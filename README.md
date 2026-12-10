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
