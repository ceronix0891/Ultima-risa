"""Genera las imágenes que no se editan a mano: para compartir en redes (og) e iconos.

Uso (desde la carpeta web/):  python herramientas/imagenes.py
Necesita Pillow. Usa la fuente Anton (licencia SIL OFL) de herramientas/fuentes/.
Escribe en public/img/: og.jpg, og/<producto>.jpg, og/guia-<guia>.jpg, iconos,
logo-92.png y las versiones ligeras .webp de portadas y muestras (productos/).
Los resultados se guardan en el repositorio: solo hay que volver a ejecutarlo
si cambian los textos de guías o productos.
"""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont

AQUI = pathlib.Path(__file__).resolve().parent
WEB = AQUI.parent
sys.path.insert(0, str(WEB))
import generar  # noqa: E402  (solo para leer PRODUCTOS y GUIAS)

IMG = WEB / "public" / "img"
NEGRO, CREMA, ORO, TENUE = (0, 0, 0), (251, 239, 223), (250, 188, 34), (207, 196, 180)
ANTON = str(AQUI / "fuentes" / "Anton-Regular.ttf")
F = lambda n: ImageFont.truetype(ANTON, n)


def lienzo():
    im = Image.new("RGB", (1200, 630), NEGRO)
    return im, ImageDraw.Draw(im)


def marca(im, d):
    logo = Image.open(IMG / "logo.png").convert("RGBA")
    logo.thumbnail((110, 110))
    im.paste(logo, (64, 86), logo)
    d.text((192, 82), "ÚLTIMA RISA", font=F(40), fill=ORO)


def ajustar(d, texto, ancho, tamanos):
    """Parte el texto en líneas que quepan en `ancho`; prueba tamaños de mayor a menor."""
    for n in tamanos:
        f = F(n)
        lineas, actual = [], ""
        for palabra in texto.split():
            prueba = (actual + " " + palabra).strip()
            if d.textlength(prueba, font=f) <= ancho:
                actual = prueba
            else:
                lineas.append(actual)
                actual = palabra
        lineas.append(actual)
        if len(lineas) <= 4 and all(d.textlength(l, font=f) <= ancho for l in lineas):
            return f, lineas, n
    return f, lineas, n


def og_general():
    im, d = lienzo()
    marca(im, d)
    for i, (txt, c) in enumerate([("¿TIENES UNA IDEA", CREMA), ("DE NEGOCIO?", CREMA), ("DA EL PRIMER PASO", ORO)]):
        d.text((64, 220 + i * 92), txt, font=F(76), fill=c)
    d.text((66, 548), "CUADERNOS EN PDF Y GUÍAS PARA EMPEZAR", font=F(26), fill=TENUE)
    for i, n in enumerate(["reto", "valida", "libreta"]):
        c = Image.open(IMG / "productos" / f"{n}-portada.jpg").convert("RGBA")
        c.thumbnail((250, 360))
        c = c.rotate((-6, 0, 7)[i], expand=True, resample=Image.BICUBIC)
        im.paste(c, ((800, 860, 930)[i], (170, 120, 190)[i]), c)
    im.save(IMG / "og.jpg", quality=86, optimize=True)


def og_producto(p):
    im, d = lienzo()
    marca(im, d)
    f, lineas, n = ajustar(d, p["nombre"].upper(), 640, (84, 72, 62, 54))
    y = 200
    for l in lineas:
        d.text((64, y), l, font=f, fill=CREMA)
        y += int(n * 1.18)
    d.text((64, y + 18), f"PDF · {p['paginas']} PÁGINAS · GRATIS", font=F(34), fill=ORO)
    c = Image.open(IMG / "productos" / f"{p['id']}-portada.jpg").convert("RGBA")
    c.thumbnail((380, 520))
    c = c.rotate(5, expand=True, resample=Image.BICUBIC)
    im.paste(c, (1200 - c.width - 70, (630 - c.height) // 2), c)
    im.save(IMG / "og" / f"{p['id']}.jpg", quality=86, optimize=True)


def og_guia(g):
    im, d = lienzo()
    marca(im, d)
    d.rectangle((64, 190, 144, 198), fill=ORO)
    f, lineas, n = ajustar(d, g["h1"].upper(), 1070, (80, 70, 62, 54, 46))
    y = 225
    for l in lineas:
        d.text((64, y), l, font=f, fill=CREMA)
        y += int(n * 1.18)
    d.text((66, 548), "GUÍA GRATUITA · SIN PROMESAS · CON FUENTES", font=F(26), fill=TENUE)
    im.save(IMG / "og" / f"guia-{g['slug']}.jpg", quality=86, optimize=True)


def og_plantillas():
    im, d = lienzo()
    marca(im, d)
    hojas = [h for _, x in generar.PLANTILLAS for h in x]
    for i, l in enumerate(("PLANTILLAS PARA", "EMPRENDEDORES")):
        d.text((64, 220 + i * 92), l, font=F(76), fill=CREMA)
    d.text((64, 420), f"{len(hojas)} HOJAS EN PDF · GRATIS", font=F(40), fill=ORO)
    for i, (pid, pag, *_) in enumerate((hojas[0], hojas[5], hojas[10])):
        c = Image.open(IMG / "plantillas" / f"{pid}-{pag}.webp").convert("RGBA")
        c.thumbnail((290, 400))
        c = c.rotate((8, 0, -7)[i], expand=True, resample=Image.BICUBIC)
        im.paste(c, ((640, 760, 860)[i], (60, 120, 170)[i]), c)
    im.save(IMG / "og" / "plantillas.jpg", quality=86, optimize=True)


def iconos():
    logo = Image.open(IMG / "logo.png").convert("RGBA")
    for nombre, lado in (("apple-touch-icon", 180), ("icon-192", 192), ("icon-512", 512)):
        base = Image.new("RGBA", (lado, lado), NEGRO + (255,))
        w = int(lado * 0.9)
        l = logo.resize((w, int(w * logo.height / logo.width)), Image.LANCZOS)
        base.alpha_composite(l, ((lado - l.width) // 2, (lado - l.height) // 2))
        base.convert("RGB").save(IMG / f"{nombre}.png", optimize=True)


def ligeras():
    """Versiones ligeras para las páginas: logo a su tamaño real y portadas/muestras en WebP.
    Los JPEG originales se conservan (datos estructurados y copias de seguridad)."""
    logo = Image.open(IMG / "logo.png").convert("RGBA")
    logo.resize((92, round(92 * logo.height / logo.width)), Image.LANCZOS).save(IMG / "logo-92.png", optimize=True)
    n = 0
    for f in sorted((IMG / "productos").glob("*.jpg")):
        im = Image.open(f).convert("RGB")
        ancho = 680 if f.stem.endswith("portada") else 744
        if im.width > ancho:
            im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
        im.save(f.with_suffix(".webp"), "WEBP", quality=80, method=6)
        n += 1
    return n


if __name__ == "__main__":
    (IMG / "og").mkdir(parents=True, exist_ok=True)
    print("Versiones ligeras:", ligeras())
    og_general()
    for p in generar.PRODUCTOS:
        og_producto(p)
    for g in generar.GUIAS:
        og_guia(g)
    og_plantillas()
    iconos()
    print("Imágenes generadas:", 2 + len(generar.PRODUCTOS) + len(generar.GUIAS), "para compartir y 3 iconos")
