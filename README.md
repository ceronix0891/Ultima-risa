# Última Risa · web

Web estática de Última Risa: 5 cuadernos en PDF y guías, todo gratis (decisión del dueño, 24-12-2026).

- `public/` es lo que se publica (HTML, CSS, JS, imágenes y fuentes).
- `generar.py` genera todas las páginas a partir de los datos de los productos: `python generar.py`.
- Ver en local: `cd public && python -m http.server 4321` y abrir http://localhost:4321
- Los cuadernos se descargan de `public/descargas/` (lista `DESCARGAS` en `generar.py`). Se construyen y aligeran en la carpeta del proyecto (`productos/_herramientas/build.py` y `aligerar.py`).
- Portada interactiva: `camino()` en `generar.py` (textos en `PUNTOS`, guías en `GRUPOS`); ilustraciones de `productos/_herramientas/ilustraciones_web.py`. Sin JavaScript se ven todos los pasos.
- Siguiente cuaderno («Próximamente»): `PROXIMO` en `generar.py`. Con `None` no se muestra.
- Las páginas legales son borradores con huecos `[…]`: hay que completarlas y revisarlas antes de publicar.

Fuentes Anton e Inter con licencia SIL Open Font License (`public/fonts/OFL-*.txt`).

- Seguridad: `public/_headers` trae la CSP estricta y el resto de cabeceras (vale en Netlify y Cloudflare Pages; en otro alojamiento hay que ponerlas en su configuración). Probadas en Chrome sin errores. La web no ejecuta nada de terceros.

## Buscadores (SEO)

- El dominio (`DOMINIO` en `generar.py`) ya es `https://ultimarisa.es`: crea canónicas, `sitemap.xml`, datos estructurados e imagen al compartir. Con `DOMINIO=""` se desactiva.
- Las guías están en `guias.py` y `guias2.py` (una por grupo de búsquedas). `guias3.py` amplía o retoca guías ya publicadas (`AMPLIADAS`) y `guias4.py` tiene las páginas nuevas del 24-12-2026, entre ellas la calculadora (`js/calculadora.js`, que genera `generar.py`). `guias5.py` amplía las 6 guías que eran cortas. Las hojas de `plantillas.html` están en `PLANTILLAS` (`generar.py`) con su número de página del PDF; si cambia un PDF, revisar los números y ejecutar `herramientas/plantillas.py`. Cada guía puede llevar su propia `fecha`; si no, usa `FECHA`. Al cambiar el contenido de una guía, actualizar su fecha.
- Las páginas legales llevan `noindex` mientras tengan huecos `[…]` o el aviso «Borrador». Al completarlas, quitar `BORRADOR` de su texto en `generar.py` para que se indexen.
- Imágenes para compartir (una por guía y producto) e iconos: `python herramientas/imagenes.py` (necesita Pillow). Repetirlo si cambian títulos de guías o productos.
- Cuando existan perfiles de la marca (YouTube, Instagram, etc.), ponerlos en `REDES` (`generar.py`) y volver a generar.
- Con `DOMINIO` también se genera `llms.txt` (resumen de la web para asistentes de IA) y `site.webmanifest` se genera siempre.
- Pasos para publicar, en orden: `ultima-risa/docs/LANZAMIENTO.md` (carpeta del proyecto, fuera de este repositorio).
- Los datos de producto para buscadores llevan precio 0 €.
- Después de publicar: alta en Google Search Console y Bing Webmaster Tools y envío del sitemap.

## Hosting (Vercel)

- `vercel.json` (raíz de `web/`) pone las cabeceras de seguridad (CSP estricta, etc.), la caché de fuentes, imágenes, CSS y JS, y redirige `/index.html` y `/guias/index.html` a su URL limpia. Vercel **no lee** `public/_headers` ni `public/.htaccess`: esos dos valen para Cloudflare/Netlify y Apache.
- Si se cambia la CSP, mantenerla igual en `vercel.json`, `public/_headers` y `public/.htaccess`. La calculadora funciona con ella (el script va en un archivo propio, sin código en línea).
- Las portadas y muestras se sirven en WebP (`herramientas/imagenes.py` las crea a partir de los JPEG, que se conservan).
- La redirección de `www` a la web sin `www` se hace en el panel de Vercel (Domains), donde se puede marcar como permanente (308).
