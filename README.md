# Última Risa · web

Web estática de Última Risa: 5 productos digitales en PDF (≤ 5 €).

- `public/` es lo que se publica (HTML, CSS, JS, imágenes y fuentes).
- `generar.py` genera todas las páginas a partir de los datos de los productos: `python generar.py`.
- Ver en local: `cd public && python -m http.server 4321` y abrir http://localhost:4321
- Pagos: poner los enlaces de pago de cada producto en `public/js/pago.js`. Mientras estén vacíos, nadie puede comprar.
- Los PDF **no** están en este repositorio: se entregan desde la plataforma de pago.
- Las páginas legales son borradores con huecos `[…]`: hay que completarlas y revisarlas antes de publicar.

Fuentes Anton e Inter con licencia SIL Open Font License (`public/fonts/OFL-*.txt`).

- Seguridad: `public/_headers` trae la CSP estricta y el resto de cabeceras (vale en Netlify y Cloudflare Pages; en otro alojamiento hay que ponerlas en su configuración). Probadas en Chrome sin errores. Los PDF nunca van al repositorio (`.gitignore`) y la web no ejecuta nada de terceros.

## Buscadores (SEO)

- Antes de publicar, poner el dominio en `DOMINIO` (`generar.py`) y volver a generar: crea canónicas, `sitemap.xml`, datos estructurados e imagen al compartir.
- Las guías están en `guias.py` y `guias2.py` (una por grupo de búsquedas). Cada guía puede llevar su propia `fecha`; si no, usa `FECHA`. Al cambiar el contenido de una guía, actualizar su fecha.
- Las páginas legales llevan `noindex` mientras tengan huecos `[…]` o el aviso «Borrador». Al completarlas, quitar `BORRADOR` de su texto en `generar.py` para que se indexen.
- Imágenes para compartir (una por guía y producto) e iconos: `python herramientas/imagenes.py` (necesita Pillow). Repetirlo si cambian títulos de guías o productos.
- Cuando existan perfiles de la marca (YouTube, Instagram, etc.), ponerlos en `REDES` (`generar.py`) y volver a generar.
- Con `DOMINIO` también se genera `llms.txt` (resumen de la web para asistentes de IA) y `site.webmanifest` se genera siempre.
- Pasos para publicar, en orden: `ultima-risa/docs/LANZAMIENTO.md` (carpeta del proyecto, fuera de este repositorio).
- Los datos de producto (precio y disponibilidad) para buscadores solo se añaden cuando hay enlace de pago.
- Después de publicar: alta en Google Search Console y Bing Webmaster Tools y envío del sitemap.
