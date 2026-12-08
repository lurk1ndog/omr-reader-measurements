"""Claude Opus 4.7 vision runner for OMR.

Reads a PNG, asks Claude for a structured note list via the Anthropic API,
converts the JSON to MusicXML via music21. Output matches the OMRRunner
interface so it plugs into run_batch.py unchanged.
"""
from __future__ import annotations

import base64
import json
import os
from pathlib import Path

import anthropic
import music21

from runners import OMRRunner


def _load_env_file(path: Path) -> None:
    """Tiny .env loader — sets each KEY=VALUE if not already in os.environ."""
    if not path.exists():
        return
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip())


# Load API keys from ~/omr-eval/.env at module import time so worker processes
# in ProcessPoolExecutor pick them up.
_load_env_file(Path.home() / "omr-eval" / ".env")


SYSTEM_PROMPT = (
    "You are an expert music transcriber. You will be shown an image of a "
    "single staff of Western music notation. Transcribe every note in the "
    "order it appears, left to right.\n\n"
    "For each note, output:\n"
    "- `pitch`: Scientific Pitch Notation (SPN). C4 is middle C. Examples: "
    "'C4', 'F#5', 'Bb3', 'Eb4'. Use sharps and flats consistent with the "
    "key signature shown on the staff.\n"
    "- `duration`: one of 'whole', 'half', 'dotted-half', 'quarter', "
    "'dotted-quarter', 'eighth', 'dotted-eighth', '16th', '32nd'.\n\n"
    "Ignore the clef name — derive each pitch from where the notehead sits "
    "on the staff under the printed clef.\n"
    "Output structured JSON only. No commentary, no markdown."
)


OUTPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "notes": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "pitch": {"type": "string"},
                    "duration": {
                        "type": "string",
                        "enum": [
                            "whole", "half", "dotted-half",
                            "quarter", "dotted-quarter",
                            "eighth", "dotted-eighth",
                            "16th", "32nd",
                        ],
                    },
                },
                "required": ["pitch", "duration"],
                "additionalProperties": False,
            },
        },
    },
    "required": ["notes"],
    "additionalProperties": False,
}


DURATION_QL = {
    "whole": 4.0,
    "half": 2.0,
    "dotted-half": 3.0,
    "quarter": 1.0,
    "dotted-quarter": 1.5,
    "eighth": 0.5,
    "dotted-eighth": 0.75,
    "16th": 0.25,
    "32nd": 0.125,
}


class ClaudeOpusRunner(OMRRunner):
    """Run Claude Opus 4.8 vision on a PNG, produce MusicXML."""

    MODEL = "claude-opus-4-8"

    def __init__(self) -> None:
        # SDK reads ANTHROPIC_API_KEY from env (loaded above)
        self.client = anthropic.Anthropic()

    def name(self) -> str:
        return "Claude Opus 4.7"

    def run(self, input_path: str, output_dir: str) -> list[str]:
        out_dir = Path(output_dir)
        out_dir.mkdir(parents=True, exist_ok=True)

        with open(input_path, "rb") as f:
            image_data = base64.standard_b64encode(f.read()).decode("utf-8")

        response = self.client.messages.create(
            model=self.MODEL,
            max_tokens=4000,
            system=SYSTEM_PROMPT,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image",
                            "source": {
                                "type": "base64",
                                "media_type": "image/png",
                                "data": image_data,
                            },
                        },
                        {"type": "text", "text": "Transcribe this music."},
                    ],
                }
            ],
            output_config={
                "format": {"type": "json_schema", "schema": OUTPUT_SCHEMA},
            },
        )

        # Save raw response for debugging
        raw_path = out_dir / "claude_response.json"
        text = next(b.text for b in response.content if b.type == "text")
        raw_path.write_text(text)

        # Also save usage stats (token counts) for cost tracking
        usage_path = out_dir / "claude_usage.json"
        usage_path.write_text(json.dumps({
            "input_tokens": response.usage.input_tokens,
            "output_tokens": response.usage.output_tokens,
            "cache_read_input_tokens": getattr(response.usage, "cache_read_input_tokens", 0),
            "cache_creation_input_tokens": getattr(response.usage, "cache_creation_input_tokens", 0),
        }))

        data = json.loads(text)
        notes_data = data.get("notes", [])
        if not notes_data:
            return []

        score = music21.stream.Score()
        part = music21.stream.Part()
        for n in notes_data:
            try:
                note = music21.note.Note(n["pitch"])
                note.duration = music21.duration.Duration(DURATION_QL[n["duration"]])
                part.append(note)
            except Exception:
                # Skip notes that don't parse (e.g. malformed pitch string).
                # We still want a partial output so the scorer can grade what we have.
                continue
        score.append(part)

        out_xml = out_dir / "claude_output.musicxml"
        score.write("musicxml", fp=str(out_xml))
        return [str(out_xml)]
