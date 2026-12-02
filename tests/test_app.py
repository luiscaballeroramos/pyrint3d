import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


APP = Path(__file__).resolve().parents[1] / "app.py"


class AppTests(unittest.TestCase):
    def test_empty_app_loads(self):
        app = AppTest.from_file(str(APP), default_timeout=15).run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.title[0].value, "Pyrint3D")
        self.assertEqual(app.caption[0].value, "Aplicación en preparación.")


if __name__ == "__main__":
    unittest.main()
