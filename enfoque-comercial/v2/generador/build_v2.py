# Construye gen_v2.py a partir del motor de v1/generador/gen_animada.py (CSS y JS) con el cuerpo nuevo de la versión 2.
# Uso: python3 -I build_v2.py   (escribe gen_v2.py junto a este archivo)
import os, re
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "..", "..", "v1", "generador", "gen_animada.py"), encoding="utf-8").read()

LOGO = '<img class="logo" src="%%LOGO%%" alt="Tech and Solve">'
def slide(k, title, body, extra=""):
    return f'<section class="s"{extra}>\n  {LOGO}\n  <p class="k r">{k}</p>\n  <h2 class="r" style="--d:.15s">{title}</h2>\n{body}\n</section>\n\n'

V = '<span class="ev v">Verificado</span>'
O = '<span class="ev o">Observado</span>'
H = '<span class="ev h">Hipótesis</span>'
P = '<span class="ev p">Por validar</span>'
PEND = '<span class="tag p">Pendiente</span>'

S = []
# 1 Portada
S.append('''<section class="s cover" style="padding:5cqw 6cqw 5.5cqw">
  <img class="clg r" style="--d:.1s" src="%%LOGO%%" alt="Tech and Solve">
  <div class="grow" style="justify-content:center">
    <p class="k r" style="--d:.3s;font-size:1.2cqw">Propuesta de enfoque comercial · Versión 2</p>
    <h1 class="r" style="--d:.6s;font-size:5.6cqw;line-height:1.3;font-weight:700;max-width:80cqw;margin-bottom:1.6cqw">Un nuevo modelo para <span class="hl">seguir siendo competitivos</span></h1>
    <div class="bar2 r" style="--d:1s"></div>
    <p class="sub r" style="--d:1.3s">Dos modelos, dos éxitos: primero costo, después dominio</p>
  </div>
  <div class="cf r" style="--d:1.7s"><span>Tech and Solve · Enfoque comercial<br>Documento de uso interno</span><span style="text-align:right">Noviembre de 2026<br>Confidencial</span></div>
</section>

''')

# 2 Resumen
S.append(slide("Resumen", "Dos modelos, dos éxitos: <em>primero costo, después dominio</em>",
'''  <div class="grow"><div class="row c3">
    <div class="card win r" style="--d:.5s"><div class="t">Fase 1 · Costo</div><ul><li>Equipos compactos con harness.</li><li>IA incluida en el servicio, sin cobrarla aparte.</li><li>Todo el equipo trabajando con IA.</li></ul></div>
    <div class="card r" style="--d:1s"><div class="t">Fase 2 · Dominio</div><ul><li>Gobierno de un campo de conocimiento del cliente: IA en Viva y, según el cliente, arquitectura, seguridad u otro.</li><li>Harness de conocimiento y talento comercial y técnico por cliente.</li></ul></div>
    <div class="card hot r" style="--d:1.5s"><div class="t">El objetivo</div><ul><li><b>No es ganar más.</b></li><li>Es un costo más competitivo y reinvertir el margen en crecer con nuevos servicios.</li></ul></div>
  </div>
  <p class="line r" style="--d:2.2s">Cada fase se mide por separado: <em>una no depende de la otra</em>.</p></div>'''))

# 3 Mercado
S.append(slide("El mercado", "Cada competidor <em>eligió su camino</em>",
'''  <div class="grow">
  <table class="tb r" style="--d:.4s"><thead><tr><th>Competidor</th><th>Camino que elige</th><th>Cómo juega</th></tr></thead><tbody>
    <tr><td>NTT DATA</td><td>Dominio</td><td>Eligió la IA como dominio: como todo usa IA, al dominarla domina todo en el cliente. Hermético. Claude para su equipo '''+O+'''. Ingresos de ¥5,0 billones (año fiscal a marzo de 2026) '''+V+'''</td></tr>
    <tr><td>SETI</td><td>Costo</td><td>Compite por costo para quedarse con proyectos; si uno abre puertas, sacrifica su ganancia. No traslada la IA al cliente '''+O+'''</td></tr>
    <tr><td>Ezy</td><td>Calidad y hermetismo</td><td>Costoso, con calidad. Lo que vende, nadie más lo modifica. GitHub Copilot; el cliente no ve su costo '''+O+'''</td></tr>
    <tr class="us"><td>Tech and Solve</td><td>Calidad en el servicio</td><td>Como Ezy, apostamos por la calidad, pero no somos herméticos ni controlamos el dominio del cliente: le entregamos todo y no nos quedamos con contexto. Sin IA para desarrolladores; reactivos</td></tr>
  </tbody></table>
    <p class="fine r" style="--d:1.8s;margin-top:.6cqw">Observado: relato de Tech and Solve, sin respaldo público. Verificado: fuente oficial.</p></div>'''))

# 4 Dos modelos
S.append(slide("Cómo lo ordenamos", "Dos modelos a los que <em>tenemos que migrar</em>",
'''  <div class="grow">
  <table class="tb r" style="--d:.4s"><thead><tr><th></th><th>Fase 1 · Costo</th><th>Fase 2 · Dominio</th></tr></thead><tbody>
    <tr><td>Qué es</td><td>Equipos compactos full stack con harness. IA incluida en el servicio, sin cobrarla aparte.</td><td>Servicio de gobierno de un campo de conocimiento del cliente, con harness de conocimiento y talento comercial y técnico por cliente.</td></tr>
    <tr><td>Qué se gana</td><td>Un costo más competitivo y todo el equipo trabajando con IA, al nivel de la competencia.</td><td>Ser el defensor y quien domina ese campo en el cliente, como NTT DATA lo es con la IA en SURA.</td></tr>
    <tr><td>Por qué migrar</td><td>Sin esto competimos por costo en desventaja.</td><td>Sin esto otro ocupa el espacio y se queda con el cliente.</td></tr>
    <tr><td>Cómo se mide</td><td>Proyectos cortos con menos personas: alcance, plazo y costo.</td><td>Un plan propio, versión 2, por diseñar.</td></tr>
  </tbody></table>
  <p class="line r" style="--d:1.2s;font-size:1.8cqw">No es ganar más: es <em>costo competitivo y reinvertir el margen</em> en nuevos servicios.</p>
  <p class="fine r" style="--d:1.6s;margin-bottom:2.5cqw">Fase 2 aplica a cualquier campo: gobierno de IA, de arquitectura o de seguridad, según el cliente. En Viva, la IA.</p></div>'''))

# 5 Giro
S.append('''<section class="s" data-tl="shift">
  '''+LOGO+'''
  <p class="k r">Fase 1 · El nuevo modelo</p>
  <h2 class="r" style="--d:.15s">Dos personas senior <em>con harness</em>, en lugar de cinco roles</h2>
  <div class="grow">
    <div class="team" id="t52">
      <div class="fig keep"><div class="ic">%%SVG%%</div><div class="rl">Líder técnico</div><div class="cs">%%LT%%</div><div class="bd">Claude Ultra · US$200</div></div>
      <div class="fig" id="g1"><div class="ic">%%SVG%%</div><div class="rl">Desarrollador</div><div class="cs">%%DEV%%</div></div>
      <div class="fig" id="g2"><div class="ic">%%SVG%%</div><div class="rl">DevOps</div><div class="cs">%%DEVOPS%%</div></div>
      <div class="fig" id="g3"><div class="ic">%%SVG%%</div><div class="rl">Scrum Master</div><div class="cs">%%SM%%</div></div>
      <div class="fig keep"><div class="ic">%%SVG%%</div><div class="rl">QA</div><div class="cs">%%QA%%</div><div class="bd">Claude Max · US$100</div></div>
    </div>
    <div class="harn r" style="--d:.5s"><b>Harness</b> · la práctica de desarrollo con IA: skills de entrega (desarrollo, DevOps, pruebas). La IA va incluida en el servicio, sin línea aparte para el cliente</div>
    <div class="total" style="margin-top:1.2cqw"><div class="lab">Un mes de desarrollo end-to-end</div><div class="big" id="tot5">%%T5C%%</div><div style="margin-top:1.2cqw"><span class="pill" id="pill5">−%%SAVEPCTC%%&nbsp;%</span></div></div>
    <p class="fine r" style="--d:.6s;text-align:center;max-width:82cqw;margin:0 auto">Ya lo hicimos en Pago programado de la TUA: líder técnico al 100 % y tester al 50 %, 5 semanas, USD 19.974 fijo. El porcentaje es una ilustración con tarifas por confirmar y la premisa de igual alcance. <span class="ev p">Por validar</span></p>
  </div>
</section>

''')

# 6 Punto de equilibrio
S.append(slide("Fase 1 · La premisa tiene margen de error", "Aunque el equipo compacto tarde más, conviene <em>hasta %%BREAKC%% meses</em>",
'''  <div class="grow">
    <div class="r" style="--d:.5s;font-size:1.5cqw;margin-bottom:1cqw">Plazo del equipo compacto: <b id="mo" style="color:var(--c)">1,0 mes</b></div>
    <div class="r" style="--d:.6s"><input type="range" id="sl1" min="1" max="3" step="0.1" value="1"></div>
    <div class="r" style="--d:.8s;margin-top:1.4cqw">
      <div class="bl"><span>Equipo de 5 · 1 mes</span><b>%%T5C%%</b></div><div class="bar"><i style="width:100%;background:#7a5be0"></i></div>
      <div class="bl"><span>Equipo compacto · <span id="mo2">1,0</span> mes(es), con licencias</span><b id="v2">%%T2C%%</b></div><div class="bar"><i id="b2" style="width:42%;background:var(--c)"></i></div>
    </div>
    <div class="verd r" id="verd1" style="--d:1s"></div>
    <p class="fine r" style="--d:1.1s">Cálculo sobre costo, con tarifas internas por confirmar. Es el margen que da la premisa: la apuesta no depende de que el plazo sea igual, sino de que no pase de este punto. El piloto lo mide. <span class="ev p">Por validar</span></p>
  </div>'''))

# 7 Fase 2 dominio
S.append(slide("Fase 2 · Dominio", "Lo que hizo NTT DATA en SURA, <em>aplicado a cualquier campo</em> del cliente",
'''  <div class="grow"><div class="row c2" style="grid-template-columns:1.1fr 1fr">
    <div class="card r" style="--d:.5s"><div class="t">SURA · lo que vimos '''+O+'''</div>
      <ul><li>NTT DATA creó IA First para dominar toda iniciativa de IA de SURA, y lo usó como argumento para que trabajaran solo con ellos.</li><li>Su harness trae la arquitectura y los lineamientos de IA: un arquitecto recién llegado hacía propuestas muy asertivas desde el primer día.</li><li><b>No peleó por un proyecto: peleó por el dominio de la IA.</b></li></ul></div>
    <div style="display:flex;flex-direction:column;gap:1.2cqw">
      <div class="card hot r" style="--d:1.1s"><div class="t">Viva · IA '''+H+'''</div><p>El cliente no tiene conocimiento en IA y está empezando. NTT DATA podría estar intentando quedarse con ese espacio.</p></div>
      <div class="card win r" style="--d:1.6s"><div class="t">Otro cliente, otro campo</div><p>Dudas de arquitectura: gobierno de arquitectura. Dudas de seguridad: gobierno de seguridad.</p></div>
    </div>
  </div>
  <p class="line r" style="--d:2.2s">Un gobierno de conocimiento por cliente, <em>según lo que necesite</em>.</p></div>'''))

# 8 Estructura con el cliente
S.append(slide("Fase 2 · Cómo se construye", "Una estructura distinta: <em>comercial y técnica, junto al cliente</em>",
'''  <div class="grow">
    <div class="k r" style="--d:.4s;margin-bottom:.6cqw">Con el cliente, siempre · fuera del servicio prestado</div>
    <div class="row c2 r" style="--d:.5s">
      <div class="card win"><div class="t">Talento comercial</div><p>Negocia, proyecta y abre oportunidades. Siempre con el cliente.</p></div>
      <div class="card win"><div class="t">Contraparte técnica</div><p>Ve al cliente completo, no solo un proyecto.</p></div>
    </div>
    <p class="r" style="--d:1.2s;margin:1.2cqw 0;font-size:1.4cqw;color:var(--c);font-weight:600;text-align:center">Juntos identifican oportunidades, apoyados en el harness de conocimiento del cliente</p>
    <div class="k r" style="--d:1.6s;margin-bottom:.6cqw">En la ejecución</div>
    <div class="row r" style="--d:1.7s;grid-template-columns:2fr 1fr">
      <div class="card"><div class="t">Talento full stack</div><p>Equipos compactos con sistemas agénticos y harness (Fase 1).</p></div>
      <div class="card hot"><div class="t">Equipo transversal</div><p>Capacita en el harness y lo mejora con cada cliente.</p></div>
    </div>
    <p class="fine r" style="--d:2.4s">Quien pasa a ser netamente operativo pierde la visión de negocio: por eso estos roles se separan de la ejecución. Hoy, el apoyo transversal (por ejemplo, el líder de calidad en PUI) no se cobra a ningún proyecto.</p>
  </div>'''))

# 9 Fase 2 medición
S.append(slide("Fase 2 · Cómo se mide", "El dominio se mide aparte y <em>necesita su propio plan</em>",
'''  <div class="grow"><div class="row c2">
    <div class="card win r" style="--d:.5s"><div class="t">Indicadores candidatos '''+H+'''</div>
      <ul><li>Propuestas proactivas que genera el harness y cuántas acepta el cliente.</li><li>Parte de las iniciativas del campo que pasan por nosotros.</li><li>Que el cliente nos consulte antes de decidir en ese campo.</li><li>Servicios nuevos contratados con ese cliente.</li></ul></div>
    <div class="card r" style="--d:1.1s"><div class="t">Qué debe traer el plan de la Fase 2 '''+PEND+'''</div>
      <ul><li>Campo elegido por cliente.</li><li>Harness de conocimiento: fuentes, datos y permisos autorizados.</li><li>Equipo comercial y técnico por cliente.</li><li>Metas, plazos e inversión.</li><li>Un servicio que no sea hermético: el cliente conserva el dominio de lo que le entregamos.</li></ul></div>
  </div>
  <p class="line r" style="--d:1.9s">La Fase 1 se valida con un proyecto corto. <em>La Fase 2 se valida con su propio plan.</em></p></div>'''))

# 7 Caso de negocio
S.append(slide("Reinversión", "El objetivo no es ganar más: <em>el margen se reinvierte</em> en crecer con nuevos servicios",
'''  <div class="grow">
    <div class="row c3 r" style="--d:.4s">
      <div><div class="sl-l">Personas para nuevos servicios (gobiernos, cliente, equipo transversal): <b id="sv3" style="color:var(--c)">3</b></div><input type="range" id="sl3" min="0" max="8" step="1" value="3"></div>
      <div><div class="sl-l">Proyectos compactos en paralelo: <b id="sv4" style="color:var(--c)">2</b></div><input type="range" id="sl4" min="0" max="6" step="1" value="2"></div>
      <div><div class="sl-l">Parte del ahorro que se reinvierte: <b id="sv5" style="color:var(--c)">100 %</b></div><input type="range" id="sl5" min="0" max="100" step="10" value="100"></div>
    </div>
    <div class="row c3 r" style="--d:.9s;margin-top:1.6cqw">
      <div class="card"><div class="t">Ahorro mensual que se reinvierte</div><div class="big" style="font-size:2.8cqw;color:var(--c)" id="og">$0</div></div>
      <div class="card"><div class="t">Costo mensual del equipo a sumar</div><div class="big" style="font-size:2.8cqw" id="oc">$0</div></div>
      <div class="card" id="ocard"><div class="t">Balance mensual</div><div class="big" style="font-size:2.8cqw" id="ob">$0</div></div>
    </div>
    <div class="verd r" id="ov" style="--d:1.2s"></div>
    <p class="fine r" style="--d:1.4s">Ilustración con la Fase 1: usa el ahorro de costo por proyecto compacto (%%NETC%% al mes, con la premisa por validar) y el valor mensual del líder técnico (%%LT%%) como referencia del costo de cada persona. No incluye ingresos por contratos nuevos, que es lo que se busca. El costo real del equipo y la inversión de arranque: con Finanzas. <span class="ev p">Por validar</span></p>
  </div>'''))

# 9 Personas
S.append(slide("Las personas", "Un plan para que <em>nuestra gente</em> pueda ejercer varios roles",
'''  <div class="grow"><div class="row c2" style="grid-template-columns:1.2fr 1fr">
    <div style="display:flex;flex-direction:column;gap:1.3cqw">
      <div class="step r" style="--d:.4s"><div class="n">1</div><div><h3>Diagnóstico</h3><p>Qué sabe hoy cada persona de desarrollo, DevOps y pruebas.</p></div></div>
      <div class="step r" style="--d:.8s"><div class="n">2</div><div><h3>Capacitación y herramientas</h3><p>Licencias extendidas, harness y formación.</p></div></div>
      <div class="step r" style="--d:1.2s"><div class="n">3</div><div><h3>Rutas de rol</h3><p>Full stack para ejecutar, contraparte técnica y talento comercial.</p></div></div>
      <div class="step r" style="--d:1.6s"><div class="n">4</div><div><h3>Soporte continuo</h3><p>Un equipo transversal que capacita y orienta.</p></div></div>
    </div>
    <div class="card hot r" style="--d:2s"><div class="t">Decisiones de dirección '''+PEND+'''</div>
      <p><b>¿Qué pasa con quien no llega al nivel?</b></p>
      <ul><li>Más plazo con acompañamiento.</li><li>Roles que siguen siendo necesarios: operación, soporte y QA.</li><li>Incorporar talento full stack al crecer, con el margen adicional.</li></ul>
      <p class="fine" style="margin-top:.8cqw">Plazos, responsables y criterios: por definir.</p></div>
  </div></div>'''))

# 10 Riesgos
S.append(slide("Riesgos", "Los riesgos que vemos y <em>cómo los mitigamos</em>",
'''  <div class="grow">
  <table class="tb r" style="--d:.4s"><thead><tr><th>Riesgo</th><th>Mitigación propuesta</th><th>Estado</th></tr></thead><tbody>
    <tr><td>Datos del cliente</td><td>Usar solo lo que el contrato autoriza por escrito, con el harness separado por cliente y revisión legal antes de empezar.</td><td>'''+P+'''</td></tr>
    <tr><td>Dependencia de la herramienta</td><td>Harness portable entre modelos, licencias empresariales y un proveedor alterno identificado.</td><td>'''+H+'''</td></tr>
    <tr><td>Dependencia de pocas personas</td><td>Conocimiento en el harness, parejas de líder técnico y QA, y documentación al día.</td><td>'''+H+'''</td></tr>
    <tr><td>Calidad con menos revisión</td><td>QA dedicado, pruebas automatizadas en el pipeline y criterios de aceptación con el cliente.</td><td>'''+H+'''</td></tr>
    <tr><td>Alcance</td><td>El equipo compacto aplica a proyectos pequeños end-to-end; los grandes siguen con equipos más amplios.</td><td><span class="ev v">Definido</span></td></tr>
  </tbody></table></div>'''))

# 13 Piloto
S.append(slide("Cómo probamos la Fase 1", "Un proyecto corto con <em>menos personas</em>",
'''  <div class="grow">
  <table class="tb r" style="--d:.4s"><thead><tr><th>Criterio</th><th>Éxito si…</th></tr></thead><tbody>
    <tr><td>Alcance</td><td>Entrega lo mismo que un equipo de 5, aceptado por el cliente.</td></tr>
    <tr><td>Plazo</td><td>No pasa de %%BREAKC%% veces el plazo del equipo de 5, el punto de equilibrio de costo.</td></tr>
    <tr><td>Costo</td><td>Cuesta menos que el equipo de 5, medido con tarifas reales.</td></tr>
    <tr><td>Calidad</td><td>Defectos y aceptación al nivel del equipo de 5 (umbral por definir).</td></tr>
    <tr><td>IA</td><td>Va incluida en el servicio, sin línea aparte para el cliente, y todo el equipo trabaja con ella.</td></tr>
  </tbody></table>
  <div class="row c2 r" style="--d:1.2s;margin-top:1.4cqw">
    <div class="card"><div class="t">Al final del piloto</div><p>Se decide: escalar, ajustar o detener. Proyecto, duración, presupuesto y responsables: '''+PEND+'''</p></div>
    <div class="card hot"><div class="t">La Fase 2 va aparte</div><p>No depende de este piloto. Se diseña con su propio plan y sus propias metas.</p></div>
  </div></div>'''))

# 14 Decisión
S.append(slide("Lo que pedimos", "Tres decisiones para <em>empezar a migrar</em>",
'''  <div class="grow">
    <div class="row c3">
      <div class="step r" style="--d:.5s"><div class="n">1</div><div><h3>Aprobar la Fase 1 y su piloto</h3><p>Equipos compactos con harness y IA incluida en el servicio, con presupuesto y criterios de éxito definidos antes de empezar.</p></div></div>
      <div class="step r" style="--d:.9s"><div class="n">2</div><div><h3>Encargar el plan de la Fase 2</h3><p>Versión 2 del plan: gobierno de conocimiento, empezando por IA en Viva, con harness de conocimiento y estructura comercial y técnica.</p></div></div>
      <div class="step r" style="--d:1.3s"><div class="n">3</div><div><h3>Asignar responsables</h3><p>Reglas de datos del cliente con Legal, y el plan de personas con Talento.</p></div></div>
    </div>
    <div class="row c2 r" style="--d:1.8s;margin-top:2cqw">
      <div class="card win"><div class="t">Cómo se financia</div><p>El objetivo no es ganar más: es un costo más competitivo y reinvertir el margen en crecer con nuevos servicios.</p></div>
      <div class="card hot"><div class="t">Fecha de decisión</div><p>Por definir. La IA en Viva apenas empieza: cada mes cuenta. '''+PEND+'''</p></div>
    </div>
  </div>'''))

# 13 Anexo evidencia
S.append(slide("Anexo", "Qué sabemos, qué observamos y <em>qué falta validar</em>",
'''  <div class="grow">
  <table class="tb sm r" style="--d:.3s"><thead><tr><th>Dato</th><th>Nivel</th><th>Cómo se valida</th></tr></thead><tbody>
    <tr><td>Ingresos de NTT DATA: ¥5.004,6 mil millones (año fiscal 2026)</td><td>'''+V+'''</td><td>nttdata.com/global/en/about-us/profile</td></tr>
    <tr><td>Licencias Claude: Ultra US$200 y Max US$100 al mes</td><td>'''+V+'''</td><td>claude.com/pricing, 26 de noviembre de 2026</td></tr>
    <tr><td>Propuesta de Pago programado: líder técnico y tester, 5 semanas, USD 19.974</td><td>'''+V+'''</td><td>Propuesta de Tech and Solve en Viva</td></tr>
    <tr><td>IA habilitada en Ezy, NTT DATA y SETI; SETI sin ganancia y sin trasladar la IA</td><td>'''+O+'''</td><td>Fuentes públicas o conversación con el cliente</td></tr>
    <tr><td>Caso SURA: IA First y el harness de NTT DATA</td><td>'''+O+'''</td><td>Contraste con SURA</td></tr>
    <tr><td>NTT DATA intentando dominar la IA en Viva</td><td>'''+H+'''</td><td>Conversación con el cliente</td></tr>
    <tr><td>Tarifas por rol (costo o tarifa al cliente) y TRM de %%TRM%%</td><td>'''+P+'''</td><td>Finanzas, con tarifas en USD</td></tr>
    <tr><td>Mismo alcance con 2 personas</td><td>'''+P+'''</td><td>Piloto</td></tr>
    <tr><td>Uso de código, Datadog y Jira del cliente para el harness</td><td>'''+P+'''</td><td>Contrato y revisión legal</td></tr>
  </tbody></table></div>'''))

body = "<!-- 1. Portada -->\n" + "".join(S)

i = src.index("<!-- 1. Portada -->")
j = src.index('<div class="hint">')
out = src[:i] + body + src[j:]

# CSS adicional
extra_css = """.ev{display:inline-block;font-size:.8cqw;font-weight:700;letter-spacing:.06em;text-transform:uppercase;padding:.15cqw .7cqw;border-radius:999px;margin-left:.4cqw;vertical-align:middle;white-space:nowrap}
.ev.v{background:var(--c);color:var(--bg)}.ev.o{background:rgba(255,255,255,.2);color:#fff}.ev.h{border:1.5px dashed var(--c);color:var(--c)}.ev.p{border:1.5px solid var(--amb);color:var(--amb)}
.tb{width:100%;border-collapse:collapse;font-size:1.3cqw}
.tb th{text-align:left;font-size:.95cqw;letter-spacing:.1em;text-transform:uppercase;font-weight:600;color:var(--c);padding:.6cqw .9cqw;border-bottom:2px solid var(--c)}
.tb td{padding:.9cqw;border-bottom:1px solid rgba(255,255,255,.14);vertical-align:top;color:var(--l);font-weight:300}
.tb td:first-child{font-weight:700;color:#fff;width:20%}
.tb tr.us td{background:rgba(255,184,77,.12)}
.tb.sm{font-size:1.05cqw}.tb.sm td{padding:.55cqw .8cqw}
.sl-l{font-size:1.25cqw;margin-bottom:.8cqw}
.cover h1{font-size:5.6cqw;max-width:80cqw}"""
out = out.replace(".cover h1{font-size:5.6cqw;max-width:80cqw}", extra_css, 1)

# JS: reemplazar sliders
a = out.index("// slider de plazo"); b = out.index("var h=parseInt")
old_js = out[a:b]
k = old_js.index("// slider de reparto")
plazo = old_js[:k]
new_js = plazo + """// caso de negocio
var LTR=%%LTR%%;
var a3=document.getElementById('sl3'),a4=document.getElementById('sl4'),a5=document.getElementById('sl5');
function upd3(){var pe=parseInt(a3.value),pr=parseInt(a4.value),pc=parseInt(a5.value);
  var cost=pe*LTR,gain=pr*NET*pc/100,bal=gain-cost;
  document.getElementById('sv3').textContent=pe;document.getElementById('sv4').textContent=pr;document.getElementById('sv5').textContent=pc+' %';
  document.getElementById('og').textContent=cop(gain);document.getElementById('oc').textContent=cop(cost);
  var ob=document.getElementById('ob');ob.textContent=(bal<0?'-':'')+cop(Math.abs(bal));ob.style.color=bal>=0?'var(--c)':'var(--red)';
  var v=document.getElementById('ov'),per=NET*pc/100,need=per>0?Math.ceil(cost/per):null;
  if(pe===0){v.className='verd ok';v.innerHTML='Sin personas adicionales no hay nada que financiar.'}
  else if(bal>=0){v.className='verd ok';v.innerHTML='Con '+pr+' proyectos compactos en paralelo se financian '+pe+' personas.<br><span style="font-size:1.4cqw;font-weight:400;color:var(--l)">El mínimo para esas '+pe+' personas es '+need+' proyecto'+(need===1?'':'s')+' compacto'+(need===1?'':'s')+'.</span>'}
  else{v.className='verd no';v.innerHTML='Con '+pr+' proyecto'+(pr===1?'':'s')+' no alcanza.<br><span style="font-size:1.4cqw;font-weight:400;color:var(--l)">'+(need?'Se necesitan al menos '+need+' proyectos compactos en paralelo.':'Con 0 % reinvertido no hay con qué financiar.')+'</span>'}}
[a3,a4,a5].forEach(function(e){e.addEventListener('input',upd3)});upd3();
"""
out = out[:a] + new_js + out[b:]

# valores nuevos
out = out.replace('"%%LICPCT%%":', '"%%BREAKC%%": f"{T5/T2:.1f}".replace(".", ","), "%%LTR%%": str(R["lt"]), "%%LICPCT%%":', 1)
out = out.replace("<title>Tech and Solve - Equipos compactos con IA</title>", "<title>Tech and Solve - Enfoque comercial v2</title>")
out = out.replace('open(os.path.join(out, "presentacion-animada.html"), "w", encoding="utf-8")', 'open(os.path.join(out, "presentacion-animada.html"), "w", encoding="utf-8")')
open(os.path.join(here, "gen_v2.py"), "w", encoding="utf-8").write(out)
print("gen_v2.py escrito")
