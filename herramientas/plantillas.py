"""Miniaturas de las hojas de la página «Plantillas gratis» (PLANTILLAS en generar.py).

Uso (desde web/):  ~/.venvs/pdf/Scripts/python.exe herramientas/plantillas.py
Necesita pypdfium2 y Pillow. Escribe public/img/plantillas/<producto>-<página>.webp
"""
import pathlib, sys
WEB = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WEB))
import generar, pypdfium2  # noqa: E402

SAL = WEB / "public" / "img" / "plantillas"
if __name__ == "__main__":
    SAL.mkdir(parents=True, exist_ok=True)
    for pid, pag, *_ in (x for _, hojas in generar.PLANTILLAS for x in hojas):
        doc = pypdfium2.PdfDocument(str(WEB / "public" / generar.DESCARGAS[pid]))
        im = doc[pag - 1].render(scale=0.8).to_pil().convert("RGB")
        im.save(SAL / f"{pid}-{pag}.webp", "WEBP", quality=78, method=4)
    print(len(list(SAL.glob("*.webp"))), "miniaturas")
