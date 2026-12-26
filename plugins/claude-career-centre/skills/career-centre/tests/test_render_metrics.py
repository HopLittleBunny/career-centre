from __future__ import annotations

import hashlib
import os
import sys
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT_ROOT = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPT_ROOT))

from render_docx import _parse_density  # noqa: E402


class RenderMetricTests(unittest.TestCase):
    def test_bbox_parser_numbers_logical_pages_sequentially(self) -> None:
        xml = """<?xml version="1.0" encoding="UTF-8"?>
<doc xmlns="http://www.w3.org/1999/xhtml">
  <page width="612" height="792"><flow><block><line>
    <word xMin="72" yMin="100" xMax="120" yMax="112">First</word>
  </line></block></flow></page>
  <page width="612" height="792"><flow><block><line>
    <word xMin="72" yMin="200" xMax="130" yMax="214">Second</word>
  </line></block></flow></page>
</doc>"""
        with tempfile.TemporaryDirectory() as temporary:
            bbox = Path(temporary) / "bbox.xml"
            bbox.write_text(xml, encoding="utf-8")
            pages = _parse_density(bbox)
        self.assertEqual([page["page"] for page in pages], [1, 2])
        self.assertGreater(pages[0]["body_fill_ratio"], 0)
        self.assertGreater(pages[1]["body_fill_ratio"], pages[0]["body_fill_ratio"])

    def test_missing_docx_fails_cleanly_and_writes_a_report(self) -> None:
        renderer = SCRIPT_ROOT / "render_docx.py"
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            process = subprocess.run(
                [
                    sys.executable,
                    str(renderer),
                    str(root / "missing.docx"),
                    "--output-dir",
                    str(root / "render"),
                    "--expected-pages",
                    "2",
                ],
                capture_output=True,
                text=True,
            )
            report = (root / "render" / "missing_Render_Validation.json").read_text(encoding="utf-8")
        self.assertEqual(process.returncode, 2)
        self.assertIn("Source DOCX is missing", report)
        self.assertNotIn("Traceback", process.stderr)
        self.assertEqual(json.loads(report)["source_docx"], "missing.docx")

    def test_missing_rendering_dependency_is_reported_as_pending(self) -> None:
        renderer = SCRIPT_ROOT / "render_docx.py"
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            docx = root / "Candidate_CV.docx"
            from docx import Document
            Document().save(docx)
            source = docx.read_bytes()
            empty_bin = root / "empty-bin"
            empty_bin.mkdir()
            environment = os.environ.copy()
            environment["PATH"] = str(empty_bin)
            process = subprocess.run(
                [
                    sys.executable,
                    str(renderer),
                    str(docx),
                    "--output-dir",
                    str(root / "render"),
                    "--expected-pages",
                    "2",
                ],
                capture_output=True,
                text=True,
                env=environment,
            )
            report = json.loads(
                (root / "render" / "Candidate_CV_Render_Validation.json").read_text(encoding="utf-8")
            )
        self.assertEqual(process.returncode, 2)
        self.assertNotIn("Traceback", process.stderr)
        self.assertEqual(report["status"], "pending")
        self.assertEqual(report["visual_inspection"], "pending")
        # An empty PATH hides all four tools, and the reason names each of them.
        self.assertEqual(
            report["reasons"],
            ["Missing rendering dependency: LibreOffice/soffice, pdftoppm, pdftotext, pdfinfo"],
        )
        self.assertEqual(report["source_sha256"], hashlib.sha256(source).hexdigest())


if __name__ == "__main__":
    unittest.main()

class RendererSafety(unittest.TestCase):
    def test_rejects_active_input_and_preserves_plain_docx(self):
        import zipfile
        from docx import Document
        from render_docx import _check_docx
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/'sample.docx'
            Document().save(f)
            _check_docx(f)
            with zipfile.ZipFile(f,'a') as z:
                z.writestr('word/vbaProject.bin',b'fixture')
            with self.assertRaises(ValueError):
                _check_docx(f)
            Document().save(f)
            with zipfile.ZipFile(f,'a') as z:
                z.writestr('word/_rels/fixture.xml.rels','<Relationships><Relationship Type="image" TargetMode="External" Target="https://example.invalid/image"/></Relationships>')
            with self.assertRaises(ValueError):
                _check_docx(f)

    def test_docx_doctype_rejected_before_open_or_render(self):
        import zipfile
        from docx import Document
        from render_docx import _check_docx
        from validate_docx import validate
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "sample.docx"
            for part in ("customXml/sample.xml", "word/_rels/sample.xml.rels"):
                with self.subTest(part=part):
                    Document().save(f)
                    with zipfile.ZipFile(f, "a") as archive:
                        archive.writestr(part, "<!DOCTYPE sample><sample/>".encode("utf-16"))
                    with self.assertRaisesRegex(ValueError, "DOCTYPE"):
                        _check_docx(f)
                    self.assertIn("DOCTYPE", str(validate(f)["errors"]))
                    from review_cv_text import extract_text
                    with self.assertRaisesRegex(ValueError, "DOCTYPE"):
                        extract_text(f)

    def test_isolated_process(self):
        from unittest.mock import patch
        import render_docx
        with patch.dict('os.environ',{'TEST_PRIVATE':'do not inherit'}), patch('render_docx.subprocess.run') as run:
            render_docx._run(['test'])
            self.assertNotIn('TEST_PRIVATE',run.call_args.kwargs['env'])
