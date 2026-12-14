import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINKS_SCRIPT = ROOT / "_tools" / "links.py"
INDEX_SCRIPT = ROOT / "_tools" / "index.py"


class TestLinksAndIndex(unittest.TestCase):
    def test_workspace_links_pass(self):
        res = subprocess.run(
            [sys.executable, "-I", str(LINKS_SCRIPT)],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(res.returncode, 0, f"links.py failed:\n{res.stdout}\n{res.stderr}")
        self.assertIn("0 broken", res.stdout)

    def test_links_skips_gitignored_setup_and_checks_templates_strictly(self):
        with tempfile.TemporaryDirectory(prefix="acm-links-") as tmp:
            ws = Path(tmp)
            (ws / "setup").mkdir()
            (ws / "workflows" / "01_demo").mkdir(parents=True)
            (ws / "_shared").mkdir()
            (ws / "_shared" / "ok.md").write_text("# OK\n", encoding="utf-8")

            # Personal gitignored setup/my-voice.md and user_files/ drafts with root-relative web paths should be skipped
            (ws / "setup" / "my-voice.md").write_text(
                "![Banner](/assets/writeups/demo/banner.png)\n",
                encoding="utf-8",
            )
            (ws / "user_files" / "drafts" / "01_draft").mkdir(parents=True)
            (ws / "user_files" / "drafts" / "01_draft" / "demo.md").write_text(
                "![Missing](assets/not-in-repo.png)\n",
                encoding="utf-8",
            )
            (ws / "workflows" / "01_demo" / "CONTEXT.md").write_text(
                "# Demo\n\n## Inputs\n- Reference: `../../_shared/ok.md`\n",
                encoding="utf-8",
            )
            ok = subprocess.run(
                [sys.executable, "-I", str(LINKS_SCRIPT), str(ws)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)

            # Broken Template input should fail strictly even when parent directory exists
            (ws / "_templates").mkdir()
            (ws / "workflows" / "01_demo" / "CONTEXT.md").write_text(
                "# Demo\n\n## Inputs\n- Template (when creating): `../../_templates/missing.md`\n",
                encoding="utf-8",
            )
            bad = subprocess.run(
                [sys.executable, "-I", str(LINKS_SCRIPT), str(ws)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(bad.returncode, 1)
            self.assertIn("missing.md", bad.stdout)

    def test_index_generates_lab_index(self):
        with tempfile.TemporaryDirectory(prefix="acm-index-") as tmp:
            labs = Path(tmp) / "labs"
            (labs / "htb-alpha").mkdir(parents=True)
            (labs / "htb-beta").mkdir(parents=True)
            (labs / "htb-alpha" / "CONTEXT.md").write_text(
                "---\ntitle: Alpha\ndescription: AD lab\nstatus: debriefed\n---\n# Alpha\n",
                encoding="utf-8",
            )
            (labs / "htb-beta" / "CONTEXT.md").write_text(
                "---\ntitle: Beta\ndescription: Web lab\nstatus: active\n---\n# Beta\n",
                encoding="utf-8",
            )
            res = subprocess.run(
                [sys.executable, "-I", str(INDEX_SCRIPT), str(labs)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            idx_text = (labs / "_index.md").read_text(encoding="utf-8")
            self.assertIn("[Alpha](htb-alpha/CONTEXT.md) - AD lab (debriefed)", idx_text)
            self.assertIn("[Beta](htb-beta/CONTEXT.md) - Web lab (active)", idx_text)


if __name__ == "__main__":
    unittest.main()
