# Lección 1 · Git paso a paso
@tema: Tema 1 · Git desde cero

Imagina que escribes un trabajo y guardas `trabajo-final.doc`, `trabajo-final-2.doc`,
`trabajo-final-ahora-si.doc`… **Git** hace eso por ti, pero bien: guarda cada versión
con un mensaje y te deja volver a cualquiera.

---

Cada versión guardada se llama **commit**. Antes de hacer commit, eliges qué cambios
entran usando `git add`. Es como meter cosas en una caja antes de cerrarla.

?? Has cambiado `index.html` pero aún no has hecho nada más. ¿Está ya en el historial?
A) Sí, Git lo guarda solo
B) No, primero hay que hacer `git add` y después `git commit` *
C) Solo si cierro el editor
!! Git no guarda nada por su cuenta: `add` prepara el cambio y `commit` lo guarda en el historial.

---

Para saber en qué punto estás, usa siempre `git status`: te dice qué has cambiado,
qué está preparado y en qué rama estás.

?? ¿Qué comando usarías para ver qué archivos están preparados para el próximo commit?
A) git log
B) git status *
C) git push
!! `git status` es tu brújula; `git log` enseña commits ya hechos y `git push` los sube a un servidor.

---

Una **rama** es una copia paralela del proyecto para probar cosas sin romper lo que funciona.
Se crea con `git switch -c nombre` y se une a la principal con `git merge nombre`.

?? Quieres probar un diseño nuevo sin tocar la versión buena. ¿Qué haces?
A) Crear una rama, trabajar en ella y fusionarla si sale bien *
B) Borrar la carpeta y empezar de cero
C) Hacer commit directamente en la principal y cruzar los dedos
!! Para eso existen las ramas: si el experimento sale mal, borras la rama y la principal sigue intacta.
