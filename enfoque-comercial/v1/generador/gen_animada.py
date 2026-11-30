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
P2 = R["lt"] + R["qa"]
LIC = (ULTRA + MAX) * TRM
T2 = P2 + LIC
NET = T5 - T2

def cop(n): return "$" + f"{round(n):,}".replace(",", ".")

VALUES = {
    "%%T5%%": str(T5), "%%T2%%": str(T2), "%%P2%%": str(P2), "%%LIC%%": str(LIC), "%%NET%%": str(NET),
    "%%T5C%%": cop(T5), "%%T2C%%": cop(T2), "%%NETC%%": cop(NET), "%%LICC%%": cop(LIC),
    "%%LT%%": cop(R["lt"]), "%%DEV%%": cop(R["dev"]), "%%DEVOPS%%": cop(R["devops"]), "%%SM%%": cop(R["sm"]), "%%QA%%": cop(R["qa"]),
    "%%ULTRAC%%": cop(ULTRA * TRM), "%%MAXC%%": cop(MAX * TRM), "%%TRM%%": cop(TRM),
    "%%SAVEPCT%%": f"{NET/T5*100:.1f}", "%%SAVEPCTC%%": f"{NET/T5*100:.1f}".replace(".", ","), "%%BREAK%%": f"{T5/T2:.2f}",
    "%%LICPCT%%": f"{LIC/T2*100:.1f}".replace(".", ","),
    "%%LOGO%%": LOGO,
}

TEMPLATE = r'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Tech and Solve - Equipos compactos con IA</title>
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
    <p class="k r" style="--d:.3s;font-size:1.2cqw">Propuesta de enfoque comercial</p>
    <h1 class="r" style="--d:.6s;font-size:5.6cqw;line-height:1.3;font-weight:700;max-width:80cqw;margin-bottom:1.6cqw">Un nuevo modelo para <span class="hl">seguir siendo competitivos</span></h1>
    <div class="bar2 r" style="--d:1s"></div>
    <p class="sub r" style="--d:1.3s">Lo que exige el mercado y la decisión que nos corresponde tomar</p>
  </div>
  <div class="cf r" style="--d:1.7s"><span>Tech and Solve · Enfoque comercial<br>Documento de uso interno</span><span style="text-align:right">Noviembre de 2026<br>Confidencial</span></div>
</section>

<!-- 2. El mercado cambió -->
<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">El mercado ya cambió</p>
  <h2 class="r" style="--d:.15s">El mercado ya cambió, y quien crece rápido lo hace con <em>fórmulas agresivas</em></h2>
  <div class="grow"><div class="row c4">
    <div class="card r" style="--d:.5s"><div class="t">Compite en Viva</div><h3>Ezy</h3><p>GitHub Copilot para sus desarrolladores. La tienen, aunque el cliente no ve su costo.</p></div>
    <div class="card r" style="--d:.9s"><div class="t">Crece con fórmulas agresivas</div><h3>NTT DATA</h3><p>Claude para su equipo de trabajo. Propuestas sin margen e IA First en SURA.</p></div>
    <div class="card r" style="--d:1.3s"><div class="t">Compite por precio y por cómo vende</div><h3>SETI</h3><p>A veces va con proyectos aunque no tengan ganancia, y no traslada al cliente el costo de la IA.</p></div>
    <div class="card hot r" style="--d:1.9s"><div class="t">Hoy</div><h3>Tech and Solve</h3><p>Sin IA para los desarrolladores. El costo de los tokens se lo trasladamos al cliente.</p></div>
  </div>
  <p class="fine r" style="--d:2.2s">Datos de proveedores aportados por Tech and Solve, pendientes de validar con fuente pública.</p></div>
</section>

<!-- 3. Tres caminos para ganar o perder una cuenta -->
<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Cómo se pierden las cuentas</p>
  <h2 class="r" style="--d:.15s">Hay <em>tres caminos</em> para quedarse con una cuenta</h2>
  <div class="grow"><div class="row c3">
    <div class="card r" style="--d:.5s"><div class="t">Por valor</div><h3>Propuestas que el cliente no esperaba</h3><p>El competidor llega con algo que el cliente no pidió y en lo que encuentra valor.</p><p style="margin-top:.8cqw"><b>Hoy somos reactivos:</b> esperamos la solicitud.</p></div>
    <div class="card hot r" style="--d:1.1s"><div class="t">Por dominio</div><h3>Quedarse con un área de negocio</h3><p>NTT DATA en SURA no peleó por un proyecto: se quedó con el dominio de la IA, que hoy abarca casi cualquier iniciativa.</p><p style="margin-top:.8cqw"><b>Hoy no tenemos una estrategia de dominio.</b></p></div>
    <div class="card r" style="--d:1.7s"><div class="t">Por costo</div><h3>Competir solo por el costo del servicio</h3><p>SETI y NTT DATA van a veces sin ganancia, y SETI no traslada la IA al cliente. Ezy la tiene habilitada y el cliente no ve su costo.</p><p style="margin-top:.8cqw"><b>Hoy peleamos proyecto por proyecto,</b> sin IA habilitada y cuidando el margen.</p></div>
  </div>
  <p class="line r" style="--d:2.4s">En los tres hay que competir. Lo importante es <em>elegir a conciencia</em> en cuál jugamos.</p></div>
</section>

<!-- 3a. Lo que ve el cliente en Viva -->
<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Camino del costo · Lo que pasa en Viva</p>
  <h2 class="r" style="--d:.15s">El cliente compara <em>precios visibles</em>, no costos reales</h2>
  <div class="grow"><div class="cmp">
    <div class="cc r" style="--d:.5s"><div class="ch">Propuesta de Tech and Solve</div>
      <div class="stk"><div class="seg ia"><b>IA</b>se la mostramos</div><div class="seg ppl">Equipo</div></div>
      <div class="cv">El cliente ve un precio <b>más alto</b></div></div>
    <div class="cc r" style="--d:1s"><div class="ch">Propuesta de Ezy</div>
      <div class="stk"><div class="seg ia ghost r" style="--d:2.2s"><b>IA</b>la tienen, no se la muestran</div><div class="seg ppl">Equipo</div></div>
      <div class="cv">El cliente ve un precio <b>más bajo</b></div></div>
    <div class="cx r" style="--d:1.5s"><ul>
      <li>El cliente dice que somos costosos y que otros no cobran la IA.</li>
      <li>Hablando con personas de Ezy, supimos que <b>sí la tienen habilitada</b>.</li>
      <li>Quizá el cliente no lo sabe, o el costo no se le transparenta.</li></ul></div>
  </div>
  <p class="line r" style="--d:3s">Los dos tienen IA. <em>Solo uno la muestra como cobro.</em></p>
  <p class="fine r" style="--d:3.2s">Ilustración conceptual: las alturas no representan cifras. Relato de Tech and Solve sobre Viva, pendiente de respaldo público.</p></div>
</section>

<!-- 3b. Lo que aprendimos en SURA -->
<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Camino del dominio · Lo que aprendimos en SURA</p>
  <h2 class="r" style="--d:.15s">El conocimiento del cliente <em>vive en el harness</em>, no en la persona</h2>
  <div class="grow"><div class="row c2" style="grid-template-columns:1.25fr 1fr;align-items:center">
    <div style="display:flex;flex-direction:column;gap:1.5cqw">
      <div class="step r" style="--d:.5s"><div class="n">1</div><div><h3>Crearon IA First</h3><p>Un proyecto independiente para dominar toda iniciativa de IA de SURA.</p></div></div>
      <div class="step r" style="--d:1.1s"><div class="n">2</div><div><h3>Lo usaron como argumento</h3><p>Para que SURA trabajara solo con ellos, como proveedor autorizado.</p></div></div>
      <div class="step r" style="--d:1.7s"><div class="n">3</div><div><h3>Construyeron un harness completo</h3><p>Con las definiciones de arquitectura de los procesos de IA y la documentación de los sistemas agénticos.</p></div></div>
    </div>
    <div class="card win r" style="--d:2.4s;padding:2.2cqw 2.2cqw"><div class="t">Lo que vimos desde adentro</div><p style="font-size:1.6cqw;line-height:1.5">Un arquitecto recién contratado por NTT DATA hacía propuestas <b>muy asertivas desde el primer día</b>, porque seguían todos los lineamientos de IA First.</p><p style="font-size:1.6cqw;line-height:1.5;margin-top:1cqw">Él no tenía el conocimiento de negocio. <b>Lo tenía el harness.</b> Así garantizan que el servicio es bueno.</p><p style="font-size:1.6cqw;line-height:1.5;margin-top:1cqw">NTT DATA <b>no peleó por un proyecto: peleó por el dominio de la IA.</b></p></div>
  </div>
  <p class="fine r" style="--d:2.8s">Relato de Tech and Solve, observado en SURA; pendiente de respaldo público.</p></div>
</section>

<!-- 6. Lo que el mercado exige -->
<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Lo que exige el mercado</p>
  <h2 class="r" style="--d:.15s">Lo que necesitamos para competir <em>en los tres caminos</em></h2>
  <div class="grow"><div class="row c3">
    <div class="card win r" style="--d:.5s"><div class="t">1 · Entregar distinto · camino del costo</div><h3>Equipos compactos, full stack</h3><p>Menos roles especializados y más talento que cubre varios, con sistemas agénticos y un harness que lo respalde.</p></div>
    <div class="card win r" style="--d:1s"><div class="t">2 · Conocer al cliente · caminos de valor y dominio</div><h3>Gente aliada al cliente</h3><p>Personas que entienden su negocio y abren nuevas oportunidades, apoyadas en un harness de conocimiento del cliente.</p></div>
    <div class="card win r" style="--d:1.5s"><div class="t">3 · Tener gente preparada · sostiene los tres</div><h3>Capacitación y herramientas</h3><p>Que quien hoy ejerce un rol especializado pueda ejercer varios, con IA extendida y soporte.</p></div>
  </div>
  <p class="line r" style="--d:2.2s">Y lo primero que cambia no es la herramienta: es <em>la mentalidad</em>.</p></div>
</section>

<!-- 7. Mentalidad -->
<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">El cambio de mindset</p>
  <h2 class="r" style="--d:.15s">Usar IA no es <em>cobrar más por entregar en menos tiempo</em></h2>
  <div class="grow"><div class="row c2">
    <div class="card hot r" style="--d:.5s"><div class="t">Mentalidad que hay que evitar</div><h3>Pensar servicio por servicio</h3><p>Por ejemplo: cobrar un 30 % más y entregar en un 50 % menos de tiempo, como si la IA solo moviera el precio y el plazo de cada servicio.</p><p class="fine">Ejemplo ilustrativo, no un dato.</p></div>
    <div class="card win r" style="--d:1.1s"><div class="t">Mentalidad nueva</div><h3>Si se sabe usar, se abren otros caminos</h3>
      <ul><li>El objetivo no es ganar más por cada servicio con IA, sino <b>cerrar más contratos</b> con propuestas más llamativas.</li><li>El costo-beneficio cambia: no se logra literalmente con cada servicio; parte de entender el negocio del cliente y sus necesidades.</li><li>Nosotros mismos abrimos camino a nuevos proyectos.</li></ul></div>
  </div>
  <p class="line r" style="--d:1.9s">La inversión más grande es en <em>el cambio de mindset</em>.</p></div>
</section>

<!-- 7b. El dinero adicional -->
<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Para qué es el margen adicional</p>
  <h2 class="r" style="--d:.15s">El objetivo es <em>cerrar más contratos</em>, y reinvertir lo que quede</h2>
  <div class="grow"><div class="flow">
    <div class="card r" style="--d:.5s"><div class="t">Para el cliente</div><h3>Propuestas más llamativas</h3><p>Equipos compactos y harness permiten propuestas que al cliente le resultan más atractivas.</p></div>
    <div class="ar r" style="--d:.9s">%%ARROW%%</div>
    <div class="card win r" style="--d:1.1s"><div class="t">Resultado</div><h3>Más contratos cerrados</h3><p>Ganar más cuentas, no cobrar más por cada servicio.</p></div>
    <div class="ar r" style="--d:1.5s">%%ARROW%%</div>
    <div class="card r" style="--d:1.7s"><div class="t">Lo que queda</div><h3>Margen adicional</h3><p>Un modelo de costo que deja más margen de ganancia.</p></div>
    <div class="ar r" style="--d:2.1s">%%ARROW%%</div>
    <div class="card hot r" style="--d:2.3s"><div class="t">Reinversión en la compañía</div><ul>
      <li>Talento de cara al cliente, dedicado y fuera del servicio prestado</li>
      <li>Equipo transversal que capacita en el harness y lo mejora con cada cliente</li>
      <li>Talento full stack, que cobra algo más</li>
      <li>Licencias de IA</li></ul></div>
  </div>
  <p class="line r" style="--d:3s">Y la reinversión hace las propuestas <em>aún más llamativas</em>.</p>
  <p class="fine r" style="--d:3.3s">Las dos licencias del equipo compacto pesan %%LICPCT%% % de su costo. Cuánto se reinvierte y en qué orden: por discutir.</p></div>
</section>

<!-- 4. La raíz -->
<section class="s" data-tl="build">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">La raíz</p>
  <h2 class="r" style="--d:.15s">No es el talento: es <em>cómo armamos el equipo</em></h2>
  <div class="grow">
    <div class="team" id="t5">
      <div class="fig pre" data-add="%%LT%%"><div class="ic">%%SVG%%</div><div class="rl">Líder técnico</div><div class="cs">%%LT%%</div></div>
      <div class="fig pre"><div class="ic">%%SVG%%</div><div class="rl">Desarrollador</div><div class="cs">%%DEV%%</div></div>
      <div class="fig pre"><div class="ic">%%SVG%%</div><div class="rl">DevOps</div><div class="cs">%%DEVOPS%%</div></div>
      <div class="fig pre"><div class="ic">%%SVG%%</div><div class="rl">Scrum Master</div><div class="cs">%%SM%%</div></div>
      <div class="fig pre"><div class="ic">%%SVG%%</div><div class="rl">QA</div><div class="cs">%%QA%%</div></div>
    </div>
    <div class="total"><div class="lab">Un mes de desarrollo end-to-end</div><div class="big" id="tot4">$0</div></div>
    <p class="fine r" style="--d:3.2s;text-align:center">Más personas, más inversión y más gestión: con 5 personas hay 10 canales de comunicación entre ellas. Tarifas mensuales aportadas por Tech and Solve; un perfil por rol (supuesto).</p>
  </div>
</section>

<!-- 5. El giro -->
<section class="s" data-tl="shift">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">El giro</p>
  <h2 class="r" style="--d:.15s">Dos personas senior, <em>con un harness de IA</em></h2>
  <div class="grow">
    <div class="team" id="t52">
      <div class="fig keep" data-b="Claude Ultra · US$200"><div class="ic">%%SVG%%</div><div class="rl">Líder técnico</div><div class="cs">%%LT%%</div><div class="bd">Claude Ultra · US$200</div></div>
      <div class="fig" id="g1"><div class="ic">%%SVG%%</div><div class="rl">Desarrollador</div><div class="cs">%%DEV%%</div></div>
      <div class="fig" id="g2"><div class="ic">%%SVG%%</div><div class="rl">DevOps</div><div class="cs">%%DEVOPS%%</div></div>
      <div class="fig" id="g3"><div class="ic">%%SVG%%</div><div class="rl">Scrum Master</div><div class="cs">%%SM%%</div></div>
      <div class="fig keep"><div class="ic">%%SVG%%</div><div class="rl">QA</div><div class="cs">%%QA%%</div><div class="bd">Claude Max · US$100</div></div>
    </div>
    <div class="harn r" style="--d:.5s"><b>Harness</b> · la práctica de desarrollo con IA: skills de entrega (desarrollo, DevOps, pruebas) + conocimiento del cliente (arquitectura, procesos, documentación)</div>
    <div class="total" style="margin-top:1.2cqw"><div class="lab">El mismo alcance, un mes</div><div class="big" id="tot5">%%T5C%%</div><div style="margin-top:1.2cqw"><span class="pill" id="pill5">−%%SAVEPCTC%%&nbsp;%</span></div></div>
    <p class="fine r" style="--d:.6s;text-align:center;max-width:78cqw;margin-left:auto;margin-right:auto">El líder técnico desarrolla, despliega y automatiza pruebas; el QA identifica escenarios y paraleliza la certificación. Licencias a TRM %%TRM%%. Es un orden de magnitud ilustrativo: el costo-beneficio real no se calcula servicio por servicio (diapositiva 7). Premisa por validar con un proyecto real.</p>
  </div>
</section>

<!-- 7. Y si tardamos más -->
<section class="s" data-slider="time">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">La objeción de siempre</p>
  <h2 class="r" style="--d:.15s">¿Y si el equipo compacto <em>tarda más</em>?</h2>
  <div class="grow">
    <div class="r" style="--d:.5s;font-size:1.5cqw;margin-bottom:1cqw">Mueve el plazo del equipo compacto: <b id="mo" style="color:var(--c)">1,0 mes</b></div>
    <div class="r" style="--d:.6s"><input type="range" id="sl1" min="1" max="3" step="0.1" value="1"></div>
    <div class="r" style="--d:.8s;margin-top:1.4cqw">
      <div class="bl"><span>Equipo de 5 · 1 mes</span><b>%%T5C%%</b></div><div class="bar"><i style="width:100%;background:#7a5be0"></i></div>
      <div class="bl"><span>Equipo compacto · <span id="mo2">1,0</span> mes(es)</span><b id="v2">%%T2C%%</b></div><div class="bar"><i id="b2" style="width:42%;background:var(--c)"></i></div>
    </div>
    <div class="verd r" id="verd1" style="--d:1s"></div>
    <p class="fine r" style="--d:1.1s">El equipo compacto cuesta %%T2C%% al mes con licencias; el de 5, %%T5C%% por mes. Compara un mes del equipo de 5 con el plazo elegido para el compacto. Cálculo sobre costo, no sobre precio.</p>
  </div>
</section>

<!-- 11. Estructura con el cliente -->
<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Cómo abordamos al cliente</p>
  <h2 class="r" style="--d:.15s">Una estructura distinta: <em>comercial y técnica, junto al cliente</em></h2>
  <div class="grow">
    <div class="k r" style="--d:.4s;margin-bottom:.6cqw">Con el cliente, siempre</div>
    <div class="row c2 r" style="--d:.5s">
      <div class="card win"><div class="t">Talento comercial</div><p>Siempre con el cliente: negocia, proyecta y abre oportunidades.</p></div>
      <div class="card win"><div class="t">Contraparte técnica</div><p>Ve al cliente completo, no solo la operación de un proyecto.</p></div>
    </div>
    <p class="r" style="--d:1.2s;margin:1.2cqw 0;font-size:1.4cqw;color:var(--c);font-weight:600;text-align:center">Juntos identifican oportunidades, apoyados en el harness de conocimiento del cliente</p>
    <div class="k r" style="--d:1.6s;margin-bottom:.6cqw">En la ejecución</div>
    <div class="row r" style="--d:1.7s;grid-template-columns:2fr 1fr">
      <div class="card"><div class="t">Talento full stack</div><p>Equipos compactos con sistemas agénticos y harness.</p></div>
      <div class="card hot"><div class="t">Soporte</div><p>Capacita y orienta al talento de ejecución.</p></div>
    </div>
    <p class="fine r" style="--d:2.4s">Quien pasa a ser netamente operativo pierde la visión de negocio: por eso estos roles se separan de la ejecución.</p>
  </div>
</section>

<!-- 9b. Harness de conocimiento del cliente -->
<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Lo que hizo NTT DATA en SURA, lo hacemos en Viva</p>
  <h2 class="r" style="--d:.15s">Un <em>harness de conocimiento</em> del cliente que nos haga ver lo que él no ve</h2>
  <div class="grow"><div class="flow">
    <div class="card r" style="--d:.5s"><div class="t">Lo que ya vemos</div><ul>
      <li>Datadog del cliente</li><li>Código fuente: backend, frontend y bases de datos</li><li>Boards de Jira <span class="tag p">Por confirmar</span></li><li>Lo que ven a diario nuestros desarrolladores</li></ul></div>
    <div class="ar r" style="--d:.9s">%%ARROW%%</div>
    <div class="card win r" style="--d:1.1s"><div class="t">Harness de conocimiento</div><h3>Viva, centralizado</h3><p>Arquitectura, procesos y cómo trabajan, en nuestros sistemas agénticos.</p></div>
    <div class="ar r" style="--d:1.5s">%%ARROW%%</div>
    <div class="card r" style="--d:1.7s"><div class="t">Hallazgos</div><ul>
      <li>Performance</li><li>Escalabilidad</li><li>Seguridad</li><li>Buenas prácticas de desarrollo</li><li>Cuellos de botella en la gestión</li></ul></div>
    <div class="ar r" style="--d:2.1s">%%ARROW%%</div>
    <div class="card hot r" style="--d:2.3s"><div class="t">Propuestas proactivas</div><h3>Servicios especializados</h3><p>Que el cliente no ha pedido ni ha identificado.</p></div>
  </div>
  <p class="line r" style="--d:2.7s">Y cada proyecto alimenta al siguiente: <em>más conocimiento, más ventaja</em>.</p>
  <p class="fine r" style="--d:3.1s">Acceso a Datadog y al código fuente: según Tech and Solve. Jira por confirmar. Los hallazgos son ejemplos de lo que se puede identificar, no resultados todavía.</p></div>
</section>

<!-- 12a. Dominar la IA en Viva -->
<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Camino del dominio</p>
  <h2 class="r" style="--d:.15s">La IA en Viva apenas empieza: el momento de <em>dominarla</em> es ahora</h2>
  <div class="grow"><div class="row c4">
    <div class="card r" style="--d:.5s"><div class="t">Lo que pasó en SURA</div><h3>IA First</h3><p>NTT DATA se quedó con el dominio de la IA, no con un proyecto, y con él todas las iniciativas.</p></div>
    <div class="card hot r" style="--d:1s"><div class="t">Lo que pasa en Viva</div><h3>Un espacio sin dueño</h3><p>El cliente no tiene conocimiento en IA y está empezando. NTT DATA podría estar intentando quedarse con él, como en SURA. <span class="tag h">Posible</span></p></div>
    <div class="card win r" style="--d:1.5s"><div class="t">Lo que ya tenemos</div><ul><li>Varios roles en proyectos del cliente.</li><li>Acceso a Datadog y al código fuente.</li><li>La base para un harness de conocimiento.</li></ul></div>
    <div class="card win r" style="--d:2s"><div class="t">Nuestro dominio</div><h3>El área de IA de Viva</h3><p>Ser la referencia en IA dentro de Viva, y no solo un proveedor de proyectos.</p></div>
  </div>
  <p class="line r" style="--d:2.7s">Quien ocupa primero ese espacio <em>se queda con el dominio</em>, como pasó en SURA.</p>
  <p class="fine r" style="--d:3s">Que NTT DATA esté intentándolo en Viva es una posibilidad que ve Tech and Solve, sin confirmar.</p></div>
</section>

<!-- 12b. El talento que necesitamos -->
<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">El talento que necesitamos</p>
  <h2 class="r" style="--d:.15s">Software engineers full stack, <em>potenciados por el harness</em></h2>
  <div class="grow"><div class="row c2" style="grid-template-columns:1fr 1.3fr">
    <div class="card win r" style="--d:.5s"><div class="t">El perfil</div>
      <p>En el mercado internacional, un software engineer casi puede hacer un desarrollo end-to-end. No es el máximo experto en todo, pero saca soluciones completas.</p>
      <div class="chips"><span class="chip">Desarrollo</span><span class="chip">Calidad</span><span class="chip">Pruebas</span><span class="chip">Seguridad</span><span class="chip">Infrastructure as code</span><span class="chip">Cloud</span></div>
      <p class="fine" style="margin-top:1cqw">Criterio de Tech and Solve. El harness complementa lo que no domina a fondo.</p></div>
    <div style="display:flex;flex-direction:column;gap:1.2cqw">
      <div class="card r" style="--d:1s"><div class="t">Camino 1</div><h3>Capacitar al talento actual</h3><p>Con el equipo transversal y el harness. <span class="tag p">A discutir: ¿el talento actual lo permite?</span></p></div>
      <div class="card r" style="--d:1.5s"><div class="t">Camino 2</div><h3>Incorporar talento full stack al crecer</h3><p>Con más margen se puede atraer a quien cobra algo más y garantiza continuidad y mejores resultados con menos personas y más roles.</p></div>
    </div>
  </div></div>
</section>

<!-- 13. Plan de transición -->
<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">El plan de transición</p>
  <h2 class="r" style="--d:.15s">Que <em>nuestra gente</em> pueda ejercer varios roles</h2>
  <div class="grow"><div class="row c4">
    <div class="card r" style="--d:.5s"><div class="t">Paso 1</div><h3>Diagnóstico</h3><p>Qué sabe hoy cada persona de desarrollo, DevOps y pruebas, y quién ya puede ejercer varios roles.</p></div>
    <div class="card r" style="--d:.9s"><div class="t">Paso 2</div><h3>Capacitación y herramientas</h3><p>Licencias de IA extendidas, harness y formación para cerrar las brechas.</p></div>
    <div class="card r" style="--d:1.3s"><div class="t">Paso 3</div><h3>Rutas de rol</h3><p>Full stack para ejecutar, contraparte técnica y talento comercial aliado del cliente.</p></div>
    <div class="card r" style="--d:1.7s"><div class="t">Paso 4</div><h3>Soporte continuo</h3><p>Un equipo que capacita y orienta mientras la gente trabaja.</p></div>
  </div>
  <p class="line r" style="--d:2.4s">El punto de partida son <em>las personas que ya tenemos</em>.</p>
  <p class="fine r" style="--d:2.7s">Plazos, responsables y alcance del plan: por definir. <span class="tag p">Pendiente</span></p></div>
</section>

<!-- 14. Qué discutir y gestionar -->
<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">Lo que hay que hacer bien</p>
  <h2 class="r" style="--d:.15s">Qué hay que <em>discutir</em>, y qué hay que gestionar</h2>
  <div class="grow"><div class="row c2">
    <div class="card win r" style="--d:.5s"><div class="t">A discutir</div>
      <ul><li><b>¿El talento que tenemos permite hacerlo?</b> Define cuánto capacitamos y cuánto incorporamos.</li>
      <li><b>¿Cuánto del margen adicional se reinvierte, y en qué orden?</b> Cliente dedicado, equipo transversal, talento full stack.</li>
      <li><b>¿Cómo dedicamos talento de cara al cliente</b> sin cargarlo al servicio prestado?</li></ul></div>
    <div class="card hot r" style="--d:1.1s"><div class="t">Qué hay que gestionar</div>
      <ul><li><b>Dependencia de la herramienta:</b> con IA es muy difícil volver a trabajar a mano. Ya sucede en el mercado.</li>
      <li><b>Dependencia de pocas personas.</b> Se mitiga si el conocimiento vive en el harness. <span class="tag h">Hipótesis nuestra</span></li>
      <li><b>Datos del cliente:</b> confirmar que el contrato permite usar su código, Datadog y Jira. <span class="tag p">Por validar</span></li>
      <li><b>Alcance:</b> el equipo compacto aplica a proyectos pequeños end-to-end.</li></ul></div>
  </div></div>
</section>

<!-- 15. Decisión -->
<section class="s">
  <img class="logo" src="%%LOGO%%" alt="Tech and Solve">
  <p class="k r">La decisión</p>
  <h2 class="r" style="--d:.15s">Orientar <em>el norte</em> de nuestros servicios a este nuevo modelo</h2>
  <div class="grow">
    <div class="row c3">
      <div class="step r" style="--d:.5s"><div class="n">1</div><div><h3>Orientar el norte</h3><p>Elegir a conciencia cómo competimos en cada cliente y conformar cada servicio con equipos compactos, sistemas agénticos y harness.</p></div></div>
      <div class="step r" style="--d:.9s"><div class="n">2</div><div><h3>Capacitar y dar herramientas</h3><p>Un equipo transversal que capacita en el harness y lo mejora con cada cliente, y talento full stack al crecer.</p></div></div>
      <div class="step r" style="--d:1.3s"><div class="n">3</div><div><h3>Recomponer cómo abordamos al cliente</h3><p>Talento comercial y contraparte técnica dedicados, fuera del servicio prestado. En Viva, con foco en dominar la IA.</p></div></div>
    </div>
    <div class="card win r" style="--d:1.8s;margin-top:2cqw"><div class="t">Cómo se financia</div><p>Con el margen adicional que deja el nuevo modelo, reinvertido en la compañía. El objetivo no es ganar más por servicio: es <b>cerrar más contratos</b>.</p></div>
    <p class="line r" style="--d:2.4s;font-size:1.8cqw">Para ser <em>igual de competitivos</em>, ahora que la IA en Viva apenas empieza.</p>
  </div>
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
// slider de plazo
var sl1=document.getElementById('sl1');
function upd1(){var m=parseFloat(sl1.value),c=T2*m,ms=m.toFixed(1).replace('.',',');
  document.getElementById('mo').textContent=ms+(m===1?' mes':' meses');document.getElementById('mo2').textContent=ms;
  document.getElementById('v2').textContent=cop(c);
  var b=document.getElementById('b2');b.style.width=Math.min(100,c/T5*100)+'%';
  var v=document.getElementById('verd1'),d=T5-c;
  if(d>0){b.style.background='var(--c)';v.className='verd ok';
    v.innerHTML='Sigue costando '+cop(d)+' menos ('+(d/T5*100).toFixed(1).replace('.',',')+' %).<br><span style="font-size:1.4cqw;font-weight:400;color:var(--l)">El punto de equilibrio está en '+String(BREAK.toFixed(1)).replace('.',',')+' meses.</span>'}
  else{b.style.background='var(--red)';v.className='verd no';
    v.innerHTML='Ya cuesta '+cop(-d)+' más que el equipo de 5.<br><span style="font-size:1.4cqw;font-weight:400;color:var(--l)">Pasado el punto de equilibrio ('+String(BREAK.toFixed(1)).replace('.',',')+' meses) deja de convenir.</span>'}}
sl1.addEventListener('input',upd1);upd1();
// slider de reparto
var sl2=document.getElementById('sl2');
function upd2(){var p=parseFloat(sl2.value);document.getElementById('sh').textContent=p+' %';
  document.getElementById('sc').textContent=cop(NET*p/100);document.getElementById('sm').textContent=cop(NET*(100-p)/100)}
if(sl2){sl2.addEventListener('input',upd2);upd2()}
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
open(os.path.join(out, "presentacion-animada.html"), "w", encoding="utf-8").write(html)
