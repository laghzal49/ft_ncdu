"""Exercise the Tk GUI's background scanner without opening a window."""
import importlib.util
import pathlib
import tempfile
import unittest

SRC = pathlib.Path(__file__).resolve().parents[1] / "ft_ncdu/scripts/ft_ncdu_gui.py"
SPEC = importlib.util.spec_from_file_location("ft_ncdu_gui", str(SRC))
GUI = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(GUI)


class ScannerTest(unittest.TestCase):
    def scan(self, path):
        results = []
        scanner = GUI.Scanner(path, results.append, lambda _path: None)
        scanner.start()
        scanner.join(5)
        self.assertFalse(scanner.is_alive())
        self.assertEqual(len(results), 1)
        return results[0]

    def test_totals_and_symlink_not_followed(self):
        with tempfile.TemporaryDirectory() as root:
            path = pathlib.Path(root)
            (path / "folder").mkdir()
            (path / "folder" / "nested").write_bytes(b"abc")
            (path / "file").write_bytes(b"12345")
            link = path / "link"
            link.symlink_to("folder")
            node = self.scan(path)
            children = {child.name: child for child in node.children}
            self.assertEqual(node.size, 8 + link.lstat().st_size + (path / "folder").stat().st_size)
            self.assertEqual(children["folder"].children[0].size, 3)
            self.assertTrue(children["link"].is_symlink)
            self.assertFalse(children["link"].is_dir)
            self.assertEqual(children["link"].children, [])

    def test_file_cannot_be_a_scan_root(self):
        with tempfile.NamedTemporaryFile() as entry:
            self.assertIsNone(self.scan(entry.name))


if __name__ == "__main__":
    unittest.main()
