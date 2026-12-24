<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/banner-movil.es.svg">
    <img src="assets/banner.es.svg" alt="ESTUDIO — web de estudio offline, by 3spC0d3x" width="100%">
  </picture>
</p>

<p align="center">
  <img alt="autor" src="https://img.shields.io/badge/BY-3spC0d3x-ffffff?style=for-the-badge&labelColor=000000">
  <img alt="versión" src="https://img.shields.io/badge/VERSION-1.0.0-2b2b2b?style=for-the-badge&labelColor=000000">
  <img alt="offline" src="https://img.shields.io/badge/UN%20SOLO%20HTML-SIN%20INTERNET-2b2b2b?style=for-the-badge&labelColor=000000">
  <img alt="python" src="https://img.shields.io/badge/GENERADOR-PYTHON%20STDLIB-2b2b2b?style=for-the-badge&labelColor=000000">
  <a href="https://github.com/3spC0d3x/Estudio/actions/workflows/ci.yml"><img alt="tests" src="https://img.shields.io/github/actions/workflow/status/3spC0d3x/Estudio/ci.yml?branch=main&label=TESTS&style=for-the-badge&labelColor=000000&color=2b2b2b"></a>
  <a href="https://github.com/3spC0d3x/Estudio/actions/workflows/codeql.yml"><img alt="codeql" src="https://img.shields.io/github/actions/workflow/status/3spC0d3x/Estudio/codeql.yml?branch=main&label=CODEQL&style=for-the-badge&labelColor=000000&color=2b2b2b"></a>
  <img alt="licencia" src="https://img.shields.io/badge/LICENCIA-MIT-2b2b2b?style=for-the-badge&labelColor=000000">
</p>

<p align="center"><a href="README.md">English</a> · <b>Español</b></p>

<p align="center"><code>// LECCIONES GUIADAS · TESTS QUE SE CORRIGEN SOLOS · FLASHCARDS ESPACIADAS · POMODORO //</code></p>

---

## `01 /` Qué es

**GHOST//ESTUDIO** convierte tus apuntes en Markdown en **una sola página HTML** para estudiar sin
conexión: lecciones paso a paso con preguntas, temas con test autocorregido, flashcards con repaso
espaciado, un plan de «hoy toca», cuenta atrás a los exámenes y un pomodoro integrado.
El progreso se guarda en tu navegador.

<p align="center">
  <img src="assets/inicio.png" alt="Inicio de GHOST//ESTUDIO con el temario de ejemplo" width="820"><br>
  <img src="assets/test.png" alt="Test autocorregido de un tema de ejemplo" width="820"><br>
  <sub><code>CAPTURAS CON EL TEMARIO DE EJEMPLO (GIT Y HTML)</code></sub>
</p>

<p align="center">
  <img src="assets/demo.gif" alt="Demo animada" width="820"><br>
  <sub><code>DEMO · TEMARIO DE EJEMPLO</code></sub>
</p>

## `02 /` Cómo se usa

- **Solo mirar:** abre `ESTUDIO.html` con doble clic. Ya viene generado con el temario de ejemplo.
- **Con tu temario:** escribe tus `.md` en `contenido/` y haz doble clic en **`ACTUALIZAR-WEB.cmd`**
  (o `python _web\generar.py`). Necesita Python 3.9+, sin dependencias.

```
contenido/
  plan.json        tu nombre, exámenes y tareas por día (opcional)
  guia.md          cómo estudiar
  lecciones/*.md   lecciones guiadas paso a paso
  temas/*.md       temas: resumen, ejercicios, test y flashcards
  simulacros/*.md  exámenes de práctica (opcional)
  fallos.md        tus apuntes de fallos
```

**Pruebas:** `python -m unittest discover -s tests -v` comprueba el generador con el temario de ejemplo. Se
ejecutan solas en **GitHub Actions** con cada cambio (insignia **TESTS**). Historial en [CHANGELOG.md](CHANGELOG.md).

## `03 /` Formato de los archivos

**Tema** (`temas/*.md`): secciones `##`. Una sección cuyo título contiene **Test** se convierte en test, y
una que contiene **Flashcards**, en tarjetas.

```markdown
## 5. Test tipo examen
1. ¿Qué hace git add? a) Guarda un commit b) Prepara cambios c) Sube al servidor
2. V/F: Una rama sirve para trabajar en paralelo.

<details><summary>Soluciones</summary>
1b · 2V
</details>

## 6. Flashcards
| Pregunta | Respuesta |
|---|---|
| ¿Qué es un commit? | Una foto del proyecto con mensaje |
```

**Lección guiada** (`lecciones/*.md`): pasos separados por `---`. `??` pregunta, `A)`… opciones
(la correcta acaba en ` *`), `!!` explicación. `@tema:` enlaza con el tema al terminar.

```markdown
# Lección 1 · Git paso a paso
@tema: Tema 1 · Git desde cero

Texto que explica una idea…

?? ¿Está ya en el historial?
A) Sí
B) No, falta git add y git commit *
!! Git no guarda nada por su cuenta.
```

**Plan** (`plan.json`): `nombre` (saludo), `examenes` (cuenta atrás), `tareas` por día y `sesiones`.
Las fechas pueden ser absolutas (`2027-03-01`) o relativas al día en que generas la web (`+3`).
Tipos de tarea: `L` lección, `T` test de un tema, `R` repaso de flashcards, `F` mis fallos, `X` texto libre.

## `04 /` Cómo estudiar con ella

1. **Pomodoro:** 25 min de foco + 5 de descanso (arriba a la derecha).
2. **Recordar, no releer:** responde antes de mirar.
3. **Repaso espaciado:** las tarjetas que fallas vuelven pronto; las que aciertas, cada vez más tarde.
4. **Hacer, no mirar:** los ejercicios antes que las soluciones. Lo fallado va solo a «Mis fallos».

## `05 /` Privacidad

Todo es local: la página no carga nada de Internet y guarda el progreso en el `localStorage` del navegador.
El temario incluido es **de ejemplo y escrito para este repositorio**; sustitúyelo por el tuyo.
Si publicas tu copia, no subas material con derechos de terceros.

---

<p align="center">
  <code>© 2026 3spC0d3x · LICENCIA MIT</code><br>
  <sub>Úsalo, cámbialo y compártelo libremente manteniendo el aviso de copyright. Ver <a href="LICENSE">LICENSE</a>.</sub>
</p>
