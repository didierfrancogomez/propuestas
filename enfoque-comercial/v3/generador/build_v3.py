# Construye gen_v3.py a partir del motor de v2 (CSS, JS y algunas slides) con el cuerpo nuevo de la versión 3.
import os, re
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "..", "..", "v2", "generador", "gen_v2.py"), encoding="utf-8").read()
i = src.index("<!-- 1. Portada -->"); j = src.index('<div class="hint">')
old_body = src[i:j]
secs = re.findall(r"<section.*?</section>", old_body, re.S)
def pick(key):
    m = [s for s in secs if key in s]
    assert len(m) == 1, (key, len(m))
    return m[0] + "\n\n"
def rep(s, a, b):
    assert a in s, a[:60]
    return s.replace(a, b)

LOGO = '<img class="logo" src="%%LOGO%%" alt="Tech and Solve">'
def slide(k, title, body):
    return f'<section class="s">\n  {LOGO}\n  <p class="k r">{k}</p>\n  <h2 class="r" style="--d:.15s">{title}</h2>\n{body}\n</section>\n\n'
V = '<span class="ev v">Verificado</span>'; O = '<span class="ev o">Observado</span>'
H = '<span class="ev h">Hipótesis</span>'; P = '<span class="ev p">Por validar</span>'
PEND = '<span class="tag p">Pendiente</span>'

B = []
# 1 portada
s = pick("Propuesta de enfoque comercial · Versión 2")
s = rep(s, "Versión 2", "Versión 3")
s = rep(s, 'Un nuevo modelo para <span class="hl">seguir siendo competitivos</span>', 'Crecer con el cliente, <span class="hl">no proyecto por proyecto</span>')
s = rep(s, "Dos modelos, dos éxitos: primero costo, después dominio", "Cuatro formas de ser competitivos cuando todos ya trabajan con IA")
B.append(s)
# 2 mercado
B.append(pick("Cada competidor <em>eligió su camino</em>"))
# 3 trampa
B.append(slide("Lo que no alcanza", "Hacer cada proyecto más rápido y cobrar más <em>no nos hace competitivos</em>",
'''  <div class="grow"><div class="row c3">
    <div class="card hot r" style="--d:.5s"><div class="t">No basta con</div><h3>Entregar en menos tiempo y cobrar más</h3><p>Todos ya ofrecen servicios con IA, así que todos pueden hacerlo. Y al final nos comparan por precio.</p></div>
    <div class="card hot r" style="--d:1s"><div class="t">No conviene</div><h3>Trasladar al cliente el costo de la IA</h3><p>Los competidores no se lo cobran, o el cliente no lo ve. Nosotros quedamos como el proveedor más caro.</p></div>
    <div class="card hot r" style="--d:1.5s"><div class="t">No es suficiente</div><h3>Pensar un proyecto a la vez</h3><p>Querer sacarle más ganancia e invertir menos a cada uno, porque la IA nos hace más eficientes.</p></div>
  </div>
  <p class="line r" style="--d:2.2s">Con IA todos son más eficientes. La eficiencia sola ya <em>no nos diferencia</em>.</p></div>'''))
# 4 cuatro formas
B.append(slide("El plan", "Hay <em>cuatro formas</em> de ser competitivos, no solo una",
'''  <div class="grow"><div class="row c4">
    <div class="card r" style="--d:.5s"><div class="t">1 · El piso</div><h3>Todos trabajan con IA</h3><p>Estar al nivel del mercado, con la IA incluida en el servicio y sin trasladarla al cliente.</p></div>
    <div class="card win r" style="--d:1s"><div class="t">2 · Costo</div><h3>Equipos compactos senior</h3><p>Una persona abarca varios roles. Baja el costo operativo y el costo es eficiente para el cliente.</p></div>
    <div class="card win r" style="--d:1.5s"><div class="t">3 · Valor</div><h3>Consultores del cliente y harness</h3><p>Roles dedicados al cliente, con su conocimiento, que llevan propuestas proactivas.</p></div>
    <div class="card hot r" style="--d:2s"><div class="t">4 · Dominio</div><h3>Ser los primeros en un campo</h3><p>Encontrar la falencia del cliente y entrar primero, para quedarnos con el dominio.</p></div>
  </div>
  <p class="line r" style="--d:2.7s">Ninguna depende de <em>cobrar más</em> ni de trasladar la IA al cliente.</p></div>'''))
# 5 figuras
s = pick('data-tl="shift"')
s = rep(s, "El nuevo modelo", "Formas 1 y 2 · Todos con IA, equipos compactos")
s = rep(s, "Dos personas senior <em>con harness</em>, en lugar de cinco roles", "Con IA y harness, <em>dos personas senior</em> pueden cubrir los roles de un equipo de cinco")
B.append(s)
# 6 plazo
s = pick('id="sl1"')
s = rep(s, "La premisa tiene margen de error", "Forma 2 · La premisa tiene margen de error")
B.append(s)
# 7 consultores
s = pick("Fase 2 · Cómo se construye")
s = rep(s, "Fase 2 · Cómo se construye", "Forma 3 · Roles dedicados al cliente")
s = rep(s, "Una estructura distinta: <em>comercial y técnica, junto al cliente</em>", "Consultores del cliente, <em>no operadores</em> de un proyecto")
s = rep(s, "con sistemas agénticos y harness (Fase 1).", "con sistemas agénticos y harness.")
B.append(s)
# 8 harness
B.append(slide("Forma 3 · Harness de conocimiento del cliente", "Lo que ya vemos del cliente se convierte en <em>propuestas proactivas</em>",
'''  <div class="grow"><div class="flow">
    <div class="card r" style="--d:.5s"><div class="t">Lo que ya vemos</div><ul><li>Datadog del cliente</li><li>Código fuente: backend, frontend y bases de datos</li><li>Boards de Jira <span class="tag p">Por confirmar</span></li><li>Lo que ven a diario nuestros desarrolladores</li></ul></div>
    <div class="ar r" style="--d:.9s">%%ARROW%%</div>
    <div class="card win r" style="--d:1.1s"><div class="t">Harness de conocimiento</div><h3>El cliente, centralizado</h3><p>Arquitectura, procesos y cómo trabaja, en nuestros sistemas agénticos.</p></div>
    <div class="ar r" style="--d:1.5s">%%ARROW%%</div>
    <div class="card r" style="--d:1.7s"><div class="t">Hallazgos</div><ul><li>Performance</li><li>Escalabilidad</li><li>Seguridad</li><li>Buenas prácticas</li><li>Cuellos de botella en la gestión</li></ul></div>
    <div class="ar r" style="--d:2.1s">%%ARROW%%</div>
    <div class="card hot r" style="--d:2.3s"><div class="t">Propuestas proactivas</div><h3>Servicios especializados</h3><p>Que el cliente no ha pedido ni ha identificado.</p></div>
  </div>
  <p class="line r" style="--d:2.7s">Todos trabajan con IA y alimentan el harness: <em>cada proyecto hace más inteligente al siguiente</em>.</p>
  <p class="fine r" style="--d:3s">Acceso a Datadog y código fuente: según Tech and Solve. El uso de datos del cliente depende de lo que autorice el contrato. '''+P+'''</p></div>'''))
# 9 dominio
s = pick("Lo que hizo NTT DATA en SURA, <em>aplicado")
s = rep(s, "Fase 2 · Dominio", "Forma 4 · Dominio")
s = rep(s, "Lo que hizo NTT DATA en SURA, <em>aplicado a cualquier campo</em> del cliente", "Entrar primero donde el cliente tiene la falencia: <em>el dominio</em>")
B.append(s)
# 10 crecimiento
s = pick('id="sl3"')
s = rep(s, "Reinversión", "Cómo crecemos")
s = rep(s, "El objetivo no es ganar más: <em>el margen se reinvierte</em> en crecer con nuevos servicios", "El objetivo no es ganar más: <em>el ahorro se reinvierte</em> en crecer con el cliente")
s = rep(s, "Personas para nuevos servicios (gobiernos, cliente, equipo transversal):", "Personas dedicadas al cliente y a nuevos servicios:")
s = rep(s, "Ilustración con la Fase 1: usa", "Ilustración: usa")
B.append(s)
# 11 medir
B.append(slide("Cómo se ve que funciona", "Cada forma <em>se mide distinto</em>",
'''  <div class="grow">
  <table class="tb r" style="--d:.4s"><thead><tr><th>Forma</th><th>Qué se gana</th><th>Cómo se ve que funciona</th></tr></thead><tbody>
    <tr><td>1 y 2 · IA para todos y equipos compactos</td><td>Un costo operativo menor y un costo eficiente para el cliente.</td><td>Proyecto corto con menos personas: alcance, plazo y costo frente a un equipo de 5.</td></tr>
    <tr><td>3 · Consultores y harness</td><td>Propuestas proactivas y nuevos servicios con el cliente.</td><td>Propuestas proactivas que el cliente acepta y servicios nuevos contratados '''+H+'''</td></tr>
    <tr><td>4 · Dominio</td><td>Ser la referencia del cliente en un campo.</td><td>Un plan propio, por diseñar '''+PEND+'''</td></tr>
  </tbody></table>
  <p class="line r" style="--d:1.2s">Una no depende de la otra: <em>se pueden probar y crecer por separado</em>.</p></div>'''))
# 12 riesgos
B.append(pick("Los riesgos que vemos"))
# 13 cierre
B.append(slide("Hacia dónde vamos", "Del proyecto a la relación: <em>cambia cómo competimos</em>",
'''  <div class="grow">
  <table class="tb sm r" style="--d:.4s"><thead><tr><th>De</th><th>A</th></tr></thead><tbody>
    <tr><td>Un proyecto a la vez, sacando más ganancia</td><td>Crecer con el cliente, con nuevos servicios</td></tr>
    <tr><td>Trasladar la IA al cliente</td><td>IA incluida en el servicio, para todo el equipo</td></tr>
    <tr><td>Varios roles especializados por proyecto</td><td>Equipos compactos de roles senior</td></tr>
    <tr><td>Esperar la solicitud del cliente</td><td>Propuestas proactivas desde el harness de conocimiento</td></tr>
    <tr><td>Operadores en todos los roles</td><td>Consultores dedicados al cliente, junto a la ejecución</td></tr>
    <tr><td>Competir por precio</td><td>Competir por valor y por dominio</td></tr>
  </tbody></table>
  <div class="card win r" style="--d:1.4s;margin-top:1cqw;padding:.9cqw 1.4cqw"><div class="t">Por dónde empezamos</div><p style="font-size:1.15cqw">Viva: la IA apenas empieza. Un equipo compacto en un proyecto corto, y el harness de conocimiento con Datadog y el código fuente.</p></div>
  </div>'''))
# 14 anexo
B.append(pick("Qué sabemos, qué observamos"))

body = "<!-- 1. Portada -->\n" + "".join(B)
out = src[:i] + body + src[j:]
out = out.replace("<title>Tech and Solve - Enfoque comercial v2</title>", "<title>Tech and Solve - Enfoque comercial v3</title>")
open(os.path.join(here, "gen_v3.py"), "w", encoding="utf-8").write(out)
print("gen_v3.py escrito")
