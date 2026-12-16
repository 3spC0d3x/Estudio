# Cambios

Todos los cambios importantes de GHOST//ESTUDIO. Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/); versiones según [SemVer](https://semver.org/lang/es/).

## [Sin publicar]

### Añadido
- Pruebas del generador (`tests/`) y GitHub Actions (Windows y Linux, Python 3.9 y 3.13) con insignia en el README.
- README en inglés (la versión en español pasa a `README.es.md`).
- Análisis de seguridad con CodeQL y avisos de Dependabot para las dependencias.
- GIF de demostración en el README (`assets/demo.gif`, con datos de prueba).

## [1.0.0] - 2026-12-13

### Añadido
- Web de estudio offline en un solo `ESTUDIO.html`: lecciones guiadas, temas, tests autocorregidos, flashcards con repaso espaciado y pomodoro.
- Generador sin dependencias (`_web/generar.py`) que convierte los `.md` de `contenido/` en la web.
- Plan con exámenes, tareas por día y sesiones (fechas absolutas o relativas `+N`).
- Temario de ejemplo de Git y HTML.

[Sin publicar]: https://github.com/3spC0d3x/Estudio/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/3spC0d3x/Estudio/releases/tag/v1.0.0
