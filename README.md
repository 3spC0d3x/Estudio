<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/banner-movil.svg">
    <img src="assets/banner.svg" alt="ESTUDIO — offline study page, by 3spC0d3x" width="100%">
  </picture>
</p>

<p align="center">
  <img alt="author" src="https://img.shields.io/badge/BY-3spC0d3x-ffffff?style=for-the-badge&labelColor=000000">
  <img alt="version" src="https://img.shields.io/badge/VERSION-1.0.0-2b2b2b?style=for-the-badge&labelColor=000000">
  <img alt="offline" src="https://img.shields.io/badge/ONE%20HTML%20FILE-NO%20INTERNET-2b2b2b?style=for-the-badge&labelColor=000000">
  <img alt="python" src="https://img.shields.io/badge/GENERATOR-PYTHON%20STDLIB-2b2b2b?style=for-the-badge&labelColor=000000">
  <a href="https://github.com/3spC0d3x/Estudio/actions/workflows/ci.yml"><img alt="tests" src="https://img.shields.io/github/actions/workflow/status/3spC0d3x/Estudio/ci.yml?branch=main&label=TESTS&style=for-the-badge&labelColor=000000&color=2b2b2b"></a>
  <a href="https://github.com/3spC0d3x/Estudio/actions/workflows/codeql.yml"><img alt="codeql" src="https://img.shields.io/github/actions/workflow/status/3spC0d3x/Estudio/codeql.yml?branch=main&label=CODEQL&style=for-the-badge&labelColor=000000&color=2b2b2b"></a>
  <img alt="license" src="https://img.shields.io/badge/LICENSE-MIT-2b2b2b?style=for-the-badge&labelColor=000000">
</p>

<p align="center"><b>English</b> · <a href="README.es.md">Español</a></p>

<p align="center"><code>// GUIDED LESSONS · SELF-MARKING TESTS · SPACED FLASHCARDS · POMODORO //</code></p>

---

## `01 /` What it is

**GHOST//ESTUDIO** turns your Markdown notes into **a single HTML page** for studying offline:
step-by-step lessons with questions, topics with self-marking tests, flashcards with spaced
repetition, a "today's plan", exam countdowns and a built-in pomodoro timer.
Your progress is saved in your browser.

<p align="center">
  <img src="assets/inicio.png" alt="GHOST//ESTUDIO home page with the sample syllabus" width="820"><br>
  <img src="assets/test.png" alt="Self-marking test of a sample topic" width="820"><br>
  <sub><code>SCREENSHOTS WITH THE SAMPLE SYLLABUS (GIT AND HTML)</code></sub>
</p>

<p align="center">
  <img src="assets/demo.gif" alt="Animated demo" width="820"><br>
  <sub><code>DEMO · SAMPLE SYLLABUS</code></sub>
</p>

> The page and the sample content are in Spanish.

## `02 /` How to use it

- **Just look:** double-click `ESTUDIO.html`. It comes already built with the sample syllabus.
- **With your own syllabus:** write your `.md` files in `contenido/` and double-click **`ACTUALIZAR-WEB.cmd`**
  (or run `python _web\generar.py`). Needs Python 3.9+, no dependencies.

```
contenido/
  plan.json        your name, exams and tasks per day (optional)
  guia.md          how to study
  lecciones/*.md   step-by-step guided lessons
  temas/*.md       topics: summary, exercises, test and flashcards
  simulacros/*.md  practice exams (optional)
  fallos.md        notes on your mistakes
```

**Tests:** `python -m unittest discover -s tests -v` checks the generator with the sample syllabus. They
run automatically on **GitHub Actions** on every change (**TESTS** badge), and **CodeQL** scans the code. History in [CHANGELOG.md](CHANGELOG.md).

## `03 /` File format

**Topic** (`temas/*.md`): `##` sections. A section whose title contains **Test** becomes a test, and
one that contains **Flashcards** becomes cards. The keywords are the Spanish ones shown below.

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

**Guided lesson** (`lecciones/*.md`): steps separated by `---`. `??` question, `A)`… options
(the correct one ends with ` *`), `!!` explanation. `@tema:` links to the topic at the end.

```markdown
# Lección 1 · Git paso a paso
@tema: Tema 1 · Git desde cero

Text that explains one idea…

?? ¿Está ya en el historial?
A) Sí
B) No, falta git add y git commit *
!! Git no guarda nada por su cuenta.
```

**Plan** (`plan.json`): `nombre` (greeting), `examenes` (countdown), `tareas` per day and `sesiones`.
Dates can be absolute (`2027-03-01`) or relative to the day you build the page (`+3`).
Task types: `L` lesson, `T` topic test, `R` flashcard review, `F` my mistakes, `X` free text.

## `04 /` How to study with it

1. **Pomodoro:** 25 min of focus + 5 of rest (top right).
2. **Recall, don't re-read:** answer before looking.
3. **Spaced repetition:** cards you miss come back soon; cards you get right, later and later.
4. **Do, don't watch:** exercises before solutions. Whatever you miss goes to «Mis fallos» automatically.

## `05 /` Privacy

Everything is local: the page loads nothing from the Internet and keeps progress in the browser's `localStorage`.
The included syllabus is **a sample written for this repository**; replace it with your own.
If you publish your copy, don't upload material whose rights belong to others.

---

<p align="center">
  <code>© 2026 3spC0d3x · MIT LICENSE</code><br>
  <sub>Use it, change it and share it freely, keeping the copyright notice. See <a href="LICENSE">LICENSE</a>.</sub>
</p>
