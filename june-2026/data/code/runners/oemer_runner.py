import os
import subprocess
import glob
from runners import OMRRunner


class OemerRunner(OMRRunner):
    """Run Oemer (end-to-end neural OMR). Outputs MusicXML."""

    def name(self) -> str:
        return "Oemer"

    def run(self, input_path: str, output_dir: str) -> list[str]:
        """Run Oemer on input image. Returns list of MusicXML file paths.

        Oemer works on images (PNG/JPG), not PDFs. If given a PDF,
        we extract pages as images first.
        """
        os.makedirs(output_dir, exist_ok=True)

        # If PDF, extract pages as images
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
                    ["oemer", img_path, "-o", output_dir],
                    capture_output=True, text=True, timeout=120
                )
                # Oemer outputs .musicxml files in the output dir
                new_xmls = glob.glob(os.path.join(output_dir, "*.musicxml"))
                xml_files.extend(new_xmls)
            except subprocess.TimeoutExpired:
                continue
            except Exception as e:
                continue

        return xml_files
