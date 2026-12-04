import unittest
from pathlib import Path
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

from test_registro import FakeStore
from pyrint3d.registro import list_projects


APP = Path(__file__).resolve().parents[1] / "app.py"


class AppTests(unittest.TestCase):
    def test_app_shows_configuration_when_store_is_missing(self):
        app = AppTest.from_file(str(APP), default_timeout=15).run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.title[0].value, "Pyrint3D")
        self.assertIn("Configura el repositorio", app.info[0].value)

    def test_create_project_and_attempt(self):
        store = FakeStore()
        with patch("pyrint3d.interfaz.get_store", return_value=store):
            app = AppTest.from_file(str(APP), default_timeout=15).run()
            next(button for button in app.button if button.label == "Nuevo proyecto").click().run()
            app.text_input[0].set_value("Soporte")
            next(button for button in app.button if button.label == "Guardar proyecto").click().run()
            self.assertEqual(len(app.exception), 0)
            self.assertEqual(len(store.list_paths(store.head(), "pyrint3d/projects")), 1)
            next(button for button in app.button if button.label.startswith("Soporte ·")).click().run()
            next(button for button in app.button if button.label == "Nuevo intento").click().run()
            app.text_input[0].set_value("Ender-3 V3 KE")
            app.text_input[1].set_value("PLA")
            next(button for button in app.button if button.label == "Guardar intento").click().run()
            self.assertEqual(len(app.exception), 0)
            self.assertEqual(list_projects(store, store.head())[0].attempts[0].material, "PLA")
            next(button for button in app.button if button.label.startswith("Soporte ·")).click().run()
            next(button for button in app.button if button.label == "Editar intento").click().run()
            app.text_area[0].set_value("Pieza correcta")
            next(button for button in app.button if button.label == "Guardar intento").click().run()
            self.assertEqual(len(app.exception), 0)
            self.assertEqual(list_projects(store, store.head())[0].attempts[0].comments, "Pieza correcta")

    def test_failed_publication_is_retried_without_duplicate_project(self):
        store = FakeStore()
        store.fail_after_publish = True
        with patch("pyrint3d.interfaz.get_store", return_value=store):
            app = AppTest.from_file(str(APP), default_timeout=15).run()
            next(button for button in app.button if button.label == "Nuevo proyecto").click().run()
            app.text_input[0].set_value("Prueba")
            next(button for button in app.button if button.label == "Guardar proyecto").click().run()
            self.assertTrue(app.error)
            app.run()
            next(button for button in app.button if button.label == "Verificar o reintentar el mismo guardado").click().run()
            self.assertEqual(len(list_projects(store, store.head())), 1)
            self.assertEqual(len(store.revisions), 2)


if __name__ == "__main__":
    unittest.main()
