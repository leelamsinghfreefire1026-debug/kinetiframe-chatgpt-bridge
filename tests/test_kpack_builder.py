import json
import struct
import tempfile
import unittest
import zipfile
from pathlib import Path

from bridge.kpack_builder import PNG_SIGNATURE, build_pack


def write_png_header(path: Path, width: int, height: int) -> None:
    # Minimal PNG header for builder validation tests; pixel decoding is KinetiFrame's job.
    path.write_bytes(
        PNG_SIGNATURE + struct.pack(">I", 13) + b"IHDR"
        + struct.pack(">II", width, height) + bytes([8, 6, 0, 0, 0])
        + b"\x00\x00\x00\x00"
    )


class BuildPackTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)

    def test_builds_pack_with_manifest_and_flat_png_names(self):
        image = self.root / "Naruto idle.png"
        write_png_header(image, 512, 512)
        output = self.root / "test.kpack"
        result = build_pack([str(image)], str(output), "Naruto poses")
        self.assertTrue(result["ok"])
        with zipfile.ZipFile(output) as archive:
            self.assertEqual(set(archive.namelist()), {"meta.json", "frame_000.png"})
            manifest = json.loads(archive.read("meta.json"))
        self.assertEqual(manifest["total_items"], 1)
        self.assertEqual(manifest["items"][0]["name"], "Naruto idle")

    def test_rejects_non_square_or_wrong_dimension_image(self):
        image = self.root / "pose.png"
        write_png_header(image, 256, 512)
        with self.assertRaises(ValueError):
            build_pack([str(image)], str(self.root / "x.kpack"), "Test")

    def test_does_not_overwrite_without_force(self):
        image = self.root / "pose.png"
        write_png_header(image, 512, 512)
        output = self.root / "x.kpack"
        output.write_bytes(b"keep")
        with self.assertRaises(FileExistsError):
            build_pack([str(image)], str(output), "Test")
        self.assertEqual(output.read_bytes(), b"keep")

    def test_rejects_duplicate_names(self):
        a = self.root / "pose.png"
        b = self.root / "POSE.PNG"
        write_png_header(a, 512, 512)
        write_png_header(b, 512, 512)
        with self.assertRaises(ValueError):
            build_pack([str(a), str(b)], str(self.root / "x.kpack"), "Test")


if __name__ == "__main__":
    unittest.main()
