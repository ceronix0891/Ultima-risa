"""Guías de Última Risa: una página por cada grupo de búsquedas reales.

Cada guía responde a la pregunta, cita sus fuentes y enlaza al cuaderno que
toca. Datos tomados de las notas de investigación del proyecto (8-12-2026).
Nada de cifras ni testimonios inventados; los ejemplos van marcados.
"""

FECHA = "2026-12-21"
FECHA_TXT = "21 de diciembre de 2026"

GRUPOS = [
    ("Tengo una idea", ["tengo-una-idea-de-negocio-por-donde-empezar",
                        "como-saber-si-mi-idea-de-negocio-es-buena",
                        "plan-de-negocio-en-una-pagina-plantilla",
                        "ideas-de-negocio-de-servicios-para-empezar",
                        "como-empezar-un-negocio-desde-cero-sin-dinero"]),
    ("Quiero validarla", ["como-validar-una-idea-de-negocio",
                          "preguntas-para-validar-una-idea-de-negocio",
                          "validar-una-idea-de-negocio-con-ia"]),
    ("Me cuesta arrancar", ["miedo-a-emprender",
                            "como-dejar-de-procrastinar-con-tu-proyecto"]),
    ("Quiero vender", ["como-poner-precio-a-un-servicio",
                       "calculadora-tarifa-por-hora-autonomo",
                       "que-es-una-propuesta-de-valor-y-como-escribirla",
                       "como-hacer-una-oferta-de-servicios",
                       "mensajes-para-ofrecer-tus-servicios",
                       "cuando-darse-de-alta-como-autonomo",
                       "como-conseguir-tu-primer-cliente"]),
    ("Usar IA", ["prompts-de-ia-para-emprendedores"]),
]

# fuentes reutilizadas
MOM = ("Reseña de «The Mom Test», de Rob Fitzpatrick (mtlynch.io)", "https://mtlynch.io/book-reports/the-mom-test/")
YC = ("Y Combinator: resumen de «How to Talk to Users»", "https://www.ycombinator.com/blog/startup-school-week-1-recap-kevin-hale-and-eric-migicovsky")
NNG = ("Nielsen Norman Group: entrevistas a usuarios", "https://www.nngroup.com/articles/user-interviews/")
LEAN = ("Lean Canvas, de Ash Maurya", "https://leanspark.ai/leancanvas")
SI = ("Gollwitzer y Sheeran (2006): planes «si… entonces…»", "https://doi.org/10.1016/S0065-2601(06)38002-1")
STEEL = ("Steel (2007): metaanálisis sobre procrastinación", "https://doi.org/10.1037/0033-2909.133.1.65")
SIROIS = ("Sirois y Pychyl (2013): procrastinación y estado de ánimo", "https://eprints.whiterose.ac.uk/91793")
WOHL = ("BPS Research Digest: perdonarse y procrastinar", "https://bps.org.uk/research-digest/cure-procrastination-forgive-yourself")
BOE_CUOTA = ("BOE: Orden de cotización 2026", "https://www.boe.es/buscar/act.php?id=BOE-A-2026-7296")
SIMULADOR = ("Seguridad Social: simulador de cuota de autónomos", "https://portal.seg-social.gob.es/wps/portal/importass/importass/tramites/simuladorRETAPublico/inicio/")
LSSI = ("BOE: Ley 34/2002 (LSSI), artículos 20 a 22", "https://www.boe.es/buscar/act.php?id=BOE-A-2002-13758")

GUIAS = [
{
"slug": "tengo-una-idea-de-negocio-por-donde-empezar",
"corto": "Tengo una idea y no sé por dónde empezar",
"titulo": "Tengo una idea de negocio: ¿por dónde empiezo?",
"desc": "Tienes una idea de negocio pero no sabes cómo empezar. Cinco pasos pequeños para esta semana, sin capital y sin plan de negocio de 40 páginas.",
"h1": "Tengo una idea de negocio pero no sé cómo empezar",
"intro": "No empieces por el logo, la web ni el plan de negocio. Empieza por comprobar que alguien tiene el problema que quieres resolver. Se puede hacer en una semana y sin gastar dinero.",
"producto": "libreta",
"cuerpo": """
<h2>1. Escribe la idea en una sola frase</h2>
<p>Usa este molde: <b>«Ayudo a [quién] que [problema] a [qué consigue]. Hoy lo resuelve así: [alternativa]»</b>. La última parte importa: casi siempre hay una alternativa, aunque sea una hoja de cálculo, un cuñado o no hacer nada.</p>
<p class="ejemplo"><b>Ejemplo inventado:</b> «Ayudo a gente que trabaja a turnos y no llega a cocinar a tener la cena resuelta. Hoy lo resuelve con comida precocinada».</p>
<h2>2. Pon nombre a tres personas</h2>
<p>No «mujeres de 25 a 45 años». Tres personas reales a las que puedas escribir esta semana y que vivan ese problema. Si no se te ocurre ninguna, ese es tu primer hallazgo: busca dónde se juntan antes de construir nada.</p>
<h2>3. Separa lo que sabes de lo que supones</h2>
<p>Haz una lista de todo lo que tendría que ser verdad para que tu idea funcione: que les pasa a menudo, que les molesta lo suficiente, que ya gastan tiempo o dinero en ello. Marca la que, si fuera falsa, lo tumbaría todo. Esa es la que compruebas primero.</p>
<h2>4. Habla con ellas antes de enseñar nada</h2>
<p>Diez minutos por persona, preguntando por lo que les pasó y no por lo que harían. Tienes el guion en <a href="preguntas-para-validar-una-idea-de-negocio.html">preguntas para validar una idea de negocio</a>.</p>
<h2>5. Decide un solo paso, con día y hora</h2>
<p>«Voy a avanzar con mi idea» no es un paso. «El martes a las 20:00, en la mesa de la cocina, escribo a las tres personas» sí lo es. Los planes con momento y lugar («si pasa esto, haré aquello») se cumplen más que las buenas intenciones.</p>
<h2>Lo que puede esperar</h2>
<ul><li>El nombre, el logo y el dominio.</li><li>La app o la web.</li><li>El plan financiero a cinco años.</li></ul>
<p>Los trámites (alta de autónomo, IVA) sí hay que mirarlos antes de cobrar a alguien. Para eso, habla con un gestor.</p>""",
"faq": [("¿Necesito un plan de negocio para empezar?", "Para dar el primer paso, no. Una frase clara, una lista de lo que supones y unas conversaciones dan más información al principio. Un plan completo puede hacer falta más adelante, por ejemplo para pedir financiación."),
        ("¿Y si me copian la idea por contarla?", "Al principio no hace falta contar la solución. Pregunta por el problema: es lo que más te interesa saber.")],
"fuentes": [LEAN, MOM, SI],
},
{
"slug": "como-validar-una-idea-de-negocio",
"corto": "Cómo validar una idea de negocio",
"titulo": "Cómo validar una idea de negocio paso a paso",
"desc": "Cómo validar una idea de negocio sin gastar dinero: a quién preguntar, qué señales cuentan y cuándo seguir, ajustar o parar.",
"h1": "Cómo validar una idea de negocio antes de gastar dinero",
"intro": "Validar no es preguntar «¿te gusta mi idea?». Es buscar pruebas de que alguien tiene el problema, de que ya intenta resolverlo y de que está dispuesto a poner algo de su parte.",
"producto": "valida",
"cuerpo": """
<h2>Los pasos</h2>
<ol>
<li><b>Escribe qué quieres comprobar.</b> Una sola cosa, la que más riesgo tiene.</li>
<li><b>Elige a quién preguntar.</b> Personas que vivan el problema, no quien más te quiera.</li>
<li><b>Pide 10 minutos.</b> Di la verdad: estás aprendiendo y no vas a vender nada.</li>
<li><b>Pregunta por el pasado.</b> «Cuéntame la última vez que te pasó».</li>
<li><b>Apunta sus palabras,</b> no tu interpretación.</li>
<li><b>Busca hechos:</b> qué probó, cuánto tiempo o dinero le costó.</li>
<li><b>Decide:</b> seguir, ajustar o parar.</li>
</ol>
<h2>Qué señales cuentan y cuáles no</h2>
<div class="tabla"><table><tr><th>Cuenta poco</th><th>Cuenta mucho</th></tr>
<tr><td>«¡Qué buena idea!»</td><td>«La semana pasada perdí una tarde con esto»</td></tr>
<tr><td>«Yo lo usaría»</td><td>«Ya pago por algo parecido»</td></tr>
<tr><td>«Avísame cuando salga»</td><td>Te presenta a otra persona con el mismo problema</td></tr>
<tr><td>Un «me gusta» en redes</td><td>Reserva, paga una señal o deja tiempo para probarlo</td></tr></table></div>
<h2>Cuántas conversaciones hacen falta</h2>
<p>No hay un número mágico. Tres bien hechas sirven para empezar: ver si el problema existe para alguien y aprender cómo lo cuenta. No dicen cuánta gente lo tiene ni si pagará. Como regla orientativa para principiantes (no es un método científico):</p>
<ul><li>Si ninguna de las tres te cuenta un caso reciente, cambia de problema o de persona.</li>
<li>Si una sí, concreta más el perfil y habla con otras tres.</li>
<li>Si dos o tres sí, y alguien ya intentó resolverlo, sigue con más conversaciones o una prueba pequeña de compromiso.</li></ul>""",
"faq": [("¿Cómo validar una idea de negocio digital u online?", "Igual: primero el problema. Después puedes hacer una prueba pequeña, como ofrecer el servicio a mano a una persona antes de programar nada."),
        ("¿Puedo validar una idea con IA?", "La IA puede ayudarte a preparar preguntas o a ordenar notas, pero no puede contestar por tus clientes. Una respuesta generada no es una prueba de demanda.")],
"fuentes": [MOM, YC, NNG],
},
{
"slug": "preguntas-para-validar-una-idea-de-negocio",
"corto": "Preguntas para validar tu idea",
"titulo": "Preguntas para validar una idea de negocio",
"desc": "Las preguntas para validar una idea de negocio sin que te digan que sí por quedar bien: ejemplos, repreguntas y un guion de 10 minutos.",
"h1": "Preguntas para validar una idea de negocio (y las que conviene evitar)",
"intro": "Las buenas preguntas hablan de la vida de la otra persona, de cosas que ya pasaron y de hechos concretos. Las malas piden una opinión sobre tu idea o una promesa de futuro.",
"producto": "valida",
"cuerpo": """
<h2>Cambia estas preguntas</h2>
<div class="tabla"><table><tr><th>En lugar de…</th><th>Pregunta…</th></tr>
<tr><td>¿Te parece buena idea?</td><td>¿Cómo lo resolviste la última vez?</td></tr>
<tr><td>¿Lo usarías?</td><td>¿Qué has probado ya?</td></tr>
<tr><td>¿Cuánto pagarías?</td><td>¿Cuánto te costó la última vez, en dinero o en horas?</td></tr>
<tr><td>¿Te pasa a menudo?</td><td>¿Cuándo fue la última vez? Cuéntamela.</td></tr>
<tr><td>¿No te parece un rollo?</td><td>¿Qué fue lo más difícil?</td></tr></table></div>
<h2>Guion de 10 minutos</h2>
<ol>
<li>Gracias, para qué es y si puedes tomar notas.</li>
<li>«Cuéntame cómo es para ti [la situación]».</li>
<li>«¿Qué es lo más difícil?».</li>
<li>«Cuéntame la última vez que te pasó».</li>
<li>«¿Qué hiciste para resolverlo? ¿Qué no te gustó de eso?».</li>
<li>«¿Con quién más debería hablar?».</li>
</ol>
<h2>Repreguntas que abren la conversación</h2>
<p>«¿Y qué hiciste entonces?», «¿Me pones un ejemplo?», «¿Por qué fue difícil?». Y un truco sencillo: después de una respuesta, cuenta hasta tres antes de hablar.</p>
<h2>Si te hacen un cumplido</h2>
<p>Da las gracias y vuelve a su vida: «Gracias. Y tú, ¿cómo lo resolviste la última vez?».</p>
<h2>Mensaje para pedir esos 10 minutos</h2>
<p class="ejemplo">«Hola, [nombre]. Estoy intentando entender mejor [problema] antes de montar nada. No te voy a vender nada. ¿Te vienen bien 10 minutos esta semana? Si no, sin problema».</p>""",
"faq": [("¿Cuántas preguntas hago?", "Pocas. Con cuatro o cinco abiertas y sus repreguntas llenas diez minutos."),
        ("¿Sirve una encuesta online?", "Sirve para contar, no para descubrir. Antes de saber qué preguntar en una encuesta, conviene hablar con algunas personas.")],
"fuentes": [MOM, YC, NNG],
},
{
"slug": "como-saber-si-mi-idea-de-negocio-es-buena",
"corto": "¿Mi idea de negocio es buena?",
"titulo": "Cómo saber si mi idea de negocio es buena o viable",
"desc": "Cómo saber si tu idea de negocio es buena, viable o rentable: tres comprobaciones sencillas antes de invertir tiempo o dinero.",
"h1": "Cómo saber si tu idea de negocio es buena, viable y rentable",
"intro": "Nadie puede saberlo solo pensando. Sí puedes comprobar tres cosas, en este orden: que el problema existe, que puedes entregar una solución y que las cuentas salen.",
"producto": "libreta",
"cuerpo": """
<h2>1. ¿Es buena? El problema existe</h2>
<p>Alguien te cuenta un caso reciente, sin que se lo pongas en la boca, y ya ha hecho algo para resolverlo. Cómo preguntarlo: <a href="preguntas-para-validar-una-idea-de-negocio.html">preguntas para validar tu idea</a>.</p>
<h2>2. ¿Es viable? Puedes hacerlo tú, ahora</h2>
<ul><li>¿Puedes dar una primera versión a mano a una persona este mes?</li>
<li>¿Necesitas licencia, título o permisos para esa actividad?</li>
<li>¿Cuántas horas a la semana tienes de verdad?</li></ul>
<h2>3. ¿Es rentable? Las cuentas salen</h2>
<p>Haz la cuenta con un solo cliente antes de imaginar mil: lo que cobras, menos lo que te cuesta servirle, menos las horas que te lleva. Luego divide tus gastos fijos del mes entre lo que te queda por cliente: ese es el número de clientes que necesitas solo para no perder.</p>
<p class="ejemplo"><b>Ejemplo inventado:</b> cobras 60 € por un servicio que te cuesta 10 € en materiales. Te quedan 50 €. Con 300 € de gastos fijos al mes, necesitas 6 clientes para cubrirlos, y todavía no te has pagado tus horas ni los impuestos.</p>
<h2>Cuándo parar no es fracasar</h2>
<p>Si nadie reconoce el problema, o las cuentas no salen con ningún precio que alguien aceptaría, cambiar de idea en una semana es mucho más barato que hacerlo en un año.</p>""",
"faq": [("¿Cómo saber si mi idea ya existe?", "Búscala como la buscaría un cliente. Que exista no es malo: indica que hay quien paga. La pregunta es qué harás distinto y para quién."),
        ("¿Puede alguien garantizarme que funcionará?", "No. Desconfía de quien lo haga. Lo que sí puedes es reducir el riesgo con comprobaciones pequeñas.")],
"fuentes": [MOM, LEAN],
},
{
"slug": "como-empezar-un-negocio-desde-cero-sin-dinero",
"corto": "Empezar desde cero con poco dinero",
"titulo": "Cómo empezar un negocio desde cero sin dinero",
"desc": "Cómo empezar un negocio desde cero sin dinero o con muy poco: qué sí se puede hacer gratis, qué gastos llegan al vender y por dónde empezar.",
"h1": "Cómo empezar un negocio desde cero sin dinero (o con muy poco)",
"intro": "Puedes empezar a comprobar una idea sin gastar nada. Ejercer una actividad no es siempre gratis: cuando empiezas a cobrar aparecen impuestos, cuotas y, a veces, permisos.",
"producto": "reto",
"cuerpo": """
<h2>Lo que puedes hacer sin dinero</h2>
<ul><li>Escribir la idea y lo que das por hecho.</li>
<li>Hablar con personas que tengan el problema.</li>
<li>Preparar una oferta en una página.</li>
<li>Usar herramientas que ya tienes: el teléfono, el correo, una hoja de papel.</li></ul>
<h2>Elige un servicio antes que un producto</h2>
<p>Un servicio se puede probar con una sola persona y sin almacén: clases, ayuda con gestiones digitales, limpieza, fotografía, gestión de redes. Parte de algo que ya sepas hacer. Algunas actividades exigen titulación o licencia: compruébalo antes.</p>
<h2>Los gastos que llegan al cobrar (España)</h2>
<ul><li><b>Cuota de autónomos:</b> depende de tus rendimientos netos. En 2026, el tramo más bajo ronda los 206 € al mes. Existe una tarifa reducida para nuevos autónomos: confirma condiciones e importe en la Seguridad Social.</li>
<li><b>IVA:</b> el tipo general es del 21 %, con excepciones según la actividad.</li>
<li><b>IRPF:</b> al facturar a empresas como profesional suele haber retención.</li></ul>
<p>Esto es orientación general. Antes de facturar, confírmalo con un gestor.</p>
<h2>Un plan de cuatro semanas</h2>
<ol><li><b>Semana 1:</b> la idea en una frase y tres personas con nombre.</li>
<li><b>Semana 2:</b> tres conversaciones.</li>
<li><b>Semana 3:</b> oferta en una página y precio.</li>
<li><b>Semana 4:</b> envíala a quien mostró interés y apunta qué te contestan.</li></ol>
<p>No garantiza ventas. Sí que al final del mes sabrás mucho más que hoy.</p>""",
"faq": [("¿Puedo empezar sin darme de alta como autónomo?", "Hablar, preparar y probar el interés, sí. En cuanto ejerces una actividad de forma habitual y cobras, hay obligaciones. Pregunta a un gestor por tu caso concreto antes de cobrar."),
        ("¿Qué negocio empiezo desde casa?", "El que resuelva un problema de alguien a quien puedas llegar. Haz la lista de lo que sabes hacer y de a quién conoces, y cruza las dos.")],
"fuentes": [BOE_CUOTA, SIMULADOR],
},
{
"slug": "miedo-a-emprender",
"corto": "Miedo a emprender",
"titulo": "Miedo a emprender: cómo dar el primer paso",
"desc": "Tengo miedo a emprender un negocio: cómo separar los riesgos reales de la vergüenza y el qué dirán, y dar un paso pequeño igualmente.",
"h1": "Miedo a emprender: cómo dar un paso sin esperar a que se vaya",
"intro": "No hace falta que el miedo desaparezca para avanzar. Hace falta que el siguiente paso sea tan pequeño que el riesgo sea casi nulo.",
"producto": "reto",
"cuerpo": """
<h2>Ponle nombre</h2>
<p>«Me da miedo» suele esconder cosas distintas: perder dinero, que se rían, no saber hacerlo o empezar y dejarlo. Cada una se trata de forma distinta. Escríbela.</p>
<h2>Tres columnas</h2>
<ol><li><b>Qué es lo peor que puede pasar,</b> con detalle.</li>
<li><b>Qué puedes hacer para que sea menos probable.</b></li>
<li><b>Cómo lo arreglarías si pasa.</b></li></ol>
<p>Es un ejercicio popular (se conoce como «fear setting»), sin estudios propios detrás, pero útil para pasar del miedo difuso a problemas concretos.</p>
<h2>Haz el paso más pequeño</h2>
<ul><li>No «montar el negocio», sino «escribir a una persona».</li>
<li>No «lanzar la web», sino «escribir la idea en una frase».</li></ul>
<p>Un paso así no arriesga dinero ni tiene que verlo nadie más.</p>
<h2>Elige a quién contárselo</h2>
<p>No hace falta anunciarlo a todo el mundo. Cuéntaselo a una o dos personas que te den una opinión honesta sin reírse, y habla del problema con quienes lo viven.</p>
<h2>Cuándo pedir ayuda</h2>
<p>Si la ansiedad te impide dormir, trabajar o hacer tu vida, eso no lo arregla un artículo ni un cuaderno: habla con un profesional de la salud.</p>""",
"faq": [("¿Es normal tener miedo a emprender?", "Sí. Es habitual cuando hay dinero, tiempo o imagen en juego. Lo útil es distinguir los riesgos que puedes reducir de los que solo imaginas."),
        ("¿Tengo que dejar mi trabajo?", "No para empezar a probar. Los primeros pasos caben en ratos sueltos. Revisa tu contrato por si hay límites a otras actividades.")],
"fuentes": [SIROIS, SI],
},
{
"slug": "como-dejar-de-procrastinar-con-tu-proyecto",
"corto": "Dejar de procrastinar con tu proyecto",
"titulo": "Cómo dejar de procrastinar con tu proyecto",
"desc": "Cómo dejar de procrastinar con un proyecto que llevas meses aplazando: versión mínima de 2 minutos, hora fija y planes «si… entonces…».",
"h1": "Cómo dejar de procrastinar con el proyecto que llevas meses aplazando",
"intro": "Aplazar no suele ser pereza. Muchas veces evitas una tarea para sentirte mejor ahora. Por eso funciona más hacer la tarea menos desagradable que regañarte.",
"producto": "reto",
"cuerpo": """
<h2>Por qué pasa</h2>
<p>La investigación relaciona la procrastinación con tareas desagradables, recompensas lejanas, poca confianza en que saldrá bien y distracciones. Un proyecto propio suele reunir las cuatro.</p>
<h2>Cuatro cambios pequeños</h2>
<ol>
<li><b>Define la siguiente acción física.</b> «Avanzar la web» no; «escribir el primer párrafo» sí.</li>
<li><b>Ten una versión de 2 minutos</b> para los días malos. Abrir el documento y escribir una línea cuenta.</li>
<li><b>Fija hora y lugar.</b> «Si son las 21:00 y he recogido la cena, abro la libreta».</li>
<li><b>No te castigues si fallas.</b> Perdonarse se asocia con procrastinar menos la vez siguiente. Retoma donde lo dejaste.</li>
</ol>
<h2>Qué no esperar de un reto de 30 días</h2>
<p>En los estudios, un hábito suele tardar en volverse automático alrededor de dos meses, con mucha diferencia entre personas. En 30 días puedes mover un proyecto y empezar a coger el momento, no dar el hábito por hecho.</p>""",
"faq": [("¿Sirve la técnica Pomodoro?", "A muchas personas les ayuda trabajar en bloques cortos con descanso. Pruébala una semana y quédate con ella si te sirve."),
        ("¿Y si llevo años así en todo, no solo con este proyecto?", "Si te afecta a varias áreas de tu vida, habla con un profesional. La terapia tiene evidencia contra la procrastinación.")],
"fuentes": [STEEL, SIROIS, WOHL, SI,
    ("Singh y otros (2024): cuánto tarda un hábito", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11641623/")],
},
{
"slug": "como-poner-precio-a-un-servicio",
"corto": "Cómo poner precio a un servicio",
"titulo": "Cómo poner precio a un servicio sin regalarlo",
"desc": "Cómo poner precio a un servicio y calcular tu tarifa por hora como autónomo en 2026, con un ejemplo hecho y los errores más habituales.",
"h1": "Cómo poner precio a un servicio sin regalar tu trabajo",
"intro": "Calcula primero tu suelo: por debajo de él pierdes dinero. Después mira cuánto se cobra por algo parecido y qué le aporta al cliente para decidir cuánto ponerte por encima.",
"producto": "oferta",
"cuerpo": """
<h2>La tarifa mínima por hora</h2>
<p class="formula">(lo que quieres ganar al mes + cuota de autónomos + gastos del negocio) ÷ horas que de verdad facturas al mes</p>
<p>La trampa está en las horas. Buscar clientes, hacer presupuestos, la contabilidad y los desplazamientos no se facturan.</p>
<p class="ejemplo"><b>Ejemplo ilustrativo:</b> quieres ganar 1.200 €, pagas 210 € de cuota y 190 € de gastos: 1.600 €. Si facturas 80 horas al mes, tu suelo son 20 € por hora, antes de IRPF. Si solo facturas 50, son 32 €.</p>
<p>La cuota depende de tus rendimientos: compruébala en el simulador oficial. Y recuerda apartar para el IRPF.</p>
<h2>Mira el mercado y el valor</h2>
<ul><li>Pregunta o consulta cuánto se cobra por lo mismo en tu zona.</li>
<li>Piensa qué le ahorra o le permite al cliente.</li>
<li>Da un precio por el trabajo completo cuando puedas, con lo que incluye y lo que no.</li></ul>
<h2>Errores habituales</h2>
<ul><li>Copiar el precio más barato que encuentres.</li>
<li>No decir qué pasa con los cambios y los extras.</li>
<li>Olvidar el IVA: a un particular se le enseña el precio final, con IVA incluido.</li>
<li>Bajar el precio antes de que te lo pidan.</li></ul>""",
"faq": [("¿Cuánto cobrar por mi servicio si estoy empezando?", "Nunca por debajo de tu suelo. Puedes ofrecer un alcance más pequeño a menor precio, mejor que el mismo trabajo mucho más barato."),
        ("¿Pongo el precio en la oferta?", "Si el trabajo está bien definido, sí: ahorra tiempo a los dos. Si depende de cada caso, pon desde cuánto y qué lo hace subir.")],
"fuentes": [BOE_CUOTA, SIMULADOR,
    ("Infoautónomos: plantilla de precio por hora", "https://www.infoautonomos.com/utilidades/plantillas/plantilla-de-calculo-del-precio-hora-cobrar-por-tu-trabajo/")],
},
{
"slug": "como-hacer-una-oferta-de-servicios",
"corto": "Cómo hacer una oferta de servicios",
"titulo": "Cómo hacer una oferta de servicios: plantilla",
"desc": "Cómo hacer una oferta de servicios en una página: las partes que no pueden faltar, una plantilla de propuesta de valor y un ejemplo.",
"h1": "Cómo hacer una oferta de servicios que se entienda a la primera",
"intro": "Una buena oferta dice para quién es, qué problema resuelve, qué incluye, cuánto cuesta y qué tiene que hacer la persona ahora. Cabe en una página.",
"producto": "oferta",
"cuerpo": """
<h2>Las partes</h2>
<ol><li>Titular: qué haces y para quién.</li><li>El problema, con las palabras del cliente.</li><li>El resultado que puede esperar, sin exagerar.</li><li>Qué incluye.</li><li>Qué no incluye.</li><li>Cómo se trabaja, en tres pasos.</li><li>Precio y forma de pago.</li><li>Plazo.</li><li>Condiciones: cambios y cancelaciones.</li><li>Un único siguiente paso.</li></ol>
<h2>Plantilla de propuesta de valor en una frase</h2>
<p class="formula">Ayudo a [quién] a [resultado concreto] con [servicio], sin [lo que le frena].</p>
<h2>Ejemplo inventado</h2>
<div class="ejemplo"><p><b>Fotos para tu carta, en una mañana.</b></p>
<p>Para bares de barrio con una carta que no abre el apetito. Incluye 20 platos fotografiados y retocados, en una visita de 3 horas. No incluye diseño ni impresión de la carta. Entrega en 7 días. 180 €, IVA incluido. ¿Te reservo una mañana?</p></div>
<h2>Antes de enviarla</h2>
<p>Enséñasela cinco segundos a alguien y pregúntale qué vendes. Si no lo sabe, el titular todavía no está claro. Y no prometas resultados que no controlas ni pongas opiniones de clientes que no existen.</p>""",
"faq": [("¿Qué diferencia hay entre una oferta y una propuesta de valor?", "La propuesta de valor es la frase que explica por qué te eligen. La oferta la completa con alcance, precio, plazo y siguiente paso."),
        ("¿La hago en Word, en PDF o en un mensaje?", "Lo que tu cliente vaya a leer. Muchas veces basta un mensaje corto y la página completa solo si muestra interés.")],
"fuentes": [("Nielsen Norman Group: escribir para la web", "https://www.nngroup.com/articles/concise-scannable-and-objective-how-to-write-for-the-web/")],
},
{
"slug": "como-conseguir-tu-primer-cliente",
"corto": "Cómo conseguir tu primer cliente",
"titulo": "Cómo conseguir tu primer cliente sin pagar anuncios",
"desc": "Cómo conseguir mi primer cliente: empezar por quien ya te conoce, un mensaje de tres líneas y lo que dice la ley sobre enviar publicidad.",
"h1": "Cómo conseguir tu primer cliente sin gastar en anuncios",
"intro": "El primer cliente casi nunca llega por una web recién hecha. Suele estar cerca: alguien que ya te conoce, o alguien que esa persona te presenta.",
"producto": "oferta",
"cuerpo": """
<h2>Haz la lista</h2>
<p>Apunta 20 personas: antiguos compañeros, comercios donde compras, familiares, vecinos. No para venderles a todas, sino para ver quién tiene el problema o conoce a alguien que lo tenga.</p>
<h2>Mensaje de tres líneas</h2>
<p class="ejemplo">«Hola, [nombre]. He empezado a [servicio] para [quién] y me acordé de ti porque [motivo real].<br>¿Te cuento en dos minutos cómo lo hago?<br>Si no te encaja, sin problema, y gracias igual».</p>
<h2>Cuidado con la publicidad no pedida</h2>
<p>En España, enviar publicidad por correo o mensajería sin que la persona la haya pedido o autorizado está prohibido por el artículo 21 de la LSSI, salvo en algunos casos con clientes anteriores. No compres listas ni envíes mensajes en masa.</p>
<h2>Después del primer sí</h2>
<ul><li>Deja por escrito qué incluye, el precio y el plazo.</li><li>Cumple lo pequeño.</li><li>Pregunta qué mejorarías y si conoce a alguien más.</li></ul>""",
"faq": [("¿Cómo consigo el primer cliente en plataformas como Fiverr o Workana?", "Ofrece un servicio muy concreto, con un ejemplo de tu trabajo. Lee antes las condiciones y comisiones de cada plataforma."),
        ("¿Trabajo gratis para conseguirlo?", "Si haces una prueba, que sea corta, acordada por escrito y con algo a cambio, como permiso para enseñar el resultado.")],
"fuentes": [LSSI],
},
{
"slug": "prompts-de-ia-para-emprendedores",
"corto": "Prompts de IA para emprendedores",
"titulo": "Prompts de ChatGPT para emprendedores: 5 ejemplos",
"desc": "Prompts de IA para emprendedores principiantes, para ChatGPT, Claude, Gemini o Copilot: cinco ejemplos para copiar y cómo revisar la respuesta.",
"h1": "Prompts de IA para emprendedores que están empezando",
"intro": "Un buen prompt dice quién eres, qué quieres, para quién es y en qué formato lo necesitas. Sirve en ChatGPT, Claude, Gemini o Copilot. La respuesta es un borrador, no un dato comprobado.",
"producto": "prompts",
"cuerpo": """
<h2>Primero, tu contexto</h2>
<p class="formula">Soy [tu situación]. Quiero ofrecer [qué] a [quién] en [dónde]. Tengo [horas] a la semana y [presupuesto]. Respóndeme en español de España y sin exagerar.</p>
<h2>Cinco prompts para copiar</h2>
<h3>Aclarar la idea</h3><p class="formula">Antes de darme consejos, hazme cinco preguntas, de una en una, para entender mi idea: [idea].</p>
<h3>Encontrar lo que supones</h3><p class="formula">Haz una lista de lo que tendría que ser verdad para que esta idea funcione y ordénala de más a menos arriesgado: [idea].</p>
<h3>Preparar conversaciones</h3><p class="formula">Escribe cinco preguntas abiertas sobre hechos pasados para hablar con [tipo de persona] sobre [problema]. No menciones mi solución.</p>
<h3>Revisar tu oferta</h3><p class="formula">Lee esta oferta como si fueras [cliente]. Dime qué no entiendes y qué promesa no te crees: [oferta].</p>
<h3>Llevarte la contraria</h3><p class="formula">Dame las tres razones más fuertes por las que esto podría no funcionar y cómo comprobar cada una sin gastar dinero.</p>
<h2>Revisa antes de usar</h2>
<ul><li>Comprueba cifras, leyes y nombres en la fuente original.</li><li>No pegues datos personales de clientes.</li><li>Reescribe con tu voz.</li></ul>""",
"faq": [("¿Hace falta la versión de pago?", "Para estos ejemplos, no. Las versiones gratuitas tienen límites de uso que cambian con el tiempo."),
        ("¿Puede la IA hacerme el plan de negocio?", "Puede redactar un borrador, pero se inventa datos con facilidad. Las cifras del mercado, los clientes y los costes tienes que comprobarlos tú.")],
"fuentes": [("Anthropic: buenas prácticas para escribir prompts", "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices"),
    ("OpenAI: buenas prácticas en ChatGPT", "https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt"),
    ("Microsoft: escribir un buen prompt", "https://support.microsoft.com/en-us/microsoft-365-copilot/write-a-great-prompt-in-microsoft-365-copilot")],
},
]

# Segunda tanda (23-12-2026)
from guias2 import NUEVAS, FECHA2
GUIAS += NUEVAS

# Tercera y cuarta tanda (24-12-2026): ampliaciones (guias3.py) y páginas nuevas (guias4.py)
from guias3 import aplicar, FECHA3
GUIAS = aplicar(GUIAS)
from guias5 import aplicar5; GUIAS = aplicar5(GUIAS)
