from abc import ABC, abstractmethod


class OMRRunner(ABC):
    """Base class for OMR engine runners."""

    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def run(self, input_path: str, output_dir: str) -> str:
        """Run OMR on input file. Returns path to MusicXML output."""
        pass
