"""Convert ABC notation to MusicXML using music21."""
import music21
import os


def abc_to_musicxml(abc_string: str, output_path: str) -> str:
    """Convert ABC notation string to MusicXML file.

    Args:
        abc_string: ABC notation as a string
        output_path: Where to save the .musicxml file

    Returns:
        Path to the saved MusicXML file
    """
    score = music21.converter.parse(abc_string, format='abc')
    score.write('musicxml', fp=output_path)
    return output_path
