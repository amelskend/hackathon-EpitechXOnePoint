import tempfile
import unittest
from pathlib import Path

from core.explorer import MAX_SIZE, explore


def make(root: Path, files: dict) -> None:
    for rel, size in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"x" * size)


class ExplorerTest(unittest.TestCase):
    def test_sorts_files_and_explains_exclusions(self):
        with tempfile.TemporaryDirectory() as tmp:
            make(Path(tmp), {
                "src/server.js": 10, "dist/app.js": 20, "logo.PNG": 30, ".env": 5,
                ".env.example": 5, "node_modules/a/index.js": 40, "big.js": MAX_SIZE + 1,
            })
            result = explore(Path(tmp))
        self.assertEqual([f["path"] for f in result["files"]], ["src/server.js", ".env.example"])
        reasons = {s["path"]: s["reason"] for s in result["skipped"]}
        self.assertEqual(reasons, {
            ".env": "secret potentiel, contenu non lu",
            "big.js": "trop volumineux",
            "dist/app.js": "généré ou minifié",
            "logo.PNG": "binaire",
            "node_modules/": "dépendances",
        })
        sizes = {s["path"]: s["size"] for s in result["skipped"]}
        self.assertEqual(sizes["node_modules/"], 40)
        self.assertEqual(result["errors"], [])

    def test_empty_repository_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(explore(Path(tmp))["errors"])


if __name__ == "__main__":
    unittest.main()
