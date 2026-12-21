import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from bridge.kframe_inspect import inspect_archive


class InspectArchiveTests(unittest.TestCase):
    def make_archive(self, entries):
        temp = tempfile.NamedTemporaryFile(suffix=".kframe", delete=False)
        temp.close()
        path = Path(temp.name)
        with zipfile.ZipFile(path, "w") as archive:
            for name, content in entries.items():
                archive.writestr(name, content)
        self.addCleanup(path.unlink, missing_ok=True)
        return str(path)

    def test_recognizes_required_metadata(self):
        path = self.make_archive({
            "manifest.json": json.dumps({"name": "Demo"}),
            "document.json": json.dumps({"frames": []}),
            "frames/000.png": b"not-decoded-here",
        })
        result = inspect_archive(path)
        self.assertTrue(result["required_files_present"])
        self.assertEqual(result["entry_count"], 3)

    def test_reports_missing_document(self):
        path = self.make_archive({"manifest.json": "{}"})
        result = inspect_archive(path)
        self.assertFalse(result["required_files_present"])
        self.assertEqual(result["missing_required_files"], ["document.json"])

    def test_rejects_parent_traversal(self):
        path = self.make_archive({
            "manifest.json": "{}",
            "document.json": "{}",
            "../outside.txt": "bad",
        })
        with self.assertRaises(ValueError):
            inspect_archive(path)

    def test_rejects_invalid_json(self):
        path = self.make_archive({
            "manifest.json": "{broken",
            "document.json": "{}",
        })
        with self.assertRaises(ValueError):
            inspect_archive(path)


if __name__ == "__main__":
    unittest.main()
