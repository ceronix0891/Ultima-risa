# Última Risa · web

Web estática de Última Risa: cuadernos en PDF (uno gratuito y cuatro de pago, ≤ 5 €) y guías.

- `public/` es lo que se publica (HTML, CSS, JS, imágenes y fuentes).
- `generar.py` genera todas las páginas a partir de los datos de los productos: `python generar.py`.
- Ver en local: `cd public && python -m http.server 4321` y abrir http://localhost:4321
- Pagos: poner los enlaces de pago de cada producto en `public/js/pago.js`. Mientras estén vacíos, nadie puede comprar.
- Los PDF de pago **no** están en este repositorio: se entregan desde la plataforma de pago. El único PDF público es la libreta gratuita (`public/descargas/`, lista `DESCARGAS` en `generar.py`). No poner ahí ninguno de pago.
- Siguiente cuaderno («Próximamente»): `PROXIMO` en `generar.py`. Con `None` no se muestra.
- Las páginas legales son borradores con huecos `[…]`: hay que completarlas y revisarlas antes de publicar.

Fuentes Anton e Inter con licencia SIL Open Font License (`public/fonts/OFL-*.txt`).

- Seguridad: `public/_headers` trae la CSP estricta y el resto de cabeceras (vale en Netlify y Cloudflare Pages; en otro alojamiento hay que ponerlas en su configuración). Probadas en Chrome sin errores. Los PDF de pago nunca van al repositorio (`.gitignore`) y la web no ejecuta nada de terceros.

## Buscadores (SEO)

- El dominio (`DOMINIO` en `generar.py`) ya es `https://ultimarisa.es`: crea canónicas, `sitemap.xml`, datos estructurados e imagen al compartir. Con `DOMINIO=""` se desactiva.
- Las guías están en `guias.py` y `guias2.py` (una por grupo de búsquedas). `guias3.py` amplía o retoca guías ya publicadas (`AMPLIADAS`) y `guias4.py` tiene las páginas nuevas del 24-12-2026, entre ellas la calculadora (`js/calculadora.js`, que genera `generar.py`). Cada guía puede llevar su propia `fecha`; si no, usa `FECHA`. Al cambiar el contenido de una guía, actualizar su fecha.
- Las páginas legales llevan `noindex` mientras tengan huecos `[…]` o el aviso «Borrador». Al completarlas, quitar `BORRADOR` de su texto en `generar.py` para que se indexen.
- Imágenes para compartir (una por guía y producto) e iconos: `python herramientas/imagenes.py` (necesita Pillow). Repetirlo si cambian títulos de guías o productos.
- Cuando existan perfiles de la marca (YouTube, Instagram, etc.), ponerlos en `REDES` (`generar.py`) y volver a generar.
- Con `DOMINIO` también se genera `llms.txt` (resumen de la web para asistentes de IA) y `site.webmanifest` se genera siempre.
- Pasos para publicar, en orden: `ultima-risa/docs/LANZAMIENTO.md` (carpeta del proyecto, fuera de este repositorio).
- Los datos de producto (precio y disponibilidad) para buscadores solo se añaden en el cuaderno gratuito y en los que tengan enlace de pago.
- Después de publicar: alta en Google Search Console y Bing Webmaster Tools y envío del sitemap.

## Hosting (Vercel)

- `vercel.json` (raíz de `web/`) pone las cabeceras de seguridad (CSP estricta, etc.), la caché de fuentes, imágenes, CSS y JS, y redirige `/index.html` y `/guias/index.html` a su URL limpia. Vercel **no lee** `public/_headers` ni `public/.htaccess`: esos dos valen para Cloudflare/Netlify y Apache.
- Si se cambia la CSP, mantenerla igual en `vercel.json`, `public/_headers` y `public/.htaccess`. La calculadora funciona con ella (el script va en un archivo propio, sin código en línea).
- Las portadas y muestras se sirven en WebP (`herramientas/imagenes.py` las crea a partir de los JPEG, que se conservan).
- La redirección de `www` a la web sin `www` se hace en el panel de Vercel (Domains), donde se puede marcar como permanente (308).
