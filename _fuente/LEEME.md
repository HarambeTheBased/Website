# Cómo mantener la web

La web publicada son los `.html` de la raíz. **No los edites a mano**: se generan desde aquí.

    python3 _fuente/construir.py

Solo hace falta Python 3. Regenera páginas, blog, buscador, relacionados, `sitemap.xml` y `rss.xml`.

## Publicar un artículo
1. Guarda la foto (1200 x 750) como `img/articulos/NOMBRE.webp` y otra de 600 x 375 como `NOMBRE-600.webp`.
2. Copia cualquier archivo de `_fuente/articulos/`. El nombre del archivo es la dirección de la página.
3. Rellena la cabecera: titulo, seo, descripcion (máx. 158 caracteres), fecha (AAAA-MM-DD), categoria e imagen.
   Categorías: familia, vivienda, deudas, penal, herencias, contratos, english.
4. Escribe el texto debajo de `---` y ejecuta el comando.

## Atajos de texto
- `[[CP 147.1]]` enlaza ese artículo en el BOE. Claves: CP, LECrim, LEC, CC, LAU, LH, LRCSCVM, RGC, LAJG, CE...
- `[[CP 235|art. 235.1.4.º CP]]` cambia el texto visible.
- `{{210/2017}}` enlaza una sentencia dada de alta en `JUR`, dentro de `construir.py`.
- En páginas de servicio, `? pregunta` y `= respuesta` crean el desplegable y sus datos para Google.
