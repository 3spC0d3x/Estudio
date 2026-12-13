# Tema 1 · Git desde cero

## 1. Resumen en 2 minutos

**Git** guarda el historial de un proyecto como una serie de fotos llamadas **commits**.
Cada commit sabe quién lo hizo, cuándo y qué cambió. Trabajas en tres zonas:

| Zona | Qué hay | Comando para pasar a la siguiente |
|---|---|---|
| Directorio de trabajo | tus archivos tal cual | `git add archivo` |
| Área de preparación (*staging*) | lo que entrará en el próximo commit | `git commit -m "mensaje"` |
| Repositorio | el historial guardado | `git push` (si hay remoto) |

> Idea clave: **nada entra en el historial hasta que haces commit**.

## 2. Comandos que usarás todos los días

```bash
git init                 # convierte la carpeta en un repositorio
git status               # qué ha cambiado y qué está preparado
git add .                # prepara todos los cambios
git commit -m "Añade el menú"
git log --oneline        # historial resumido
git switch -c nueva-rama # crea una rama y se cambia a ella
git merge nueva-rama     # trae los cambios de esa rama a la actual
```

## 3. Ramas en una frase

Una **rama** es una línea de trabajo independiente. Pruebas cosas en una rama y, si salen bien,
las **fusionas** (`merge`) con la principal. Si salen mal, la borras y no ha pasado nada.

## 4. Ejercicios (hazlos antes de mirar la solución)

1. Crea una carpeta, conviértela en repositorio y haz un primer commit con un `README.md`.
2. Crea la rama `estilos`, cambia un archivo, haz commit y fusiónala con `main`.
3. ¿Qué comando te dice qué archivos has cambiado pero aún no has preparado?

<details><summary>Soluciones</summary>

1. `git init` → crea `README.md` → `git add README.md` → `git commit -m "Primer commit"`.
2. `git switch -c estilos` → cambia → `git commit -am "Estilos"` → `git switch main` → `git merge estilos`.
3. `git status`.

</details>

## 5. Test tipo examen

1. ¿Qué hace `git add`? a) Guarda un commit b) Prepara cambios para el próximo commit c) Sube cambios al servidor
2. ¿Qué comando muestra el historial resumido? a) git status b) git log --oneline c) git diff
3. Una rama sirve para... a) Borrar el historial b) Trabajar en una línea independiente c) Comprimir archivos
4. V/F: Un cambio que solo está en el directorio de trabajo ya forma parte del historial.
5. ¿Con qué comando traes los cambios de otra rama a la actual? a) git merge b) git init c) git clone
6. V/F: `git switch -c rama` crea la rama y se cambia a ella.

<details><summary>Soluciones</summary>
1b · 2b · 3b · 4F · 5a · 6V
</details>

## 6. Flashcards (tapa la respuesta y contesta en voz alta)

| Pregunta | Respuesta |
|---|---|
| ¿Qué es un commit? | Una foto del proyecto con autor, fecha y mensaje |
| ¿Para qué sirve el área de preparación? | Para elegir qué cambios entran en el próximo commit |
| Comando para ver qué ha cambiado | `git status` |
| Comando para crear una rama y cambiarte a ella | `git switch -c nombre` |
| ¿Qué hace `git merge`? | Une los cambios de otra rama con la actual |
