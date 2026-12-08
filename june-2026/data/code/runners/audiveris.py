import subprocess
import os
import zipfile
import glob
from runners import OMRRunner


class AudiverisRunner(OMRRunner):

    AUDIVERIS_PATH = "/Applications/Audiveris.app/Contents/MacOS/Audiveris"

    def name(self) -> str:
        return "Audiveris"

    def run(self, input_path: str, output_dir: str) -> list[str]:
        """Run Audiveris on input PDF. Returns list of MusicXML file paths."""
        os.makedirs(output_dir, exist_ok=True)

        result = subprocess.run(
            [self.AUDIVERIS_PATH, "-batch", "-transcribe", "-export",
             "-output", output_dir, input_path],
            capture_output=True, text=True, timeout=300
        )

        # Audiveris outputs .mxl files (compressed MusicXML)
        mxl_files = glob.glob(os.path.join(output_dir, "*.mxl"))

        # Unzip each .mxl to get .musicxml
        xml_files = []
        for mxl in mxl_files:
            extract_dir = mxl.replace(".mxl", "")
            os.makedirs(extract_dir, exist_ok=True)
            with zipfile.ZipFile(mxl, 'r') as z:
                z.extractall(extract_dir)
            # Find the .xml file inside
            for f in glob.glob(os.path.join(extract_dir, "**/*.xml"), recursive=True):
                if "META-INF" not in f:
                    xml_files.append(f)

        return xml_files
