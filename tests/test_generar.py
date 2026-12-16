"""Pruebas del generador de ESTUDIO.html (sin tocar el ESTUDIO.html real).

Ejecutar:  python -m unittest discover -s tests -v
"""
import json
import sys
import tempfile
import unittest
from datetime import date, datetime, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "_web"))

import generar  # noqa: E402


class Funciones(unittest.TestCase):
    def test_dia_absoluto_y_relativo(self):
        hoy = date(2027, 1, 30)
        self.assertEqual(generar.dia("2027-03-01", hoy), "2027-03-01")
        self.assertEqual(generar.dia("+0", hoy), "2027-01-30")
        self.assertEqual(generar.dia("+3", hoy), "2027-02-02")  # cruza de mes

    def test_quitar_h1_solo_el_primero(self):
        md = "# Título\ntexto\n# Otro\n"
        self.assertEqual(generar.quitar_h1(md), "texto\n# Otro\n")

    def test_titulo(self):
        self.assertEqual(generar.titulo("# Tema 1 · Git\n", Path("T1.md")), "Tema 1 · Git")
        self.assertEqual(generar.titulo("sin título", Path("T9-Algo.md")), "T9-Algo")
        self.assertEqual(generar.titulo("# Lo que sea", Path("fallos.md")), "Mis fallos (apuntes)")

    def test_plantilla_tiene_hueco_de_datos(self):
        self.assertEqual(generar.PLANTILLA.read_text(encoding="utf-8").count("/*DATA*/"), 1)


class GenerarWeb(unittest.TestCase):
    """Genera con el contenido de ejemplo en una carpeta temporal y revisa los datos."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="estudio-test-"))
        self.antes = generar.SALIDA, generar.PLANTILLA
        generar.SALIDA = self.tmp / "ESTUDIO.html"
        generar.PLANTILLA = self.tmp / "plantilla.html"
        generar.PLANTILLA.write_text("/*DATA*/", encoding="utf-8")

    def tearDown(self):
        generar.SALIDA, generar.PLANTILLA = self.antes

    def test_datos_generados(self):
        generar.main()
        datos = json.loads(generar.SALIDA.read_text(encoding="utf-8").replace("<\\/", "</"))
        grupos = [d["group"] for d in datos["docs"]]
        self.assertGreaterEqual(len(datos["docs"]), 1)
        self.assertIn("Temas", grupos)
        # cada documento empieza por su título y las lecciones van marcadas
        for d in datos["docs"]:
            self.assertTrue(d["md"].startswith(f"# {d['title']}\n"), d["title"])
            self.assertEqual(d["kind"] == "lesson", d["group"] == "Lecciones guiadas")
        # fechas relativas resueltas y plan ordenado
        hoy = datetime.now().date()
        self.assertIn(hoy.isoformat(), datos["tareas"])
        self.assertTrue(all(not k.startswith("+") for k in datos["tareas"]))
        self.assertEqual(datos["plan"], sorted(datos["plan"], key=lambda p: (p["date"], p["time"])))
        self.assertTrue(datos["examenes"][0]["fecha"].startswith((hoy + timedelta(days=21)).isoformat()))

    def test_no_rompe_el_html_con_script(self):
        generar.main()
        self.assertNotIn("</script", generar.SALIDA.read_text(encoding="utf-8").lower())


if __name__ == "__main__":
    unittest.main()
