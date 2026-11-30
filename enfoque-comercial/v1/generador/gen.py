# Genera el deck de enfoque comercial (16:9, modo presentación) con diseño propio.
# Solo toma de la referencia los dos logos (blanco para la portada, oscuro para el encabezado).
# Uso: python3 -I gen.py <html_con_logos> <carpeta_salida>
import sys, re, os

ref = open(sys.argv[1], encoding="utf-8").read()
out = sys.argv[2]
COVER = re.search(r'<img src="([^"]+)" alt="Tech and Solve" class="cover-logo">', ref).group(1)
BRAND = re.search(r'<img src="([^"]+)" alt="Tech and Solve" class="brand">', ref).group(1)

# ---- Datos (tarifas aportadas por Tech and Solve; ver insumos/context.md) ----
RATES = [("Líder técnico", 14717426), ("Desarrollador senior", 10331512), ("DevOps senior", 13462814),
         ("Scrum master senior", 9232591), ("QA senior", 7425729), ("Líder QA senior", 12985749)]
R = dict(RATES)
TEAM5 = R["Líder técnico"] + R["Scrum master senior"] + R["Desarrollador senior"] + R["DevOps senior"] + R["QA senior"]
TEAM2 = R["Líder técnico"] + R["QA senior"]
TEAM1 = R["Líder técnico"]

# Licencias de Claude (precios públicos en USD, claude.com/pricing) y TRM de referencia (supuesto declarado)
ULTRA_USD, MAX_USD = 200, 100
TRM = 3170  # TRM del 16 de octubre de 2026 (Superfinanciera, vía prensa). Actualizar antes de presentar.
LIC = (ULTRA_USD + MAX_USD) * TRM
TEAM2_TOTAL = TEAM2 + LIC
NET = TEAM5 - TEAM2_TOTAL

def cop(n): return "$" + f"{n:,}".replace(",", ".")
def pct(x): return f"{x:.1f}".replace(".", ",") + "&nbsp;%"

CSS = """
:root{--v:#280265;--vl:#EBEBFF;--a:#5300DF;--b:#22D0FF;--ink:#14121F;--mut:#5B5A66;--line:#DCD8EC;}
*{box-sizing:border-box}
html,body{margin:0;font-family:"Poppins",sans-serif;color:var(--ink)}
body{background:#E7E5F2;padding:24px 0 60px;counter-reset:slide}
.slide{container-type:inline-size;position:relative;width:min(1280px,96vw);aspect-ratio:16/9;margin:0 auto 24px;overflow:hidden;background:#fff;counter-increment:slide;scroll-margin-top:12px}
.in{position:absolute;inset:0;padding:3.4cqw 4.6cqw 4.6cqw;display:flex;flex-direction:column;font-size:1.4cqw;line-height:1.45}
.logo{position:absolute;top:2.6cqw;right:4.6cqw;width:9cqw;height:auto}
.eyebrow{font-size:1cqw;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--a);margin:0 0 .8cqw}
h2{font-size:2.7cqw;line-height:1.18;font-weight:700;color:var(--v);margin:0 0 2cqw;max-width:78cqw}
h2 em{font-style:normal;color:var(--a)}
.body{flex:1;display:flex;flex-direction:column;min-height:0}
.foot{position:absolute;left:4.6cqw;right:4.6cqw;bottom:1.5cqw;display:flex;gap:1.4cqw;font-size:.9cqw;color:var(--mut)}
.foot::after{content:counter(slide);margin-left:auto;font-weight:600;color:var(--v)}
b,strong{font-weight:600}
p{margin:0 0 .8cqw}
.tag{display:inline-block;font-size:.78cqw;font-weight:700;letter-spacing:.08em;text-transform:uppercase;padding:.15cqw .7cqw;border-radius:999px;vertical-align:middle;white-space:nowrap}
.tag.pend{border:1.5px dashed var(--a);color:var(--a)}
.tag.hip{background:var(--vl);color:var(--a)}
.tag.ok{background:var(--v);color:#fff}
.cols{display:grid;gap:1.6cqw;flex:1;min-height:0}
.c3{grid-template-columns:repeat(3,1fr)}.c2{grid-template-columns:1fr 1fr}
.col{border-top:.35cqw solid var(--a);padding-top:1.1cqw}
.col.dim{border-top-color:var(--line)}
.col h3{font-size:1.7cqw;line-height:1.25;color:var(--v);margin:.5cqw 0 .9cqw;font-weight:700}
.col .k{font-size:.95cqw;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--a)}
.col ul{margin:0;padding-left:1.4cqw}.col li{margin-bottom:.6cqw}
.num{font-size:3.2cqw;font-weight:700;color:var(--v);line-height:1.05}
table{width:100%;border-collapse:collapse;font-size:1.3cqw}
th{text-align:left;font-size:.9cqw;letter-spacing:.1em;text-transform:uppercase;font-weight:600;color:var(--v);padding:.5cqw .8cqw;border-bottom:.2cqw solid var(--v)}
td{padding:.85cqw .8cqw;border-bottom:1px solid var(--line);vertical-align:top}
td:first-child{font-weight:600;color:var(--v)}
td.n,th.n{text-align:right;white-space:nowrap}
tr.us td{background:var(--vl)}
.call{margin-top:auto;background:var(--v);color:#fff;border-radius:.9cqw;padding:1cqw 1.5cqw;font-size:1.3cqw}
.call b{color:var(--b)}
.fine{margin-top:1cqw;font-size:1cqw;color:var(--mut)}
.split{display:grid;grid-template-columns:1.15fr 1fr;gap:3cqw;flex:1;min-height:0}
.side h3{font-size:1.5cqw;color:var(--v);margin:0 0 .7cqw}
.big{font-size:3.6cqw;font-weight:700;color:var(--v);line-height:1.05}
.bars{display:flex;flex-direction:column;gap:1.5cqw;margin-top:.4cqw}
.bar-l{display:flex;justify-content:space-between;font-size:1.25cqw;margin-bottom:.4cqw}
.bars.tight{gap:.8cqw;margin-top:1.2cqw}.bars.tight .bar{height:1.7cqw}.t6 td{padding:.5cqw .8cqw}
.bar-l span:last-child{font-weight:700;color:var(--v)}
.bar{height:2.6cqw;border-radius:.5cqw;background:var(--vl);position:relative}
.bar i{position:absolute;left:0;top:0;bottom:0;border-radius:.5cqw;background:var(--a)}
.bar i.ref{background:var(--v)}
.bar i.lo{background:var(--b)}
.save{font-size:1.1cqw;color:var(--a);font-weight:600;margin-top:.3cqw}
.person{border:.2cqw solid var(--v);border-radius:1cqw;padding:1.3cqw 1.5cqw}
.chips{display:flex;flex-wrap:wrap;gap:.6cqw;margin:.6cqw 0 0}
.chip{background:var(--vl);color:var(--v);font-weight:600;border-radius:999px;padding:.35cqw 1cqw;font-size:1.15cqw}
.harness{margin-top:.8cqw;background:var(--a);color:#fff;border-radius:.7cqw;padding:.8cqw 1.2cqw;font-weight:600;font-size:1.2cqw}
.mix{border-left:.35cqw solid var(--a);padding:.2cqw 0 .2cqw 1.2cqw;margin-bottom:1.3cqw}
.mix b{display:block;color:var(--v);font-size:1.45cqw}
.mix .p{font-size:1.1cqw;color:var(--a);font-weight:600}
.cover{background:var(--v);color:#fff}
.cover .in{padding:5cqw 6cqw}
.cover .logo-c{width:13cqw;height:auto;display:block}
.cover .mid{margin:auto 0}
.cover .k{color:var(--b);font-size:1.2cqw;font-weight:600;letter-spacing:.12em;text-transform:uppercase;margin:0 0 1.2cqw}
.cover h1{font-size:4.6cqw;line-height:1.1;font-weight:700;margin:0 0 1.4cqw;max-width:78cqw}
.cover h1 span{background:var(--a);padding:0 .6cqw;border-radius:.5cqw}
.cover .bar2{width:9cqw;height:.45cqw;background:var(--b);border-radius:.3cqw;margin:0 0 1.4cqw}
.cover .sub{font-size:1.8cqw;font-weight:300;margin:0;color:var(--vl);max-width:70cqw}
.cover .cf{display:flex;justify-content:space-between;font-size:1.1cqw;color:var(--vl)}

.teams{display:grid;grid-template-columns:5fr 2.4fr;gap:2.4cqw;flex:1;min-height:0}
.team .k{font-size:.95cqw;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--mut);margin-bottom:.8cqw}
.team.new .k{color:var(--a)}
.figs{display:grid;gap:.8cqw}.f5{grid-template-columns:repeat(5,1fr)}.f2{grid-template-columns:repeat(2,1fr)}
.fig{border:1px solid var(--line);border-radius:.9cqw;padding:.9cqw .6cqw;text-align:center;color:var(--mut)}
.fig.ai{border-color:var(--a);color:var(--a);background:#F6F3FF}
.ico{width:46%;margin:0 auto .5cqw}
.fr{font-size:1cqw;font-weight:600;color:var(--v);line-height:1.2;min-height:2.4cqw}
.fc{font-size:1.05cqw;font-weight:700;color:var(--ink);margin-top:.3cqw}
.fl{font-size:.85cqw;font-weight:600;color:var(--a);margin-top:.5cqw;line-height:1.3}
.tot{margin-top:.9cqw;border-radius:.8cqw;background:var(--vl);padding:.8cqw 1.1cqw;display:flex;flex-direction:column}
.tot span{font-size:.95cqw;color:var(--mut)}.tot b{font-size:2.1cqw;color:var(--v);line-height:1.15}
.tot.new{background:var(--a)}.tot.new span{color:#fff}.tot.new b{color:#fff}
@page{size:13.333in 7.5in;margin:0}
@media print{body{padding:0;background:#fff}.slide{width:13.333in;margin:0;break-after:page}}
"""

TAG = {"pend": '<span class="tag pend">Pendiente</span>', "hip": '<span class="tag hip">Hipótesis</span>'}
FOOT = "Tech and Solve · Enfoque comercial"

def slide(eyebrow, title, body, src=""):
    foot = FOOT + (" · " + src if src else "")
    return (f'<section class="slide"><div class="in"><img class="logo" src="{BRAND}" alt="Tech and Solve">'
            f'<div class="eyebrow">{eyebrow}</div><h2>{title}</h2><div class="body">{body}</div>'
            f'<div class="foot">{foot}</div></div></section>')

s = []

# 1. Portada
s.append(f'''<section class="slide cover"><div class="in">
<img class="logo-c" src="{COVER}" alt="Tech and Solve">
<div class="mid"><p class="k">Propuesta de enfoque comercial</p>
<h1>Equipos más pequeños, <span>más senior</span>, con IA</h1><div class="bar2"></div>
<p class="sub">Cómo ser más competitivos frente a otros proveedores sin sacrificar margen</p></div>
<div class="cf"><span>Tech and Solve · Enfoque comercial<br>Borrador en iteración</span><span style="text-align:right">Noviembre de 2026<br>Documento confidencial de uso interno</span></div>
</div></section>''')

# 2. Tres preguntas
s.append(slide("Punto de partida", "Tres preguntas que un comercial de Tech and Solve tiene que poder responder",
 '<div class="cols c3">'
 '<div class="col"><div class="k">1 · Desarrollado</div><h3>¿Cómo ser más competitivos?</h3><ul><li>El mercado ya usa IA y varios no cobran su uso.</li><li>Nuestros equipos son robustos y cuestan más.</li><li>Equipos compactos y senior, con un harness de IA.</li></ul></div>'
 f'<div class="col dim"><div class="k">2 · Por desarrollar</div><h3>¿Cómo integrarnos de verdad con el cliente?</h3><p>{TAG["pend"]}</p></div>'
 f'<div class="col dim"><div class="k">3 · Por desarrollar</div><h3>¿Cómo ser más eficaces identificando oportunidades?</h3><p>{TAG["pend"]}</p></div>'
 '</div>'))

# 3. Mercado
s.append(slide("1 · Competitividad · El mercado", "El mercado ya trabaja con IA, y varios proveedores <em>no le cobran su uso</em> al cliente",
 '<table><thead><tr><th>Proveedor</th><th>IA habilitada al equipo</th><th>Cómo trata el costo</th></tr></thead><tbody>'
 f'<tr><td>Ezy <span style="font-weight:400;color:var(--mut)">(compite con nosotros en Viva)</span></td><td>GitHub Copilot para desarrolladores</td><td>{TAG["pend"]}</td></tr>'
 f'<tr><td>NTT DATA</td><td>Claude para su equipo de trabajo</td><td>Puede ir a pérdida para quedarse con el gobierno de la cuenta. Ingresos de ¥5,0&nbsp;billones en el año fiscal cerrado en marzo de 2026</td></tr>'
 '<tr><td>SETI</td><td>La misma licencia de Claude que proponemos (Ultra)</td><td>Lo asume como parte del servicio: nunca lo traslada al cliente</td></tr>'
 '<tr class="us"><td>Tech and Solve</td><td>Ninguna para los desarrolladores</td><td>Trasladamos al cliente el pago del uso de tokens</td></tr>'
 '</tbody></table>'
 '<div class="call"><b>Resultado:</b> el cliente nos compara con proveedores que no le cobran la IA. Estamos en desventaja por no tener la herramienta y en una mayor por cobrar su uso.</div>',
 src="Datos de proveedores aportados por Tech and Solve · Ingresos de NTT DATA: nttdata.com/global/en/about-us/profile"))

# 4. Composición de equipos hoy
rows = ''.join(f'<tr><td>{r}</td><td class="n">{cop(v)}</td></tr>' for r, v in RATES)
s.append(slide("1 · Competitividad · Nuestro costo", "Hoy cada propuesta de software exige un equipo robusto, y <em>cada rol suma inversión y gestión</em>",
 f'<div class="split"><div><table><thead><tr><th>Rol</th><th class="n">Valor mensual</th></tr></thead><tbody>{rows}</tbody></table>'
 f'<p class="fine">Tarifas aportadas por Tech and Solve. Falta confirmar si son costo o tarifa al cliente, y la moneda. {TAG["pend"]}</p></div>'
 f'<div class="side"><h3>Un equipo de referencia de 5 roles</h3><div class="big">{cop(TEAM5)}</div><p style="color:var(--mut)">al mes: líder técnico, Scrum Master, desarrollador, DevOps y QA, un perfil de cada uno (supuesto ilustrativo).</p>'
 '<div class="mix" style="margin-top:2cqw"><b>Más personas, más inversión</b>Cada rol especializado se factura aparte.</div>'
 '<div class="mix"><b>Más personas, más gestión</b>Coordinar un equipo grande exige un rol que solo gestiona.</div></div></div>',
 src="Tarifas aportadas por Tech and Solve"))

# 5. Un mes, dos equipos
PERSON = '<svg viewBox="0 0 40 52" width="100%" aria-hidden="true"><circle cx="20" cy="13" r="9" fill="currentColor"/><path d="M3 51c0-13 7-21 17-21s17 8 17 21z" fill="currentColor"/></svg>'
def fig(role, cost, extra="", cls=""):
    return (f'<div class="fig {cls}"><div class="ico">{PERSON}</div><div class="fr">{role}</div>'
            f'<div class="fc">{cop(cost)}</div>{extra}</div>')
team5 = ''.join([fig("Líder técnico", R["Líder técnico"]), fig("Desarrollador senior", R["Desarrollador senior"]),
                 fig("DevOps senior", R["DevOps senior"]), fig("Scrum master senior", R["Scrum master senior"]),
                 fig("QA senior", R["QA senior"])])
team2 = ''.join([
    fig("Líder técnico", R["Líder técnico"], f'<div class="fl">+ Claude Ultra<br>US${ULTRA_USD} · {cop(ULTRA_USD*TRM)}</div>', "ai"),
    fig("QA senior", R["QA senior"], f'<div class="fl">+ Claude Max<br>US${MAX_USD} · {cop(MAX_USD*TRM)}</div>', "ai")])
s.append(slide("1 · Competitividad · La alternativa", "Un mes de desarrollo end-to-end: el mismo alcance con <em>2 personas en lugar de 5</em>",
 '<div class="teams">'
 f'<div class="team"><div class="k">Equipo actual · 5 roles</div><div class="figs f5">{team5}</div>'
 f'<div class="tot"><span>Costo del mes</span><b>{cop(TEAM5)}</b></div></div>'
 f'<div class="team new"><div class="k">Equipo compacto con harness de IA · 2 roles</div><div class="figs f2">{team2}</div>'
 f'<div class="tot new"><span>Personas {cop(TEAM2)} + IA {cop(LIC)}</span><b>{cop(TEAM2_TOTAL)}</b></div></div>'
 '</div>'
 f'<div class="call"><b>Mismo alcance, un mes: {cop(NET)} menos ({pct(NET/TEAM5*100)}).</b> El líder técnico desarrolla, despliega y automatiza con el harness; el QA identifica los escenarios y paraleliza la certificación con el desarrollo.</div>'
 f'<p class="fine">Premisa por validar con un proyecto real: el mismo alcance en un mes. Aplica a proyectos pequeños end-to-end. Licencias en USD a TRM {cop(TRM)} (referencia, actualizar). {TAG["pend"]}</p>',
 src="Tarifas aportadas por Tech and Solve · Precios de Claude: claude.com/pricing"))

# 6. Qué se optimiza
rows6 = [
 ("Personas", "5", "2", "−60,0&nbsp;%"),
 ("Roles solo de gestión", "1 (Scrum Master)", "0", "−100&nbsp;%"),
 ("Costo de personas", cop(TEAM5), cop(TEAM2), "−" + pct((1-TEAM2/TEAM5)*100)),
 ("Licencias de IA", "$0", cop(LIC), "+" + cop(LIC)),
 ("Costo total del mes", cop(TEAM5), cop(TEAM2_TOTAL), "−" + pct(NET/TEAM5*100)),
]
t6 = ''.join(f'<tr><td>{r}</td><td class="n">{x}</td><td class="n">{y}</td><td class="n" style="font-weight:700;color:var(--a)">{d}</td></tr>' for r, x, y, d in rows6)
s.append(slide("1 · Competitividad · Qué se optimiza", f"Qué se optimiza: <em>{pct(NET/TEAM5*100)} del costo</em> y el rol de gestión",
 f'<table class="t6"><thead><tr><th>Concepto</th><th class="n">Equipo de 5</th><th class="n">Equipo compacto</th><th class="n">Variación</th></tr></thead><tbody>{t6}</tbody></table>'
 f'<div class="bars tight"><div><div class="bar-l"><span>Equipo de 5 roles</span><span>{cop(TEAM5)}</span></div><div class="bar"><i class="ref" style="width:100%"></i></div></div>'
 f'<div><div class="bar-l"><span>Equipo compacto, con licencias de IA</span><span>{cop(TEAM2_TOTAL)}</span></div><div class="bar"><i class="lo" style="width:{TEAM2_TOTAL/TEAM5*100:.1f}%"></i></div></div></div>'
 f'<div class="call">Las licencias de IA son <b>{pct(LIC/TEAM2_TOTAL*100)} del costo del equipo compacto</b> y {pct(LIC/(TEAM5-TEAM2)*100)} de lo que se ahorra en personas: se pueden absorber en el servicio sin trasladarlas al cliente.</div>',
 src="Cálculo propio sobre tarifas aportadas por Tech and Solve y precios públicos de Claude"))

# 7. Qué se requiere
s.append(slide("1 · Competitividad · Qué se necesita", "Para lograrlo se necesitan <em>tres cosas</em>, y una contrapartida que ya conocemos",
 '<div class="cols c3">'
 '<div class="col"><div class="k">Talento</div><h3>Conocimiento para cubrir varios roles</h3><ul><li>Capacidades de desarrollo, DevOps y automatización de pruebas.</li><li>Visión transversal de la solución.</li><li>Muy buena autogestión.</li></ul></div>'
 '<div class="col"><div class="k">Herramienta</div><h3>Licencia extendida de IA</h3><ul><li>Claude Ultra (US$200 al mes) para el líder técnico y Max (US$100) para el QA.</li><li>Suficientes tokens para trabajar toda la jornada sin afectaciones.</li><li>Hoy las licencias más económicas no lo permiten y generan un cuello de botella.</li><li>Una versión Enterprise podría costar menos; su precio está por conocer.</li></ul></div>'
 '<div class="col"><div class="k">Harness</div><h3>Un harness que complete los skills</h3><ul><li>Ayuda a cubrir lo que antes hacían otros roles.</li><li>Se construye una vez y lo usa todo el equipo.</li></ul></div>'
 '</div>'
 '<div class="call"><b>Contrapartida:</b> se genera dependencia de la herramienta. Con IA es muy difícil volver a trabajar de forma manual: en nuestra experiencia, hace en una hora lo que una persona hace en un día. Es algo que ya sucede en el mercado.</div>'))

# 8. Qué cambia frente a la competencia
s.append(slide("1 · Competitividad · Frente a la competencia", "Con equipos compactos competimos <em>sin ir a pérdida</em> y sin cobrar la IA aparte",
 '<div class="cols c3">'
 f'<div class="col"><div class="k">Frente a Ezy y NTT DATA</div><h3>Igualamos la herramienta</h3><p>Nuestros desarrolladores pasan de no tener IA a tener una licencia que les permite trabajar la jornada completa, la misma que ya da SETI.</p></div>'
 f'<div class="col"><div class="k">Frente a SETI</div><h3>Costo transparente {TAG["hip"]}</h3><p>Asumimos la IA dentro del servicio, como SETI, en lugar de trasladar los tokens al cliente.</p></div>'
 f'<div class="col"><div class="k">Frente al escenario A</div><h3>Competir sin perder margen {TAG["hip"]}</h3><p>No igualamos a quien acepta pérdidas con ¥5,0&nbsp;billones de ingresos; bajamos el costo del servicio con menos personas.</p></div>'
 '</div>'
 f'<p class="fine">Las hipótesis requieren validar, con un proyecto real, que dos personas entregan el mismo alcance en un mes. {TAG["pend"]}</p>'))

# 9. Siguiente paso
s.append(slide("Siguiente paso", "Cerrar los otros dos problemas y <em>validar los números</em> del primero",
 '<div class="cols c2">'
 f'<div class="col"><div class="k">Por desarrollar</div><h3>Problemas 2 y 3</h3><ul><li>Cómo integrarnos de verdad con el cliente. {TAG["pend"]}</li><li>Cómo ser más eficaces identificando oportunidades. {TAG["pend"]}</li></ul></div>'
 '<div class="col"><div class="k">Por validar</div><h3>Datos del problema 1</h3><ul><li>Tarifas: costo o tarifa al cliente, y moneda.</li><li>Que 2 personas entregan el mismo alcance en un mes, con un proyecto real.</li><li>Precio de la licencia Enterprise de Claude.</li><li>Umbral de tamaño de proyecto para equipos compactos.</li><li>Si Ezy y NTT DATA absorben el costo de la IA.</li><li>TRM vigente para convertir las licencias.</li></ul></div>'
 '</div>'))

html = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Tech and Solve - Enfoque comercial · Competitividad</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
{chr(10).join(s)}
<script>
(function(){{var sl=[].slice.call(document.querySelectorAll('.slide'));
function cur(){{var y=window.scrollY+window.innerHeight/3,i=0;sl.forEach(function(e,k){{if(e.offsetTop<=y)i=k}});return i}}
document.addEventListener('keydown',function(ev){{var d={{ArrowRight:1,ArrowDown:1,PageDown:1,' ':1,ArrowLeft:-1,ArrowUp:-1,PageUp:-1}}[ev.key];
if(!d)return;ev.preventDefault();var n=Math.max(0,Math.min(sl.length-1,cur()+d));sl[n].scrollIntoView({{behavior:'smooth',block:'start'}})}});}})();
</script>
</body>
</html>
'''
open(os.path.join(out, 'enfoque-comercial.html'), 'w', encoding='utf-8').write(html)
