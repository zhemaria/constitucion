# La Constitución en tres libros · The Constitution in Three Books

Biblioteca gratuita y bilingüe (español e inglés) sobre la Constitución de los EE. UU., la Constitución de Illinois y la bandera. Para adultos que estudian para el GED® o el HiSET® y para quienes deben cumplir el requisito de la Constitución de Illinois.

Autor: José M. Fernández, ABE/ASE Math Master Teacher, Harry S. Truman College — City Colleges of Chicago. Licencia CC BY-NC-SA 4.0.

Actualiza y amplía el libro interactivo *Constitución de EE. UU.: breve visión histórica* (2022), dividido en tres libros.

## Estado
- **Libro 1 · La Constitución de los EE. UU.**: completo (11 capítulos, examen final de 25 preguntas, glosario y fuentes), en `eeuu/es/` y `eeuu/en/`. El capítulo 3 incluye los tres videos animados (iroqueses, aztecas, incas), alojados en YouTube y cargados solo al pulsar (youtube-nocookie.com).
- **Libro 2 · La Constitución de Illinois**: completo (10 capítulos, examen final de 25 preguntas, glosario y fuentes), en `illinois/es/` y `illinois/en/`.
- **Libro 3 · La bandera**: 7 capítulos, examen final de 25 preguntas, glosario y fuentes, en `bandera/es/` y `bandera/en/`. Los diagramas (partes, evolución, media asta, posiciones, tribuna, doblado) son SVG exactos generados por `tools/bandera_svg.py`. Las escenas ilustradas (`comun/img/escena-*.webp`) se insertan solas cuando el archivo existe.

## Estructura
- `index.html` (inglés) y `es/index.html` (español): la biblioteca con los tres libros. La portada en inglés abre la versión en español si el navegador está en español.
- `eeuu/es/`, `eeuu/en/`, `illinois/es/` y `illinois/en/`: portada del libro (`index.html`), capítulos (`capitulo-N.html` / `chapter-N.html`), `examen-final.html` / `final-test.html`, `glosario.html` / `glossary.html` y `fuentes.html` / `sources.html`.
- `comun/`: hoja de estilo (`libro.css`), programa común (`libro.js`: letra grande, alto contraste, lectura en voz alta, comprobaciones de dos intentos y examen final), fuentes tipográficas e imágenes en WebP.
- `tools/`: el generador. Cada texto se escribe una sola vez con sus dos idiomas, `T("inglés", "español")`, para que las dos versiones digan lo mismo.
  - `base.py`: piezas comunes (cajas, tablas, figuras, citas, preguntas).
  - Libro 1: `eeuu_a.py` (capítulos 1–4), `eeuu_b.py` (5–7), `eeuu_c.py` (8–11 y fuentes) y `glosario_us.py`.
  - Libro 2: `illinois_a.py` (capítulos 1–5), `illinois_b.py` (capítulos 6–10) y `glosario_il.py`.
  - Libro 3: `bandera_svg.py` (diagramas), `bandera_a.py` (capítulos 1–4), `bandera_b.py` (capítulos 5–7 y fuentes) y `glosario_ba.py`.
  - `construir.py`: genera todas las páginas. Se corre desde la raíz: `python3 tools/construir.py`.

## Convenciones
- Comprobaciones: pista al primer error y solución al segundo; en las preguntas de dos opciones, la explicación va directamente. Las preguntas se identifican con letras.
- Las citas de los documentos (Constitución, Declaración, Pacto del Mayflower…) van en su inglés original; en español, la traducción del libro con el original plegado.
- Sin cuentas ni rastreo; las preferencias se guardan solo en el navegador.
- Datos comprobados en diciembre de 2026 (véase `fuentes.html`).
