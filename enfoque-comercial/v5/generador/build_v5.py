# Construye gen_v5.py a partir del motor de v4: reemplaza las slides 8 y 9 (equipos en paralelo y ejercicio de ganancia).
import os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "..", "..", "v4", "generador", "gen_v4.py"), encoding="utf-8").read()

def swap_section(s, key, new):
    k = s.index(key)
    a = s.rfind("<section", 0, k)
    b = s.index("</section>", k) + len("</section>")
    return s[:a] + new.strip("\n") + s[b:]

LOGO = '<img class="logo" src="%%LOGO%%" alt="Tech and Solve">'
ROW = 'display:flex;justify-content:space-between;font-size:1.35cqw;padding:.55cqw 0;border-bottom:1px solid rgba(255,255,255,.14)'

S8 = f'''<section class="s">
  {LOGO}
  <p class="k r">Forma 2 · Cuánto vale cada equipo en un mes</p>
  <h2 class="r" style="--d:.15s">Un mes de trabajo: <em>equipo de 5 frente a equipo compacto</em></h2>
  <div class="grow">
    <div class="row c2">
      <div class="card r" style="--d:.5s">
        <div class="t">Equipo de 5 · hoy</div>
        <div style="{ROW}"><span>Líder técnico</span><b>%%LT%%</b></div>
        <div style="{ROW}"><span>Desarrollador</span><b>%%DEV%%</b></div>
        <div style="{ROW}"><span>DevOps</span><b>%%DEVOPS%%</b></div>
        <div style="{ROW}"><span>Scrum Master</span><b>%%SM%%</b></div>
        <div style="{ROW}"><span>QA</span><b>%%QA%%</b></div>
        <div class="lab" style="margin-top:1.2cqw;font-size:1.1cqw;color:var(--mut);letter-spacing:.1em;text-transform:uppercase;font-weight:600">Costo mensual</div>
        <div class="big" style="font-size:3.6cqw">%%T5C%%</div>
      </div>
      <div class="card win r" style="--d:1s">
        <div class="t">Equipo compacto · con IA y harness</div>
        <div style="{ROW}"><span>Arquitecto de software · Claude Ultra</span><b>%%ALT%%</b></div>
        <div style="{ROW}"><span>QA · Claude Ultra</span><b>%%AQA%%</b></div>
        <div style="{ROW}"><span>Licencias de IA (US$400 a TRM %%TRM%%)</span><b>%%LICC%%</b></div>
        <p style="margin-top:1.4cqw;font-size:1.2cqw">Desarrollo, DevOps y coordinación quedan cubiertos con IA y harness. La IA va incluida en el servicio, sin línea aparte para el cliente.</p>
        <div class="lab" style="margin-top:1.2cqw;font-size:1.1cqw;color:var(--mut);letter-spacing:.1em;text-transform:uppercase;font-weight:600">Costo mensual</div>
        <div class="big" style="font-size:3.6cqw;color:var(--c)">%%T2C%%</div>
      </div>
    </div>
    <p class="line r" style="--d:1.6s;text-align:center">El equipo compacto cuesta <em>%%NETC%% menos al mes</em> ({'%%SAVEPCTC%%'} %).</p>
    <p class="fine r" style="--d:2s;text-align:center">Tarifas mensuales por rol aportadas por Tech and Solve, por confirmar si son costo o tarifa al cliente. Premisa de igual alcance. <span class="ev p">Por validar</span></p>
  </div>
</section>'''

TH = 'style="text-align:right"'
CW = 'style="text-align:right;background:rgba(34,208,255,.1)"'
S9 = f'''<section class="s">
  {LOGO}
  <p class="k r">Forma 2 · Qué pasa con la ganancia</p>
  <h2 class="r" style="--d:.15s">Si cobramos lo mismo, <em>la ganancia sube</em></h2>
  <div class="grow">
    <div class="row c2 r" style="--d:.4s">
      <div><div class="sl-l">Margen de ganancia sobre el costo: <b id="sv6" style="color:var(--c)">30 %</b></div><input type="range" id="sl6" min="10" max="50" step="5" value="30"></div>
      <div><div class="sl-l">Plazo del equipo compacto: <b id="sv7" style="color:var(--c)">1,0 mes</b></div><input type="range" id="sl7" min="1" max="3" step="0.1" value="1"></div>
    </div>
    <table class="tb r" style="--d:.8s;margin-top:.6cqw">
      <thead><tr><th></th><th {TH}>Equipo de 5 · hoy</th><th {TH}>Compacto, cobrando lo mismo</th><th {TH}>Compacto, cobrando costo + margen</th></tr></thead>
      <tbody>
        <tr><td>Costo del servicio</td><td {TH} id="c5">-</td><td {CW} id="c2a">-</td><td {TH} id="c2b">-</td></tr>
        <tr><td>Precio al cliente</td><td {TH} id="p5">-</td><td {CW} id="p2a">-</td><td {TH} id="p2b">-</td></tr>
        <tr><td>Ganancia</td><td {TH} id="g5">-</td><td {CW} id="g2a" style="text-align:right;background:rgba(34,208,255,.1);font-weight:800;color:var(--c)">-</td><td {TH} id="g2b">-</td></tr>
        <tr><td>Ganancia / costo</td><td {TH} id="r5">-</td><td {CW} id="r2a">-</td><td {TH} id="r2b">-</td></tr>
        <tr><td>Precio frente a hoy</td><td {TH}>-</td><td {CW}>Igual</td><td {TH} id="d2b">-</td></tr>
      </tbody>
    </table>
    <div class="verd r" id="verd1" style="--d:1.2s"></div>
    <p class="fine r" style="--d:1.4s">Ejercicio en COP: tarifa igual a costo, margen sobre el costo (30 %: costo 100 millones, precio 130), igual alcance, licencias de IA incluidas. <span class="ev p">Por validar</span></p>
  </div>
</section>'''

JS_OLD_A = src.index("// slider de plazo")
JS_OLD_B = src.index("// caso de negocio")
JS = '''// ejercicio de ganancia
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
'''
out = src[:JS_OLD_A] + JS + src[JS_OLD_B:]
out = swap_section(out, 'data-tl="shift"', S8)
out = swap_section(out, 'id="sl1"', S9)
for a, b in [("Versión 4", "Versión 5"), ("enfoque comercial v4", "enfoque comercial v5"), ("Enfoque comercial v4", "Enfoque comercial v5"),
             ("Forma 2 · Cómo se logra", "Forma 2 · Cómo se logra")]:
    out = out.replace(a, b)
def rp(a, b):
    global out
    assert a in out, a[:40]
    out = out.replace(a, b)
rp("P2 = R[\"lt\"] + R[\"qa\"]", "ALT, AQA = 23000000, 13000000  # equipo compacto: arquitecto de software y QA\nP2 = ALT + AQA")
rp('"%%LOGO%%": LOGO,', '"%%LOGO%%": LOGO, "%%ALT%%": cop(ALT), "%%AQA%%": cop(AQA),')
rp("parejas de líder técnico y QA", "parejas de arquitecto de software y QA")
rp("LIC = (ULTRA + MAX) * TRM", "LIC = 2 * ULTRA * TRM  # los dos perfiles con Claude Ultra")
rp("Claude Ultra y Max, para trabajar", "Claude Ultra para todos, para trabajar")
rp("Licencias Claude: Ultra US$200 y Max US$100 al mes", "Licencia Claude Ultra: US$200 al mes por persona")
open(os.path.join(here, "gen_v5.py"), "w", encoding="utf-8").write(out)
print("gen_v5.py escrito")
