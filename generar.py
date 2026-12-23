"""Genera la web estática de Última Risa en public/.

Uso:  python generar.py
Todo el contenido de los productos está en PRODUCTOS. Los enlaces de pago
van en public/js/pago.js (vacíos hasta elegir plataforma).
"""
import html, pathlib, json, os, re, struct
from guias import GUIAS, GRUPOS, FECHA, FECHA_TXT

RAIZ = pathlib.Path(__file__).parent / "public"
E = html.escape

# Dirección pública de la web, sin barra final (p. ej. "https://midominio.es").
# Sin ella no se generan canónicas, sitemap ni las direcciones de compartir.
# Por defecto es el dominio real (www y http redirigen a él); DOMINIO="" lo desactiva.
DOMINIO = os.environ.get("DOMINIO", "https://ultimarisa.es").rstrip("/")

# Perfiles oficiales de la marca (direcciones completas). Vacío hasta que existan:
# cuando haya, se añaden a los datos de Organization (sameAs) para que los
# buscadores relacionen la web con sus perfiles.
REDES = []

# Título y descripción que ve el buscador en cada producto.
SEO = {
 "libreta": ("Cuaderno para emprendedores en PDF: tu primera idea", "¿Tienes una idea de negocio y no sabes cómo empezar? Cuaderno guiado en PDF rellenable para dar tu primer paso esta semana. 40 páginas, 2,99 €."),
 "reto": ("Reto de 30 días para emprender: planner en PDF", "Planner en PDF para dejar de aplazar tu idea: una tarea de 10 a 20 minutos al día hasta hablar con un cliente real. 44 páginas, 3,99 €."),
 "valida": ("Validar una idea de negocio: guía y guion en PDF", "Cómo validar tu idea de negocio con 3 conversaciones: guion, preguntas, mensajes y hojas de registro en PDF rellenable. 40 páginas, 4,99 €."),
 "prompts": ("30 prompts de IA para emprendedores en PDF", "Prompts para ChatGPT, Claude, Gemini o Copilot ordenados por idea, oferta y venta, con ejemplos y qué revisar. PDF de 44 páginas, 3,99 €."),
 "oferta": ("Plantilla de oferta de servicios en PDF con ejemplos", "Plantilla para explicar qué vendes, a quién y por cuánto en una página, con cálculo de tarifa y 10 ejemplos inventados. 40 páginas, 4,99 €."),
}
POR_SLUG = {g["slug"]: g for g in GUIAS}
FECHA_WEB = max([FECHA] + [g.get("fecha", FECHA) for g in GUIAS])
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
LASTMOD = {}  # ruta -> fecha de última modificación (sitemap)

def fecha_txt(iso):
    a, m, d = iso.split("-")
    return f"{int(d)} de {MESES[int(m) - 1]} de {a}"
PAGINAS = []  # rutas que van al sitemap

PRODUCTOS = [
  {"id": "libreta", "slug": "la-libreta-de-la-primera-idea", "n": "01",
   "nombre": "La libreta de la primera idea", "nombre_html": "La libreta de la <span>primera idea</span>",
   "precio": "2,99", "paginas": 40, "formato": "Cuaderno guiado · PDF rellenable e imprimible (A4)",
   "corto": "De «tengo una idea» a «ya hablé con 3 personas y sé mi primer paso».",
   "titular": "Tu idea lleva meses en un cajón. Esta libreta te saca el primer paso.",
   "lead": "Un cuaderno guiado para hablar con 3 personas, aprender de ellas y decidir qué haces la próxima semana.",
   "tiempo": "Unas horas repartidas en una semana. Lo que más tiempo lleva es hablar con 3 personas.",
   "dentro": [
     ("Tu idea en una frase", "Y a quién ayuda: 3 personas reales con nombre, no un cliente imaginario."),
     ("Lo que das por hecho", "Un mapa sencillo para ver qué crees que es verdad y qué comprobar primero."),
     ("3 conversaciones", "Las preguntas ya escritas y 3 mensajes listos para pedir 10 minutos."),
     ("Qué aprendí y qué cambio", "Tarjetas para pasar de notas sueltas a una decisión: seguir, ajustar o parar."),
     ("Tu primer paso", "Uno solo, pequeño, con día, hora y plan «si pasa esto, haré aquello»."),
     ("3 ejemplos rellenados", "Tres ideas distintas: una sigue, otra se ajusta y otra se para. Todas inventadas."),
   ],
   "pasos": [("Escribe tu idea", "En una frase y sin florituras."),
             ("Habla con 3 personas", "Pregunta por lo que les pasó, no por lo que harían."),
             ("Decide tu primer paso", "Uno solo, pequeño y con fecha.")],
   "si": ["Tienes una idea y llevas meses sin empezar.", "Quieres probarla sin gastar dinero.", "Prefieres una hoja clara a un curso largo."],
   "no": ["Buscas una fórmula para hacerte rico.", "Esperas un curso con horas de vídeo.", "Quieres resultados sin hablar con nadie."],
   "honesto": "<b>Lo que no hace:</b> tres conversaciones sirven para empezar, no para terminar. Te ayudan a afinar o descartar una idea; no demuestran que haya mercado.",
   "muestras": ["Tu idea en una frase", "Una hoja de conversación", "Uno de los 3 ejemplos rellenados"]},
  {"id": "reto", "slug": "reto-de-30-dias", "n": "02",
   "nombre": "Reto de 30 días: el primer paso", "nombre_html": "Reto de 30 días: <span>el primer paso</span>",
   "precio": "3,99", "paginas": 44, "formato": "Planner · PDF rellenable e imprimible (A4)",
   "corto": "Una tarea pequeña al día, de tu idea a una primera conversación con un cliente real.",
   "titular": "Una tarea pequeña al día. Treinta pasos hasta tu primera conversación con un cliente real.",
   "lead": "Para quien se bloquea con las tareas grandes: cada día tiene una tarea de 10 a 20 minutos y una versión mínima de 2 minutos para los días malos.",
   "tiempo": "De 10 a 20 minutos al día. Son 30 tareas, no 30 días seguidos: si fallas uno, sigues donde lo dejaste.",
   "dentro": [
     ("30 páginas de día", "Tarea de 10 a 20 minutos, versión mínima de 2 minutos y por qué importa."),
     ("Calendario y registro", "Para marcar cada día, apuntar minutos y ver tu avance."),
     ("Tu compromiso", "Hora y lugar fijos, planes «si… entonces…» y un compañero opcional."),
     ("Plan B", "Qué hacer los días que no puedes. Sin culpa y sin volver a empezar."),
     ("4 repasos semanales", "Qué avancé, qué me frenó, qué cambio y una pequeña victoria."),
     ("Diploma final", "Para el día 30. No es un título oficial: es la prueba de que empezaste."),
   ],
   "pasos": [("Elige hora y lugar", "Los mismos cada día, si puedes."),
             ("Haz la tarea del día", "Completa o, si no da para más, la versión de 2 minutos."),
             ("Marca y repasa", "Una casilla al día y un repaso cada 7.")],
   "si": ["Necesitas estructura para no dejarlo.", "Las tareas grandes te bloquean.", "Quieres llegar a hablar con un cliente real."],
   "no": ["Buscas un curso o teoría.", "Quieres resultados sin hacer las tareas.", "Necesitas ayuda profesional por ansiedad: eso no lo sustituye un cuaderno."],
   "honesto": "<b>Con honestidad:</b> los estudios dicen que un hábito suele tardar más de 30 días en volverse automático. No te prometemos un hábito; te proponemos 30 pasos y una primera conversación.",
   "muestras": ["Calendario del reto", "Una página de día", "El diploma"]},
  {"id": "valida", "slug": "valida-tu-idea-en-3-conversaciones", "n": "03",
   "nombre": "Valida tu idea en 3 conversaciones", "nombre_html": "Valida tu idea en <span>3 conversaciones</span>",
   "precio": "4,99", "paginas": 40, "formato": "Mini guía + guion + hojas de registro · PDF rellenable (A4)",
   "corto": "Cómo preguntar sin que te digan que sí por quedar bien.",
   "titular": "Pregunta sin que te digan que sí por quedar bien.",
   "lead": "Una guía de 7 pasos con el guion, las hojas para apuntar y una forma honesta de leer las respuestas antes de gastar dinero.",
   "tiempo": "Una tarde para leer la guía y unos 10 minutos por conversación.",
   "dentro": [
     ("7 capítulos, uno por paso", "Cada uno con un ejemplo resuelto y un ejercicio para ti."),
     ("Guion de 10 minutos", "Preguntas sobre lo que pasó, no sobre lo que harían, y repreguntas para volver a lo concreto."),
     ("Señales de que hay negocio", "Tiempo, reputación y dinero: lo que cuenta y lo que solo suena bien."),
     ("Mensajes listos", "Para pedir 10 minutos a conocidos, a conocidos de conocidos y en comunidades."),
     ("Un caso completo", "Tres conversaciones de principio a fin, una de ellas mal hecha. Inventado."),
     ("Herramientas de campo", "Chuleta del guion, lista de comprobación, 3 hojas de registro, tabla resumen y hoja de decisión."),
   ],
   "pasos": [("Prepara", "Qué quieres aprender y a quién preguntar."),
             ("Conversa", "Diez minutos, preguntando por el pasado."),
             ("Decide", "Seguir, ajustar o parar, con lo que has oído.")],
   "si": ["Quieres montar algo sin gastar antes de probar.", "Te cuesta preguntar sin vender.", "Quieres un método, no solo una plantilla."],
   "no": ["Buscas un estudio de mercado completo.", "Quieres que alguien valide la idea por ti.", "No piensas hablar con nadie."],
   "honesto": "<b>Lo que no hace:</b> no hay un número mágico de conversaciones. Tres bien hechas sirven para descartar o afinar; no confirman que haya mercado.",
   "muestras": ["Tres reglas y una advertencia", "El guion de 10 minutos", "Hoja de registro"]},
  {"id": "prompts", "slug": "30-prompts-de-ia-para-emprender", "n": "04",
   "nombre": "30 prompts de IA para emprendedores principiantes", "nombre_html": "30 prompts de IA para <span>emprender</span>",
   "precio": "3,99", "paginas": 44, "formato": "Biblioteca de prompts + guía de uso · PDF (A4)",
   "corto": "Para escribir tu oferta, tus mensajes y tu plan más rápido. No para dejar de pensar.",
   "titular": "Usa la IA para empezar más rápido. No para dejar de pensar.",
   "lead": "Treinta prompts ordenados por fase (idea, oferta y venta), cada uno con un ejemplo de cómo rellenarlo y qué revisar en la respuesta.",
   "tiempo": "Cinco minutos para preparar tu «bloque de contexto» y luego cada prompt cuando lo necesites.",
   "dentro": [
     ("Cómo hablar con una IA", "Lo que recomiendan las guías oficiales de Google, Microsoft, OpenAI y Anthropic, en dos páginas."),
     ("Tu bloque de contexto", "Lo rellenas una vez y lo pegas en cada prompt."),
     ("30 prompts en 3 fases", "Idea, oferta y venta: de aclarar tu frase a responder a un cliente que pide extras."),
     ("Ejemplo y revisión", "Cada prompt con un ejemplo de relleno y una lista de qué comprobar."),
     ("Errores típicos", "Datos inventados, privacidad, normas en España y perder tu propia voz."),
     ("Plantilla", "Para guardar tus mejores prompts y lo que te funcionó."),
   ],
   "pasos": [("Rellena tu contexto", "Una vez, con tu negocio."),
             ("Copia el prompt", "Cambia lo que va entre corchetes."),
             ("Revisa la respuesta", "Con la lista de cada prompt, antes de usarla.")],
   "si": ["Quieres usar IA y no sabes por dónde empezar.", "Usas ChatGPT, Claude, Gemini o Copilot (vale la versión gratuita).", "Quieres respuestas útiles, no genéricas."],
   "no": ["Esperas que la IA haga el negocio por ti.", "Buscas trucos para engañar a los clientes.", "Vas a pegar datos personales de tus clientes."],
   "honesto": "<b>Con honestidad:</b> la IA se equivoca y a veces se inventa datos. Por eso cada prompt lleva una lista de qué revisar antes de usar la respuesta.",
   "muestras": ["Cómo adaptar un prompt", "Un prompt con su ejemplo", "Lista de comprobación"]},
  {"id": "oferta", "slug": "tu-primera-oferta-en-una-pagina", "n": "05",
   "nombre": "Tu primera oferta en una página", "nombre_html": "Tu primera oferta <span>en una página</span>",
   "precio": "4,99", "paginas": 40, "formato": "Plantilla + 10 ejemplos · PDF rellenable (A4)",
   "corto": "Qué vendes, a quién y por cuánto, en una sola página.",
   "titular": "Qué vendes, a quién y por cuánto. En una sola página.",
   "lead": "Una plantilla para plantear tu servicio con claridad, una forma de poner precio sin regalarlo y un mensaje de 3 líneas para ofrecerlo.",
   "tiempo": "Una tarde para tu primera versión. Luego la mejoras con lo que te digan.",
   "dentro": [
     ("Las 10 partes de una oferta", "Para quién, qué problema, qué incluye y qué no, precio, plazo y siguiente paso."),
     ("Precio sin regalarlo", "Cálculo de una tarifa mínima de autónomo con cifras de 2026 y una hoja para hacer el tuyo."),
     ("Mensaje de 3 líneas", "Listo para enviar, con variantes para WhatsApp, email y en persona."),
     ("10 ejemplos", "Barbería, fisioterapia, clases, entrenador, nutrición, fotografía, web, asesoría, limpieza y redes. Negocios inventados con precios de referencia reales."),
     ("Plantilla rellenable", "Tu oferta en blanco, lista para escribir."),
     ("Antes de enviar", "Una lista de 12 comprobaciones, incluida la prueba de los 5 segundos."),
   ],
   "pasos": [("Rellena la plantilla", "Mirando los ejemplos de negocios parecidos al tuyo."),
             ("Pon tu precio", "Con la hoja de cálculo de tarifa mínima."),
             ("Envía el mensaje", "A personas que ya conoces, sin presionar.")],
   "si": ["Quieres vender un servicio y no sabes cómo plantearlo.", "Te cuesta poner precio.", "Quieres algo que puedas enviar esta semana."],
   "no": ["Buscas asesoramiento fiscal o legal.", "Vendes productos físicos en tienda.", "Quieres enviar publicidad masiva sin permiso."],
   "honesto": "<b>Importante:</b> los ejemplos son negocios inventados. Las cifras de autónomos e IVA son orientación general de 2026; confírmalas con un gestor.",
   "muestras": ["Cálculo de la tarifa mínima", "Un ejemplo: fisioterapia", "La plantilla en blanco"]},
]

FAQ_COMUN = [
  ("¿Qué formato tiene?", "Un PDF en tamaño A4. Puedes rellenarlo en pantalla con Adobe Acrobat Reader o el navegador, o imprimirlo y escribir a mano. En apps de notas como GoodNotes los campos no funcionan: allí se escribe a mano encima."),
  ("¿Cómo lo recibo?", "Al completar el pago recibes el archivo para descargar. (La plataforma de pago todavía no está activada.)"),
  ("¿Esto me hará ganar dinero?", "No te prometemos eso. Es una herramienta para dar un primer paso con orden; lo que hagas después depende de ti."),
  ("¿Puedo pedir la devolución?", "Al ser un archivo de entrega inmediata, antes de comprar se te pide que aceptes expresamente perder el derecho de desistimiento cuando empiece la descarga. Si hay un problema con el archivo, escríbenos y lo resolvemos."),
  ("¿Las historias del canal son reales?", "No. Leo y el resto de personajes son ficticios y están creados con IA. Los ejemplos de los PDF también son inventados y van marcados como tales."),
  ("¿Es asesoramiento profesional?", "No. Es material formativo. Para temas fiscales, legales o de salud, consulta con un profesional."),
]

def absoluta(ruta):
    return f"{DOMINIO}/{ruta}" if DOMINIO else ""

def pagos():
    """Enlaces de pago activos, leídos de public/js/pago.js."""
    f = RAIZ / "js" / "pago.js"
    m = re.search(r"window\.PAGO\s*=\s*(\{.*?\})\s*;", f.read_text(encoding="utf-8"), re.S) if f.exists() else None
    return json.loads(m.group(1)) if m else {}

def medidas(ruta):
    """width y height de un PNG o JPEG, para que la página no salte al cargar."""
    d = (RAIZ / ruta).read_bytes()
    if d[:8] == b"\x89PNG\r\n\x1a\n":
        w, h = struct.unpack(">II", d[16:24])
        return f'width="{w}" height="{h}"'
    i = 2
    while i < len(d):
        marca, largo = d[i + 1], struct.unpack(">H", d[i + 2:i + 4])[0]
        if marca in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack(">HH", d[i + 5:i + 9])
            return f'width="{w}" height="{h}"'
        i += 2 + largo
    return ""

def datos(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("<", "\\u003c") + "</script>"

def migas_datos(pasos):
    if not DOMINIO:
        return []
    return [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": absoluta(r)} for i, (n, r) in enumerate(pasos, 1)]}]

def faq_datos(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def cabeza(titulo, desc, pre, ruta=None, ld=(), tipo="website", indexar=True, imagen="img/og.jpg"):
    if len(titulo) + 14 <= 62 and "Última Risa" not in titulo:
        titulo += " · Última Risa"
    seo = f'<meta name="robots" content="{"index,follow,max-image-preview:large" if indexar else "noindex,follow"}">'
    if ruta is not None and DOMINIO:
        url = absoluta(ruta)
        seo += f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">'
        seo += f'<meta property="og:image" content="{absoluta(imagen)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
        seo += f'<meta name="twitter:card" content="summary_large_image">'
    if ruta is not None and indexar:
        PAGINAS.append(ruta)
    return f"""<!doctype html><html lang="es-ES"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(titulo)}</title><meta name="description" content="{E(desc)}">
{seo}<meta name="theme-color" content="#000000">
<link rel="icon" href="{pre}img/favicon.png"><link rel="apple-touch-icon" href="{pre}img/apple-touch-icon.png"><link rel="manifest" href="{pre}site.webmanifest"><link rel="preload" href="{pre}fonts/anton.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}css/estilo.css">
<meta property="og:type" content="{tipo}"><meta property="og:locale" content="es_ES"><meta property="og:site_name" content="Última Risa">
<meta property="og:title" content="{E(titulo)}"><meta property="og:description" content="{E(desc)}">
{"".join(datos(o) for o in ld)}
</head><body><a class="skip" href="#contenido">Saltar al contenido</a>
<div class="wrap"><header class="top"><a class="brand" href="{pre}index.html"><img src="{pre}img/logo.png" alt="">ÚLTIMA RISA</a>
<nav class="menu" aria-label="Principal"><a href="{pre}index.html#productos">Cuadernos</a><a href="{pre}guias/">Guías</a><a href="{pre}index.html#preguntas">Preguntas</a>
<a class="btn sm" href="{pre}index.html#productos">Ver los 5</a></nav></header></div><main id="contenido">"""

def pie(pre):
    guias = "".join(f'<a href="{pre}guias/{g["slug"]}.html">{E(g["corto"])}</a>' for g in GUIAS)
    return f"""</main><div class="wrap"><nav class="pie-guias" aria-label="Guías"><a href="{pre}guias/"><b>Guías:</b></a>{guias}</nav>
<footer><div class="brand"><img src="{pre}img/logo.png" style="width:34px" alt="">ÚLTIMA RISA</div>
<div>Historias ficticias creadas con IA · Material formativo, sin promesas de resultados</div>
<div class="legales"><a href="{pre}legal/aviso-legal.html">Aviso legal</a><a href="{pre}legal/privacidad.html">Privacidad</a><a href="{pre}legal/cookies.html">Cookies</a><a href="{pre}legal/condiciones.html">Condiciones de venta</a><a href="{pre}legal/desistimiento.html">Desistir del contrato</a></div></footer></div>
<div class="visor" id="visor" role="dialog" aria-label="Página ampliada"><img alt=""></div>
<script src="{pre}js/pago.js"></script><script src="{pre}js/web.js"></script></body></html>"""

def faq(items):
    return "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in items)

def tarjeta(p, pre):
    return f"""<a class="prod" href="{pre}productos/{p['slug']}.html"><div class="tapa"><img src="{pre}img/productos/{p['id']}-portada.jpg" alt="Portada de {E(p['nombre'])}" loading="lazy" {medidas(f"img/productos/{p['id']}-portada.jpg")}></div>
<div class="txt"><span class="n">{p['n']}</span><h3>{E(p['nombre'])}</h3><p>{E(p['corto'])}</p>
<div class="pie"><span class="precio">{p['precio']} €</span><span class="ver">{p['paginas']} páginas · Ver por dentro →</span></div></div></a>"""

def lista_guias(pre):
    return "".join(f'<div class="item"><h3>{E(nombre)}</h3><ul class="enlaces">' +
        "".join(f'<li><a href="{pre}guias/{s}.html">{E(POR_SLUG[s]["corto"])}</a></li>' for s in slugs) +
        "</ul></div>" for nombre, slugs in GRUPOS)

def preguntas_portada():
    faqs = list(FAQ_COMUN)
    if not any(pagos().values()):
        faqs[1] = ("¿Cómo lo recibo?", "Como un archivo para descargar al completar el pago. Todavía no está a la venta: falta activar el pago.")
    else:
        faqs[1] = ("¿Cómo lo recibo?", "Al completar el pago recibes el archivo para descargar.")
    return faqs

def inicio():
    pre = ""
    ld = []
    if DOMINIO:
        org = {"@context": "https://schema.org", "@type": "Organization", "name": "Última Risa", "url": absoluta(""), "logo": absoluta("img/logo.png")}
        if REDES:
            org["sameAs"] = list(REDES)
        ld = [org,
              {"@context": "https://schema.org", "@type": "WebSite", "name": "Última Risa", "url": absoluta(""), "inLanguage": "es-ES"}]
    t = cabeza("Última Risa · Cuadernos para empezar un negocio", "¿Tienes una idea de negocio y no sabes cómo empezar? Cuadernos en PDF y guías para validarla, poner precio y dar el primer paso. Sin promesas de riqueza.", pre, "", ld + [faq_datos(preguntas_portada())])
    tarjetas = "".join(tarjeta(p, pre) for p in PRODUCTOS)
    t += f"""<div class="wrap"><section class="hero" style="border:0">
<div><h1>Tu idea no necesita que nadie crea en ella. <span>Necesita un primer paso.</span></h1>
<p>Cinco cuadernos en PDF para emprendedores principiantes: para pasar de «tengo una idea de negocio» a validarla hablando con personas reales y decidir qué haces la semana que viene. Ninguno cuesta más de 5 €.</p>
<a class="btn" href="#productos">Ver los cuadernos</a><p class="small">PDF rellenable o imprimible · pago único · sin suscripciones</p></div>
<div class="pila" aria-hidden="true"><img src="img/productos/libreta-portada.jpg" alt="" {medidas("img/productos/libreta-portada.jpg")}><img src="img/productos/valida-portada.jpg" alt="" {medidas("img/productos/valida-portada.jpg")}><img src="img/productos/reto-portada.jpg" alt="" {medidas("img/productos/reto-portada.jpg")}></div>
</section>
<section id="productos"><h2>Los <span>5 cuadernos</span></h2><p class="lead">Herramientas pequeñas para un primer paso. Elige el que te haga falta ahora; no hace falta comprarlos todos.</p>
<div class="productos">{tarjetas}</div></section>
<section id="guias"><h2>¿En qué <span>punto estás?</span></h2><p class="lead">Guías para leer ahora, sin registro: cómo empezar un negocio desde cero, validar una idea, poner precio y conseguir tu primer cliente.</p>
<div class="grid">{lista_guias(pre)}</div></section>
<section id="historia" class="story"><div><h2>Leo apuntó su primer paso <span>esa misma noche.</span></h2>
<p class="lead">En clase, todos se rieron de su idea. Él no dijo nada: abrió una libreta y escribió el primer paso. Estos cuadernos son los que él habría querido tener.</p>
<span class="tag">Historia ficticia creada con IA. Leo no existe.</span></div>
<div class="quote">«No hace falta que nadie crea en tu idea. Solo que tú des el primer paso.»</div></section>
<section><h2>Cómo están <span>hechos</span></h2><div class="grid">
<div class="item"><span class="n">1</span><h3>Con fuentes</h3><p>Se apoyan en estudios y guías reales, citados al final de cada PDF. Si un dato es dudoso, lo decimos.</p></div>
<div class="item"><span class="n">2</span><h3>Para hacer, no para leer</h3><p>Ejemplo resuelto, ejemplo a medias y tu hoja en blanco. Cada página sirve para algo.</p></div>
<div class="item"><span class="n">3</span><h3>Sin promesas</h3><p>No vendemos riqueza ni resultados. Vendemos un primer paso con orden.</p></div>
<div class="item"><span class="n">4</span><h3>Casos inventados, marcados</h3><p>Todos los ejemplos son ficticios y lo pone. No hay testimonios falsos.</p></div></div></section>
<section id="preguntas"><h2>Preguntas <span>frecuentes</span></h2>{faq(preguntas_portada())}</section></div>"""
    t += pie(pre)
    (RAIZ / "index.html").write_text(t, encoding="utf-8")

def producto(p):
    pre = "../"
    titulo, desc = SEO[p["id"]]
    ruta = f"productos/{p['slug']}.html"
    ld = migas_datos([("Inicio", ""), (p["nombre"], ruta)])
    if DOMINIO and pagos().get(p["id"]):
        ld.append({"@context": "https://schema.org", "@type": "Product", "name": p["nombre"], "description": desc,
                   "image": absoluta(f"img/productos/{p['id']}-portada.jpg"), "brand": {"@type": "Brand", "name": "Última Risa"},
                   "offers": {"@type": "Offer", "price": p["precio"].replace(",", "."), "priceCurrency": "EUR",
                              "availability": "https://schema.org/InStock", "url": absoluta(ruta)}})
    t = cabeza(titulo, desc, pre, ruta, ld, imagen=f"img/og/{p['id']}.jpg")
    relacionadas = "".join(f'<li><a href="{pre}guias/{g["slug"]}.html">{E(g["titulo"])}</a></li>' for g in GUIAS if g["producto"] == p["id"])
    dentro = "".join(f'<div class="item"><span class="n">{i:02d}</span><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i, (a, b) in enumerate(p["dentro"], 1))
    pasos = "".join(f'<div class="step"><div class="n">{i}</div><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i, (a, b) in enumerate(p["pasos"], 1))
    si = "".join(f"<li>{E(x)}</li>" for x in p["si"]); no = "".join(f"<li>{E(x)}</li>" for x in p["no"])
    mu = "".join(f'<figure><img src="{pre}img/productos/{p["id"]}-muestra-{i}.jpg" alt="Página de muestra: {E(c)}" loading="lazy" {medidas(f"img/productos/{p['id']}-muestra-{i}.jpg")}><figcaption>{E(c)}</figcaption></figure>' for i, c in enumerate(p["muestras"], 1))
    otros = "".join(tarjeta(o, pre) for o in PRODUCTOS if o["id"] != p["id"])
    t += f"""<div class="wrap"><p class="migas"><a href="{pre}index.html">Inicio</a> / {E(p['nombre'])}</p>
<section class="hero" style="border:0"><div><h1>{E(p['titular'])}</h1><p>{E(p['lead'])}</p>
<button class="btn" data-comprar="{p['id']}">Lo quiero · {p['precio']} €</button><p class="small">{E(p['formato'])} · {p['paginas']} páginas · pago único</p></div>
<div class="book"><img src="{pre}img/productos/{p['id']}-portada.jpg" alt="Portada de {E(p['nombre'])}" fetchpriority="high" {medidas(f"img/productos/{p['id']}-portada.jpg")}></div></section>
<section><h2>Qué hay <span>dentro</span></h2><div class="grid tres">{dentro}</div><div class="honesto">{p['honesto']}</div></section>
<section><h2>Míralo <span>por dentro</span></h2><p class="lead">Tres de sus {p['paginas']} páginas. Pulsa para ampliar.</p><div class="muestras">{mu}</div></section>
<section><h2>Cómo <span>se usa</span></h2><div class="steps">{pasos}</div><p class="small" style="margin-top:18px">Tiempo: {E(p['tiempo'])}</p></section>
<section><h2>¿Es <span>para ti</span>?</h2><div class="two"><div><h3>Sí, si…</h3><ul>{si}</ul></div><div><h3>No, si…</h3><ul>{no}</ul></div></div></section>
<section id="comprar"><h2 class="centro" style="text-align:center">{p['nombre_html']}</h2>
<div class="buy"><div class="price">{p['precio']} €</div><p class="small">IVA incluido · pago único</p>
<ul><li>PDF de {p['paginas']} páginas</li><li>{E(p['formato'].split(' · ')[0])}</li><li>Rellenable en pantalla o imprimible</li><li>Descarga inmediata tras el pago</li></ul>
<button class="btn" data-comprar="{p['id']}">Comprar</button><p class="small">Antes de pagar te pediremos dos confirmaciones obligatorias.</p></div></section>
<section><h2>Guías <span>relacionadas</span></h2><ul class="enlaces">{relacionadas}</ul></section>
<section><h2>Preguntas <span>frecuentes</span></h2>{faq(preguntas_portada())}</section>
<section><h2>Los otros <span>cuadernos</span></h2><div class="productos">{otros}</div></section></div>
<dialog class="compra" id="dlg-compra"><h3>{E(p['nombre'])}</h3><p class="small" style="margin-top:0">{p['precio']} € IVA incluido · PDF de {p['paginas']} páginas</p>
<label><input type="checkbox" id="ck-cond"> <span>He leído y acepto las <a href="{pre}legal/condiciones.html" target="_blank" rel="noopener">condiciones de venta</a> y la <a href="{pre}legal/privacidad.html" target="_blank" rel="noopener">política de privacidad</a>.</span></label>
<label><input type="checkbox" id="ck-desist"> <span>Pido recibir el archivo de inmediato y acepto que, al empezar la descarga, <b>pierdo el derecho de desistimiento</b> (art. 103 m del texto refundido de la Ley General para la Defensa de los Consumidores y Usuarios). Recibiré esta confirmación por escrito.</span></label>
<div class="aviso" id="aviso-pago" hidden>El pago todavía no está activado: falta elegir la plataforma. Nadie puede comprar aún.</div>
<div class="acciones"><button class="btn linea sm" id="btn-cerrar">Cancelar</button><button class="btn" id="btn-pagar" disabled>Pagar {p['precio']} €</button></div></dialog>"""
    t += pie(pre)
    (RAIZ / "productos" / f"{p['slug']}.html").write_text(t, encoding="utf-8")

HUECO = lambda s: f'<span class="hueco">[{E(s)}]</span>'
BORRADOR = '<div class="borrador"><b>Borrador.</b> Falta completar los datos entre corchetes y que lo revise un asesor antes de publicar la web.</div>'

LEGALES = {
 "aviso-legal": ("Aviso legal", f"""{BORRADOR}
<h2>Titular de la web</h2><p>En cumplimiento del artículo 10 de la Ley 34/2002 (LSSI): titular {HUECO('nombre o razón social')}, NIF {HUECO('NIF')}, domicilio {HUECO('domicilio')}, correo {HUECO('correo de contacto')}. {HUECO('Datos registrales, si es una sociedad')}.</p>
<h2>Qué ofrece esta web</h2><p>Venta de productos digitales en PDF de carácter formativo. Las historias y personajes de la marca son ficticios y están creados con inteligencia artificial.</p>
<h2>Responsabilidad</h2><p>Los contenidos son orientación general y no sustituyen el asesoramiento profesional (fiscal, legal, sanitario o de otro tipo). No garantizamos resultados económicos.</p>
<h2>Propiedad intelectual</h2><p>Los textos, diseños y PDF son de {HUECO('titular')}. Las fuentes tipográficas Anton e Inter se usan con licencia SIL Open Font License.</p>"""),
 "privacidad": ("Política de privacidad", f"""{BORRADOR}
<h2>Responsable</h2><p>{HUECO('nombre o razón social')}, NIF {HUECO('NIF')}, {HUECO('correo de contacto')}.</p>
<h2>Qué datos tratamos y para qué</h2><ul><li><b>Compras:</b> nombre, correo y datos de la compra, para entregarte el archivo, emitir el justificante y cumplir obligaciones fiscales. El pago lo gestiona {HUECO('plataforma de pago')}; no vemos los datos de tu tarjeta.</li><li><b>Soporte:</b> los datos que nos envíes al escribirnos, para responderte.</li></ul>
<h2>Base legal y plazos</h2><p>La ejecución del contrato de compra y las obligaciones legales. Guardamos los datos de compra el tiempo que exige la normativa fiscal y los de soporte hasta resolver tu consulta.</p>
<h2>Con quién se comparten</h2><p>Con la plataforma de pago y, si aplica, con nuestro asesor fiscal. {HUECO('Indicar si hay transferencias fuera del Espacio Económico Europeo')}.</p>
<h2>Tus derechos</h2><p>Puedes pedir acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a {HUECO('correo de contacto')}. También puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es).</p>"""),
 "cookies": ("Política de cookies", f"""{BORRADOR}
<p>Esta web <b>no usa cookies</b> ni herramientas de analítica o publicidad. Las fuentes tipográficas se sirven desde nuestro propio servidor, sin servicios de terceros.</p>
<p>Si en el futuro añadimos analítica o la plataforma de pago usa cookies propias, actualizaremos esta página y te pediremos permiso con un botón de «Rechazar» tan visible como el de «Aceptar», como indica la guía de la AEPD.</p>"""),
 "condiciones": ("Condiciones de venta", f"""{BORRADOR}
<h2>Vendedor</h2><p>{HUECO('nombre o razón social')}, NIF {HUECO('NIF')}, {HUECO('domicilio')}, {HUECO('correo de contacto')}.</p>
<h2>Productos y precios</h2><p>Productos digitales en PDF. Los precios incluyen el IVA aplicable y se muestran antes de pagar. No hay gastos de envío ni suscripciones.</p>
<h2>Entrega</h2><p>Tras el pago recibes el enlace de descarga del archivo de forma inmediata.</p>
<h2>Derecho de desistimiento</h2><p>Como consumidor tienes, en general, 14 días para desistir de una compra a distancia. En los contenidos digitales que se entregan de inmediato, este derecho se pierde cuando empieza la descarga, siempre que antes hayas dado tu consentimiento expreso y reconocido que lo pierdes (art. 103 m del TRLGDCU). Por eso te lo pedimos en dos casillas antes de pagar y te lo confirmamos por escrito. Si no se cumplen esos requisitos, conservas tu derecho.</p>
<h2>Problemas con el archivo</h2><p>Si el archivo no se descarga, está dañado o no corresponde con lo descrito, escríbenos a {HUECO('correo de contacto')} y lo solucionamos o te devolvemos el dinero.</p>
<h2>Licencia de uso</h2><p>Uso personal. No se permite revender, compartir ni publicar el archivo.</p>
<h2>Ley aplicable</h2><p>Legislación española. Como consumidor puedes acudir a los tribunales de tu domicilio.</p>"""),
 "desistimiento": ("Desistir del contrato", f"""{BORRADOR}
<p>Si quieres desistir de una compra y todavía conservas ese derecho (por ejemplo, porque no habías aceptado perderlo antes de la descarga), escríbenos indicando:</p>
<ul><li>Tu nombre y el correo con el que compraste.</li><li>El producto y la fecha de compra.</li><li>Que deseas desistir del contrato.</li></ul>
<p>Correo: {HUECO('correo de contacto')}. Te confirmaremos la recepción sin demora.</p>
<p class="small">A partir del 25 de enero de 2027 la tienda deberá ofrecer una función de «desistir del contrato aquí» (Real Decreto-ley 44/2026). Esta página es su versión provisional; se sustituirá por un formulario cuando se active la tienda.</p>"""),
}

def legales():
    pre = "../"
    for slug, (tit, cuerpo) in LEGALES.items():
        t = cabeza(tit, f"{tit} de Última Risa.", pre, f"legal/{slug}.html", indexar='class="hueco"' not in cuerpo and 'class="borrador"' not in cuerpo)
        t += f'<div class="wrap"><div class="legal"><p class="migas"><a href="{pre}index.html">Inicio</a> / {E(tit)}</p><h1>{E(tit)}</h1>{cuerpo}</div></div>'
        t += pie(pre)
        (RAIZ / "legal" / f"{slug}.html").write_text(t, encoding="utf-8")

def guias():
    pre = "../"
    for g in GUIAS:
        ruta = f"guias/{g['slug']}.html"
        fecha = g.get("fecha", FECHA)
        LASTMOD[ruta] = fecha
        imagen = f"img/og/guia-{g['slug']}.jpg"
        p = next(x for x in PRODUCTOS if x["id"] == g["producto"])
        ld = migas_datos([("Inicio", ""), ("Guías", "guias/"), (g["corto"], ruta)]) + [faq_datos(g["faq"])]
        if DOMINIO:
            ld.append({"@context": "https://schema.org", "@type": "Article", "headline": g["titulo"], "description": g["desc"],
                       "inLanguage": "es-ES", "datePublished": fecha, "dateModified": fecha, "image": absoluta(imagen),
                       "mainEntityOfPage": absoluta(ruta), "author": {"@type": "Organization", "name": "Última Risa", "url": absoluta("")},
                       "publisher": {"@type": "Organization", "name": "Última Risa", "logo": {"@type": "ImageObject", "url": absoluta("img/logo.png")}}})
        fuentes = "".join(f'<li><a href="{E(u)}" rel="noopener" target="_blank">{E(n)}</a></li>' for n, u in g["fuentes"])
        grupo = next(s for _, s in GRUPOS if g["slug"] in s)
        otras = [s for s in grupo if s != g["slug"]] + [x["slug"] for x in GUIAS if x["producto"] == g["producto"] and x["slug"] not in grupo]
        otras += [s for s in ("como-validar-una-idea-de-negocio", "tengo-una-idea-de-negocio-por-donde-empezar", "como-poner-precio-a-un-servicio") if s not in otras and s != g["slug"]]
        sigue = "".join(f'<li><a href="{s}.html">{E(POR_SLUG[s]["titulo"])}</a></li>' for s in otras[:4])
        t = cabeza(g["titulo"], g["desc"], pre, ruta, ld, tipo="article", imagen=imagen)
        t += f"""<div class="wrap"><article class="guia"><p class="migas"><a href="{pre}index.html">Inicio</a> / <a href="./">Guías</a> / {E(g['corto'])}</p>
<h1>{E(g['h1'])}</h1><p class="small">Última Risa · Actualizado el <time datetime="{fecha}">{fecha_txt(fecha)}</time></p>
<p class="intro">{E(g['intro'])}</p>{g['cuerpo']}
<aside class="caja"><h2>Para hacerlo <span>sobre el papel</span></h2><p><b>{E(p['nombre'])}</b>. {E(p['corto'])} PDF de {p['paginas']} páginas, {p['precio']} €.</p><a class="btn" href="{pre}productos/{p['slug']}.html">Ver por dentro</a></aside>
<h2>Preguntas frecuentes</h2>{faq(g['faq'])}
<h2>Fuentes</h2><ul>{fuentes}</ul>
<h2>Sigue por aquí</h2><ul>{sigue}</ul></article></div>"""
        t += pie(pre)
        (RAIZ / "guias" / f"{g['slug']}.html").write_text(t, encoding="utf-8")
    t = cabeza("Guías para empezar un negocio desde cero", "Guías sencillas para emprendedores principiantes: validar una idea, poner precio, hacer una oferta, vencer el miedo y conseguir el primer cliente.", pre, "guias/",
               migas_datos([("Inicio", ""), ("Guías", "guias/")]))
    t += f"""<div class="wrap"><section style="border:0"><p class="migas"><a href="{pre}index.html">Inicio</a> / Guías</p>
<h1 class="titulo">Guías para empezar un <span>negocio desde cero</span></h1><p class="lead">Respuestas cortas, con fuentes y sin promesas. Elige según el punto en el que estés.</p>
<div class="grid">{lista_guias(pre)}</div></section></div>"""
    t += pie(pre)
    (RAIZ / "guias" / "index.html").write_text(t, encoding="utf-8")

def extras():
    t = cabeza("Página no encontrada", "La página que buscas no existe.", "/", indexar=False)
    t += """<div class="wrap"><section style="border:0"><h1 class="titulo">Esta página <span>no existe</span></h1>
<p class="lead">Puede que el enlace esté mal escrito. <a href="/">Volver al inicio</a> o <a href="/guias/">ver las guías</a>.</p></section></div>"""
    (RAIZ / "404.html").write_text(t + pie("/"), encoding="utf-8")
    robots = "User-agent: *\nAllow: /\n"
    mapa = RAIZ / "sitemap.xml"
    if DOMINIO:
        robots += f"\nSitemap: {absoluta('sitemap.xml')}\n"
        urls = "".join(f"<url><loc>{absoluta(r)}</loc><lastmod>{LASTMOD.get(r, FECHA_WEB)}</lastmod></url>\n" for r in PAGINAS)
        mapa.write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', encoding="utf-8")
        llms = ["# Última Risa", "", "> Cuadernos en PDF (a 5 € como máximo) y guías gratuitas para emprendedores principiantes en España: validar una idea, poner precio, hacer una oferta y conseguir el primer cliente. Los ejemplos son inventados y están marcados; no se prometen resultados.", "", "## Guías"]
        llms += [f"- [{g['titulo']}]({absoluta('guias/' + g['slug'] + '.html')}): {g['desc']}" for g in GUIAS]
        llms += ["", "## Cuadernos en PDF"]
        llms += [f"- [{p['nombre']}]({absoluta('productos/' + p['slug'] + '.html')}): {p['corto']} ({p['precio']} €)" for p in PRODUCTOS]
        (RAIZ / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8")
    else:
        mapa.unlink(missing_ok=True)
        (RAIZ / "llms.txt").unlink(missing_ok=True)
    (RAIZ / "robots.txt").write_text(robots, encoding="utf-8")
    manifest = {"name": "Última Risa", "short_name": "Última Risa", "lang": "es-ES", "start_url": "/", "display": "browser",
                "background_color": "#000000", "theme_color": "#000000",
                "icons": [{"src": "/img/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/img/icon-512.png", "sizes": "512x512", "type": "image/png"}]}
    (RAIZ / "site.webmanifest").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

JS_PAGO = """// Enlaces de pago por producto (p. ej., Payment Links de Stripe). Vacíos hasta elegir plataforma.
// Mientras estén vacíos, el botón de pagar no lleva a ningún sitio.
window.PAGO = {"libreta": "", "reto": "", "valida": "", "prompts": "", "oferta": ""};
"""
JS_WEB = """(function(){
  // visor de páginas de muestra
  const v=document.getElementById('visor'); const vi=v&&v.querySelector('img');
  document.querySelectorAll('.muestras img').forEach(im=>im.addEventListener('click',()=>{vi.src=im.src;vi.alt=im.alt;v.classList.add('abierto');}));
  v&&v.addEventListener('click',()=>v.classList.remove('abierto'));
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&v)v.classList.remove('abierto');});
  // compra: dos casillas obligatorias antes de pagar
  const d=document.getElementById('dlg-compra'); if(!d) return;
  const c1=d.querySelector('#ck-cond'), c2=d.querySelector('#ck-desist'), pagar=d.querySelector('#btn-pagar'), aviso=d.querySelector('#aviso-pago');
  let prod=null;
  const estado=()=>{pagar.disabled=!(c1.checked&&c2.checked);};
  c1.addEventListener('change',estado); c2.addEventListener('change',estado);
  document.querySelectorAll('[data-comprar]').forEach(b=>b.addEventListener('click',()=>{prod=b.dataset.comprar;c1.checked=c2.checked=false;estado();aviso.hidden=true;d.showModal();}));
  d.querySelector('#btn-cerrar').addEventListener('click',()=>d.close());
  pagar.addEventListener('click',()=>{const url=(window.PAGO||{})[prod]; if(url){location.href=url;} else {aviso.hidden=false;}});
})();
"""

def main():
    PAGINAS.clear()
    for sub in ("productos", "legal", "js", "guias"):
        (RAIZ / sub).mkdir(parents=True, exist_ok=True)
    pago = RAIZ / "js" / "pago.js"
    if not pago.exists():
        pago.write_text(JS_PAGO, encoding="utf-8")
    (RAIZ / "js" / "web.js").write_text(JS_WEB, encoding="utf-8")
    inicio()
    for p in PRODUCTOS:
        producto(p)
    guias()
    legales()
    extras()
    print("Web generada en", RAIZ, "·", len(PAGINAS), "páginas indexables")
    if not DOMINIO:
        print("AVISO: falta DOMINIO: sin canónicas, sitemap ni imagen al compartir.")

if __name__ == "__main__":
    main()
