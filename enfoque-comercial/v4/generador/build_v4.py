# Construye gen_v4.py a partir del motor de v3 (CSS, JS y slides base) con el cuerpo de la versión 4.
import os, re
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "..", "..", "v3", "generador", "gen_v3.py"), encoding="utf-8").read()
i = src.index("<!-- 1. Portada -->"); j = src.index('<div class="hint">')
secs = re.findall(r"<section.*?</section>", src[i:j], re.S)
def pick(key):
    m = [s for s in secs if key in s]
    assert len(m) == 1, (key, len(m))
    return m[0] + "\n\n"
def rep(s, a, b):
    assert a in s, a[:70]
    return s.replace(a, b)
LOGO = '<img class="logo" src="%%LOGO%%" alt="Tech and Solve">'
def slide(k, title, body):
    return f'<section class="s">\n  {LOGO}\n  <p class="k r">{k}</p>\n  <h2 class="r" style="--d:.15s">{title}</h2>\n{body}\n</section>\n\n'
V='<span class="ev v">Verificado</span>'; O='<span class="ev o">Observado</span>'
H='<span class="ev h">Hipótesis</span>'; P='<span class="ev p">Por validar</span>'
B = []

# 1 portada
s = pick("Versión 3")
s = rep(s, "Versión 3", "Versión 4")
B.append(s)

# 2 propuesta en una frase
B.append(slide("La propuesta", "Proponemos <em>cambiar cómo competimos</em>, en este orden",
'''  <div class="grow">
    <div class="row c3">
      <div class="step r" style="--d:.5s"><div class="n">1</div><div><h3>Equipos compactos senior, con IA y harness</h3><p>Menos personas y más senior, capacitadas, con IA incluida en el servicio y un harness que las ayuda por defecto. Un costo eficiente para el cliente.</p></div></div>
      <div class="step r" style="--d:1s"><div class="n">2</div><div><h3>Todos alimentan el Orbe con lo que ven del cliente</h3><p>Una persona técnica y una comercial convierten ese conocimiento en propuestas para el cliente.</p></div></div>
      <div class="step r" style="--d:1.5s"><div class="n">3</div><div><h3>Proyectos específicos o dominio</h3><p>De ahí salen propuestas puntuales o un modelo de dominio donde nos quedamos con el negocio completo.</p></div></div>
    </div>
    <p class="line r" style="--d:2.2s">No es hacer cada proyecto más rápido y cobrar más: es <em>crecer con el cliente</em>.</p>
    <p class="fine r" style="--d:2.6s">El objetivo no es ganar más: es un costo competitivo y reinvertir el margen en crecer con nuevos servicios.</p>
  </div>'''))

# 3 de -> a (subida)
s = pick("Del proyecto a la relación")
s = rep(s, "Hacia dónde vamos", "El cambio en una tabla")
s = rep(s, "<tr><td>Operadores en todos los roles</td>", "<tr><td>Cada rol ve solo su proyecto</td><td>Todos los roles alimentan el Orbe con lo que ven del cliente</td></tr>\n    <tr><td>Operadores en todos los roles</td>")
s = rep(s, "Viva: la IA apenas empieza. Un equipo compacto en un proyecto corto, y el harness de conocimiento con Datadog y el código fuente.", "Viva: la IA apenas empieza. Un equipo compacto en un proyecto corto y el Orbe con lo que ya vemos del cliente.")
B.append(s)

# 4 mercado, 5 no alcanza
B.append(pick("Cada competidor <em>eligió su camino</em>"))
B.append(pick("Hacer cada proyecto más rápido"))

# 6 cuatro formas, con orden
s = pick("Hay <em>cuatro formas</em>")
s = rep(s, "Roles dedicados al cliente, con su conocimiento, que llevan propuestas proactivas.", "Propuestas puntuales, una por una, a partir de lo que el Orbe aprende del cliente.")
s = rep(s, "Encontrar la falencia del cliente y entrar primero, para quedarnos con el dominio.", "Entrar primero en un campo entero del cliente y ser su referencia, no resolver un solo proyecto.")
s = rep(s, '<p class="line r" style="--d:2.7s">Ninguna depende de <em>cobrar más</em> ni de trasladar la IA al cliente.</p>', '<p class="line r" style="--d:2.7s">Orden: <em>1 y 2 primero</em>, luego 3, y 4 cuando el Orbe ya conoce al cliente.</p>\n  <p class="fine r" style="--d:3s">Ninguna depende de cobrar más ni de trasladar la IA al cliente.</p>')
B.append(s)

# 7 cómo se logra
B.append(slide("Forma 2 · Cómo se logra", "Menos personas, más senior: <em>capacitar, dar IA y un harness</em> que ayude por defecto",
'''  <div class="grow"><div class="row c4">
    <div class="card win r" style="--d:.5s"><div class="t">1 · Capacitar</div><h3>Personas que abarcan varios roles</h3><p>Perfiles más senior, de ingeniería de software completa, con formación para cubrir desarrollo, pruebas y operación.</p></div>
    <div class="card win r" style="--d:1s"><div class="t">2 · Dar IA</div><h3>Licencia extendida</h3><p>Claude Ultra y Max, para trabajar toda la jornada sin límites, incluida en el servicio y sin cobrarla aparte.</p></div>
    <div class="card win r" style="--d:1.5s"><div class="t">3 · Un harness por defecto</div><h3>Que ayude en el día a día</h3><p>Para que no se compliquen en lo que implementan: ya trae el conocimiento técnico que cada rol necesita.</p></div>
    <div class="card hot r" style="--d:2s"><div class="t">4 · Reutilizable</div><h3>Queda para la compañía</h3><p>Lo que se construye no es de un proyecto: sirve a todos. Ya lo trabajamos con el proyecto Orbe.</p></div>
  </div>
  <p class="line r" style="--d:2.7s">Con IA y harness, <em>una persona senior cubre lo que antes hacían varios roles</em>.</p>
  <p class="fine r" style="--d:3s">Orbe: proyecto interno de Tech and Solve en marcha, relato del equipo. '''+O+'''</p></div>'''))

# 8 ilustración
s = pick('data-tl="shift"')
s = rep(s, "Formas 1 y 2 · Todos con IA, equipos compactos", "Forma 2 · Ilustración con un mes de trabajo")
s = rep(s, 'id="pill5"', 'id="pill5" style="font-size:1.4cqw"')
s = rep(s, "−%%SAVEPCTC%%&nbsp;%</span>", "−%%SAVEPCTC%%&nbsp;% · ilustrativo</span>")
B.append(s)

# 9 plazo
B.append(pick('id="sl1"'))

# 10 Orbe
B.append(slide("Forma 3 · El Orbe", "Todos los roles alimentan el Orbe, y <em>una persona técnica</em> lo convierte en propuestas",
'''  <div class="grow"><div class="flow">
    <div class="card r" style="--d:.5s"><div class="t">Lo que ve cada rol, con IA</div><ul><li>Desarrollador</li><li>QA</li><li>Tester</li><li>DevOps</li><li>Operaciones</li></ul></div>
    <div class="ar r" style="--d:.9s">%%ARROW%%</div>
    <div class="card win r" style="--d:1.1s"><div class="t">Orbe</div><h3>Conocimiento del cliente</h3><p>Contexto de negocio, arquitectura y procesos, con lo que cada rol ve.</p></div>
    <div class="ar r" style="--d:1.5s">%%ARROW%%</div>
    <div class="card r" style="--d:1.7s"><div class="t">Persona técnica + comercial</div><p>La técnica ve todo, identifica necesidades, genera las propuestas y ajusta el harness. La comercial la acompaña.</p></div>
    <div class="ar r" style="--d:2.1s">%%ARROW%%</div>
    <div class="card hot r" style="--d:2.3s"><div class="t">Al cliente</div><h3>Propuestas</h3><p>Llevadas por la dupla, sin ser operadores del proyecto.</p></div>
  </div>
  <div class="row c2 r" style="--d:2.8s;margin-top:1.2cqw">
    <div class="card"><div class="t">Puede salir</div><p><b>Proyectos específicos</b> para el cliente.</p></div>
    <div class="card hot"><div class="t">O también</div><p><b>Un modelo de dominio</b> donde nos quedamos con el negocio completo.</p></div>
  </div>
  <p class="fine r" style="--d:3.2s;margin-top:.8cqw">Fuentes que hoy vemos: Datadog y código fuente del cliente; boards de Jira por confirmar. El uso de datos del cliente depende de lo que autorice el contrato. '''+P+'''</p></div>'''))

# 11 roles dedicados
s = pick("Forma 3 · Roles dedicados al cliente")
s = rep(s, "Forma 3 · Roles dedicados al cliente", "Forma 3 · Quién lo hace")
B.append(s)

# 12 dominio
s = pick("Entrar primero donde el cliente tiene la falencia")
s = rep(s, "Un gobierno de conocimiento por cliente, <em>según lo que necesite</em>.", "Una propuesta puntual resuelve un problema; <em>el dominio nos hace la referencia en un campo entero</em>.")
B.append(s)

# 13 crecimiento, 14 medir, 15 riesgos
B.append(pick('id="sl3"'))
B.append(pick("Cada forma <em>se mide distinto</em>"))
B.append(pick("Los riesgos que vemos"))

# 16 anexo + Orbe
s = pick("Qué sabemos, qué observamos")
s = rep(s, "<tr><td>NTT DATA intentando dominar la IA en Viva</td>", "<tr><td>Orbe: proyecto interno en marcha, harness reutilizable</td><td>"+O+"</td><td>Equipo de Tech and Solve</td></tr>\n    <tr><td>NTT DATA intentando dominar la IA en Viva</td>")
s = rep(s, "Qué sabemos, qué observamos y <em>qué falta validar</em>", "Qué sabemos y <em>qué falta validar</em>")
s = rep(s, "Ingresos de NTT DATA: ¥5.004,6 mil millones (año fiscal 2026)", "Ingresos de NTT DATA: ¥5.004,6 mil millones")
s = rep(s, "Propuesta de Pago programado: líder técnico y tester, 5 semanas, USD 19.974", "Pago programado: 2 personas, 5 semanas, USD 19.974")
s = rep(s, "IA habilitada en Ezy, NTT DATA y SETI; SETI sin ganancia y sin trasladar la IA", "IA en Ezy, NTT DATA y SETI; SETI sin trasladarla")
s = rep(s, "Uso de código, Datadog y Jira del cliente para el harness", "Uso de código, Datadog y Jira del cliente")
B.append(s)

body = "<!-- 1. Portada -->\n" + "".join(B)
out = src[:i] + body + src[j:]
out = out.replace(".tb.sm{font-size:1.05cqw}.tb.sm td{padding:.55cqw .8cqw}", ".tb.sm{font-size:.95cqw}.tb.sm td{padding:.32cqw .8cqw}.tb.sm th{padding:.4cqw .8cqw}")
out = out.replace("<title>Tech and Solve - Enfoque comercial v3</title>", "<title>Tech and Solve - Enfoque comercial v4</title>")
open(os.path.join(here, "gen_v4.py"), "w", encoding="utf-8").write(out)
print("gen_v4.py escrito")
