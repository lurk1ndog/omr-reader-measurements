import os
import subprocess
import glob
from runners import OMRRunner


class HomrRunner(OMRRunner):
    """Run HOMR (hybrid UNet + transformer OMR). Outputs MusicXML."""

    def name(self) -> str:
        return "HOMR"

    def run(self, input_path: str, output_dir: str) -> list[str]:
        """Run HOMR on input image(s). Returns list of MusicXML file paths."""
        import sys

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
        for img_path in image_files:
            try:
                result = subprocess.run(
                    [sys.executable, "-m", "homr", img_path],
                    capture_output=True, text=True, timeout=180
                )
                # HOMR saves .musicxml in the same directory as the input image
                img_dir = os.path.dirname(img_path)
                img_stem = os.path.splitext(os.path.basename(img_path))[0]
                possible_outputs = [
                    os.path.join(img_dir, img_stem + ".musicxml"),
                    os.path.join(img_dir, img_stem + ".xml"),
                    os.path.join(output_dir, img_stem + ".musicxml"),
                ]
                for out in possible_outputs:
                    if os.path.exists(out):
                        xml_files.append(out)
                        break
            except subprocess.TimeoutExpired:
                continue
            except Exception:
                continue

        return xml_files
