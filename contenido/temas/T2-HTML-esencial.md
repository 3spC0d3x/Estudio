# Tema 2 · HTML esencial

## 1. Resumen en 2 minutos

**HTML** describe la *estructura* de una página: qué es un título, qué es un párrafo, qué es un enlace.
El aspecto (colores, tamaños) es cosa de **CSS**, y el comportamiento, de **JavaScript**.

```html
<!DOCTYPE html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <title>Mi página</title>
  </head>
  <body>
    <h1>Hola</h1>
    <p>Esto es un párrafo con un <a href="https://example.com">enlace</a>.</p>
  </body>
</html>
```

## 2. Etiquetas que más se usan

| Etiqueta | Para qué |
|---|---|
| `<h1>`…`<h6>` | títulos, de más a menos importante |
| `<p>` | párrafo |
| `<a href="…">` | enlace |
| `<img src="…" alt="…">` | imagen (el `alt` describe la imagen) |
| `<ul>` / `<ol>` + `<li>` | listas sin y con números |
| `<header>`, `<main>`, `<footer>` | zonas de la página (HTML semántico) |

## 3. Ejercicios

1. Escribe una página con un título, dos párrafos y una lista de tres elementos.
2. Añade una imagen con su texto alternativo.

<details><summary>Soluciones</summary>

1. `<h1>…</h1><p>…</p><p>…</p><ul><li>…</li><li>…</li><li>…</li></ul>`
2. `<img src="foto.png" alt="Descripción de la foto">`

</details>

## 4. Test tipo examen

1. ¿Qué lenguaje se encarga del aspecto visual? a) HTML b) CSS c) SQL
2. ¿Qué atributo describe una imagen para quien no la ve? a) src b) alt c) href
3. ¿Qué etiqueta crea un enlace? a) <a> b) <link> c) <p>
4. V/F: `<h6>` es el título más importante.
5. ¿Dónde va el `<title>` de la página? a) En <body> b) En <head> c) En <footer>

<details><summary>Soluciones</summary>
1b · 2b · 3a · 4F · 5b
</details>

## 5. Flashcards

| Pregunta | Respuesta |
|---|---|
| ¿Qué describe HTML? | La estructura y el significado del contenido |
| ¿Para qué sirve `alt` en una imagen? | Describe la imagen (accesibilidad y si no carga) |
| Lista con números | `<ol>` con `<li>` dentro |
| ¿Dónde va el `<meta charset>`? | Dentro de `<head>` |
