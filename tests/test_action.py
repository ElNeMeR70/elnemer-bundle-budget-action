import os, tempfile, unittest
import entrypoint

class TestBundleBudget(unittest.TestCase):
    def test_gzip_measurement(self):
        with tempfile.TemporaryDirectory() as d:
            open(os.path.join(d, "app.js"), "w").write("console.log('hello');\n" * 100)
            rep = entrypoint.measure_dir(d)
            self.assertEqual(len(rep["files"]), 1)
            self.assertLess(rep["total_gzip"], rep["total_raw"])

if __name__ == "__main__":
    unittest.main()
