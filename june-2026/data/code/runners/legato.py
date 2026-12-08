import os
import sys
import subprocess
import glob
from pathlib import Path
from runners import OMRRunner

# Decoder patch (2026-06-03): LEGATO emits a standalone `dot` token after
# a `dur_*` token (e.g. `dur_eighth dot` = dotted eighth). The original decoder had
# no handler for `dot`, so every dotted duration was silently downgraded to its
# undotted base — LEGATO scored 0% on all dotted classes despite its raw tokens
# being correct. This is a decoder bug in OUR token->music21 step, NOT a change to
# LEGATO's pretrained weights. Set env LEGATO_STOCK_DECODER=1 to reproduce the
# original (buggy) behavior for before/after comparison.
STOCK_DECODER = os.environ.get("LEGATO_STOCK_DECODER") == "1"


class LegatoRunner(OMRRunner):
    """Run LEGATO locally on CPU. Outputs ABC tokens, converts to MusicXML via music21."""

    LEGATO_DIR = Path.home() / "omr-essential"
    CHECKPOINT = Path.home() / "omr-essential" / "checkpoint_latest.pt"
    VOCAB = Path.home() / "omr-essential" / "vocab.json"

    def name(self) -> str:
        return "LEGATO"

    def run(self, input_path: str, output_dir: str) -> list[str]:
        """Run LEGATO on input image(s). Returns list of MusicXML file paths."""
        os.makedirs(output_dir, exist_ok=True)

        # If PDF, extract pages as images first
        if input_path.lower().endswith(".pdf"):
            subprocess.run(
                ["pdftoppm", "-r", "300", input_path,
                 os.path.join(output_dir, "page"), "-png"],
                check=True
            )
            image_files = sorted(glob.glob(os.path.join(output_dir, "page-*.png")))
        else:
            image_files = [input_path]

        xml_files = []
        for i, img_path in enumerate(image_files):
            try:
                # Run inference.py with correct paths
                result = subprocess.run(
                    [sys.executable,
                     str(self.LEGATO_DIR / "inference.py"),
                     "--image", img_path,
                     "--checkpoint", str(self.CHECKPOINT),
                     "--vocab", str(self.VOCAB)],
                    capture_output=True, text=True, timeout=180,
                    cwd=str(self.LEGATO_DIR),
                    env={**os.environ, "PYTHONPATH": str(self.LEGATO_DIR)}
                )

                # Extract tokens from stdout
                abc_tokens = self._extract_tokens(result.stdout)
                if not abc_tokens:
                    continue

                # Save raw token output for reference
                token_file = os.path.join(output_dir, f"legato_page{i+1}_tokens.txt")
                with open(token_file, "w") as f:
                    f.write(" ".join(abc_tokens))

                # Convert tokens to MusicXML via music21
                xml_path = os.path.join(output_dir, f"legato_page{i+1}.musicxml")
                xml_path = self._tokens_to_musicxml(abc_tokens, xml_path)
                if xml_path:
                    xml_files.append(xml_path)

            except subprocess.TimeoutExpired:
                continue
            except Exception:
                continue

        return xml_files

    def _extract_tokens(self, stdout: str) -> list[str]:
        """Extract music tokens from inference.py stdout."""
        capture = False
        tokens = []
        for line in stdout.split("\n"):
            if "PREDICTED OUTPUT" in line:
                capture = True
                continue
            if "INFERENCE COMPLETE" in line:
                break
            if capture and line.strip() and not line.startswith("=") and not line.startswith("Generated"):
                tokens.extend(line.strip().split())
        return tokens

    def _tokens_to_musicxml(self, tokens: list[str], output_path: str) -> str:
        """Convert LEGATO token sequence to MusicXML.

        LEGATO outputs structured tokens like:
        staff_start measure_start clef_bass key_G time_4_4 pitch_G_2 dur_16th ...

        We parse these into a music21 stream.
        """
        try:
            import music21

            score = music21.stream.Score()
            part = music21.stream.Part()
            current_measure = None
            current_clef = None
            current_key = None
            current_time = None
            pending_spanners = []   # wedges to attach to the part after the loop
            open_wedge = None       # (Crescendo|Diminuendo class, start_note)

            for token in tokens:
                if token == "measure_start":
                    if current_measure is not None:
                        part.append(current_measure)
                    current_measure = music21.stream.Measure()
                    if current_clef and len(part.getElementsByClass('Measure')) == 0:
                        current_measure.append(current_clef)
                    if current_key and len(part.getElementsByClass('Measure')) == 0:
                        current_measure.append(current_key)
                    if current_time and len(part.getElementsByClass('Measure')) == 0:
                        current_measure.append(current_time)

                elif token == "measure_end":
                    continue

                elif token.startswith("clef_"):
                    clef_name = token.replace("clef_", "")
                    if clef_name == "bass":
                        current_clef = music21.clef.BassClef()
                    elif clef_name == "treble":
                        current_clef = music21.clef.TrebleClef()

                elif token.startswith("key_"):
                    key_name = token.replace("key_", "")
                    try:
                        current_key = music21.key.Key(key_name)
                    except Exception:
                        pass

                elif token.startswith("time_"):
                    parts = token.replace("time_", "").split("_")
                    if len(parts) == 2:
                        try:
                            current_time = music21.meter.TimeSignature(f"{parts[0]}/{parts[1]}")
                        except Exception:
                            pass

                elif token.startswith("pitch_"):
                    # Parse pitch like pitch_G_2, pitch_Fs_3
                    pitch_parts = token.replace("pitch_", "").rsplit("_", 1)
                    if len(pitch_parts) == 2:
                        note_name = pitch_parts[0].replace("s", "#").replace("f", "-")
                        octave = pitch_parts[1]
                        try:
                            n = music21.note.Note(f"{note_name}{octave}")
                            # Duration will be set by next dur_ token
                            if current_measure is not None:
                                current_measure.append(n)
                        except Exception:
                            pass

                elif token.startswith("dur_"):
                    dur_name = token.replace("dur_", "")
                    dur_map = {
                        "whole": 4.0, "half": 2.0, "quarter": 1.0,
                        "eighth": 0.5, "16th": 0.25, "32nd": 0.125,
                        "dotted_half": 3.0, "dotted_quarter": 1.5,
                        "dotted_eighth": 0.75
                    }
                    if dur_name in dur_map and current_measure is not None:
                        notes = current_measure.notes
                        if notes:
                            notes[-1].duration = music21.duration.Duration(dur_map[dur_name])

                elif token == "dot" and not STOCK_DECODER:
                    # Local patch: LEGATO emits `dot` as a standalone token
                    # modifying the immediately preceding note's duration.
                    # The stock decoder dropped it (0% on every dotted class).
                    if current_measure is not None:
                        notes = current_measure.notes
                        if notes:
                            notes[-1].duration.dots += 1

                elif token.startswith("art_") and not STOCK_DECODER:
                    # Local patch (2026-06-09): LEGATO emits articulation tokens
                    # (art_staccato/tenuto/marcato/...) after the note's dur_ token.
                    # The stock decoder dropped them (0% on every articulation despite
                    # the tokens being present). Propagate onto the preceding note.
                    _art_map = {
                        "staccato": music21.articulations.Staccato,
                        "staccatissimo": music21.articulations.Staccatissimo,
                        "tenuto": music21.articulations.Tenuto,
                        "marcato": music21.articulations.StrongAccent,
                        "accent": music21.articulations.Accent,
                        "up_bow": music21.articulations.UpBow,
                        "down_bow": music21.articulations.DownBow,
                    }
                    art_name = token[len("art_"):]
                    if art_name == "fermata":
                        if current_measure is not None and current_measure.notes:
                            current_measure.notes[-1].expressions.append(music21.expressions.Fermata())
                    else:
                        cls = _art_map.get(art_name)
                        if cls and current_measure is not None and current_measure.notes:
                            current_measure.notes[-1].articulations.append(cls())

                elif token.startswith("dyn_") and not STOCK_DECODER:
                    # Local patch (2026-06-09): LEGATO emits dynamics tokens
                    # (dyn_f/ff/mf/mp/p..., dyn_cresc/decresc/hairpin_end). The stock
                    # decoder dropped them (apparent 0% on dynamics despite the tokens).
                    name = token[len("dyn_"):]
                    if name == "cresc":
                        if current_measure is not None and current_measure.notes:
                            open_wedge = (music21.dynamics.Crescendo, current_measure.notes[-1])
                    elif name == "decresc":
                        if current_measure is not None and current_measure.notes:
                            open_wedge = (music21.dynamics.Diminuendo, current_measure.notes[-1])
                    elif name == "hairpin_end":
                        if open_wedge is not None and current_measure is not None and current_measure.notes:
                            wcls, start_n = open_wedge
                            sp = wcls(); sp.addSpannedElements([start_n, current_measure.notes[-1]])
                            pending_spanners.append(sp)
                            open_wedge = None
                    else:
                        # a dynamic mark (p/pp/mp/mf/f/ff/fff/sf/sfz/...)
                        try:
                            d = music21.dynamics.Dynamic(name)
                            if current_measure is not None:
                                off = current_measure.notes[-1].offset if current_measure.notes else 0.0
                                current_measure.insert(off, d)
                        except Exception:
                            pass

            # Append last measure
            if current_measure is not None:
                part.append(current_measure)

            for sp in pending_spanners:
                part.insert(0, sp)

            score.append(part)
            score.write('musicxml', fp=output_path)
            return output_path

        except Exception:
            return None
