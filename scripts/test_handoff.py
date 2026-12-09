import tempfile
import unittest
from pathlib import Path
from verify_handoff import verify

class Ledger(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        (self.root / "poster.pdf").write_bytes(b"synthetic path fixture, not a real PDF")

    def row(self, kind="static-visual-inspected", ev="viewed-export"):
        return {"path":"poster.pdf","status":"ready","claims":[{"kind":kind,"evidence":{"kind":ev,"note":"Synthetic observation fixture"}}]}

    def check(self, *rows):
        return verify({"outputs":list(rows)}, self.root)

    def test_static(self):
        self.assertEqual([], self.check(self.row()))
    def test_pdf_is_not_print(self):
        self.assertIn("requires observed-physical-print", self.check(self.row("physical-print-inspected"))[0])
    def test_transcript_is_not_audio(self):
        self.assertIn("requires listened-audio", self.check(self.row("audio-verified","read-transcript"))[0])
    def test_still_is_not_runtime(self):
        self.assertIn("requires ran-runtime", self.check(self.row("runtime-tested"))[0])
    def test_pdf_is_not_editable_source(self):
        self.assertIn("requires opened-native-file", self.check(self.row("native-editability-verified"))[0])
    def test_missing_ready_output(self):
        self.assertTrue(self.check(dict(self.row(), path="missing.pdf")))
    def test_pending_requires_no_claims(self):
        self.assertTrue(self.check(dict(self.row(), status="pending", reason="no renderer")))
        self.assertEqual([], self.check(dict(self.row(), status="pending", reason="no renderer", claims=[])))
    def test_path_traversal_and_duplicate(self):
        self.assertTrue(self.check(dict(self.row(), path="../outside.pdf")))
        self.assertTrue(self.check(self.row(), self.row()))
        root = self.root / "artifact-root"
        root.mkdir()
        (root / "escape.pdf").symlink_to(self.root / "poster.pdf")
        row = dict(self.row(), path="escape.pdf")
        self.assertIn("escapes", verify({"outputs":[row]}, root)[0])
    def test_malformed(self):
        self.assertTrue(verify(None,self.root))
        self.assertTrue(self.check(dict(self.row(), claims=[{"kind":[]}])))

if __name__ == "__main__":
    unittest.main()
