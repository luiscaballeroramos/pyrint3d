import copy
import importlib.util
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1] / "docs" / "investigacion-3d"
SPEC = importlib.util.spec_from_file_location("biblioteca", ROOT / "herramientas" / "biblioteca.py")
assert SPEC is not None and SPEC.loader is not None
biblioteca = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(biblioteca)


class MigracionTest(unittest.TestCase):
    def setUp(self):
        self.documentos = {
            "fuentes.md": (
                "# Fuentes\n\n### O01\n[Primera](https://example.org/a) — nota.\n\n"
                "### O20\n[Segunda](https://example.org/b) — 2026-12-02; nota.\n"
            ),
            "temas/velocidad.md": (
                "# Velocidad\n\n| ID | Cuándo | Acción | Fuente |\n"
                "| --- | --- | --- | --- |\n"
                "| VEL-010 | Caudal | Medir 12 mm³/s. | [O01](../fuentes.md#o01) |\n"
                "| VEL-011 | Contraste | Verificar ambos límites. | C: "
                "[O01](../fuentes.md#o01), [O20](../fuentes.md#o20) |\n"
            ),
        }
        self.datos, self.plantillas = biblioteca.extraer(self.documentos)

    def test_roundtrip_con_valores_y_varias_fuentes(self):
        self.assertEqual(biblioteca.renderizar(self.datos, self.plantillas), self.documentos)
        ficha = self.datos["fichas"][1]
        self.assertEqual(ficha["evidencias"], ["EV-O01", "EV-O20"])
        self.assertEqual(ficha["grado_heredado"], "C")
        self.assertIsNone(self.datos["evidencias"][0]["afirmacion"])
        self.assertEqual(self.datos["fuentes"][0]["fechas_consulta"], ["2026-12-01", "2026-12-02"])

    def test_contradiccion_no_se_borra_en_jsonl(self):
        evidencia = self.datos["evidencias"][1]
        evidencia.update(estado="contradicha", discrepancias="La segunda fuente indica otro límite.")
        with tempfile.TemporaryDirectory() as directorio:
            ruta = Path(directorio) / "evidencias.jsonl"
            biblioteca.escribir_jsonl(ruta, self.datos["evidencias"])
            self.assertEqual(biblioteca.cargar_jsonl(ruta)[1], evidencia)
        with self.assertRaisesRegex(ValueError, "Evidencia no aceptada"):
            biblioteca.renderizar(self.datos, self.plantillas)

    def test_id_retirado_no_se_reutiliza(self):
        retirado = self.datos["fichas"][-1]
        self.assertEqual((retirado["id"], retirado["sucesor"]), ("ACC-002", "VEL-010"))
        retirado["estado"] = "aceptada"
        with self.assertRaisesRegex(ValueError, "ACC-002"):
            biblioteca.renderizar(self.datos, self.plantillas)

    def test_referencias_invalidas_y_duplicadas(self):
        for campo, valor in (("evidencias", ["EV-inexistente"]), ("sucesor", "VEL-999")):
            datos = copy.deepcopy(self.datos)
            ficha = datos["fichas"][0] if campo == "evidencias" else datos["fichas"][-1]
            ficha[campo] = valor
            with self.subTest(campo=campo), self.assertRaises(ValueError):
                biblioteca.renderizar(datos, self.plantillas)
        datos = copy.deepcopy(self.datos)
        datos["fuentes"].append(copy.deepcopy(datos["fuentes"][0]))
        with self.assertRaisesRegex(ValueError, "duplicado"):
            biblioteca.renderizar(datos, self.plantillas)
        datos = copy.deepcopy(self.datos)
        datos["fuentes"][0]["derivadas_de"] = ["O999"]
        with self.assertRaisesRegex(ValueError, "Fuente de origen inválida"):
            biblioteca.renderizar(datos, self.plantillas)

    def test_plantillas_no_pueden_omitir_o_duplicar_entradas(self):
        for cambio in ("omitir", "duplicar"):
            plantillas = self.plantillas.copy()
            token = "{{FICHA:VEL-010}}"
            plantillas["temas/velocidad.md"] = plantillas["temas/velocidad.md"].replace(
                token, "" if cambio == "omitir" else token + token
            )
            with self.subTest(cambio=cambio), self.assertRaises(ValueError):
                biblioteca.renderizar(self.datos, plantillas)

    def test_corpus_actual_roundtrip(self):
        rutas = [ROOT / "fuentes.md", *sorted((ROOT / "temas").glob("*.md"))]
        documentos = {ruta.relative_to(ROOT).as_posix(): ruta.read_text(encoding="utf-8") for ruta in rutas}
        datos, plantillas = biblioteca.extraer(documentos)
        self.assertGreaterEqual(len(datos["fichas"]), 303)
        self.assertGreaterEqual(len(datos["fuentes"]), 115)
        self.assertEqual(biblioteca.renderizar(datos, plantillas), documentos)


if __name__ == "__main__":
    unittest.main()
