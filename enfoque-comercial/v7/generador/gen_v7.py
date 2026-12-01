# Genera la presentación animada e independiente (HTML único, sin dependencias salvo Google Fonts).
# No toca el deck de v1: escribe presentacion-animada.html.
# Uso: python3 -I gen_animada.py <html_con_logos> <carpeta_salida>
import sys, re, os

ref = open(sys.argv[1], encoding="utf-8").read()
out = sys.argv[2]
LOGO = re.search(r'<img src="([^"]+)" alt="Tech and Solve" class="cover-logo">', ref).group(1)  # versión blanca

# ---- Datos aportados por Tech and Solve (ver insumos/context.md) ----
R = {"lt": 14717426, "dev": 10331512, "devops": 13462814, "sm": 9232591, "qa": 7425729}
ULTRA, MAX, TRM = 200, 100, 3170
T5 = sum(R.values())
ALT, AQA = 23000000, 13000000  # equipo compacto: arquitecto de software y QA
P2 = ALT + AQA
LIC = 2 * ULTRA * TRM  # los dos perfiles con Claude Ultra
T2 = P2 + LIC
NET = T5 - T2

def cop(n): return "$" + f"{round(n):,}".replace(",", ".")

VALUES = {
    "%%T5%%": str(T5), "%%T2%%": str(T2), "%%P2%%": str(P2), "%%LIC%%": str(LIC), "%%NET%%": str(NET),
    "%%T5C%%": cop(T5), "%%T2C%%": cop(T2), "%%NETC%%": cop(NET), "%%LICC%%": cop(LIC),
    "%%LT%%": cop(R["lt"]), "%%DEV%%": cop(R["dev"]), "%%DEVOPS%%": cop(R["devops"]), "%%SM%%": cop(R["sm"]), "%%QA%%": cop(R["qa"]),
    "%%ULTRAC%%": cop(ULTRA * TRM), "%%MAXC%%": cop(MAX * TRM), "%%TRM%%": cop(TRM),
    "%%SAVEPCT%%": f"{NET/T5*100:.1f}", "%%SAVEPCTC%%": f"{NET/T5*100:.1f}".replace(".", ","), "%%BREAK%%": f"{T5/T2:.2f}",
    "%%BREAKC%%": f"{T5/T2:.1f}".replace(".", ","), "%%LTR%%": str(R["lt"]), "%%LICPCT%%": f"{LIC/T2*100:.1f}".replace(".", ","),
    "%%LOGO%%": LOGO, "%%ALT%%": cop(ALT), "%%AQA%%": cop(AQA),
}

TEMPLATE = r'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Tech and Solve - Enfoque comercial v7</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<style>
:root{--bg:#170046;--v:#280265;--a:#5300DF;--c:#22D0FF;--l:#EBEBFF;--amb:#FFB84D;--red:#FF6B6B;--mut:#B9B2D9}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;background:#0D002B;font-family:"Poppins",sans-serif;color:#fff;overflow:hidden}
.stage{container-type:inline-size;position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:min(100vw,calc(100vh*16/9));aspect-ratio:16/9;overflow:hidden;
  background:radial-gradient(120% 90% at 85% -10%,#4a10b5 0%,#280265 45%,#170046 100%)}
.s{position:absolute;inset:0;padding:4.2cqw 5.5cqw 5cqw;display:flex;flex-direction:column;font-size:1.6cqw;line-height:1.45;opacity:0;visibility:hidden;transition:opacity .5s,visibility .5s}
.s.active{opacity:1;visibility:visible}
.r{opacity:0;transform:translateY(2.2cqw);transition:opacity .7s ease,transform .7s ease;transition-delay:var(--d,0s)}
.s.active .r{opacity:1;transform:none}
.k{font-size:1.05cqw;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--c);margin-bottom:1cqw}
h1,h2{font-weight:800;line-height:1.1;letter-spacing:-.01em}
h2{font-size:3.5cqw;max-width:80cqw;margin-bottom:2.2cqw}
h2 em,h1 em{font-style:normal;color:var(--c)}
.sub{font-size:1.9cqw;font-weight:300;color:var(--l);max-width:66cqw}
.logo{position:absolute;top:2.6cqw;right:5.5cqw;width:8.5cqw;opacity:.9}
.grow{flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0}
.row{display:grid;gap:1.6cqw}
.c4{grid-template-columns:repeat(4,1fr)}.c3{grid-template-columns:repeat(3,1fr)}.c2{grid-template-columns:1fr 1fr}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:1.2cqw;padding:1.6cqw 1.8cqw}
.card.hot{border-color:var(--amb);background:rgba(255,184,77,.1)}
.card.win{border-color:var(--c);background:rgba(34,208,255,.1)}
.card h3{font-size:1.8cqw;font-weight:700;margin-bottom:.5cqw}
.card .t{font-size:1.15cqw;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--c);margin-bottom:.6cqw}
.card.hot .t{color:var(--amb)}
.card p,.card li{font-size:1.35cqw;color:var(--l);font-weight:300}
.card ul{padding-left:1.4cqw}.card li{margin-bottom:.5cqw}
.big{font-weight:800;line-height:1;letter-spacing:-.02em}
.huge{font-size:11cqw;color:var(--c)}
.mut{color:var(--mut)}
.line{font-size:2cqw;font-weight:600;margin-top:2cqw}
.line em{font-style:normal;color:var(--c)}
.tag{display:inline-block;font-size:.85cqw;font-weight:700;letter-spacing:.08em;text-transform:uppercase;padding:.2cqw .8cqw;border-radius:999px;vertical-align:middle;margin-left:.6cqw}
.tag.h{background:rgba(255,255,255,.14);color:var(--l)}
.tag.p{border:1.5px dashed var(--c);color:var(--c)}
.fine{font-size:1.05cqw;color:var(--mut);margin-top:1.2cqw}
/* figuras */
.team{display:flex;gap:1.4cqw;justify-content:center;align-items:flex-end}
.fig{width:14.5cqw;text-align:center;transition:all .7s ease}
.fig .ic{width:6.2cqw;margin:0 auto .5cqw;color:var(--l);transition:color .5s}
.fig .rl{font-size:1.2cqw;font-weight:600}
.fig .cs{font-size:1.25cqw;font-weight:700;color:var(--c)}
.fig .bd{font-size:1.05cqw;font-weight:700;color:var(--bg);background:var(--c);border-radius:999px;padding:.2cqw .8cqw;display:inline-block;margin-top:.5cqw;white-space:nowrap;opacity:0;transform:scale(.6);transition:all .5s .3s}
.fig.keep.up .ic{color:var(--c)}.fig.keep.up .bd{opacity:1;transform:none}
.fig.gone{opacity:0;transform:scale(.4);width:0;margin:0 -.7cqw;overflow:hidden}
.fig.pre{opacity:0;transform:translateY(2cqw) scale(.8)}.fig.pre.in{opacity:1;transform:none}
.total{margin-top:2cqw;text-align:center}
.total .big{font-size:5.4cqw}
.total .lab{font-size:1.3cqw;color:var(--mut);letter-spacing:.1em;text-transform:uppercase;font-weight:600}
.pill{display:inline-block;background:var(--c);color:var(--bg);font-weight:800;font-size:2.2cqw;border-radius:999px;padding:.3cqw 1.6cqw;opacity:0;transform:scale(.6);transition:all .5s}
.pill.show{opacity:1;transform:none}
/* sliders */
input[type=range]{-webkit-appearance:none;appearance:none;width:100%;height:.8cqw;border-radius:999px;background:rgba(255,255,255,.2);outline:none}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:2.6cqw;height:2.6cqw;border-radius:50%;background:var(--c);border:.4cqw solid #fff;cursor:pointer}
input[type=range]::-moz-range-thumb{width:2.2cqw;height:2.2cqw;border-radius:50%;background:var(--c);border:.4cqw solid #fff;cursor:pointer}
.bar{height:3.4cqw;border-radius:.8cqw;background:rgba(255,255,255,.1);position:relative;overflow:hidden}
.bar i{position:absolute;left:0;top:0;bottom:0;border-radius:.8cqw;transition:width .25s,background .25s}
.bl{display:flex;justify-content:space-between;font-size:1.35cqw;margin:.9cqw 0 .4cqw}
.bl b{font-weight:700}
.verd{font-size:1.9cqw;font-weight:700;margin-top:1.6cqw;min-height:5.2cqw}
.ok{color:var(--c)}.no{color:var(--red)}
.step{display:flex;gap:1.4cqw;align-items:flex-start}
.step .n{flex:none;width:3.6cqw;height:3.6cqw;border-radius:50%;background:var(--c);color:var(--bg);font-weight:800;font-size:1.8cqw;display:flex;align-items:center;justify-content:center}
.step h3{font-size:1.8cqw;margin-bottom:.3cqw}.step p{font-size:1.35cqw;color:var(--l);font-weight:300}
/* navegación */
.prog{position:absolute;left:0;top:0;height:.35cqw;background:var(--c);width:0;transition:width .4s;z-index:5}
.nav{position:absolute;right:2cqw;bottom:1.4cqw;z-index:5;display:flex;gap:.6cqw;align-items:center;font-size:1cqw;color:var(--mut)}
.nav button{background:rgba(255,255,255,.12);color:#fff;border:0;border-radius:50%;width:2.6cqw;height:2.6cqw;font-size:1.2cqw;cursor:pointer;font-family:inherit}
.nav button:hover{background:var(--a)}
.hint{position:absolute;left:5.5cqw;bottom:1.4cqw;font-size:.95cqw;color:var(--mut);z-index:5}
.harn{margin:1.2cqw auto 0;max-width:72cqw;background:rgba(83,0,223,.55);border:1px solid var(--c);border-radius:.9cqw;padding:.8cqw 1.4cqw;text-align:center;font-size:1.2cqw;color:var(--l)}
.harn b{color:var(--c);letter-spacing:.14em;text-transform:uppercase}
.flow{display:grid;grid-template-columns:1fr auto 1fr auto 1fr auto 1fr;gap:.9cqw;align-items:stretch}
.flow .card{padding:1.3cqw 1.2cqw}.flow .card li,.flow .card p{font-size:1.2cqw}.flow .card h3{font-size:1.5cqw}
.ar{display:flex;align-items:center;width:2cqw;color:var(--c)}.ar svg{width:100%}
.loop{display:grid;grid-template-columns:1fr 1fr;gap:1.4cqw}
.nd{display:flex;gap:1.4cqw;align-items:flex-start;border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.06);border-radius:1.2cqw;padding:1.6cqw 1.8cqw;font-size:1.3cqw;color:var(--l);font-weight:300;transition:all .5s}
.nd b{display:block;color:#fff;font-weight:700;font-size:1.6cqw;margin-bottom:.3cqw}
.nd .nn{flex:none;width:3.4cqw;height:3.4cqw;border-radius:50%;background:rgba(255,255,255,.18);color:#fff;font-weight:800;font-size:1.7cqw;display:flex;align-items:center;justify-content:center;transition:all .5s}
.nd.lit{border-color:var(--c);background:rgba(34,208,255,.16)}.nd.lit .nn{background:var(--c);color:var(--bg)}
.cmp{display:grid;grid-template-columns:1fr 1fr 1.3fr;gap:2.4cqw;align-items:end}
.cc{text-align:center}.ch{font-size:1.3cqw;font-weight:600;color:var(--l);margin-bottom:1cqw}
.stk{display:flex;flex-direction:column;justify-content:flex-end;height:17cqw;gap:.4cqw}
.seg{border-radius:.8cqw;padding:.8cqw;font-size:1.1cqw;font-weight:300;color:var(--l);display:flex;flex-direction:column;justify-content:center}
.seg b{font-size:1.5cqw;font-weight:800;color:#fff}
.seg.ppl{height:11cqw;background:var(--a);justify-content:center;font-weight:700;font-size:1.5cqw;color:#fff}
.seg.ia{height:5cqw;background:rgba(34,208,255,.28);border:1px solid var(--c)}
.seg.ia.ghost{background:transparent;border:2px dashed var(--c)}
.cv{margin-top:1cqw;font-size:1.3cqw;color:var(--l)}.cv b{color:var(--c)}
.cx ul{padding-left:1.4cqw}.cx li{font-size:1.4cqw;color:var(--l);font-weight:300;margin-bottom:.8cqw}
.chips{display:flex;flex-wrap:wrap;gap:.6cqw;margin-top:1cqw}.chip{background:rgba(255,255,255,.14);color:#fff;font-weight:600;border-radius:999px;padding:.4cqw 1.1cqw;font-size:1.15cqw}
.ev{display:inline-block;font-size:.8cqw;font-weight:700;letter-spacing:.06em;text-transform:uppercase;padding:.15cqw .7cqw;border-radius:999px;margin-left:.4cqw;vertical-align:middle;white-space:nowrap}
.ev.v{background:var(--c);color:var(--bg)}.ev.o{background:rgba(255,255,255,.2);color:#fff}.ev.h{border:1.5px dashed var(--c);color:var(--c)}.ev.p{border:1.5px solid var(--amb);color:var(--amb)}
.tb{width:100%;border-collapse:collapse;font-size:1.3cqw}
.tb th{text-align:left;font-size:.95cqw;letter-spacing:.1em;text-transform:uppercase;font-weight:600;color:var(--c);padding:.6cqw .9cqw;border-bottom:2px solid var(--c)}
.tb td{padding:.9cqw;border-bottom:1px solid rgba(255,255,255,.14);vertical-align:top;color:var(--l);font-weight:300}
.tb td:first-child{font-weight:700;color:#fff;width:20%}
.tb tr.us td{background:rgba(255,184,77,.12)}
.tb.sm{font-size:.95cqw}.tb.sm td{padding:.32cqw .8cqw}.tb.sm th{padding:.4cqw .8cqw}
.sl-l{font-size:1.25cqw;margin-bottom:.8cqw}
.cover h1{font-size:5.6cqw;max-width:80cqw}
.cover h1 .hl{background:var(--a);padding:0 .8cqw;border-radius:.6cqw;white-space:nowrap}
.clg{width:13cqw;height:auto;display:block}
.bar2{width:9cqw;height:.45cqw;background:var(--c);border-radius:.3cqw;margin-bottom:1.6cqw}
.cf{display:flex;justify-content:space-between;align-items:flex-end;font-size:1.1cqw;color:var(--l);margin-top:auto;padding-bottom:1.5cqw}
</style>
</head>
<body>
<div class="stage" id="stage">
<div class="prog" id="prog"></div>

<!-- 1. Portada -->
<section class="s cover" style="padding:5cqw 6cqw 5.5cqw">
  <img class="clg r" style="--d:.1s" src="%%LOGO%%" alt="Tech and Solve">
  <div class="grow" style="justify-content:center">
    <p class="k r" style="--d:.3s;font-size:1.2cqw">Propuesta de enfoque comercial · Versión 7</p>
    <h1 class="r" style="--d:.6s;font-size:5.6cqw;line-height:1.3;font-weight:700;max-width:80cqw;margin-bottom:1.6cqw">Crecer con el cliente, <span class="hl">no proyecto por proyecto</span></h1>
    <div class="bar2 r" style="--d:1s"></div>
    <p class="sub r" style="--d:1.3s">Cuatro formas de ser competitivos cuando todos ya trabajan con IA</p>
  </div>
  <div class="cf r" style="--d:1.7s"><span>Tech and Solve · Enfoque comercial<br>Documento de uso interno</span><span style="text-align:right">Diciembre de 2026<br>Confidencial</span></div>
</section>

<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">La propuesta</p>
  <h2 class="r" style="--d:.15s">Proponemos <em>cambiar cómo competimos</em>, en este orden</h2>
  <div class="grow">
    <div class="row c3">
      <div class="step r" style="--d:.5s"><div class="n">1</div><div><h3>Equipos compactos senior, con IA y harness</h3><p>Menos personas y más senior, capacitadas, con IA incluida en el servicio y un harness que las ayuda por defecto. Un costo eficiente para el cliente.</p></div></div>
      <div class="step r" style="--d:1s"><div class="n">2</div><div><h3>Todos alimentan el Orbe con lo que ven del cliente</h3><p>Una persona técnica y una comercial convierten ese conocimiento en propuestas para el cliente.</p></div></div>
      <div class="step r" style="--d:1.5s"><div class="n">3</div><div><h3>Proyectos específicos o dominio</h3><p>De ahí salen propuestas puntuales o un modelo de dominio donde nos quedamos con el negocio completo.</p></div></div>
    </div>
    <p class="line r" style="--d:2.2s">No es hacer cada proyecto más rápido y cobrar más: es <em>crecer con el cliente</em>.</p>
    <p class="fine r" style="--d:2.6s">El objetivo no es ganar más: es un costo competitivo y reinvertir el margen en crecer con nuevos servicios.</p>
  </div>
</section>

<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">El cambio en una tabla</p>
  <h2 class="r" style="--d:.15s">Del proyecto a la relación: <em>cambia cómo competimos</em></h2>
  <div class="grow">
  <table class="tb sm r" style="--d:.4s"><thead><tr><th>De</th><th>A</th></tr></thead><tbody>
    <tr><td>Un proyecto a la vez, sacando más ganancia</td><td>Crecer con el cliente, con nuevos servicios</td></tr>
    <tr><td>Trasladar la IA al cliente</td><td>IA incluida en el servicio, para todo el equipo</td></tr>
    <tr><td>Varios roles especializados por proyecto</td><td>Equipos compactos de roles senior</td></tr>
    <tr><td>Esperar la solicitud del cliente</td><td>Propuestas proactivas desde el harness de conocimiento</td></tr>
    <tr><td>Cada rol ve solo su proyecto</td><td>Todos los roles alimentan el Orbe con lo que ven del cliente</td></tr>
    <tr><td>Operadores en todos los roles</td><td>Consultores dedicados al cliente, junto a la ejecución</td></tr>
    <tr><td>Competir por precio</td><td>Competir por valor y por dominio</td></tr>
  </tbody></table>
  <div class="card win r" style="--d:1.4s;margin-top:1cqw;padding:.9cqw 1.4cqw"><div class="t">Por dónde empezamos</div><p style="font-size:1.15cqw">Viva: la IA apenas empieza. Un equipo compacto en un proyecto corto y el Orbe con lo que ya vemos del cliente.</p></div>
  </div>
</section>

<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">El mercado</p>
  <h2 class="r" style="--d:.15s">Cada competidor <em>eligió su camino</em></h2>
  <div class="grow">
  <table class="tb r" style="--d:.4s"><thead><tr><th>Competidor</th><th>Camino que elige</th><th>Cómo juega</th></tr></thead><tbody>
    <tr><td>NTT DATA</td><td>Dominio</td><td>Eligió la IA como dominio: como todo usa IA, al dominarla domina todo en el cliente. Hermético. Claude para su equipo <span class="ev o">Observado</span>. Ingresos de ¥5,0 billones (año fiscal a marzo de 2026) <span class="ev v">Verificado</span></td></tr>
    <tr><td>SETI</td><td>Costo</td><td>Compite por costo para quedarse con proyectos; si uno abre puertas, sacrifica su ganancia. No traslada la IA al cliente <span class="ev o">Observado</span></td></tr>
    <tr><td>Ezy</td><td>Calidad y hermetismo</td><td>Costoso, con calidad. Lo que vende, nadie más lo modifica. GitHub Copilot; el cliente no ve su costo <span class="ev o">Observado</span></td></tr>
    <tr class="us"><td>Tech and Solve</td><td>Calidad en el servicio</td><td>Como Ezy, apostamos por la calidad, pero no somos herméticos ni controlamos el dominio del cliente: le entregamos todo y no nos quedamos con contexto. Sin IA para desarrolladores; reactivos</td></tr>
  </tbody></table>
    <p class="fine r" style="--d:1.8s;margin-top:.6cqw">Observado: relato de Tech and Solve, sin respaldo público. Verificado: fuente oficial.</p></div>
</section>

<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Lo que no alcanza</p>
  <h2 class="r" style="--d:.15s">Hacer cada proyecto más rápido y cobrar más <em>no nos hace competitivos</em></h2>
  <div class="grow"><div class="row c3">
    <div class="card hot r" style="--d:.5s"><div class="t">No basta con</div><h3>Entregar en menos tiempo y cobrar más</h3><p>Todos ya ofrecen servicios con IA, así que todos pueden hacerlo. Y al final nos comparan por precio.</p></div>
    <div class="card hot r" style="--d:1s"><div class="t">No conviene</div><h3>Trasladar al cliente el costo de la IA</h3><p>Los competidores no se lo cobran, o el cliente no lo ve. Nosotros quedamos como el proveedor más caro.</p></div>
    <div class="card hot r" style="--d:1.5s"><div class="t">No es suficiente</div><h3>Pensar un proyecto a la vez</h3><p>Querer sacarle más ganancia e invertir menos a cada uno, porque la IA nos hace más eficientes.</p></div>
  </div>
  <p class="line r" style="--d:2.2s">Con IA todos son más eficientes. La eficiencia sola ya <em>no nos diferencia</em>.</p></div>
</section>

<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">El plan</p>
  <h2 class="r" style="--d:.15s">Hay <em>cuatro formas</em> de ser competitivos, no solo una</h2>
  <div class="grow"><div class="row c4">
    <div class="card r" style="--d:.5s"><div class="t">1 · El piso</div><h3>Todos trabajan con IA</h3><p>Estar al nivel del mercado, con la IA incluida en el servicio y sin trasladarla al cliente.</p></div>
    <div class="card win r" style="--d:1s"><div class="t">2 · Costo</div><h3>Equipos compactos senior</h3><p>Una persona abarca varios roles. Baja el costo operativo y el costo es eficiente para el cliente.</p></div>
    <div class="card win r" style="--d:1.5s"><div class="t">3 · Valor</div><h3>Consultores del cliente y harness</h3><p>Propuestas puntuales, una por una, a partir de lo que el Orbe aprende del cliente.</p></div>
    <div class="card hot r" style="--d:2s"><div class="t">4 · Dominio</div><h3>Ser los primeros en un campo</h3><p>Entrar primero en un campo entero del cliente y ser su referencia, no resolver un solo proyecto.</p></div>
  </div>
  <p class="line r" style="--d:2.7s">Orden: <em>1 y 2 primero</em>, luego 3, y 4 cuando el Orbe ya conoce al cliente.</p>
  <p class="fine r" style="--d:3s">Ninguna depende de cobrar más ni de trasladar la IA al cliente.</p></div>
</section>

<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Forma 2 · Cómo se logra</p>
  <h2 class="r" style="--d:.15s">Menos personas, más senior: <em>capacitar, dar IA y un harness</em> que ayude por defecto</h2>
  <div class="grow"><div class="row c4">
    <div class="card win r" style="--d:.5s"><div class="t">1 · Capacitar</div><h3>Personas que abarcan varios roles</h3><p>Perfiles más senior, de ingeniería de software completa, con formación para cubrir desarrollo, pruebas y operación.</p></div>
    <div class="card win r" style="--d:1s"><div class="t">2 · Dar IA</div><h3>Licencia extendida</h3><p>Claude Ultra para todos, para trabajar toda la jornada sin límites, incluida en el servicio y sin cobrarla aparte.</p></div>
    <div class="card win r" style="--d:1.5s"><div class="t">3 · Un harness por defecto</div><h3>Que ayude en el día a día</h3><p>Para que no se compliquen en lo que implementan: ya trae el conocimiento técnico que cada rol necesita.</p></div>
    <div class="card hot r" style="--d:2s"><div class="t">4 · Reutilizable</div><h3>Queda para la compañía</h3><p>Lo que se construye no es de un proyecto: sirve a todos. Ya lo trabajamos con el proyecto Orbe.</p></div>
  </div>
  <p class="line r" style="--d:2.7s">Con IA y harness, <em>una persona senior cubre lo que antes hacían varios roles</em>.</p>
  <p class="fine r" style="--d:3s">Orbe: proyecto interno de Tech and Solve en marcha, relato del equipo. <span class="ev o">Observado</span></p></div>
</section>

<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Forma 2 · Cuánto vale cada equipo en un mes</p>
  <h2 class="r" style="--d:.15s">Un mes de trabajo: <em>equipo de 5 frente a equipo compacto</em></h2>
  <div class="grow">
    <div class="row c2">
      <div class="card r" style="--d:.5s">
        <div class="t">Equipo de 5 · hoy</div>
        <div style="display:flex;justify-content:space-between;font-size:1.35cqw;padding:.55cqw 0;border-bottom:1px solid rgba(255,255,255,.14)"><span>Líder técnico</span><b>%%LT%%</b></div>
        <div style="display:flex;justify-content:space-between;font-size:1.35cqw;padding:.55cqw 0;border-bottom:1px solid rgba(255,255,255,.14)"><span>Desarrollador</span><b>%%DEV%%</b></div>
        <div style="display:flex;justify-content:space-between;font-size:1.35cqw;padding:.55cqw 0;border-bottom:1px solid rgba(255,255,255,.14)"><span>DevOps</span><b>%%DEVOPS%%</b></div>
        <div style="display:flex;justify-content:space-between;font-size:1.35cqw;padding:.55cqw 0;border-bottom:1px solid rgba(255,255,255,.14)"><span>Scrum Master</span><b>%%SM%%</b></div>
        <div style="display:flex;justify-content:space-between;font-size:1.35cqw;padding:.55cqw 0;border-bottom:1px solid rgba(255,255,255,.14)"><span>QA</span><b>%%QA%%</b></div>
        <div class="lab" style="margin-top:1.2cqw;font-size:1.1cqw;color:var(--mut);letter-spacing:.1em;text-transform:uppercase;font-weight:600">Costo mensual</div>
        <div class="big" style="font-size:3.6cqw">%%T5C%%</div>
      </div>
      <div class="card win r" style="--d:1s">
        <div class="t">Equipo compacto · con IA y harness</div>
        <div style="display:flex;justify-content:space-between;font-size:1.35cqw;padding:.55cqw 0;border-bottom:1px solid rgba(255,255,255,.14)"><span>Arquitecto de software · Claude Ultra</span><b>%%ALT%%</b></div>
        <div style="display:flex;justify-content:space-between;font-size:1.35cqw;padding:.55cqw 0;border-bottom:1px solid rgba(255,255,255,.14)"><span>QA · Claude Ultra</span><b>%%AQA%%</b></div>
        <div style="display:flex;justify-content:space-between;font-size:1.35cqw;padding:.55cqw 0;border-bottom:1px solid rgba(255,255,255,.14)"><span>Licencias de IA (US$400 a TRM %%TRM%%)</span><b>%%LICC%%</b></div>
        <p style="margin-top:1.4cqw;font-size:1.2cqw">Desarrollo, DevOps y coordinación quedan cubiertos con IA y harness. La IA va incluida en el servicio, sin línea aparte para el cliente.</p>
        <div class="lab" style="margin-top:1.2cqw;font-size:1.1cqw;color:var(--mut);letter-spacing:.1em;text-transform:uppercase;font-weight:600">Costo mensual</div>
        <div class="big" style="font-size:3.6cqw;color:var(--c)">%%T2C%%</div>
      </div>
    </div>
    <p class="line r" style="--d:1.6s;text-align:center">El equipo compacto cuesta <em>%%NETC%% menos al mes</em> (%%SAVEPCTC%% %).</p>
    <p class="fine r" style="--d:2s;text-align:center">Tarifas mensuales por rol aportadas por Tech and Solve, por confirmar si son costo o tarifa al cliente. Premisa de igual alcance. <span class="ev p">Por validar</span></p>
  </div>
</section>

<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Forma 2 · Qué pasa con la ganancia</p>
  <h2 class="r" style="--d:.15s">Si cobramos lo mismo, <em>la ganancia sube</em></h2>
  <div class="grow">
    <div class="row c2 r" style="--d:.4s">
      <div><div class="sl-l">Margen de ganancia sobre el costo: <b id="sv6" style="color:var(--c)">30 %</b></div><input type="range" id="sl6" min="10" max="50" step="5" value="30"></div>
      <div><div class="sl-l">Plazo del equipo compacto: <b id="sv7" style="color:var(--c)">1,0 mes</b></div><input type="range" id="sl7" min="1" max="3" step="0.1" value="1"></div>
    </div>
    <table class="tb r" style="--d:.8s;margin-top:.6cqw">
      <thead><tr><th></th><th style="text-align:right">Equipo de 5 · hoy</th><th style="text-align:right">Compacto, cobrando lo mismo</th><th style="text-align:right">Compacto, cobrando costo + margen</th></tr></thead>
      <tbody>
        <tr><td>Costo del servicio</td><td style="text-align:right" id="c5">-</td><td style="text-align:right;background:rgba(34,208,255,.1)" id="c2a">-</td><td style="text-align:right" id="c2b">-</td></tr>
        <tr><td>Precio al cliente</td><td style="text-align:right" id="p5">-</td><td style="text-align:right;background:rgba(34,208,255,.1)" id="p2a">-</td><td style="text-align:right" id="p2b">-</td></tr>
        <tr><td>Ganancia</td><td style="text-align:right" id="g5">-</td><td style="text-align:right;background:rgba(34,208,255,.1)" id="g2a" style="text-align:right;background:rgba(34,208,255,.1);font-weight:800;color:var(--c)">-</td><td style="text-align:right" id="g2b">-</td></tr>
        <tr><td>Ganancia / costo</td><td style="text-align:right" id="r5">-</td><td style="text-align:right;background:rgba(34,208,255,.1)" id="r2a">-</td><td style="text-align:right" id="r2b">-</td></tr>
        <tr><td>Precio frente a hoy</td><td style="text-align:right">-</td><td style="text-align:right;background:rgba(34,208,255,.1)">Igual</td><td style="text-align:right" id="d2b">-</td></tr>
      </tbody>
    </table>
    <div class="verd r" id="verd1" style="--d:1.2s"></div>
    <p class="fine r" style="--d:1.4s">Ejercicio en COP: tarifa igual a costo, margen sobre el costo (30 %: costo 100 millones, precio 130), igual alcance, licencias de IA incluidas. <span class="ev p">Por validar</span></p>
  </div>
</section>

<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Forma 3 · El Orbe</p>
  <h2 class="r" style="--d:.15s">Todos los roles alimentan el Orbe, y <em>una persona técnica</em> lo convierte en propuestas</h2>
  <div class="grow"><div class="flow">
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
  <p class="fine r" style="--d:3.2s;margin-top:.8cqw">Fuentes que hoy vemos: Datadog y código fuente del cliente; boards de Jira por confirmar. El uso de datos del cliente depende de lo que autorice el contrato. <span class="ev p">Por validar</span></p></div>
</section>

<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Forma 3 · Quién lo hace</p>
  <h2 class="r" style="--d:.15s">Consultores del cliente, <em>no operadores</em> de un proyecto</h2>
  <div class="grow">
    <div class="k r" style="--d:.4s;margin-bottom:.6cqw">Con el cliente, siempre · fuera del servicio prestado</div>
    <div class="row c2 r" style="--d:.5s">
      <div class="card win"><div class="t">Talento comercial</div><p>Negocia, proyecta y abre oportunidades. Siempre con el cliente.</p></div>
      <div class="card win"><div class="t">Contraparte técnica</div><p>Ve al cliente completo, no solo un proyecto.</p></div>
    </div>
    <p class="r" style="--d:1.2s;margin:1.2cqw 0;font-size:1.4cqw;color:var(--c);font-weight:600;text-align:center">Juntos identifican oportunidades, apoyados en el harness de conocimiento del cliente</p>
    <div class="k r" style="--d:1.6s;margin-bottom:.6cqw">En la ejecución</div>
    <div class="row r" style="--d:1.7s;grid-template-columns:2fr 1fr">
      <div class="card"><div class="t">Talento full stack</div><p>Equipos compactos con sistemas agénticos y harness.</p></div>
      <div class="card hot"><div class="t">Equipo transversal</div><p>Capacita en el harness y lo mejora con cada cliente.</p></div>
    </div>
    <p class="fine r" style="--d:2.4s">Quien pasa a ser netamente operativo pierde la visión de negocio: por eso estos roles se separan de la ejecución. Hoy, el apoyo transversal (por ejemplo, el líder de calidad en PUI) no se cobra a ningún proyecto.</p>
  </div>
</section>

<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Forma 4 · Dominio</p>
  <h2 class="r" style="--d:.15s">Entrar primero donde el cliente tiene la falencia: <em>el dominio</em></h2>
  <div class="grow"><div class="row c2" style="grid-template-columns:1.1fr 1fr">
    <div class="card r" style="--d:.5s"><div class="t">SURA · lo que vimos <span class="ev o">Observado</span></div>
      <ul><li>NTT DATA creó IA First para dominar toda iniciativa de IA de SURA, y lo usó como argumento para que trabajaran solo con ellos.</li><li>Su harness trae la arquitectura y los lineamientos de IA: un arquitecto recién llegado hacía propuestas muy asertivas desde el primer día.</li><li><b>No peleó por un proyecto: peleó por el dominio de la IA.</b></li></ul></div>
    <div style="display:flex;flex-direction:column;gap:1.2cqw">
      <div class="card hot r" style="--d:1.1s"><div class="t">Viva · IA <span class="ev h">Hipótesis</span></div><p>El cliente no tiene conocimiento en IA y está empezando. NTT DATA podría estar intentando quedarse con ese espacio.</p></div>
      <div class="card win r" style="--d:1.6s"><div class="t">Otro cliente, otro campo</div><p>Dudas de arquitectura: gobierno de arquitectura. Dudas de seguridad: gobierno de seguridad.</p></div>
    </div>
  </div>
  <p class="line r" style="--d:2.2s">Una propuesta puntual resuelve un problema; <em>el dominio nos hace la referencia en un campo entero</em>.</p></div>
</section>

<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Cómo crecemos</p>
  <h2 class="r" style="--d:.15s">El objetivo no es ganar más: <em>el ahorro se reinvierte</em> en crecer con el cliente</h2>
  <div class="grow">
    <div class="row c3 r" style="--d:.4s">
      <div><div class="sl-l">Personas dedicadas al cliente y a nuevos servicios: <b id="sv3" style="color:var(--c)">3</b></div><input type="range" id="sl3" min="0" max="8" step="1" value="3"></div>
      <div><div class="sl-l">Proyectos compactos en paralelo: <b id="sv4" style="color:var(--c)">2</b></div><input type="range" id="sl4" min="0" max="6" step="1" value="2"></div>
      <div><div class="sl-l">Parte del ahorro que se reinvierte: <b id="sv5" style="color:var(--c)">100 %</b></div><input type="range" id="sl5" min="0" max="100" step="10" value="100"></div>
    </div>
    <div class="row c3 r" style="--d:.9s;margin-top:1.6cqw">
      <div class="card"><div class="t">Ahorro mensual que se reinvierte</div><div class="big" style="font-size:2.8cqw;color:var(--c)" id="og">$0</div></div>
      <div class="card"><div class="t">Costo mensual del equipo a sumar</div><div class="big" style="font-size:2.8cqw" id="oc">$0</div></div>
      <div class="card" id="ocard"><div class="t">Balance mensual</div><div class="big" style="font-size:2.8cqw" id="ob">$0</div></div>
    </div>
    <div class="verd r" id="ov" style="--d:1.2s"></div>
    <p class="fine r" style="--d:1.4s">Ilustración: usa el ahorro de costo por proyecto compacto (%%NETC%% al mes, con la premisa por validar) y el valor mensual del líder técnico (%%LT%%) como referencia del costo de cada persona. No incluye ingresos por contratos nuevos, que es lo que se busca. El costo real del equipo y la inversión de arranque: con Finanzas. <span class="ev p">Por validar</span></p>
  </div>
</section>

<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Cómo se ve que funciona</p>
  <h2 class="r" style="--d:.15s">Cada forma <em>se mide distinto</em></h2>
  <div class="grow">
  <table class="tb r" style="--d:.4s"><thead><tr><th>Forma</th><th>Qué se gana</th><th>Cómo se ve que funciona</th></tr></thead><tbody>
    <tr><td>1 y 2 · IA para todos y equipos compactos</td><td>Un costo operativo menor y un costo eficiente para el cliente.</td><td>Proyecto corto con menos personas: alcance, plazo y costo frente a un equipo de 5.</td></tr>
    <tr><td>3 · Consultores y harness</td><td>Propuestas proactivas y nuevos servicios con el cliente.</td><td>Propuestas proactivas que el cliente acepta y servicios nuevos contratados <span class="ev h">Hipótesis</span></td></tr>
    <tr><td>4 · Dominio</td><td>Ser la referencia del cliente en un campo.</td><td>Un plan propio, por diseñar <span class="tag p">Pendiente</span></td></tr>
  </tbody></table>
  <p class="line r" style="--d:1.2s">Una no depende de la otra: <em>se pueden probar y crecer por separado</em>.</p></div>
</section>

<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Riesgos</p>
  <h2 class="r" style="--d:.15s">Los riesgos que vemos y <em>cómo los mitigamos</em></h2>
  <div class="grow">
  <table class="tb r" style="--d:.4s"><thead><tr><th>Riesgo</th><th>Mitigación propuesta</th><th>Estado</th></tr></thead><tbody>
    <tr><td>Datos del cliente</td><td>Usar solo lo que el contrato autoriza por escrito, con el harness separado por cliente y revisión legal antes de empezar.</td><td><span class="ev p">Por validar</span></td></tr>
    <tr><td>Dependencia de la herramienta</td><td>Harness portable entre modelos, licencias empresariales y un proveedor alterno identificado.</td><td><span class="ev h">Hipótesis</span></td></tr>
    <tr><td>Dependencia de pocas personas</td><td>Conocimiento en el harness, parejas de arquitecto de software y QA, y documentación al día.</td><td><span class="ev h">Hipótesis</span></td></tr>
    <tr><td>Calidad con menos revisión</td><td>QA dedicado, pruebas automatizadas en el pipeline y criterios de aceptación con el cliente.</td><td><span class="ev h">Hipótesis</span></td></tr>
    <tr><td>Alcance</td><td>El equipo compacto aplica a proyectos pequeños end-to-end; los grandes siguen con equipos más amplios.</td><td><span class="ev v">Definido</span></td></tr>
  </tbody></table></div>
</section>

<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Anexo</p>
  <h2 class="r" style="--d:.15s">Qué sabemos y <em>qué falta validar</em></h2>
  <div class="grow">
  <table class="tb sm r" style="--d:.3s"><thead><tr><th>Dato</th><th>Nivel</th><th>Cómo se valida</th></tr></thead><tbody>
    <tr><td>Ingresos de NTT DATA: ¥5.004,6 mil millones</td><td><span class="ev v">Verificado</span></td><td>nttdata.com/global/en/about-us/profile</td></tr>
    <tr><td>Licencia Claude Ultra: US$200 al mes por persona</td><td><span class="ev v">Verificado</span></td><td>claude.com/pricing, 26 de noviembre de 2026</td></tr>
    <tr><td>Pago programado: 2 personas, 5 semanas, USD 19.974</td><td><span class="ev v">Verificado</span></td><td>Propuesta de Tech and Solve en Viva</td></tr>
    <tr><td>IA en Ezy, NTT DATA y SETI; SETI sin trasladarla</td><td><span class="ev o">Observado</span></td><td>Fuentes públicas o conversación con el cliente</td></tr>
    <tr><td>Caso SURA: IA First y el harness de NTT DATA</td><td><span class="ev o">Observado</span></td><td>Contraste con SURA</td></tr>
    <tr><td>Orbe: proyecto interno en marcha, harness reutilizable</td><td><span class="ev o">Observado</span></td><td>Equipo de Tech and Solve</td></tr>
    <tr><td>NTT DATA intentando dominar la IA en Viva</td><td><span class="ev h">Hipótesis</span></td><td>Conversación con el cliente</td></tr>
    <tr><td>Tarifas por rol (costo o tarifa al cliente) y TRM de %%TRM%%</td><td><span class="ev p">Por validar</span></td><td>Finanzas, con tarifas en USD</td></tr>
    <tr><td>Mismo alcance con 2 personas</td><td><span class="ev p">Por validar</span></td><td>Piloto</td></tr>
    <tr><td>Uso de código, Datadog y Jira del cliente</td><td><span class="ev p">Por validar</span></td><td>Contrato y revisión legal</td></tr>
  </tbody></table></div>
</section>

<div class="hint">← → o clic para avanzar · F pantalla completa</div>
<div class="nav"><button id="pv" aria-label="Anterior">←</button><span id="pg">1 / 11</span><button id="nx" aria-label="Siguiente">→</button></div>
</div>

<script>
(function(){
var T5=%%T5%%,T2=%%T2%%,NET=%%NET%%,BREAK=%%BREAK%%;
var S=[].slice.call(document.querySelectorAll('.s')),i=-1,timers=[];
function cop(n){return '$'+Math.round(n).toLocaleString('es-CO')}
function fmt(v,f){
  if(f==='pct1')return v.toFixed(1).replace('.',',')+' %';
  if(f==='x1')return v.toFixed(1).replace('.',',')+'×';
  if(f==='int')return String(Math.round(v));
  return String(v)}
var gen=0;
function tween(el,from,to,dur,render){
  var my=gen,t0=performance.now();
  (function st(){if(my!==gen)return;var p=Math.min(1,(performance.now()-t0)/dur),e=1-Math.pow(1-p,3);
    el.textContent=render(from+(to-from)*e);if(p<1)setTimeout(st,16)})()}
function later(fn,ms){timers.push(setTimeout(fn,ms))}
function reset(s){
  [].forEach.call(s.querySelectorAll('.cnt'),function(c){c.textContent=fmt(0,c.dataset.fmt)});
  [].forEach.call(s.querySelectorAll('.fig.pre'),function(f){f.classList.remove('in')});
  [].forEach.call(s.querySelectorAll('.fig.gone'),function(f){f.classList.remove('gone')});
  [].forEach.call(s.querySelectorAll('.fig.up'),function(f){f.classList.remove('up')});
  [].forEach.call(s.querySelectorAll('.nd.lit'),function(f){f.classList.remove('lit')});
  var p=document.getElementById('pill5');if(p)p.classList.remove('show');
  var a=document.getElementById('tot4');if(a)a.textContent='$0';
  var b=document.getElementById('tot5');if(b)b.textContent=cop(T5)}
function play(s){
  [].forEach.call(s.querySelectorAll('.cnt'),function(c,k){
    later(function(){tween(c,0,parseFloat(c.dataset.to),1500,function(v){return fmt(v,c.dataset.fmt)})},500+k*400)});
  if(s.dataset.tl==='build'){
    var figs=s.querySelectorAll('.fig.pre'),vals=[%%RV%%],acc=0;
    [].forEach.call(figs,function(f,k){later(function(){f.classList.add('in');var from=acc;acc+=vals[k];
      tween(document.getElementById('tot4'),from,acc,600,cop)},700+k*650)})}
  if(s.dataset.tl==='loop'){
    var nd=s.querySelectorAll('.nd'),order=[0,1,3,2],k=0;
    (function tick(){[].forEach.call(nd,function(n){n.classList.remove('lit')});nd[order[k%4]].classList.add('lit');k++;later(tick,1400)})()}
  if(s.dataset.tl==='shift'){
    later(function(){['g1','g2','g3'].forEach(function(id){document.getElementById(id).classList.add('gone')});
      [].forEach.call(s.querySelectorAll('.fig.keep'),function(f){f.classList.add('up')});
      tween(document.getElementById('tot5'),T5,T2,1600,cop);
      later(function(){document.getElementById('pill5').classList.add('show')},1500)},2200)}}
function show(n){
  n=Math.max(0,Math.min(S.length-1,n));if(n===i)return;
  timers.forEach(clearTimeout);timers=[];gen++;
  if(i>=0)S[i].classList.remove('active');
  i=n;reset(S[i]);void S[i].offsetWidth;S[i].classList.add('active');play(S[i]);
  document.getElementById('prog').style.width=((i+1)/S.length*100)+'%';
  document.getElementById('pg').textContent=(i+1)+' / '+S.length;
  try{history.replaceState(null,'','#'+(i+1))}catch(e){}}
document.addEventListener('keydown',function(e){
  if(e.target&&e.target.tagName==='INPUT'&&(e.key==='ArrowLeft'||e.key==='ArrowRight'))return;
  if(['ArrowRight','ArrowDown','PageDown',' ','Enter'].indexOf(e.key)>-1){e.preventDefault();show(i+1)}
  else if(['ArrowLeft','ArrowUp','PageUp','Backspace'].indexOf(e.key)>-1){e.preventDefault();show(i-1)}
  else if(e.key==='f'||e.key==='F'){var d=document.documentElement;document.fullscreenElement?document.exitFullscreen():d.requestFullscreen&&d.requestFullscreen()}});
document.getElementById('nx').onclick=function(){show(i+1)};
document.getElementById('pv').onclick=function(){show(i-1)};
document.getElementById('stage').addEventListener('click',function(e){
  if(e.target.closest('button,input,.card'))return;
  var r=this.getBoundingClientRect();show(e.clientX-r.left>r.width/2?i+1:i-1)});
var tx=null;document.addEventListener('touchstart',function(e){tx=e.touches[0].clientX});
document.addEventListener('touchend',function(e){if(tx===null)return;var d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>50)show(d<0?i+1:i-1);tx=null});
// ejercicio de ganancia
var sl6=document.getElementById('sl6'),sl7=document.getElementById('sl7');
function pc(x){return x.toFixed(1).replace('.',',')+' %'}
function upd1(){var m=parseInt(sl6.value)/100,mo=parseFloat(sl7.value),ms=mo.toFixed(1).replace('.',',');
  document.getElementById('sv6').textContent=sl6.value+' %';document.getElementById('sv7').textContent=ms+(mo===1?' mes':' meses');
  var c5=T5,p5=c5*(1+m),g5=p5-c5,c2=T2*mo,g2=p5-c2,p2b=c2*(1+m),g2b=c2*m;
  function set(id,t){document.getElementById(id).textContent=t}
  set('c5',cop(c5));set('c2a',cop(c2));set('c2b',cop(c2));
  set('p5',cop(p5));set('p2a',cop(p5));set('p2b',cop(p2b));
  set('g5',cop(g5));set('g2a',cop(g2));set('g2b',cop(g2b));
  set('r5',pc(m*100));set('r2a',pc(g2/c2*100));set('r2b',pc(m*100));
  set('d2b','-'+pc((1-p2b/p5)*100));
  var v=document.getElementById('verd1'),d=g2-g5;
  if(d>0){v.className='verd ok';v.innerHTML='Cobrando lo mismo, la ganancia sube '+cop(d)+' al mes.<br><span style="font-size:1.4cqw;font-weight:400;color:var(--l)">'+(g2/g5).toFixed(1).replace('.',',')+' veces la ganancia de hoy. Deja de convenir pasados '+String(BREAK.toFixed(1)).replace('.',',')+' meses.</span>'}
  else{v.className='verd no';v.innerHTML='Con este plazo la ganancia cae '+cop(-d)+' frente a hoy.<br><span style="font-size:1.4cqw;font-weight:400;color:var(--l)">Pasado el punto de equilibrio ('+String(BREAK.toFixed(1)).replace('.',',')+' meses) deja de convenir.</span>'}}
[sl6,sl7].forEach(function(e){e.addEventListener('input',upd1)});upd1();
// caso de negocio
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
var h=parseInt((location.hash||'').slice(1),10);show(isNaN(h)?0:h-1);
})();
</script>
</body>
</html>
'''

SVG = '<svg viewBox="0 0 40 52" width="100%" aria-hidden="true"><circle cx="20" cy="13" r="9" fill="currentColor"/><path d="M3 51c0-13 7-21 17-21s17 8 17 21z" fill="currentColor"/></svg>'
ARROW = '<svg viewBox="0 0 24 16" aria-hidden="true"><path d="M1 8h19M14 2l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
html = TEMPLATE.replace("%%SVG%%", SVG).replace("%%ARROW%%", ARROW)
html = html.replace("%%RV%%", ",".join(str(R[k]) for k in ("lt", "dev", "devops", "sm", "qa")))
for k, v in VALUES.items():
    html = html.replace(k, v)
assert "%%" not in html, re.findall(r"%%\w+%%", html)
open(os.path.join(out, "presentacion-ia-tech-v7.html"), "w", encoding="utf-8").write(html)
