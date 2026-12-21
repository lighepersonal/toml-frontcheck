"""Exercise the CLI against a working example."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CommandTest(unittest.TestCase):
    def test_example(self):
        files = {'post.md': '+++\ntitle = "A note"\n+++\n\nHello.\n'}
        cli = Path(__file__).resolve().with_name("cli.py")
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            for name, content in files.items():
                path = workspace / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content.encode("utf-8"))
            result = subprocess.run(
                [sys.executable, str(cli), *['post.md', '--require', 'title', '--require', 'date']],
                cwd=workspace,
                text=True,
                capture_output=True,
                check=False,
            )
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(result.stdout, 'post.md: missing date\n')


if __name__ == "__main__":
    unittest.main()
