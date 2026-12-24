"""Genera la web estática de Última Risa en public/.

Uso:  python generar.py
Todo el contenido de los productos está en PRODUCTOS. Todos los cuadernos son gratuitos
(decisión del dueño, 24-12-2026) y se sirven desde public/descargas/.
"""
import html, pathlib, json, os, re, struct
from guias import GUIAS, GRUPOS, FECHA, FECHA_TXT

RAIZ = pathlib.Path(__file__).parent / "public"
E = html.escape

# Dirección pública de la web, sin barra final (p. ej. "https://midominio.es").
# Sin ella no se generan canónicas, sitemap ni las direcciones de compartir.
# Por defecto es el dominio real (www y http redirigen a él); DOMINIO="" lo desactiva.
DOMINIO = os.environ.get("DOMINIO", "https://ultimarisa.es").rstrip("/")

# Perfiles oficiales de la marca: ("Instagram", "https://..."). Vacío hasta que existan:
# cuando haya, salen en el pie y en «Sobre», y en los datos de Organization (sameAs)
# para que los buscadores relacionen la web con sus perfiles.
REDES = [("Instagram", "https://www.instagram.com/ultima_risa/"),
         ("YouTube", "https://www.youtube.com/channel/UCEWmyvgRz_cPFK1JvIUndww"),
         ("TikTok", "https://www.tiktok.com/@ultima_risa")]

# Correo público de contacto (elegido por el dueño el 24-12-2026).
CORREO = "ultimarisa89@gmail.com"

# Frase única de la marca: la misma en la web, en los datos estructurados y en redes.
MARCA = "Última Risa es una marca de cuadernos en PDF y guías, todo gratis, para quien empieza su primer negocio en España."

# PDF gratuitos (se sirven desde public/descargas/).
DESCARGAS = {"libreta": "descargas/ultima-risa-libreta-primera-idea.pdf",
             "reto": "descargas/ultima-risa-reto-de-30-dias.pdf",
             "valida": "descargas/ultima-risa-valida-tu-idea-en-3-conversaciones.pdf",
             "prompts": "descargas/ultima-risa-30-prompts-de-ia.pdf",
             "oferta": "descargas/ultima-risa-tu-primera-oferta-en-una-pagina.pdf"}

# Siguiente cuaderno, anunciado como «Próximamente». None = no se muestra nada.
# Sin precio, páginas ni fecha hasta que el dueño los decida. La portada la hace
# productos/_herramientas/proximo.py (en la carpeta del proyecto).
PROXIMO = {"id": "kit", "n": "06", "nombre": "Kit para buscar tu primer cliente",
           "corto": "Una hoja para llevar tus contactos, qué responder cuando alguien contesta y modelos de presupuesto. No garantiza clientes: te ayuda a buscarlos con orden."}

# Título y descripción que ve el buscador en cada producto.
SEO = {
 "libreta": ("Cuaderno para emprendedores en PDF gratis: tu primera idea", "¿Tienes una idea de negocio y no sabes cómo empezar? Descarga gratis este cuaderno en PDF rellenable de 40 páginas. Sin registro ni correo."),
 "reto": ("Reto de 30 días para emprender: planner PDF gratis", "Planner en PDF para dejar de aplazar tu idea: una tarea de 10 a 20 minutos al día hasta hablar con un cliente real. 44 páginas, gratis y sin registro."),
 "valida": ("Validar una idea de negocio: guía y guion PDF gratis", "Cómo validar tu idea de negocio con 3 conversaciones: guion, preguntas, mensajes y hojas de registro en PDF rellenable de 40 páginas. Gratis."),
 "prompts": ("30 prompts de IA para emprendedores: PDF gratis", "Prompts para ChatGPT, Claude, Gemini o Copilot ordenados por idea, oferta y venta, con ejemplos y qué revisar. PDF gratis de 44 páginas."),
 "oferta": ("Plantilla de oferta de servicios en PDF gratis con ejemplos", "Plantilla para explicar qué vendes, a quién y por cuánto en una página, con cálculo de tarifa y 10 ejemplos inventados. PDF gratis."),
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
   "paginas": 40, "formato": "Cuaderno guiado · PDF rellenable e imprimible (A4)",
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
   "paginas": 44, "formato": "Planner · PDF rellenable e imprimible (A4)",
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
   "paginas": 40, "formato": "Mini guía + guion + hojas de registro · PDF rellenable (A4)",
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
   "paginas": 44, "formato": "Biblioteca de prompts + guía de uso · PDF (A4)",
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
   "paginas": 40, "formato": "Plantilla + 10 ejemplos · PDF rellenable (A4)",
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

# Página «Plantillas gratis»: (grupo, [(producto, página del PDF, título, para qué sirve)]).
# Las miniaturas las hace herramientas/plantillas.py.
PLANTILLAS = [
  ("Para aclarar la idea", [
    ("libreta", 8, "Tu idea en una frase", "Cuatro piezas para rellenar por separado y unir al final: quién, qué problema, qué usa hoy y qué harías tú."),
    ("libreta", 10, "Hoja de supuestos", "Para escribir lo que das por hecho y ver qué comprobar primero."),
    ("reto", 5, "Mi compromiso", "Hora, lugar y qué harás los días que no puedas."),
  ]),
  ("Para hablar con posibles clientes", [
    ("libreta", 17, "Ficha de entrevista", "Preguntas ya escritas y espacio para apuntar lo que te cuenten. Son dos páginas."),
    ("valida", 33, "Lista de comprobación de cada charla", "Qué preparar antes y qué apuntar después."),
    ("valida", 37, "Tabla resumen de entrevistas", "Junta tres conversaciones en una página para ver qué se repite."),
    ("valida", 38, "Hoja de decisión", "Seguir, ajustar o parar, según hechos y no según ganas."),
  ]),
  ("Para poner precio y ofrecerte", [
    ("oferta", 14, "Cálculo de tarifa por hora", "Línea a línea, para saber tu mínimo como autónomo."),
    ("oferta", 36, "Propuesta de servicios en una página", "Qué haces, para quién, qué incluye, precio y plazo. Son dos páginas."),
    ("oferta", 22, "Mensaje de tres líneas", "Para escribir a una persona concreta sin parecer un anuncio."),
  ]),
  ("Para no dejarlo a medias", [
    ("reto", 7, "Calendario de 30 días", "Una casilla para la tarea completa y otra para la versión de dos minutos."),
    ("reto", 8, "Registro de minutos y ánimo", "Una línea por día, para ver tu avance."),
  ]),
]

FAQ_PLANTILLAS = [
  ("¿Tengo que registrarme para descargarlas?", "No. Cada enlace abre el PDF completo, sin registro y sin pedir tu correo."),
  ("¿Se pueden rellenar en el ordenador?", "Sí. Son PDF con campos: se rellenan con Adobe Acrobat Reader o con el navegador. También puedes imprimirlos en A4 y escribir a mano."),
  ("¿Están en Word o en Excel?", "No, solo en PDF. Para la tarifa por hora tienes además una calculadora en la web que hace la cuenta sola."),
  ("¿Puedo usarlas en clase o en un taller?", "Sí, puedes imprimirlas y pasar el enlace a los participantes. No se pueden vender, modificar ni publicar como propias."),
]

FAQ_COMUN = [
  ("¿Qué formato tiene?", "Un PDF en tamaño A4. Puedes rellenarlo en pantalla con Adobe Acrobat Reader o el navegador, o imprimirlo y escribir a mano. En apps de notas como GoodNotes los campos no funcionan: allí se escribe a mano encima."),
  ("¿De verdad es gratis?", "Sí. Los cinco cuadernos se descargan completos, sin pagar, sin registro y sin dejar tu correo."),
  ("¿Por qué los regaláis?", "Porque dar el primer paso no debería depender de poder pagarlo. No hay ninguna obligación después."),
  ("¿Puedo compartirlos?", "Sí: pasa el enlace de la página a quien le sirva. Son para uso personal; no se pueden vender, modificar ni publicar como propios."),
  ("¿Esto me hará ganar dinero?", "No te prometemos eso. Es una herramienta para dar un primer paso con orden; lo que hagas después depende de ti."),
  ("¿Las historias del canal son reales?", "No. Leo y el resto de personajes son ficticios y están creados con IA. Los ejemplos de los PDF también son inventados y van marcados como tales."),
  ("¿Es asesoramiento profesional?", "No. Es material formativo. Para temas fiscales, legales o de salud, consulta con un profesional."),
]

def casa(pre):
    """Enlace a la portada sin escribir index.html (evita URL duplicadas)."""
    return pre or "./"

def absoluta(ruta):
    return f"{DOMINIO}/{ruta}" if DOMINIO else ""

def peso(p):
    mb = (RAIZ / DESCARGAS[p["id"]]).stat().st_size / 1e6
    return f"{mb:.1f} MB".replace(".", ",")

def boton_descarga(p, pre, texto="Descargar gratis"):
    return f'<a class="btn" href="{pre}{DESCARGAS[p["id"]]}" download>{texto}</a>'

def medidas(ruta):
    """width y height de un PNG o JPEG, para que la página no salte al cargar."""
    d = (RAIZ / ruta).read_bytes()
    if d[:8] == b"\x89PNG\r\n\x1a\n":
        w, h = struct.unpack(">II", d[16:24])
        return f'width="{w}" height="{h}"'
    if d[:4] == b"RIFF" and d[8:12] == b"WEBP":
        if d[12:16] == b"VP8 ":
            w, h = struct.unpack("<HH", d[26:30])
            return f'width="{w & 0x3fff}" height="{h & 0x3fff}"'
        if d[12:16] == b"VP8X":
            w = 1 + int.from_bytes(d[24:27], "little"); h = 1 + int.from_bytes(d[27:30], "little")
            return f'width="{w}" height="{h}"'
        return ""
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
<div class="wrap"><header class="top"><a class="brand" href="{casa(pre)}"><img src="{pre}img/logo-92.png" width="92" height="30" alt="">ÚLTIMA RISA</a>
<nav class="menu" aria-label="Principal"><a href="{casa(pre)}#productos">Cuadernos</a><a href="{pre}plantillas.html">Plantillas</a><a href="{pre}guias/">Guías</a><a href="{casa(pre)}#preguntas">Preguntas</a>
<a class="btn sm" href="{casa(pre)}#productos">Descargar gratis</a></nav></header></div><main id="contenido">"""

PIE_GUIAS = ["tengo-una-idea-de-negocio-por-donde-empezar", "como-validar-una-idea-de-negocio", "como-empezar-un-negocio-desde-cero-sin-dinero",
             "calculadora-tarifa-por-hora-autonomo", "como-conseguir-tu-primer-cliente"]

# Logotipos de las redes (trazados de simple-icons, licencia CC0).
LOGOS = {
  "Instagram": "M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077",
  "YouTube": "M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z",
  "TikTok": "M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z",
}

def redes(nombres=False):
    """Enlaces a los perfiles con su logotipo; con nombres=True se escribe también el nombre."""
    return "".join(f'<a href="{E(u)}" rel="me noopener" target="_blank"' + ("" if nombres else f' aria-label="Última Risa en {E(n)}" title="{E(n)}"') +
        f'><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{LOGOS[n]}"/></svg>{E(n) if nombres else ""}</a>' for n, u in REDES)

def pie(pre):
    cuadernos = "".join(f'<a href="{pre}productos/{p["slug"]}.html">{E(p["nombre"])}</a>' for p in PRODUCTOS)
    enlaces = "".join(f'<a href="{pre}guias/{s}.html">{E(POR_SLUG[s]["corto"])}</a>' for s in PIE_GUIAS)
    social = f'<div class="redes">{redes()}</div>' if REDES else ""
    return f"""</main><div class="wrap"><footer>
<div class="pie-marca"><a class="brand" href="{casa(pre)}"><img src="{pre}img/logo-92.png" width="92" height="30" alt="">ÚLTIMA RISA</a><p>{E(MARCA)}</p>{social}</div>
<nav aria-label="Cuadernos"><b>Cuadernos</b>{cuadernos}<a href="{pre}plantillas.html">Plantillas gratis</a></nav>
<nav aria-label="Guías"><b>Guías</b>{enlaces}<a href="{pre}guias/">Todas las guías</a></nav>
<nav aria-label="Marca y textos legales"><b>Última Risa</b><a href="{pre}sobre.html">Sobre la marca</a><a href="{casa(pre)}#preguntas">Preguntas</a><a href="mailto:{CORREO}">Contacto</a><a href="{pre}legal/aviso-legal.html">Aviso legal</a><a href="{pre}legal/privacidad.html">Privacidad</a><a href="{pre}legal/cookies.html">Cookies</a><a href="{pre}legal/condiciones.html">Condiciones de uso</a></nav>
<p class="pie-nota">Historias ficticias creadas con IA · Material formativo, sin promesas de resultados</p></footer></div>
<div class="visor" id="visor" role="dialog" aria-label="Página ampliada"><img alt=""></div>
<script src="{pre}js/web.js"></script></body></html>"""

def faq(items):
    return "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in items)

def tarjeta(p, pre):
    return f"""<a class="prod" href="{pre}productos/{p['slug']}.html"><div class="tapa"><img src="{pre}img/productos/{p['id']}-portada.webp" alt="Portada de {E(p['nombre'])}" loading="lazy" {medidas(f"img/productos/{p['id']}-portada.webp")}></div>
<div class="txt"><span class="n">{p['n']}</span><h3>{E(p['nombre'])}</h3><p>{E(p['corto'])}</p>
<div class="pie"><span class="precio">Gratis</span><span class="ver">{p['paginas']} páginas · Ver por dentro →</span></div></div></a>"""

def tarjeta_proximo(pre):
    if not PROXIMO:
        return ""
    x = PROXIMO
    return f"""<div class="prod pronto" id="proximo"><div class="tapa"><img src="{pre}img/productos/{x['id']}-portada.webp" alt="Portada provisional de {E(x['nombre'])}" loading="lazy" {medidas(f"img/productos/{x['id']}-portada.webp")}></div>
<div class="txt"><span class="n">{x['n']}</span><h3>{E(x['nombre'])}</h3><p>{E(x['corto'])}</p>
<div class="pie"><span class="aviso-pronto">Próximamente</span><span class="ver">En preparación</span></div></div></div>"""

# Un paso del camino por cada grupo de GRUPOS, en el mismo orden:
# cuaderno (también da nombre a la ilustración), frase, fondo de la ilustración y color de acento.
PUNTOS = [
  ("libreta", "La idea ya está. Falta escribirla en una frase y ver si merece un primer paso.", "radial-gradient(circle at 60% 30%,#FFE58A,#FABC22 55%,#EE9D08)", "#FABC22"),
  ("valida", "Antes de gastar dinero, pregunta. Pero bien, sin que te digan que sí por quedar bien.", "radial-gradient(circle at 50% 30%,#fff,#FBEFDF 55%,#EBD3AE)", "#FBEFDF"),
  ("reto", "Quizá no es pereza: la tarea es demasiado grande. Hazla más pequeña y empieza por ahí.", "radial-gradient(circle at 75% 20%,#A33C00,#4A1B00 55%,#1C0B02)", "#FF8A3D"),
  ("oferta", "Qué ofreces, por cuánto y cómo decirlo sin sentir que molestas.", "radial-gradient(circle at 65% 25%,#259A6F,#0F5A40 50%,#08301F)", "#3FCF96"),
  ("prompts", "Para ir más rápido con tus textos y tu plan, revisando siempre lo que contesta.", "radial-gradient(circle at 70% 22%,#6E57EA,#38289A 50%,#17104A)", "#A595FF"),
]

def camino(pre):
    """Selector «¿En qué punto estás?». Sin JavaScript se ven todos los pasos, uno debajo de otro."""
    pasos = paneles = ""
    for i, ((nombre, slugs), (pid, frase, fondo, color)) in enumerate(zip(GRUPOS, PUNTOS, strict=True), 1):
        p = next(x for x in PRODUCTOS if x["id"] == pid)
        img, med = f"{pre}img/ilu/{pid}.webp", medidas(f"img/ilu/{pid}.webp")
        var = f"--fondo:{fondo};--color:{color}"
        pasos += f'<a class="paso" id="paso-{i}" href="#punto-{i}" style="{var}"><span class="bola"><img src="{img}" alt="" loading="lazy" {med}></span><span class="nom">{E(nombre)}</span></a>'
        enlaces = "".join(f'<li><a href="{pre}guias/{s}.html"><span>{E(POR_SLUG[s]["corto"])}</span></a></li>' for s in slugs)
        paneles += f"""<div class="panel" id="punto-{i}" style="{var}"><div class="lamina"><img src="{img}" alt="" loading="lazy" {med}></div>
<div class="info"><h3>{E(nombre)}</h3><p>{E(frase)}</p><ul>{enlaces}</ul>
<a class="cuaderno" href="{pre}productos/{p['slug']}.html">Cuaderno gratis para este punto: <b>{E(p['nombre'])}</b></a></div></div>"""
    return f'<div class="camino" data-camino><div class="pasos">{pasos}</div><div class="paneles">{paneles}</div></div>'

ICONOS = {
  "fuentes": '<path d="M24 12c-5-4-11-4-17-3v28c6-1 12-1 17 3 5-4 11-4 17-3V9c-6-1-12-1-17 3zM24 12v28"/><path class="oro" d="M12 17h7M12 23h7M29 17h7M29 23h7"/>',
  "hacer": '<path d="M9 6h22v36H9z"/><path class="oro" d="M14 15l3 3 5-6M14 27l3 3 5-6"/><path d="M42 14 30 34l-1 6 5-3 12-20z"/>',
  "promesas": '<circle cx="24" cy="24" r="17"/><path class="oro" d="M29 17c-6-4-11 1-11 7s5 11 11 7M15 22h10M15 27h9"/><path d="M12 36 36 12"/>',
  "casos": '<path d="M7 9h34v22H23l-9 9v-9H7z"/><path class="oro" d="M15 17h18M15 23h11"/>',
}
def icono(n):
    return f'<svg class="icono" viewBox="0 0 48 48" aria-hidden="true">{ICONOS[n]}</svg>'

ESCENA = """<svg class="escena" viewBox="0 0 480 340" role="img" aria-label="Unas risas de fondo que se apagan y una libreta iluminada con el primer paso escrito">
<defs><radialGradient id="luz"><stop offset="0" stop-color="#FABC22" stop-opacity=".5"/><stop offset="1" stop-color="#FABC22" stop-opacity="0"/></radialGradient></defs>
<g class="risas"><text x="20" y="86" font-size="70" transform="rotate(-9 20 86)">JA</text><text x="352" y="78" font-size="84" transform="rotate(8 352 78)">JA</text><text x="150" y="58" font-size="44" transform="rotate(4 150 58)">JA JA</text><text x="8" y="196" font-size="48" transform="rotate(6 8 196)">JA</text><text x="404" y="182" font-size="50" transform="rotate(-7 404 182)">JA</text></g>
<circle class="luz" cx="240" cy="205" r="150" fill="url(#luz)"/>
<g transform="rotate(-4 240 220)"><path d="M112 128 Q176 108 240 130 Q304 108 368 128 V296 Q304 278 240 300 Q176 278 112 296 Z" fill="#B97A04" transform="translate(0 12)"/><path d="M112 128 Q176 108 240 130 V300 Q176 278 112 296 Z" fill="#FBEFDF"/><path d="M368 128 Q304 108 240 130 V300 Q304 278 368 296 Z" fill="#F1DDBF"/><path d="M240 130V300" stroke="#C9AE82" stroke-width="2"/>
<path d="M134 164q40-10 84 2M134 188q40-10 84 2M134 212q30-7 58-2" stroke="#CDBFA5" stroke-width="5" fill="none" stroke-linecap="round"/>
<text x="304" y="172" text-anchor="middle" font-size="17" fill="#0B0B0B">PRIMER PASO</text><path class="trazo" d="M268 222l24 24 48-54" stroke="#E39A0B" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></svg>"""

def inicio():
    pre = ""
    ld = []
    if DOMINIO:
        org = {"@context": "https://schema.org", "@type": "Organization", "name": "Última Risa", "url": absoluta(""), "logo": absoluta("img/logo.png"), "description": MARCA, "email": CORREO}
        if REDES:
            org["sameAs"] = [u for _, u in REDES]
        ld = [org,
              {"@context": "https://schema.org", "@type": "WebSite", "name": "Última Risa", "url": absoluta(""), "inLanguage": "es-ES"}]
    t = cabeza("Cuadernos y planners en PDF gratis para emprender", "Cuadernos en PDF para pasar de «tengo una idea» a hablar con tus primeros clientes. Gratis, sin registro y sin promesas.", pre, "", ld + [faq_datos(FAQ_COMUN)])
    tarjetas = "".join(tarjeta(p, pre) for p in PRODUCTOS) + tarjeta_proximo(pre)
    t += f"""<div class="wrap"><section class="hero portada" style="border:0">
<div><h1>Tu idea no necesita que nadie crea en ella. <span>Necesita un primer paso.</span></h1>
<p>Cinco cuadernos en PDF para emprendedores principiantes: para pasar de «tengo una idea de negocio» a validarla hablando con personas reales y decidir qué haces la semana que viene. Los cinco son gratis.</p>
<div class="botones"><a class="btn" href="productos/{PRODUCTOS[0]['slug']}.html">Empezar por la libreta</a><a class="btn linea" href="#productos">Ver los cuadernos</a></div><p class="small">PDF rellenable o imprimible · gratis · sin registro ni correo</p></div>
<div class="pila" data-pila aria-hidden="true"><i class="chispa"></i><i class="chispa"></i><i class="chispa"></i><img src="img/productos/libreta-portada.webp" alt="" fetchpriority="high" {medidas("img/productos/libreta-portada.webp")}><img src="img/productos/valida-portada.webp" alt="" {medidas("img/productos/valida-portada.webp")}><img src="img/productos/reto-portada.webp" alt="" {medidas("img/productos/reto-portada.webp")}></div>
</section>
<section id="productos"><h2>5 cuadernos, <span>todos gratis</span></h2><p class="lead">Herramientas pequeñas para un primer paso. Se descargan completos, sin registro. Empieza por la libreta o elige el que te haga falta ahora.</p>
<div class="productos">{tarjetas}</div><p class="small" style="margin-top:22px;font-size:.95rem">¿Solo necesitas una hoja? Mira las <a href="plantillas.html">plantillas gratis sueltas</a>.</p></section>
<section id="guias"><h2>¿En qué <span>punto estás?</span></h2><p class="lead">Elige tu punto del camino, desde la primera idea hasta el primer cliente, y verás las guías que te sirven ahora.</p>
{camino(pre)}</section>
<section id="historia" class="story"><div><h2>Leo apuntó su primer paso <span>esa misma noche.</span></h2>
<p class="lead">En clase, todos se rieron de su idea. Él no dijo nada: abrió una libreta y escribió el primer paso. Estos cuadernos son los que él habría querido tener.</p>
<span class="tag">Historia ficticia creada con IA. Leo no existe.</span></div>
<figure>{ESCENA}<figcaption class="quote">«No hace falta que nadie crea en tu idea. Solo que tú des el primer paso.»</figcaption></figure></section>
<section><h2>Cómo están <span>hechos</span></h2><div class="grid">
<div class="item">{icono('fuentes')}<h3>Con fuentes</h3><p>Se apoyan en estudios y guías reales, citados al final de cada PDF. Si un dato es dudoso, lo decimos.</p></div>
<div class="item">{icono('hacer')}<h3>Para hacer, no para leer</h3><p>Ejemplo resuelto, ejemplo a medias y tu hoja en blanco. Cada página sirve para algo.</p></div>
<div class="item">{icono('promesas')}<h3>Sin promesas</h3><p>No prometemos riqueza ni resultados. Solo un primer paso con orden.</p></div>
<div class="item">{icono('casos')}<h3>Casos inventados, marcados</h3><p>Todos los ejemplos son ficticios y lo pone. No hay testimonios falsos.</p></div></div><p class="small" style="margin-top:18px"><a href="sobre.html">Más sobre Última Risa y cómo trabajamos</a></p></section>
<section id="preguntas"><h2>Preguntas <span>frecuentes</span></h2>{faq(FAQ_COMUN)}</section></div>"""
    t += pie(pre)
    (RAIZ / "index.html").write_text(t, encoding="utf-8")

def producto(p):
    pre = "../"
    titulo, desc = SEO[p["id"]]
    ruta = f"productos/{p['slug']}.html"
    ld = migas_datos([("Inicio", ""), (p["nombre"], ruta)])
    if DOMINIO:
        ld.append({"@context": "https://schema.org", "@type": "Product", "name": p["nombre"], "description": desc,
                   "image": absoluta(f"img/productos/{p['id']}-portada.jpg"), "brand": {"@type": "Brand", "name": "Última Risa"},
                   "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR",
                              "availability": "https://schema.org/InStock", "url": absoluta(ruta)}})
    t = cabeza(titulo, desc, pre, ruta, ld, imagen=f"img/og/{p['id']}.jpg")
    relacionadas = "".join(f'<li><a href="{pre}guias/{g["slug"]}.html">{E(g["titulo"])}</a></li>' for g in GUIAS if g["producto"] == p["id"])
    dentro = "".join(f'<div class="item"><span class="n">{i:02d}</span><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i, (a, b) in enumerate(p["dentro"], 1))
    pasos = "".join(f'<div class="step"><div class="n">{i}</div><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i, (a, b) in enumerate(p["pasos"], 1))
    si = "".join(f"<li>{E(x)}</li>" for x in p["si"]); no = "".join(f"<li>{E(x)}</li>" for x in p["no"])
    mu = "".join(f'<figure><img src="{pre}img/productos/{p["id"]}-muestra-{i}.webp" alt="Página de muestra: {E(c)}" loading="lazy" {medidas(f"img/productos/{p['id']}-muestra-{i}.webp")}><figcaption>{E(c)}</figcaption></figure>' for i, c in enumerate(p["muestras"], 1))
    otros = "".join(tarjeta(o, pre) for o in PRODUCTOS if o["id"] != p["id"])
    boton = boton_descarga(p, pre) + f'<p class="small">PDF · {p["paginas"]} páginas · {peso(p)} · sin registro ni correo</p>'
    compra = f"""<div class="price">Gratis</div><p class="small">Sin registro y sin dejar tu correo</p>
<ul><li>PDF completo de {p['paginas']} páginas</li><li>{E(p['formato'].split(' · ')[0])}</li><li>Rellenable en pantalla o imprimible</li><li>Descarga directa ({peso(p)})</li></ul>
{boton_descarga(p, pre)}<p class="small">Para uso personal. Si le sirve a alguien, pásale el enlace de esta página.</p>"""
    t += f"""<div class="wrap"><p class="migas"><a href="{casa(pre)}">Inicio</a> / {E(p['nombre'])}</p>
<section class="hero" style="border:0"><div><h1>{E(p['titular'])}</h1><p>{E(p['lead'])}</p>
{boton}</div>
<div class="book"><img src="{pre}img/productos/{p['id']}-portada.webp" alt="Portada de {E(p['nombre'])}" fetchpriority="high" {medidas(f"img/productos/{p['id']}-portada.webp")}></div></section>
<section><h2>Qué hay <span>dentro</span></h2><div class="grid tres">{dentro}</div><div class="honesto">{p['honesto']}</div></section>
<section><h2>Míralo <span>por dentro</span></h2><p class="lead">Tres de sus {p['paginas']} páginas. Pulsa para ampliar.</p><div class="muestras">{mu}</div></section>
<section><h2>Cómo <span>se usa</span></h2><div class="steps">{pasos}</div><p class="small" style="margin-top:18px">Tiempo: {E(p['tiempo'])}</p></section>
<section><h2>¿Es <span>para ti</span>?</h2><div class="two"><div><h3>Sí, si…</h3><ul>{si}</ul></div><div><h3>No, si…</h3><ul>{no}</ul></div></div></section>
<section id="descargar"><h2 class="centro" style="text-align:center">{p['nombre_html']}</h2>
<div class="buy">{compra}</div></section>
<section><h2>Guías <span>relacionadas</span></h2><ul class="enlaces">{relacionadas}</ul></section>
<section><h2>Preguntas <span>frecuentes</span></h2>{faq(FAQ_COMUN)}</section>
<section><h2>Los otros <span>cuadernos</span></h2><div class="productos">{otros}</div></section></div>"""
    t += pie(pre)
    (RAIZ / "productos" / f"{p['slug']}.html").write_text(t, encoding="utf-8")

HUECO = lambda s: f'<span class="hueco">[{E(s)}]</span>'
ENLACE_CORREO = f'<a href="mailto:{CORREO}">{CORREO}</a>'
BORRADOR = '<div class="borrador"><b>Borrador.</b> Falta completar los datos entre corchetes y que lo revise un asesor antes de publicar la web.</div>'

LEGALES = {
 "aviso-legal": ("Aviso legal", f"""{BORRADOR}
<h2>Titular de la web</h2><p>En cumplimiento del artículo 10 de la Ley 34/2002 (LSSI): titular {HUECO('nombre o razón social')}, NIF {HUECO('NIF')}, domicilio {HUECO('domicilio')}, correo {ENLACE_CORREO}. {HUECO('Datos registrales, si es una sociedad')}.</p>
<h2>Qué ofrece esta web</h2><p>Guías y cuadernos en PDF gratuitos, de carácter formativo. Las historias y personajes de la marca son ficticios y están creados con inteligencia artificial.</p>
<h2>Responsabilidad</h2><p>Los contenidos son orientación general y no sustituyen el asesoramiento profesional (fiscal, legal, sanitario o de otro tipo). No garantizamos resultados económicos.</p>
<h2>Propiedad intelectual</h2><p>Los textos, diseños y PDF son de {HUECO('titular')}. Las fuentes tipográficas Anton e Inter se usan con licencia SIL Open Font License.</p>"""),
 "privacidad": ("Política de privacidad", f"""{BORRADOR}
<h2>Responsable</h2><p>{HUECO('nombre o razón social')}, NIF {HUECO('NIF')}, {ENLACE_CORREO}.</p>
<h2>Qué datos tratamos y para qué</h2><ul><li><b>Soporte:</b> los datos que nos envíes al escribirnos, para responderte.</li><li><b>Descargas:</b> no pedimos registro ni ningún dato para descargar los cuadernos.</li></ul>
<h2>Base legal y plazos</h2><p>Tratamos tu mensaje porque nos lo envías para que te respondamos. Lo guardamos el tiempo necesario para resolver tu consulta.</p>
<h2>Con quién se comparten</h2><p>No vendemos ni cedemos tus datos. El correo nos llega a través de Gmail (Google) y la web está alojada en Vercel, que puede registrar datos técnicos de las visitas, como la dirección IP, para servir la página y protegerla. {HUECO('Indicar si hay transferencias fuera del Espacio Económico Europeo')}.</p>
<h2>Tus derechos</h2><p>Puedes pedir acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a {ENLACE_CORREO}. También puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es).</p>"""),
 "cookies": ("Política de cookies", f"""{BORRADOR}
<p>Esta web <b>no usa cookies</b> ni herramientas de analítica o publicidad. Las fuentes tipográficas se sirven desde nuestro propio servidor, sin servicios de terceros.</p>
<p>Si en el futuro añadimos analítica, actualizaremos esta página y te pediremos permiso con un botón de «Rechazar» tan visible como el de «Aceptar», como indica la guía de la AEPD.</p>"""),
 "condiciones": ("Condiciones de uso", f"""{BORRADOR}
<h2>Quién ofrece los cuadernos</h2><p>{HUECO('nombre o razón social')}, NIF {HUECO('NIF')}, {HUECO('domicilio')}, {ENLACE_CORREO}.</p>
<h2>Gratis de verdad</h2><p>Los cuadernos en PDF y las guías son gratuitos. No hay compra, suscripción ni registro.</p>
<h2>Qué puedes hacer</h2><p>Descargar los cuadernos, rellenarlos, imprimirlos las veces que necesites para uso personal y pasar el enlace de descarga a quien quieras. No se permite venderlos, modificarlos ni publicarlos como propios.</p>
<h2>Problemas con un archivo</h2><p>Si un archivo no se descarga o está dañado, escríbenos a {ENLACE_CORREO}.</p>
<h2>Material formativo</h2><p>Los contenidos son orientación general y no sustituyen a un asesor. No garantizamos resultados.</p>
<h2>Ley aplicable</h2><p>Legislación española. Como consumidor puedes acudir a los tribunales de tu domicilio.</p>"""),
}

def sobre():
    pre = ""
    ld = migas_datos([("Inicio", ""), ("Sobre Última Risa", "sobre.html")])
    if DOMINIO:
        ld.append({"@context": "https://schema.org", "@type": "AboutPage", "name": "Sobre Última Risa", "url": absoluta("sobre.html"), "inLanguage": "es-ES",
                   "about": {"@type": "Organization", "name": "Última Risa", "url": absoluta(""), "description": MARCA}})
    t = cabeza("Sobre Última Risa: qué es y cómo trabajamos", "Qué es Última Risa, cómo se hacen los cuadernos y las guías, qué es ficción y qué no prometemos.", pre, "sobre.html", ld)
    seguir = f'<h2>Dónde encontrarnos</h2><p class="redes con-nombre">{redes(True)}</p>' if REDES else ""
    t += f"""<div class="wrap"><article class="guia"><p class="migas"><a href="{casa(pre)}">Inicio</a> / Sobre la marca</p>
<h1>Un primer paso, aunque se rían</h1>
<p class="intro">{E(MARCA)}</p>
<h2>De dónde sale el nombre</h2>
<p>De una historia inventada. Leo cuenta su idea en clase y todos se ríen. Él no discute: abre una libreta y escribe el primer paso. La última risa no es reírse de nadie; es haber empezado.</p>
<p>Leo no existe. Los personajes y las historias de la marca son ficticios y están creados con inteligencia artificial.</p>
<h2>Para quién es</h2>
<p>Para quien tiene una idea y todavía no ha hablado con ningún cliente. Si ya tienes un negocio en marcha, seguramente se te quede corto.</p>
<h2>Cómo son los cuadernos y las guías</h2>
<ul><li><b>Con fuentes.</b> Al final de cada cuaderno y de cada guía están los estudios y las páginas oficiales en los que se apoyan.</li>
<li><b>Para hacer.</b> Cada cuaderno lleva ejemplos resueltos y hojas en blanco para rellenar.</li>
<li><b>Ejemplos inventados, y lo pone.</b> No publicamos testimonios ni cifras de clientes que no existen.</li>
<li><b>Con fecha.</b> Cada guía indica cuándo se actualizó, porque las normas y las cuotas cambian.</li></ul>
<h2>Lo que no prometemos</h2>
<p>Ni dinero ni resultados. Un cuaderno ordena el primer paso; darlo depende de ti. Tampoco sustituye a un asesor: para temas fiscales, legales o de salud, consulta con un profesional.</p>
<h2>Por qué es gratis</h2>
<p>Porque dar el primer paso no debería depender de poder pagarlo. Los cuadernos y las guías se leen y se descargan sin registro y sin dejar tu correo.</p>{seguir}
<h2>Contacto</h2><p>Si ves un error en una guía o tienes un problema con un archivo, escríbenos a <a href="mailto:{CORREO}">{CORREO}</a>.</p>
<aside class="caja"><h2>Empieza por <span>la libreta</span></h2><p>{PRODUCTOS[0]['paginas']} páginas en PDF, gratis y sin registro.</p><a class="btn" href="productos/{PRODUCTOS[0]['slug']}.html">Descargar gratis</a></aside></article></div>"""
    t += pie(pre)
    (RAIZ / "sobre.html").write_text(t, encoding="utf-8")

def plantillas():
    pre, ruta = "", "plantillas.html"
    total = sum(len(h) for _, h in PLANTILLAS)
    ld = migas_datos([("Inicio", ""), ("Plantillas gratis", ruta)]) + [faq_datos(FAQ_PLANTILLAS)]
    t = cabeza(f"Plantillas para emprendedores gratis: {total} hojas en PDF", f"{total} plantillas gratis en PDF rellenable para emprendedores: ficha de entrevista, propuesta de servicios, tarifa por hora, calendario y más. Sin registro.", pre, ruta, ld, imagen="img/og/plantillas.jpg")
    cuerpo = ""
    for grupo, hojas in PLANTILLAS:
        tarjetas = ""
        for pid, pag, nombre, para in hojas:
            p = next(x for x in PRODUCTOS if x["id"] == pid)
            img = f"img/plantillas/{pid}-{pag}.webp"
            tarjetas += f"""<li class="hoja"><a class="mini" href="{DESCARGAS[pid]}#page={pag}" tabindex="-1" aria-hidden="true"><img src="{img}" alt="" loading="lazy" {medidas(img)}></a>
<div><h3>{E(nombre)}</h3><p>{E(para)}</p><a class="abrir" href="{DESCARGAS[pid]}#page={pag}">Abrir la plantilla<span class="oculto"> {E(nombre)}</span></a><p class="small">Página {pag} de <a href="productos/{p['slug']}.html">{E(p['nombre'])}</a></p></div></li>"""
        cuerpo += f'<section><h2>{E(grupo)}</h2><ul class="hojas">{tarjetas}</ul></section>'
    t += f"""<div class="wrap"><section style="border:0"><p class="migas"><a href="{casa(pre)}">Inicio</a> / Plantillas gratis</p>
<h1 class="titulo">Plantillas para emprendedores, <span>gratis y en PDF</span></h1><p class="lead">{total} hojas para rellenar en pantalla o imprimir, sacadas de nuestros cuadernos. Abre la que necesites: sin registro y sin dejar tu correo.</p>
<p class="small">Cada enlace abre el cuaderno por esa página. Si tu móvil lo abre por el principio, ve al número que indicamos.</p></section>
{cuerpo}
<section><h2>Cómo <span>usarlas</span></h2><div class="steps"><div class="step"><div class="n">1</div><h3>Elige una</h3><p>La del punto en el que estás. No hace falta rellenarlas todas.</p></div><div class="step"><div class="n">2</div><h3>Guarda tu copia</h3><p>Descarga el PDF antes de escribir, para no perder lo que rellenes.</p></div><div class="step"><div class="n">3</div><h3>Úsala con alguien</h3><p>Una ficha rellena de memoria vale poco. Llévala a una conversación real.</p></div></div>
<p class="small" style="margin-top:18px">¿Buscas una plantilla de plan de negocio? La tienes explicada en <a href="guias/plan-de-negocio-en-una-pagina-plantilla.html">plan de negocio de una página</a>. Para la tarifa, prueba la <a href="guias/calculadora-tarifa-por-hora-autonomo.html">calculadora</a>.</p></section>
<section><h2>Preguntas <span>frecuentes</span></h2>{faq(FAQ_PLANTILLAS)}</section></div>"""
    t += pie(pre)
    (RAIZ / ruta).write_text(t, encoding="utf-8")

def legales():
    pre = "../"
    for slug, (tit, cuerpo) in LEGALES.items():
        t = cabeza(tit, f"{tit} de Última Risa.", pre, f"legal/{slug}.html", indexar='class="hueco"' not in cuerpo and 'class="borrador"' not in cuerpo)
        t += f'<div class="wrap"><div class="legal"><p class="migas"><a href="{casa(pre)}">Inicio</a> / {E(tit)}</p><h1>{E(tit)}</h1>{cuerpo}</div></div>'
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
        t += f"""<div class="wrap"><article class="guia"><p class="migas"><a href="{casa(pre)}">Inicio</a> / <a href="./">Guías</a> / {E(g['corto'])}</p>
<h1>{E(g['h1'])}</h1><p class="small">Última Risa · Actualizado el <time datetime="{fecha}">{fecha_txt(fecha)}</time></p>
<p class="intro">{E(g['intro'])}</p>{g['cuerpo']}
<aside class="caja"><h2>Para hacerlo <span>sobre el papel</span></h2><p><b>{E(p['nombre'])}</b>. {E(p['corto'])} PDF de {p['paginas']} páginas, gratis y sin registro.</p><a class="btn" href="{pre}productos/{p['slug']}.html">Descargar gratis</a></aside>
<h2>Preguntas frecuentes</h2>{faq(g['faq'])}
<h2>Fuentes</h2><ul>{fuentes}</ul>
<h2>Sigue por aquí</h2><ul>{sigue}</ul></article></div>"""
        t += pie(pre)
        (RAIZ / "guias" / f"{g['slug']}.html").write_text(t, encoding="utf-8")
    t = cabeza("Guías para empezar un negocio desde cero", "Guías sencillas para emprendedores principiantes: validar una idea, poner precio, hacer una oferta, vencer el miedo y conseguir el primer cliente.", pre, "guias/",
               migas_datos([("Inicio", ""), ("Guías", "guias/")]))
    t += f"""<div class="wrap"><section style="border:0"><p class="migas"><a href="{casa(pre)}">Inicio</a> / Guías</p>
<h1 class="titulo">Guías para empezar un <span>negocio desde cero</span></h1><p class="lead">Respuestas cortas, con fuentes y sin promesas. Elige según el punto en el que estés.</p>
{camino(pre)}</section></div>"""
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
        llms = ["# Última Risa", "", "> Última Risa es una marca de cuadernos en PDF y guías, todo gratis, para quien empieza su primer negocio en España. Los cinco cuadernos son gratuitos y se descargan sin registro. Temas: validar una idea, poner precio, hacer una oferta y conseguir el primer cliente. Los ejemplos son inventados y están marcados; no se prometen resultados.", "", "## Guías"]
        llms += [f"- [{g['titulo']}]({absoluta('guias/' + g['slug'] + '.html')}): {g['desc']}" for g in GUIAS]
        llms += ["", "## Plantillas", f"- [Plantillas para emprendedores gratis en PDF]({absoluta('plantillas.html')}): " + ", ".join(h[2].lower() for _, x in PLANTILLAS for h in x)]
        llms += ["", "## Cuadernos en PDF"]
        llms += [f"- [{p['nombre']}]({absoluta('productos/' + p['slug'] + '.html')}): {p['corto']} (gratis)" for p in PRODUCTOS]
        (RAIZ / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8")
    else:
        mapa.unlink(missing_ok=True)
        (RAIZ / "llms.txt").unlink(missing_ok=True)
    (RAIZ / "robots.txt").write_text(robots, encoding="utf-8")
    manifest = {"name": "Última Risa", "short_name": "Última Risa", "lang": "es-ES", "start_url": "/", "display": "browser",
                "background_color": "#000000", "theme_color": "#000000",
                "icons": [{"src": "/img/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/img/icon-512.png", "sizes": "512x512", "type": "image/png"}]}
    (RAIZ / "site.webmanifest").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

JS_CALC = """(function(){
  // Calculadora de tarifa por hora: todo ocurre en el navegador, no se envía nada.
  const f=document.getElementById('calc'), res=document.getElementById('resultado');
  if(!f||!res) return;
  const num=id=>{const v=parseFloat(String(f.elements[id].value).replace(',','.'));return isFinite(v)&&v>0?v:0;};
  const eur=n=>n.toLocaleString('es-ES',{style:'currency',currency:'EUR',useGrouping:'always'});
  const horas=(h,p,l)=>h*(Math.min(p,100)/100)*Math.max(0,52-l)/12;
  function pinta(lineas){res.textContent='';lineas.forEach(([cl,tx])=>{const p=document.createElement('p');if(cl)p.className=cl;p.textContent=tx;res.appendChild(p);});}
  function calcula(){
    const ganar=num('ganar'),cuota=num('cuota'),gastos=num('gastos'),h=num('horas'),pct=num('pct'),libres=num('libres');
    const base=ganar+cuota+gastos, hm=horas(h,pct,libres);
    if(base<=0){pinta([['','Rellena lo que quieres ganar, tu cuota y tus gastos, y aquí verás tu tarifa mínima por hora.']]);return;}
    if(hm<=0){pinta([['','Revisa las horas: con esos datos no sale ninguna hora facturable.']]);return;}
    const t=base/hm;
    pinta([
      ['grande',eur(t)+' por hora'],
      ['','Es tu tarifa mínima sin IVA y antes de IRPF. Tienes que ingresar '+eur(base)+' al mes y facturas unas '+String(Math.round(hm*10)/10).replace('.',',')+' horas.'],
      ['','Si vendes a un particular y se aplica el IVA general del 21 %, el precio final por hora sería '+eur(t*1.21)+'.'],
      ['','Con el mismo gasto, si facturaras el 40 % de tu tiempo sería '+eur(base/horas(h,40,libres))+'; el 60 %, '+eur(base/horas(h,60,libres))+'; el 80 %, '+eur(base/horas(h,80,libres))+'.']
    ]);
  }
  f.addEventListener('input',calcula);
  f.addEventListener('submit',e=>e.preventDefault());
  calcula();
})();
"""
JS_WEB = """(function(){
  // visor de páginas de muestra
  const v=document.getElementById('visor'); const vi=v&&v.querySelector('img');
  document.querySelectorAll('.muestras img').forEach(im=>im.addEventListener('click',()=>{vi.src=im.src;vi.alt=im.alt;v.classList.add('abierto');}));
  v&&v.addEventListener('click',()=>v.classList.remove('abierto'));
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&v)v.classList.remove('abierto');});
  // «¿En qué punto estás?»: los pasos pasan a ser pestañas
  document.querySelectorAll('[data-camino]').forEach(c=>{
    const tabs=[...c.querySelectorAll('.paso')], pan=[...c.querySelectorAll('.panel')];
    c.classList.add('activo'); c.querySelector('.pasos').setAttribute('role','tablist');
    const elige=(i,foco)=>{tabs.forEach((t,k)=>{const s=k===i;t.setAttribute('aria-selected',s);t.tabIndex=s?0:-1;pan[k].classList.toggle('visto',s);});if(foco)tabs[i].focus();};
    tabs.forEach((t,i)=>{
      t.setAttribute('role','tab'); t.setAttribute('aria-controls',pan[i].id);
      pan[i].setAttribute('role','tabpanel'); pan[i].setAttribute('aria-labelledby',t.id);
      t.addEventListener('click',e=>{e.preventDefault();elige(i);});
      t.addEventListener('keydown',e=>{const n=tabs.length,k={ArrowRight:(i+1)%n,ArrowLeft:(i+n-1)%n,Home:0,End:n-1}[e.key];
        if(k!==undefined){e.preventDefault();elige(k,true);} else if(e.key===' '){e.preventDefault();elige(i);}});
    });
    const h=pan.findIndex(p=>'#'+p.id===location.hash); elige(h<0?0:h);
  });
  // movimiento, solo si la persona no ha pedido reducirlo
  const quieto=matchMedia('(prefers-reduced-motion: reduce)').matches, pila=document.querySelector('[data-pila]');
  if(pila&&!quieto&&matchMedia('(hover:hover)').matches){const z=pila.closest('.hero');
    z.addEventListener('pointermove',e=>{const b=z.getBoundingClientRect();pila.style.setProperty('--x',((e.clientX-b.left)/b.width-.5).toFixed(3));pila.style.setProperty('--y',((e.clientY-b.top)/b.height-.5).toFixed(3));});
    z.addEventListener('pointerleave',()=>{pila.style.setProperty('--x',0);pila.style.setProperty('--y',0);});}
  const esc=document.querySelector('.escena');
  if(esc&&!quieto&&'IntersectionObserver' in window){esc.classList.add('espera');
    new IntersectionObserver((v,o)=>{if(v[0].isIntersecting){esc.classList.remove('espera');o.disconnect();}},{threshold:.45}).observe(esc);}
})();
"""

def main():
    PAGINAS.clear()
    for sub in ("productos", "legal", "js", "guias"):
        (RAIZ / sub).mkdir(parents=True, exist_ok=True)
    (RAIZ / "js" / "web.js").write_text(JS_WEB, encoding="utf-8")
    (RAIZ / "js" / "calculadora.js").write_text(JS_CALC, encoding="utf-8")
    inicio()
    for p in PRODUCTOS:
        producto(p)
    guias()
    sobre()
    plantillas()
    legales()
    extras()
    print("Web generada en", RAIZ, "·", len(PAGINAS), "páginas indexables")
    if not DOMINIO:
        print("AVISO: falta DOMINIO: sin canónicas, sitemap ni imagen al compartir.")

if __name__ == "__main__":
    main()
