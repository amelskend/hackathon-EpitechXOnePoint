import tempfile
import unittest
from pathlib import Path

from main import audit
from core.runner import AXES


class PipelineTest(unittest.TestCase):
    def test_pipeline_writes_the_three_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "out"
            audit(Path(tmp), AXES, output)
            for name in ("audit.md", "findings.json", "coverage.json"):
                self.assertTrue((output / name).is_file())


if __name__ == "__main__":
    unittest.main()
