import json, struct, tempfile, unittest, zipfile, zlib
from pathlib import Path
from bridge.kpack_validator import PNG_SIGNATURE, validate_pack

def chunk(kind, payload):
    return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", zlib.crc32(kind + payload) & 0xffffffff)

def make_png(width, height):
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    raw = b"".join(b"\x00" + bytes((0, 0, 0, 0)) * width for _ in range(height))
    return PNG_SIGNATURE + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b"")

class KpackValidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)
    def write_pack(self, entries):
        path = self.root / "sample.kpack"
        with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for name, data in entries.items(): archive.writestr(name, data)
        return path
    def manifest(self, filename="frame_000.png"):
        return json.dumps({"pack_name":"Sample pack","author":"","total_items":1,
            "canvas_dimension":2,"items":[{"file":filename,"index":0,"name":"Pose","desc":""}]}).encode()
    def test_accepts_valid_pack(self):
        path = self.write_pack({"meta.json":self.manifest(),"frame_000.png":make_png(2,2)})
        self.assertTrue(validate_pack(str(path))["ok"])
    def test_rejects_path_traversal(self):
        path = self.write_pack({"meta.json":self.manifest("../escape.png"),"../escape.png":b"x"})
        with self.assertRaisesRegex(ValueError,"plain root filename"): validate_pack(str(path))
    def test_rejects_unlisted_file(self):
        path = self.write_pack({"meta.json":self.manifest(),"frame_000.png":make_png(2,2),"extra.png":make_png(2,2)})
        with self.assertRaisesRegex(ValueError,"unlisted"): validate_pack(str(path))
    def test_rejects_bad_png_crc(self):
        bad = bytearray(make_png(2,2)); bad[29] ^= 0xff
        path = self.write_pack({"meta.json":self.manifest(),"frame_000.png":bytes(bad)})
        with self.assertRaisesRegex(ValueError,"CRC mismatch"): validate_pack(str(path))
    def test_rejects_wrong_dimensions(self):
        path = self.write_pack({"meta.json":self.manifest(),"frame_000.png":make_png(3,2)})
        with self.assertRaisesRegex(ValueError,"expected 2x2"): validate_pack(str(path))

if __name__ == "__main__": unittest.main()
