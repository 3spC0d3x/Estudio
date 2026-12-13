"""Genera ESTUDIO.html a partir de los .md de la carpeta contenido/.

Uso: doble clic en ACTUALIZAR-WEB.cmd (o: python _web/generar.py).
Sin dependencias: solo la biblioteca estandar de Python.

contenido/
  plan.json        nombre, examenes y tareas por dia (opcional)
  guia.md          como estudiar (grupo "Guia")
  lecciones/*.md   lecciones guiadas paso a paso
  temas/*.md       temas con resumen, ejercicios, test y flashcards
  simulacros/*.md  examenes de practica
  fallos.md        tus apuntes de fallos
"""
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CONTENIDO = RAIZ / "contenido"
PLANTILLA = Path(__file__).resolve().parent / "plantilla.html"
SALIDA = RAIZ / "ESTUDIO.html"

GRUPOS = [
    ("Lecciones guiadas", ["lecciones/*.md"]),
    ("Guía", ["guia.md"]),
    ("Temas", ["temas/*.md"]),
    ("Simulacros", ["simulacros/*.md"]),
    ("Apuntes", ["fallos.md"]),
]
RELATIVO = re.compile(r"^\+(\d+)$")


def titulo(md: str, archivo: Path) -> str:
    if archivo.name == "fallos.md":
        return "Mis fallos (apuntes)"
    m = re.search(r"^#\s+(.+)$", md, re.M)
    return (m.group(1) if m else archivo.stem).strip()


def quitar_h1(md: str) -> str:
    """El titulo ya se pinta aparte: quita el primer '# ...'."""
    return re.sub(r"^#\s+.+\n?", "", md, count=1, flags=re.M)


def dia(clave: str, hoy: date) -> str:
    """'2027-03-01' se queda igual; '+3' = dentro de 3 dias (para que la demo no caduque)."""
    m = RELATIVO.match(clave.strip())
    return (hoy + timedelta(days=int(m.group(1)))).isoformat() if m else clave.strip()


def cargar_plan(hoy: date) -> dict:
    ruta = CONTENIDO / "plan.json"
    if not ruta.exists():
        return {}
    plan = json.loads(ruta.read_text(encoding="utf-8"))
    examenes = []
    for e in plan.get("examenes", []):
        fecha, _, hora = e["fecha"].partition("T")
        examenes.append({"n": e["n"], "fecha": f"{dia(fecha, hoy)}T{hora or '09:00'}"})
    tareas = {dia(k, hoy): v for k, v in plan.get("tareas", {}).items()}
    sesiones = [{"date": dia(s["date"], hoy), "time": s.get("time", ""), "title": s["title"]}
                for s in plan.get("sesiones", [])]
    return {"nombre": plan.get("nombre", ""), "examenes": examenes, "tareas": tareas, "plan": sesiones}


def main():
    hoy = datetime.now().date()
    docs = []
    for grupo, patrones in GRUPOS:
        for patron in patrones:
            for f in sorted(CONTENIDO.glob(patron)):
                md = f.read_text(encoding="utf-8")
                t = titulo(md, f)
                docs.append({"group": grupo, "title": t,
                             "kind": "lesson" if grupo == "Lecciones guiadas" else "doc",
                             "md": f"# {t}\n" + quitar_h1(md)})
    datos = {"docs": docs, "nombre": "", "examenes": [], "tareas": {}, "plan": []}
    datos.update(cargar_plan(hoy))
    datos["plan"].sort(key=lambda p: (p["date"], p["time"]))
    js = json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")
    html = PLANTILLA.read_text(encoding="utf-8").replace("/*DATA*/", js, 1)
    SALIDA.write_text(html, encoding="utf-8")
    print(f"OK: {SALIDA.name} ({len(docs)} documentos, {len(datos['tareas'])} dias con tareas)")


if __name__ == "__main__":
    main()
