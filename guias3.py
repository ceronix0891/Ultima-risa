"""Tercera tanda (24-12-2026): ampliaciones de guías ya publicadas y retoques de título.

Qué hay aquí:
- AMPLIADAS: campos que sustituyen o completan a los de una guía de guias.py / guias2.py.
  Claves especiales: "antes" y "despues" (HTML que se pone antes o después del cuerpo),
  "faq_extra" y "fuentes_extra" (se añaden a las existentes).
- aplicar(): aplica AMPLIADAS y añade las páginas nuevas de guias4.py.
Los ejemplos van marcados como inventados; no hay cifras ni testimonios reales sin fuente.
Motivo de cada cambio: pendiente-revision/ultima-risa-seo-investigacion/ (informes 01 y 02).
"""

FECHA3 = "2026-12-24"

MOM = ("Reseña de «The Mom Test», de Rob Fitzpatrick (mtlynch.io)", "https://mtlynch.io/book-reports/the-mom-test/")
YC = ("Y Combinator: resumen de «How to Talk to Users»", "https://www.ycombinator.com/blog/startup-school-week-1-recap-kevin-hale-and-eric-migicovsky")
NNG = ("Nielsen Norman Group: entrevistas a usuarios", "https://www.nngroup.com/articles/user-interviews/")
LEAN = ("Lean Canvas, de Ash Maurya", "https://leanspark.ai/leancanvas")
LSSI = ("BOE: Ley 34/2002 (LSSI), artículos 20 a 22", "https://www.boe.es/buscar/act.php?id=BOE-A-2002-13758")
BOE_CUOTA = ("BOE: Orden de cotización 2026", "https://www.boe.es/buscar/act.php?id=BOE-A-2026-7296")
SIMULADOR = ("Seguridad Social: simulador de cuota de autónomos", "https://portal.seg-social.gob.es/wps/portal/importass/importass/tramites/simuladorRETAPublico/inicio/")
INFOAUT = ("Infoautónomos: plantilla de precio por hora", "https://www.infoautonomos.com/utilidades/plantillas/plantilla-de-calculo-del-precio-hora-cobrar-por-tu-trabajo/")
GESTORES = ("Consejo General de Gestores Administrativos: cuándo darse de alta en el RETA", "https://www.consejogestores.org/noticias/cuando-debe-darse-de-alta-en-el-reta-un-autonomo-con-ingresos-bajos-el-tribunal-supremo-lo-aclara/")
SYCO = ("Sharma y otros (2023): «Towards Understanding Sycophancy in Language Models»", "https://arxiv.org/abs/2310.13548")
ANTHROPIC = ("Anthropic: buenas prácticas para escribir prompts", "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices")
OPENAI = ("OpenAI: buenas prácticas en ChatGPT", "https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt")
MICROSOFT = ("Microsoft: escribir un buen prompt", "https://support.microsoft.com/en-us/microsoft-365-copilot/write-a-great-prompt-in-microsoft-365-copilot")

AMPLIADAS = {

# ---------------------------------------------------------------- retoques de título
"tengo-una-idea-de-negocio-por-donde-empezar": {
    "titulo": "Tengo una idea de negocio y no sé cómo empezar: 5 pasos",
},

"miedo-a-emprender": {
    "titulo": "Miedo a emprender: cómo superarlo y dar el primer paso",
    "intro": "No hace falta que el miedo desaparezca para avanzar. Superarlo, en la práctica, es conseguir que deje de decidir por ti: para eso el siguiente paso tiene que ser tan pequeño que el riesgo sea casi nulo.",
    "fecha": FECHA3,
},

# ---------------------------------------------------------------- 1. preguntas para validar
"preguntas-para-validar-una-idea-de-negocio": {
    "desc": "25 preguntas para validar una idea de negocio hablando con posibles clientes: cuáles hacer, cuáles evitar, repreguntas y un guion de 10 minutos.",
    "h1": "Preguntas para validar una idea de negocio (y las que conviene evitar)",
    "intro": "Las buenas preguntas hablan de la vida de la otra persona, de cosas que ya pasaron y de hechos concretos. Las malas piden una opinión sobre tu idea o una promesa de futuro. Aquí tienes 25 para hacer a posibles clientes, ordenadas por bloques.",
    "fecha": FECHA3,
    "cuerpo": """
<h2>Tres reglas antes de preguntar</h2>
<ol>
<li><b>Habla de su vida, no de tu idea.</b> Lo que te interesa es cómo vive el problema, no si le gusta tu solución.</li>
<li><b>Pregunta por el pasado, no por el futuro.</b> «¿Qué harías si…?» invita a decir lo que suena bien. «¿Qué hiciste la última vez?» obliga a contar un hecho.</li>
<li><b>Habla poco y apunta mucho.</b> Si hablas más de la mitad del tiempo, estás vendiendo, no preguntando.</li></ol>
<p>Son las ideas centrales de «The Mom Test», de Rob Fitzpatrick, y coinciden en lo esencial con lo que recomiendan Y Combinator y Nielsen Norman Group para entrevistar a usuarios.</p>
<h2>25 preguntas para validar una idea de negocio</h2>
<p>No las hagas todas: elige cuatro o cinco abiertas y deja que las repreguntas llenen el resto. Cambia lo que va entre corchetes por tu situación.</p>
<h3>Para entender su día a día</h3>
<ol>
<li>Cuéntame cómo es un día normal cuando tienes que [la situación].</li>
<li>¿Qué parte de [la tarea] te lleva más tiempo?</li>
<li>¿Qué es lo que más te molesta de eso?</li>
<li>¿Con quién lo haces o a quién se lo consultas?</li>
<li>¿Cuántas veces te ha pasado en el último mes?</li></ol>
<h3>Para que cuente un caso real</h3>
<ol start="6">
<li>Cuéntame la última vez que te pasó.</li>
<li>¿Qué estabas haciendo justo antes?</li>
<li>¿Qué pasó después?</li>
<li>¿Cuánto tiempo te llevó resolverlo?</li>
<li>¿Qué fue lo más frustrante?</li>
<li>¿Se lo contaste a alguien o pediste ayuda?</li></ol>
<h3>Para saber qué ha probado ya</h3>
<ol start="12">
<li>¿Qué hiciste para resolverlo?</li>
<li>¿Qué herramientas, aplicaciones o personas probaste?</li>
<li>¿Qué no te gustó de eso?</li>
<li>Si lo dejaste, ¿por qué?</li>
<li>¿Buscaste otras opciones? ¿Qué encontraste?</li></ol>
<h3>Para conocer el tiempo y el dinero que está en juego</h3>
<ol start="17">
<li>¿Cuánto tiempo te costó la última vez?</li>
<li>¿Cuánto te costó en dinero, si pagaste algo?</li>
<li>¿Quién decide si se paga por algo así?</li>
<li>¿Hay un presupuesto o se decide cada vez que pasa?</li>
<li>¿Qué pasaría si no lo resolvieras?</li></ol>
<h3>Para cerrar la conversación</h3>
<ol start="22">
<li>¿Hay algo importante que debería haberte preguntado y no lo he hecho?</li>
<li>¿Con quién más debería hablar sobre esto?</li>
<li>¿Te importa que te escriba dentro de unas semanas para contarte lo que he aprendido?</li>
<li>¿Podrías presentarme a esa persona?</li></ol>
<h2>Cambia estas preguntas</h2>
<div class="tabla"><table><tr><th>En lugar de…</th><th>Pregunta…</th></tr>
<tr><td>¿Te parece buena idea?</td><td>¿Cómo lo resolviste la última vez?</td></tr>
<tr><td>¿Lo usarías?</td><td>¿Qué has probado ya?</td></tr>
<tr><td>¿Cuánto pagarías?</td><td>¿Cuánto te costó la última vez, en dinero o en horas?</td></tr>
<tr><td>¿Te pasa a menudo?</td><td>¿Cuándo fue la última vez? Cuéntamela.</td></tr>
<tr><td>¿No te parece un rollo?</td><td>¿Qué fue lo más difícil?</td></tr>
<tr><td>¿Comprarías esto si existiera?</td><td>¿Qué has hecho hasta ahora para solucionarlo?</td></tr>
<tr><td>¿Qué te gustaría que tuviera?</td><td>¿Qué echaste de menos cuando lo hiciste?</td></tr>
<tr><td>¿Crees que a otras personas les pasa?</td><td>¿Conoces a alguien a quien le haya pasado? ¿Qué hizo?</td></tr></table></div>
<h2>Cuatro ejemplos de pregunta floja y pregunta mejor</h2>
<p class="ejemplo"><b>Ejemplo inventado:</b> quieres ofrecer ayuda para mantener al día la ficha de Google de pequeños comercios.</p>
<div class="tabla"><table><tr><th>Pregunta floja</th><th>Lo que suele pasar</th><th>Pregunta mejor</th></tr>
<tr><td>¿Te interesaría que te llevara la ficha de Google?</td><td>«Sí, claro, estaría bien». Es cortesía, no una prueba.</td><td>¿Cuándo fue la última vez que miraste tu ficha de Google y qué viste?</td></tr>
<tr><td>¿Es importante para ti aparecer en Google?</td><td>«Sí, mucho». Nadie dice que no.</td><td>¿Qué pasó la última vez que un cliente no pudo encontrar tu horario o tu teléfono?</td></tr>
<tr><td>¿Pagarías 30 € al mes?</td><td>«Depende». No sabes nada más que antes.</td><td>¿Has pagado alguna vez a alguien por algo parecido? ¿Cuánto y por qué?</td></tr>
<tr><td>¿Te daría pereza hacerlo tú?</td><td>Te contestan lo que sugiere la pregunta.</td><td>¿Qué parte de tocar la ficha has dejado sin hacer y por qué?</td></tr></table></div>
<h2>Repreguntas que abren la conversación</h2>
<p>«¿Y qué hiciste entonces?», «¿Me pones un ejemplo?», «¿Por qué fue difícil?», «¿Qué quieres decir con…?». Y un truco sencillo: después de una respuesta, cuenta hasta tres antes de hablar. Muchas veces la persona añade lo más interesante en ese silencio.</p>
<h2>Si te hacen un cumplido</h2>
<p>Da las gracias y vuelve a su vida: «Gracias. Y tú, ¿cómo lo resolviste la última vez?». Un cumplido no es un dato. Un hecho (algo que hizo, pagó o perdió) sí lo es.</p>
<h2>Cómo apuntar lo que dicen</h2>
<p>Apunta sus palabras, no tu interpretación, y sepáralas en tres columnas para no mezclarlas al leerlas después:</p>
<div class="tabla"><table><tr><th>Hechos</th><th>Opiniones</th><th>Lo que se me ocurre a mí</th></tr>
<tr><td>«Perdí un cliente porque tenía mal el horario de agosto».</td><td>«Esto de Internet es un lío».</td><td>Quizá un recordatorio antes de cada festivo.</td></tr></table></div>
<p>Solo la primera columna cuenta como prueba. Las otras dos son pistas para la siguiente conversación.</p>
<h2>Qué pedir al final</h2>
<p>La mejor señal no es lo que dicen, sino lo que están dispuestos a hacer. Pide un paso pequeño: otra conversación, que te presenten a alguien, que prueben un borrador. Pedir dinero (una reserva o un anticipo) es la señal más fuerte, pero en cuanto cobras hay obligaciones: antes mira <a href="cuando-darse-de-alta-como-autonomo.html">cuándo darte de alta</a>.</p>
<h2>Mensajes para pedir esos 10 minutos</h2>
<p class="ejemplo"><b>A alguien que conoces:</b> «Hola, [nombre]. Estoy intentando entender mejor [problema] antes de montar nada. No te voy a vender nada. ¿Te vienen bien 10 minutos esta semana? Si no, sin problema».</p>
<p class="ejemplo"><b>A alguien que te recomiendan:</b> «Hola, [nombre]. [Conocido] me dijo que tú sabes mucho de [tema]. Estoy aprendiendo cómo se vive [problema] y me ayudaría mucho escucharte diez minutos. No es una venta».</p>
<p class="ejemplo"><b>En una comunidad donde se habla del tema (si las normas lo permiten):</b> «Estoy investigando cómo se resuelve [problema] y busco a 3 personas para una llamada de 10 minutos. No vendo nada. Si te ha pasado hace poco, escríbeme».</p>
<h2>Guion de 10 minutos</h2>
<ol>
<li>Gracias, para qué es y si puedes tomar notas.</li>
<li>«Cuéntame cómo es para ti [la situación]».</li>
<li>«¿Qué es lo más difícil?».</li>
<li>«Cuéntame la última vez que te pasó».</li>
<li>«¿Qué hiciste para resolverlo? ¿Qué no te gustó de eso?».</li>
<li>«¿Con quién más debería hablar?».</li>
</ol>
<h2>Errores que más se repiten</h2>
<ul>
<li>Contar tu idea antes de preguntar. Después ya nadie te habla del problema, sino de tu solución.</li>
<li>Preguntar solo a amigos y familia, que quieren quedar bien.</li>
<li>Hacer preguntas con la respuesta dentro («¿verdad que es un rollo?»).</li>
<li>Aceptar «yo lo compraría» como si fuera una compra.</li>
<li>No apuntar nada y fiarte de la memoria.</li>
<li>Hacer una sola conversación y sacar conclusiones.</li></ul>
<p>Para decidir qué hacer con lo que has oído, mira <a href="como-validar-una-idea-de-negocio.html">cómo validar una idea de negocio paso a paso</a>. Y si quieres usar IA para preparar el guion, lee antes <a href="validar-una-idea-de-negocio-con-ia.html">qué puede y qué no puede hacer</a>.</p>""",
    "faq": [("¿Cuántas preguntas hago?", "Pocas. Con cuatro o cinco abiertas y sus repreguntas llenas diez minutos. Las 25 de esta página son un menú, no un cuestionario."),
            ("¿Sirve una encuesta online?", "Sirve para contar, no para descubrir. Antes de saber qué preguntar en una encuesta, conviene hablar con algunas personas."),
            ("¿Puedo preguntarle a mi familia o a mis amigos?", "Sirven para practicar el guion y para que te presenten a otras personas. Como prueba de demanda valen poco, porque quieren quedar bien contigo."),
            ("¿Y si no conozco a nadie con ese problema?", "Es un dato importante. Busca dónde se juntan (comunidades, comercios, grupos) y habla allí primero, respetando sus normas.")],
    "fuentes": [MOM, YC, NNG],
},

# ---------------------------------------------------------------- 2. plan de negocio en una página
"plan-de-negocio-en-una-pagina-plantilla": {
    "titulo": "Plan de negocio de una página: plantilla Lean Canvas",
    "desc": "Plantilla de plan de negocio de una página, basada en el Lean Canvas: nueve cuadros, un ejemplo completo y los errores más habituales al rellenarla.",
    "fecha": FECHA3,
    "cuerpo": """
<h2>Los nueve cuadros y la pregunta de cada uno</h2>
<div class="tabla"><table><tr><th>Cuadro</th><th>La pregunta</th></tr>
<tr><td>1. Clientes</td><td>¿Quién tiene el problema? Una persona concreta, no «todo el mundo».</td></tr>
<tr><td>2. Problema</td><td>¿Qué les pasa y cómo lo resuelven hoy?</td></tr>
<tr><td>3. Propuesta de valor</td><td>¿Qué ofreces, en una frase, y por qué es distinto?</td></tr>
<tr><td>4. Solución</td><td>¿Qué harás exactamente? Las tres cosas más sencillas.</td></tr>
<tr><td>5. Canales</td><td>¿Cómo llegas a ellos? Empieza por los que puedes usar esta semana.</td></tr>
<tr><td>6. Ingresos</td><td>¿Quién paga, cuánto y cómo?</td></tr>
<tr><td>7. Costes</td><td>¿Qué gastos tendrás? Incluye la cuota de autónomos y tu tiempo.</td></tr>
<tr><td>8. Medidas</td><td>¿Qué número te dirá si avanzas? Por ejemplo, conversaciones hechas.</td></tr>
<tr><td>9. Ventaja especial</td><td>¿Qué tienes que otro no pueda copiar fácilmente? Puede quedarse vacío al principio.</td></tr></table></div>
<h2>En qué orden rellenarlo</h2>
<p>Empieza por <b>clientes y problema</b>, sigue con la propuesta de valor y deja para el final ingresos, costes y medidas. Escribe a lápiz y en una sola hoja: si te falta sitio, es que estás siendo vago en algo.</p>
<h2>Ejemplo completo, cuadro por cuadro</h2>
<p class="ejemplo"><b>Ejemplo inventado:</b> clases de repaso de matemáticas por videollamada. Las cifras son inventadas, solo para ver cómo se rellena.</p>
<div class="tabla"><table><tr><th>Cuadro</th><th>Respuesta del ejemplo</th></tr>
<tr><td>Clientes</td><td>Familias con un hijo en 3.º de ESO que suspende matemáticas.</td></tr>
<tr><td>Problema</td><td>Suspende los exámenes y en casa nadie sabe explicarle. Hoy usan vídeos sueltos, una academia lejos o no hacen nada.</td></tr>
<tr><td>Propuesta de valor</td><td>Una clase semanal de una hora con un plan para el próximo examen.</td></tr>
<tr><td>Solución</td><td>1) Clase por videollamada. 2) Ejercicios para entre semana. 3) Un mensaje a la familia tras cada clase.</td></tr>
<tr><td>Canales</td><td>El grupo de familias del colegio y el boca a boca de conocidos.</td></tr>
<tr><td>Ingresos</td><td>25 € por clase (cifra inventada), pagadas por meses.</td></tr>
<tr><td>Costes</td><td>Cuota de autónomos, conexión a internet y mi tiempo de preparar cada clase.</td></tr>
<tr><td>Medidas</td><td>Clases dadas por semana y cuántas familias repiten el segundo mes.</td></tr>
<tr><td>Ventaja especial</td><td>Vacío por ahora: todavía no sé qué tengo que otros no puedan copiar.</td></tr></table></div>
<h2>Marca lo que no sabes</h2>
<p>Pon un asterisco en cada cuadro que sea una suposición y no un hecho. En el ejemplo, serían tres: que las familias pagarían 25 €, que prefieren videollamada a clase presencial y que el grupo del colegio permite ofrecer el servicio. Cada asterisco se convierte en una pregunta para tus conversaciones. La suposición que, si fuera falsa, tumbaría todo, es lo primero que tienes que <a href="como-validar-una-idea-de-negocio.html">validar hablando con personas</a>.</p>
<h2>Plantilla para copiar</h2>
<p>Pégala en tus notas o escríbela a mano en un folio:</p>
<p class="formula"><b>Clientes:</b> [quién, con nombre y apellido de situación]<br><b>Problema:</b> [qué les pasa] · Hoy lo resuelven con: [alternativa]<br><b>Propuesta de valor:</b> [una frase]<br><b>Solución:</b> [tres cosas]<br><b>Canales:</b> [cómo llegar a ellos esta semana]<br><b>Ingresos:</b> [quién paga, cuánto, cuándo]<br><b>Costes:</b> [lista, con cuota de autónomos y tu tiempo]<br><b>Medidas:</b> [un número que mirar cada semana]<br><b>Ventaja especial:</b> [o «aún no lo sé»]</p>
<h2>Errores habituales al rellenarlo</h2>
<ul>
<li><b>Clientes demasiado grandes:</b> «pequeñas empresas» no es una persona. «Dueños de peluquería de barrio que acaban de abrir» sí.</li>
<li><b>Problema que en realidad es tu solución:</b> «necesitan una app» no es un problema; «pierden citas por no contestar al teléfono» sí.</li>
<li><b>Olvidar el tiempo en los costes:</b> tu tiempo también cuesta, aunque no lo cobres todavía.</li>
<li><b>Ingresos sin pasar por la calculadora:</b> prueba con <a href="calculadora-tarifa-por-hora-autonomo.html">la calculadora de tarifa por hora</a>.</li>
<li><b>Tratar las suposiciones como hechos:</b> el cuadro no es un plan cerrado, es una lista de cosas por comprobar.</li>
<li><b>Rellenarlo una vez y no volver a abrirlo:</b> tras cada conversación, revisa qué asterisco cambia.</li></ul>
<h2>La prueba de los tres minutos</h2>
<p>Cuando termines, enséñasela a alguien que no conozca tu idea y dale tres minutos. Después pídele que te cuente, con sus palabras, quién es el cliente, qué problema resuelves y de dónde salen los ingresos. Si no lo consigue, hay un cuadro vago.</p>
<h2>Cuándo revisarlo</h2>
<p>Después de cada ronda de conversaciones. Táchalo, corrige los asteriscos que han cambiado y escribe la fecha. Un plan de una página debería cambiar mucho durante el primer mes.</p>
<h2>Cuándo no basta con una página</h2>
<p>Para empezar y para ordenar ideas, una página es suficiente. Si vas a pedir un préstamo o una ayuda, lo normal es que te pidan un plan más largo; el cuadro te sirve como borrador de ese plan.</p>""",
    "faq": [("¿Qué diferencia hay con el Business Model Canvas?", "El Lean Canvas es una adaptación del Business Model Canvas pensada para negocios nuevos: sustituye algunos cuadros por «problema», «solución», «medidas» y «ventaja especial»."),
            ("¿Tengo que usar el formato exacto?", "No. Lo que importa es que respondas a esas nueve preguntas y que marques lo que supones. Puedes dibujarlo en un folio."),
            ("¿Cuánto tiempo lleva?", "Una hora para un primer borrador. Lo que más tiempo lleva es comprobar los asteriscos hablando con personas."),
            ("¿Qué hago con el cuadro de ventaja especial si no se me ocurre nada?", "Déjalo vacío. Al principio es normal no tenerla; suele aparecer después de hablar con clientes y de ver qué valoran más.")],
    "fuentes": [LEAN, MOM],
},

# ---------------------------------------------------------------- 3. poner precio
"como-poner-precio-a-un-servicio": {
    "titulo": "Cómo poner precio a un servicio: calcula tu tarifa por hora",
    "desc": "Cómo poner precio a un servicio y calcular tu tarifa por hora como autónomo en 2026, con ejemplo hecho, formas de cobrar y errores habituales.",
    "intro": "Calcula primero tu suelo: por debajo de él pierdes dinero. Después mira cuánto se cobra por algo parecido y qué le aporta al cliente para decidir cuánto ponerte por encima. Si prefieres no hacer la cuenta a mano, usa la <a href=\"calculadora-tarifa-por-hora-autonomo.html\">calculadora de tarifa por hora</a>.",
    "fecha": FECHA3,
    "cuerpo": """
<h2>La tarifa mínima por hora</h2>
<p class="formula">(lo que quieres ganar al mes + cuota de autónomos + gastos del negocio) ÷ horas que de verdad facturas al mes</p>
<p>La trampa está en las horas. Buscar clientes, hacer presupuestos, la contabilidad y los desplazamientos no se facturan.</p>
<p class="ejemplo"><b>Ejemplo ilustrativo:</b> quieres ganar 1.200 €, pagas 210 € de cuota y 190 € de gastos: 1.600 €. Si facturas 80 horas al mes, tu suelo son 20 € por hora, antes de IRPF. Si solo facturas 50, son 32 €.</p>
<p>La cuota depende de tus rendimientos: compruébala en el simulador oficial. Y recuerda apartar para el IRPF.</p>
<h2>El mismo gasto con tres horas distintas</h2>
<p>Con los mismos 1.600 € al mes, la tarifa mínima cambia mucho según las horas que consigas facturar:</p>
<div class="tabla"><table><tr><th>Horas facturadas al mes</th><th>Tarifa mínima por hora</th></tr>
<tr><td>80 h</td><td>20,00 €</td></tr>
<tr><td>65 h</td><td>24,62 €</td></tr>
<tr><td>50 h</td><td>32,00 €</td></tr></table></div>
<p>Cifras de ejemplo, antes de IRPF y sin IVA. Lo que enseña la tabla es que al empezar, cuando aún hay pocas horas facturables, el suelo es más alto que cuando ya tienes la agenda llena.</p>
<h2>Cuatro formas de cobrar</h2>
<div class="tabla"><table><tr><th>Forma</th><th>Cuándo encaja</th><th>Ojo</th></tr>
<tr><td>Por hora</td><td>Cuando no sabes cuánto trabajo habrá (asistencia, consultoría).</td><td>El cliente cuenta las horas y si eres rápido, cobras menos.</td></tr>
<tr><td>Por proyecto</td><td>Alcance cerrado: una web, una sesión de fotos, una mudanza de datos.</td><td>Si el alcance crece, pierdes. Escribe qué cambios están incluidos.</td></tr>
<tr><td>Por paquete</td><td>Servicios que se repiten, con dos o tres opciones.</td><td>Demasiadas opciones confunden; con tres es suficiente.</td></tr>
<tr><td>Mensual (iguala)</td><td>Trabajo recurrente: redes, mantenimiento, clases semanales.</td><td>Di qué entra y qué no, o acabarás con horas ilimitadas.</td></tr></table></div>
<h2>Ejemplo: de la hora al precio por proyecto</h2>
<p class="ejemplo"><b>Ejemplo inventado:</b> una sesión de fotos para la carta de un bar. Cuentas 3 horas de sesión, 4 horas de retoque y 1 hora entre mensajes y desplazamiento: 8 horas. Si tu suelo es de 25 € por hora, el trabajo sale a 200 € como mínimo. Al cliente le dices «sesión y 20 fotos retocadas, 200 €» (más el IVA, si no va incluido). No le cuentas las horas: le das un precio cerrado y tú sabes que no bajas de tu suelo.</p>
<h2>Mira el mercado y el valor</h2>
<ul><li>Pregunta o consulta cuánto se cobra por lo mismo en tu zona. Los comparadores comerciales dan rangos orientativos, no estadística oficial.</li>
<li>Piensa qué le ahorra o le permite al cliente.</li>
<li>Da un precio por el trabajo completo cuando puedas, con lo que incluye y lo que no.</li></ul>
<h2>Si te piden un descuento</h2>
<p>Bajar el precio sin cambiar nada le dice al cliente que el primer precio no era firme. Alternativas que no te hacen perder: reducir el alcance, pedir un pago por adelantado a cambio de una rebaja o proponer un paquete de varias sesiones con precio cerrado.</p>
<h2>Cómo subir el precio</h2>
<ul><li>Empieza por los clientes nuevos: no tienen una referencia anterior.</li>
<li>A los clientes actuales avísales con tiempo y explica qué incluye el precio nuevo.</li>
<li>Revisa tus tarifas cuando tu agenda esté llena y sigan llegando peticiones: es una señal de que el precio es bajo para lo que ofreces.</li></ul>
<h2>Errores habituales</h2>
<ul><li>Copiar el precio más barato que encuentres.</li>
<li>No decir qué pasa con los cambios y los extras.</li>
<li>Olvidar el IVA: a un particular se le enseña el precio final, con IVA incluido.</li>
<li>Bajar el precio antes de que te lo pidan.</li>
<li>Calcular con 160 horas al mes, como si facturaras todas las de un trabajo por cuenta ajena.</li></ul>
<p>Cuando tengas el precio, ponlo en <a href="como-hacer-una-oferta-de-servicios.html">una oferta clara</a> y no te olvides de <a href="cuando-darse-de-alta-como-autonomo.html">cuándo darte de alta</a> antes de cobrar.</p>""",
    "faq": [("¿Cuánto cobrar por mi servicio si estoy empezando?", "Nunca por debajo de tu suelo. Puedes ofrecer un alcance más pequeño a menor precio, mejor que el mismo trabajo mucho más barato."),
            ("¿Pongo el precio en la oferta?", "Si el trabajo está bien definido, sí: ahorra tiempo a los dos. Si depende de cada caso, pon desde cuánto y qué lo hace subir."),
            ("¿Cobro por hora o por proyecto?", "Por proyecto cuando el alcance está cerrado y por hora cuando no se sabe cuánto trabajo habrá. Aunque cobres por proyecto, calcula tu tarifa por hora para saber si te sale a cuenta."),
            ("¿La tarifa por hora incluye el IVA?", "El cálculo de esta guía es sin IVA. Si vendes a un particular, el precio que le enseñas tiene que incluir el IVA que corresponda; confírmalo con un gestor.")],
    "fuentes": [BOE_CUOTA, SIMULADOR, INFOAUT],
},

# ---------------------------------------------------------------- 4. primer cliente
"como-conseguir-tu-primer-cliente": {
    "desc": "Cómo conseguir mi primer cliente como freelance: empezar por quien ya te conoce, tres mensajes completos y lo que dice la ley sobre enviar publicidad.",
    "intro": "El primer cliente casi nunca llega por una web recién hecha. Suele estar cerca: alguien que ya te conoce, o alguien que esa persona te presenta. Esta guía sirve también si te preguntas cómo conseguir clientes como freelance sin experiencia.",
    "fecha": FECHA3,
    "cuerpo": """
<h2>Haz la lista</h2>
<p>Apunta 20 personas: antiguos compañeros, comercios donde compras, familiares, vecinos. No para venderles a todas, sino para ver quién tiene el problema o conoce a alguien que lo tenga.</p>
<p class="ejemplo"><b>Ejemplo inventado</b> (servicio: ordenar y subir a Internet el catálogo de comercios pequeños):</p>
<div class="tabla"><table><tr><th>Persona</th><th>Por qué está en la lista</th><th>Qué le pedirías</th></tr>
<tr><td>Una antigua compañera con tienda online</td><td>Se quejaba de lo que tarda en subir productos</td><td>Diez minutos para ver cómo lo hace</td></tr>
<tr><td>El dueño de la ferretería del barrio</td><td>Vende mucho en local y nada fuera</td><td>Que te cuente si ha pensado en vender por Internet</td></tr>
<tr><td>Mi prima, que organiza mercadillos</td><td>Conoce a muchos pequeños vendedores</td><td>Que me presente a dos</td></tr>
<tr><td>Un vecino autónomo</td><td>Lleva su propio negocio</td><td>Su opinión sobre mi oferta</td></tr>
<tr><td>Un profesor de un curso que hice</td><td>Tiene un grupo de antiguos alumnos con proyectos</td><td>Que me diga dónde puedo ofrecer el servicio</td></tr></table></div>
<h2>Tres mensajes completos</h2>
<p><b>A alguien que ya te conoce:</b></p>
<p class="ejemplo">«Hola, [nombre]. He empezado a [servicio] para [quién] y me acordé de ti porque [motivo real].<br>¿Te cuento en dos minutos cómo lo hago?<br>Si no te encaja, sin problema, y gracias igual».</p>
<p><b>A alguien a quien te presenta otra persona:</b></p>
<p class="ejemplo">«Hola, [nombre]. [Conocido] me comentó que [problema que tiene]. Yo ayudo a [quién] con [servicio] y puede que te sirva. ¿Te viene bien que te cuente en una llamada corta cómo lo hago? Si no, sin compromiso».</p>
<p><b>En un grupo donde alguien pide ese servicio (si las normas lo permiten):</b></p>
<p class="ejemplo">«Hola. Yo hago [servicio] y estoy empezando. Si te interesa, te cuento por privado qué incluye y cuánto cuesta, sin compromiso».</p>
<p>Más ejemplos, con asuntos de correo y respuestas a «¿cuánto cuesta?», en <a href="mensajes-para-ofrecer-tus-servicios.html">mensajes para ofrecer tus servicios</a>.</p>
<h2>Qué ofrecerle a tu primer cliente</h2>
<ul><li><b>Algo pequeño y cerrado:</b> un primer encargo con alcance claro, plazo y precio, en lugar de «lo que haga falta».</li>
<li><b>Con un precio, aunque sea de lanzamiento:</b> si lo dices como tal y con una fecha de fin, no devalúas tu servicio. Además, que alguien pague algo, por poco que sea, dice más sobre si el problema importa que un «me interesa».</li>
<li><b>Por escrito:</b> qué incluye, qué no, cuándo se entrega y cómo se paga. <a href="como-hacer-una-oferta-de-servicios.html">Cómo hacer la oferta</a>.</li></ul>
<h2>Si no contestan</h2>
<p>Que no te contesten casi nunca significa «no», significa «ahora no he podido». Un único mensaje de seguimiento, pasados unos días, sin presión («Por si se te pasó mi mensaje, no hace falta que contestes si no te interesa»), es suficiente. Después, para: insistir más acaba pareciendo spam.</p>
<h2>Cuidado con la publicidad no pedida</h2>
<p>En España, enviar publicidad por correo o mensajería sin que la persona la haya pedido o autorizado está prohibido por el artículo 21 de la LSSI, salvo en algunos casos con clientes anteriores. No compres listas ni envíes mensajes en masa.</p>
<h2>Cómo conseguir clientes freelance más allá de tu círculo</h2>
<ul><li><b>Plataformas de servicios</b> (por ejemplo Fiverr o Workana): ofrece algo muy concreto y lee antes las comisiones y las condiciones de cada una.</li>
<li><b>Comunidades locales o profesionales</b> donde ya se hable del problema: aporta antes de ofrecer y respeta las normas del grupo.</li>
<li><b>Colaboraciones con otros profesionales</b> que atienden al mismo cliente sin competir contigo: un fotógrafo y una diseñadora, por ejemplo.</li>
<li><b>Una muestra de tu trabajo,</b> aunque sea un caso de prueba, diciendo que lo es. Nada de opiniones inventadas.</li></ul>
<h2>Un plan de siete días</h2>
<ol>
<li><b>Día 1:</b> escribe en una frase qué haces y para quién.</li>
<li><b>Día 2:</b> haz la lista de 20 personas.</li>
<li><b>Día 3:</b> prepara el mensaje y pruébalo en voz alta: si suena raro, cámbialo.</li>
<li><b>Día 4:</b> escribe a cinco personas, una a una y con su motivo real.</li>
<li><b>Día 5:</b> escribe a otras cinco y responde a quien haya contestado.</li>
<li><b>Día 6:</b> concreta con quien muestre interés: qué incluye, precio y plazo, por escrito.</li>
<li><b>Día 7:</b> envía un único seguimiento a quien no contestó y apunta qué has aprendido.</li></ol>
<p>No garantiza un cliente en una semana. Sí que al final sabrás qué mensajes funcionan y a quién te conviene escribir.</p>
<h2>Después del primer sí</h2>
<ul><li>Deja por escrito qué incluye, el precio y el plazo.</li><li>Cumple lo pequeño.</li><li>Pregunta qué mejorarías y si conoce a alguien más.</li>
<li>Pide permiso, por escrito, antes de enseñar el resultado o su nombre.</li></ul>
<p>Si ese primer encargo se cobra, repasa <a href="cuando-darse-de-alta-como-autonomo.html">cuándo darte de alta</a> antes de emitir la factura.</p>""",
    "faq": [("¿Cómo consigo el primer cliente en plataformas como Fiverr o Workana?", "Ofrece un servicio muy concreto, con un ejemplo de tu trabajo. Lee antes las condiciones y comisiones de cada plataforma."),
            ("¿Trabajo gratis para conseguirlo?", "Si haces una prueba, que sea corta, acordada por escrito y con algo a cambio, como permiso para enseñar el resultado."),
            ("¿Cómo consigo clientes como freelance si no tengo experiencia?", "Con un caso de prueba bien hecho y contado con honestidad, un servicio muy concreto y las personas que ya te conocen. La experiencia previa ayuda, pero una oferta clara y un primer encargo pequeño pesan más."),
            ("¿Cuánto tengo que esperar a que contesten?", "No hay un plazo fijo. Un mensaje de seguimiento pasados unos días suele bastar; si sigue sin respuesta, déjalo y pasa a la siguiente persona.")],
    "fuentes": [LSSI],
},

# ---------------------------------------------------------------- 5. prompts
"prompts-de-ia-para-emprendedores": {
    "titulo": "Prompts de ChatGPT para emprendedores: 15 ejemplos",
    "desc": "15 prompts de IA para emprendedores principiantes (ChatGPT, Claude, Gemini, Copilot): de aclarar tu idea a escribir tu oferta, y cómo revisarlos.",
    "intro": "Un buen prompt dice quién eres, qué quieres, para quién es y en qué formato lo necesitas. Sirve en ChatGPT, Claude, Gemini o Copilot. La respuesta es un borrador, no un dato comprobado: estos quince están ordenados por fases para que los copies y cambies lo que va entre corchetes.",
    "fecha": FECHA3,
    "cuerpo": """
<h2>Primero, tu contexto</h2>
<p class="formula">Soy [tu situación]. Quiero ofrecer [qué] a [quién] en [dónde]. Tengo [horas] a la semana y [presupuesto]. Respóndeme en español de España y sin exagerar.</p>
<p>Pégalo al principio de cada conversación. Ahorra explicarte cada vez y evita respuestas pensadas para otro país o para una gran empresa.</p>
<h2>Fase 1 · Aclarar la idea</h2>
<h3>1. Aclararla con preguntas</h3><p class="formula">Antes de darme consejos, hazme cinco preguntas, de una en una, para entender mi idea: [idea].</p>
<h3>2. Encontrar lo que supones</h3><p class="formula">Haz una lista de lo que tendría que ser verdad para que esta idea funcione y ordénala de más a menos arriesgado: [idea].</p>
<h3>3. Ver qué alternativas existen</h3><p class="formula">¿Cómo resuelve hoy este problema una persona como [cliente]? Incluye no hacer nada, hacerlo a mano y contratar a alguien. No inventes nombres de empresas: si no estás seguro, dilo. Problema: [problema].</p>
<h3>4. Probar con una sola persona</h3><p class="formula">Propón tres formas de probar esta idea esta semana con una sola persona, sin gastar dinero y sin programar nada: [idea].</p>
<h2>Fase 2 · Preparar las conversaciones</h2>
<h3>5. Escribir preguntas abiertas</h3><p class="formula">Escribe cinco preguntas abiertas sobre hechos pasados para hablar con [tipo de persona] sobre [problema]. No menciones mi solución.</p>
<h3>6. Corregir preguntas que inducen la respuesta</h3><p class="formula">Revisa estas preguntas y marca las que inducen la respuesta o piden opinión sobre el futuro. Reescríbelas sobre hechos pasados: [tus preguntas].</p>
<h3>7. Ordenar tus notas</h3><p class="formula">Estas son mis notas de [n] conversaciones, sin nombres. Sepáralas en hechos, opiniones y peticiones. No concluyas si hay demanda: solo ordena. [notas]</p>
<h3>8. Llevarte la contraria</h3><p class="formula">Dame las tres razones más fuertes por las que esto podría no funcionar y cómo comprobar cada una sin gastar dinero.</p>
<h2>Fase 3 · Escribir la oferta</h2>
<h3>9. La frase de propuesta de valor</h3><p class="formula">Reescribe esta propuesta en una frase con este molde: ¿[problema]? [lo que hago], en [plazo], para que [resultado]. No prometas ventas ni resultados que no controlo: [texto].</p>
<h3>10. Revisar tu oferta</h3><p class="formula">Lee esta oferta como si fueras [cliente]. Dime qué no entiendes y qué promesa no te crees: [oferta].</p>
<h3>11. Qué incluye y qué no</h3><p class="formula">Redacta, en lenguaje sencillo, qué incluye y qué no incluye este servicio para evitar malentendidos con los extras: [servicio].</p>
<h3>12. Revisar tu cuenta de tarifa</h3><p class="formula">Ayúdame a revisar mi tarifa mínima por hora con estos datos: [ganancia deseada, cuota, gastos, horas facturables]. Muéstrame la cuenta paso a paso y marca qué datos he supuesto yo. La cuota la comprobaré en el simulador oficial.</p>
<h2>Fase 4 · Vender</h2>
<h3>13. Un mensaje corto</h3><p class="formula">Escribe tres versiones de un mensaje de WhatsApp de tres líneas para ofrecer [servicio] a [alguien que me conoce]. Tono cercano, sin presión, sin exagerar y con una forma fácil de decir que no.</p>
<h3>14. Responder a «¿cuánto cuesta?»</h3><p class="formula">Un cliente me pregunta cuánto cuesta [servicio] sin dar detalles. Escribe una respuesta que haga dos preguntas para ajustar el alcance y diga desde cuánto parte el precio.</p>
<h3>15. Un extra que no estaba en el acuerdo</h3><p class="formula">Un cliente pide un extra que no estaba en la oferta. Escribe una respuesta amable que explique qué incluye el acuerdo, ofrezca el extra con su precio y mantenga la buena relación.</p>
<h2>De un prompt genérico a uno que sirva</h2>
<div class="tabla"><table><tr><th>Genérico</th><th>Con contexto</th></tr>
<tr><td>Escríbeme una oferta de servicios.</td><td>Soy fotógrafo y empiezo ahora. Escribe una oferta de una página para bares de barrio que quieren mejorar las fotos de su carta. Incluye qué incluye y qué no, plazo y precio orientativo con un hueco para rellenar. Sin prometer más clientes.</td></tr></table></div>
<p>La segunda versión da un oficio, un público, un formato y una restricción. La respuesta seguirá siendo un borrador, pero un borrador del que puedes partir.</p>
<h2>Revisa antes de usar</h2>
<ul><li>Comprueba cifras, leyes y nombres en la fuente original.</li><li>No pegues datos personales de clientes: quita nombres, teléfonos y correos de las notas.</li><li>Reescribe con tu voz.</li><li>Si la IA da razón a todo lo que dices, pídele lo contrario (prompts 8 y 10).</li></ul>
<h2>Cuándo no usar la IA</h2>
<p>No sustituye hablar con personas que tengan el problema: una respuesta generada no es una prueba de demanda. Y para impuestos, contratos o salud, úsala solo como borrador y confirma con un profesional. Más en <a href="validar-una-idea-de-negocio-con-ia.html">validar una idea de negocio con IA</a>.</p>""",
    "faq": [("¿Hace falta la versión de pago?", "Para estos ejemplos, no. Las versiones gratuitas tienen límites de uso que cambian con el tiempo."),
            ("¿Puede la IA hacerme el plan de negocio?", "Puede redactar un borrador, pero se inventa datos con facilidad. Las cifras del mercado, los clientes y los costes tienes que comprobarlos tú."),
            ("¿Funcionan igual en ChatGPT, Claude, Gemini y Copilot?", "Son prompts generales y sirven en todos, aunque cada asistente responde distinto. Pruébalos en el que uses y ajusta el tono si hace falta."),
            ("¿Qué hago si la respuesta es genérica?", "Añade contexto: quién eres, para quién es, en qué ciudad y qué ya has probado. Cuanto más concreto el encargo, menos genérica la respuesta.")],
    "fuentes": [ANTHROPIC, OPENAI, MICROSOFT],
},

# ---------------------------------------------------------------- 6. validar
"como-validar-una-idea-de-negocio": {
    "desc": "Cómo validar una idea de negocio sin gastar dinero: pasos, un ejemplo de conversación, qué señales cuentan y cuándo seguir, ajustar o parar.",
    "fecha": FECHA3,
    "cuerpo": """
<h2>Los pasos</h2>
<ol>
<li><b>Escribe qué quieres comprobar.</b> Una sola cosa, la que más riesgo tiene.</li>
<li><b>Elige a quién preguntar.</b> Personas que vivan el problema, no quien más te quiera.</li>
<li><b>Pide 10 minutos.</b> Di la verdad: estás aprendiendo y no vas a vender nada.</li>
<li><b>Pregunta por el pasado.</b> «Cuéntame la última vez que te pasó». Tienes <a href="preguntas-para-validar-una-idea-de-negocio.html">25 preguntas</a> para elegir.</li>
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
<h2>Ejemplo de una conversación</h2>
<p class="ejemplo"><b>Ejemplo inventado:</b> quieres ofrecer ayuda para mantener al día la ficha de Google de pequeños comercios. Hablas con la dueña de una panadería.</p>
<div class="tabla"><table><tr><th>Tú</th><th>Ella</th></tr>
<tr><td>Cuéntame cómo llevas lo de aparecer en Google.</td><td>Me hicieron una ficha hace años y no la he vuelto a tocar.</td></tr>
<tr><td>¿Cuándo fue la última vez que alguien llamó por algo que vio ahí?</td><td>Hace un mes, preguntaron el horario de agosto y lo tenía mal.</td></tr>
<tr><td>¿Qué pasó?</td><td>Fueron un lunes y estaba cerrado. Se lo expliqué por teléfono, pero ya.</td></tr>
<tr><td>¿Qué has hecho para arreglarlo?</td><td>Nada. No sé ni cómo se entra.</td></tr></table></div>
<p><b>Cómo se lee.</b> Hay un caso reciente y concreto (el horario mal) y una consecuencia (un cliente que no entró). Es una señal buena. Pero no ha intentado resolverlo ni ha gastado tiempo o dinero en ello, así que la urgencia es media, no alta. Conclusión: el problema existe en esta persona; antes de seguir, habla con más gente y comprueba si alguien ya ha pagado por arreglarlo.</p>
<h2>Cinco preguntas para puntuar cada conversación</h2>
<ol>
<li>¿Contó un caso reciente y concreto, sin que se lo pusieras en la boca?</li>
<li>¿Ya intentó resolverlo?</li>
<li>¿Le costó tiempo o dinero?</li>
<li>¿Aceptó o te ofreció un siguiente paso?</li>
<li>¿Te presentó a alguien con el mismo problema?</li></ol>
<p>Cuenta los síes de cada conversación. No es un método científico: sirve para comparar tus conversaciones entre sí y no dejarte llevar por la simpatía de una persona.</p>
<h2>Tres niveles de compromiso</h2>
<ul>
<li><b>Tiempo:</b> acepta otra conversación o probar un borrador.</li>
<li><b>Reputación:</b> te presenta a alguien o te deja contar su caso.</li>
<li><b>Dinero:</b> reserva, paga una señal o hace un pedido. Es la señal más fuerte, pero cobrar tiene obligaciones: mira <a href="cuando-darse-de-alta-como-autonomo.html">cuándo darte de alta</a> antes.</li></ul>
<h2>Dónde encontrar a las personas</h2>
<ul><li>Tu lista de conocidos y los conocidos de tus conocidos.</li>
<li>Comunidades y grupos donde ya se queja la gente de ese problema, respetando sus normas.</li>
<li>Comercios y profesionales locales, si tu servicio es para ellos.</li></ul>
<h2>Errores que más se repiten</h2>
<ul><li>Hablar de tu solución antes de entender el problema.</li>
<li>Preguntar solo a quien te quiere.</li>
<li>Tomar un «me interesa» como una venta.</li>
<li>Hacer una sola conversación y decidir.</li>
<li>Pedirle a una IA que conteste como si fuera tu cliente: <a href="validar-una-idea-de-negocio-con-ia.html">una respuesta simulada no es una prueba</a>.</li></ul>
<h2>Qué hacer después: seguir, ajustar o parar</h2>
<div class="tabla"><table><tr><th>Lo que has visto</th><th>Decisión</th><th>Siguiente paso</th></tr>
<tr><td>Varias personas cuentan un caso reciente y ya intentaron resolverlo</td><td>Seguir</td><td>Más conversaciones con el mismo perfil o una prueba pequeña de compromiso (tiempo o dinero).</td></tr>
<tr><td>El problema existe, pero en otro perfil o con otra urgencia de la que pensabas</td><td>Ajustar</td><td>Cambia el cliente o el problema y vuelve a hablar con tres personas nuevas.</td></tr>
<tr><td>Nadie reconoce el problema o nadie ha hecho nada por resolverlo</td><td>Parar o cambiar</td><td>Guarda lo aprendido y prueba otra idea: has gastado una semana, no un año.</td></tr></table></div>
<h2>Y si mi idea es digital u online</h2>
<p>Se valida igual: primero el problema, con personas. Después puedes hacer una prueba pequeña a mano, como ofrecer el servicio a una persona antes de programar nada. Si vas a enseñar una página con un botón de «comprar» que todavía no funciona, di claramente que aún no está disponible: no vale hacer creer a alguien que puede comprar algo que no existe.</p>
<h2>Cuántas conversaciones hacen falta</h2>
<p>No hay un número mágico. Tres bien hechas sirven para empezar: ver si el problema existe para alguien y aprender cómo lo cuenta. No dicen cuánta gente lo tiene ni si pagará. Como regla orientativa para principiantes (no es un método científico):</p>
<ul><li>Si ninguna de las tres te cuenta un caso reciente, cambia de problema o de persona.</li>
<li>Si una sí, concreta más el perfil y habla con otras tres.</li>
<li>Si dos o tres sí, y alguien ya intentó resolverlo, sigue con más conversaciones o una prueba pequeña de compromiso.</li></ul>""",
    "faq_extra": [("¿Cuánto se tarda en validar una idea?", "Una semana para las primeras conversaciones y otra para decidir qué haces con ellas. Si no consigues hablar con nadie en dos semanas, es una señal por sí misma: busca dónde se junta esa gente."),
                  ("¿Qué hago si la idea no sale validada?", "Cambiar de idea o de cliente en una semana es mucho más barato que hacerlo en un año. Con lo que has oído puedes ajustar el problema o la persona y volver a probar.")],
    "fuentes": [MOM, YC, NNG],
},

# ---------------------------------------------------------------- autónomo: responde la pregunta al principio
"cuando-darse-de-alta-como-autonomo": {
    "antes": """
<h2>¿Puedo facturar sin ser autónomo?</h2>
<p>En general, no de forma habitual. No hay una cifra de ingresos por debajo de la cual puedas facturar sin darte de alta: lo que cuenta es si la actividad es habitual, personal, directa y con ánimo de lucro. Un cobro suelto también hay que facturarlo y declararlo. Según las referencias que hemos consultado, ni siquiera estar por debajo del salario mínimo te exime del alta; la excepción clara que mencionan es la de quien cobra una pensión de jubilación contributiva. Esto es orientación general: pregunta por tu caso a un gestor o en un Punto de Atención al Emprendedor antes de cobrar.</p>
""",
    "faq_extra": [("¿Puedo facturar sin ser autónomo?", "En general no, si la actividad es habitual. No existe un umbral de ingresos que te libre del alta, y un cobro puntual también hay que facturarlo y declararlo. Consulta tu caso con un gestor antes de cobrar.")],
    "fecha": FECHA3,
},
}


def aplicar(guias):
    """Aplica AMPLIADAS a las guías existentes y añade las páginas nuevas (guias4.py)."""
    from guias4 import NUEVAS4
    for g in guias:
        o = AMPLIADAS.get(g["slug"])
        if not o:
            continue
        o = dict(o)
        antes, despues = o.pop("antes", ""), o.pop("despues", "")
        faq_extra, fuentes_extra = o.pop("faq_extra", []), o.pop("fuentes_extra", [])
        g.update(o)
        g["cuerpo"] = antes + g["cuerpo"] + despues
        g["faq"] = list(g["faq"]) + faq_extra
        g["fuentes"] = list(g["fuentes"]) + fuentes_extra
    return guias + NUEVAS4
