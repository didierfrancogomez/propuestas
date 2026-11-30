# Presentación "Modelo operativo": reutiliza el motor visual (CSS y JS de navegación) de gen_v6.py con cuerpo propio.
# Uso: python3 -I gen_modelo_operativo_v6.py <html_con_logos> <carpeta_salida>
import os, sys, re
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "gen_v6.py"), encoding="utf-8").read()
LOGO = '<img class="logo" src="%%LOGO%%" alt="Tech and Solve">'
V='<span class="ev v">Verificado</span>'; O='<span class="ev o">Observado</span>'
H='<span class="ev h">Hipótesis</span>'; P='<span class="ev p">Por validar</span>'
def slide(k, title, body):
    return f'<section class="s">\n  {LOGO}\n  <p class="k r">{k}</p>\n  <h2 class="r" style="--d:.15s">{title}</h2>\n  <div class="grow">\n{body}\n  </div>\n</section>\n\n'

# ---------- Recorrido interactivo (una sola slide) ----------
def person(cls="", mix=False):
    return f'<svg class="pp {cls}" viewBox="0 0 24 34"><use href="#{"pm" if mix else "pp0"}"/></svg>'
ARR = '<svg viewBox="0 0 40 16"><path d="M4 8H36M4 8l5-5M4 8l5 5M36 8l-5-5M36 8l-5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TOUR = f'''    <svg width="0" height="0" style="position:absolute"><defs>
      <linearGradient id="mixg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22D0FF"/><stop offset="1" stop-color="#FFB84D"/></linearGradient>
      <symbol id="pp0" viewBox="0 0 24 34"><circle cx="12" cy="7" r="6" fill="currentColor"/><path d="M2 33C2 21 7 16.5 12 16.5S22 21 22 33Z" fill="currentColor"/></symbol>
      <symbol id="pm" viewBox="0 0 24 34"><circle cx="12" cy="7" r="6" fill="url(#mixg)"/><path d="M2 33C2 21 7 16.5 12 16.5S22 21 22 33Z" fill="url(#mixg)"/></symbol>
    </defs></svg>
    <div class="tour" id="tour">
      <div class="tr-row">
        <div class="tr-z" data-z="0"><div class="tr-p">{person("cl")}</div><b>Cliente</b><small>Necesita un nuevo modelo de desarrollo o una solución</small></div>
        <div class="tr-a" data-g="0">{ARR}</div>
        <div class="tr-z" data-z="1"><div class="tr-p">{person("tx")}{person("tx")}{person("co")}</div><b>Comercial + equipo transversal</b><small>Identifican la necesidad y arman la propuesta</small><div class="tr-cs"><span class="tr-c" data-f="3" data-t="3">Alcance · Tiempo · Costo</span></div></div>
        <div class="tr-a" data-g="1">{ARR}</div>
        <div class="tr-z" data-z="2"><div class="tr-p">{person("mx",True)}{person("mx",True)}{person("mx",True)}</div><b>Equipo de implementación</b><small>Pocas personas con roles mixtos, en lugar de un equipo grande por rol</small><div class="tr-cs"><span class="tr-c" data-f="4">Arquitectura</span><span class="tr-c" data-f="4">Harness</span><span class="tr-c" data-f="4">Inducción</span><span class="tr-c" data-f="5">Alcance claro</span></div></div>
        <div class="tr-a" data-g="2">{ARR}</div>
        <div class="tr-z" data-z="3"><div class="tr-p">{person("op")}{person("op")}</div><b>Operación</b><small>Opera la solución entregada</small></div>
      </div>
      <div class="tr-bw"><div class="tr-bub" id="trb"><span class="tr-ptr" id="trp"></span><h4 id="trt"></h4><p id="trx"></p></div></div>
      <div class="tr-nav"><button id="trv" aria-label="Paso anterior">&#8249;</button><span id="trd"></span><button id="trn" aria-label="Paso siguiente">&#8250;</button><em id="trh">Recorrido automático · toca un paso para seguirlo a tu ritmo</em></div>
    </div>
    <p class="fine r" style="--d:1.2s">Recorrido propuesto por el equipo, en construcción. {H}</p>'''
TOUR_CSS = r'''
.tour{margin-top:.2cqw}
.tr-row{display:grid;grid-template-columns:1fr 3.6cqw 1.35fr 3.6cqw 1.35fr 3.6cqw 1fr;align-items:stretch}
.tr-z{position:relative;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:1.2cqw;padding:1.3cqw 1.2cqw 1.1cqw;text-align:center;opacity:.5;transition:all .45s;display:flex;flex-direction:column;align-items:center}
.tr-z.on{opacity:1;border-color:var(--c);background:rgba(34,208,255,.12);transform:translateY(-.4cqw)}
.tr-z b{font-size:1.25cqw;font-weight:700;line-height:1.25;margin-top:.5cqw}
.tr-z small{font-size:.98cqw;color:var(--mut);line-height:1.35;margin-top:.3cqw}
.tr-p{display:flex;gap:.5cqw;justify-content:center;align-items:flex-end;height:5.4cqw}
.pp{width:3.2cqw;height:auto;color:var(--l)}.pp.cl{color:var(--mut)}.pp.tx{color:var(--c)}.pp.co{color:#9B8CFF}.pp.op{color:var(--mut)}.pp.mx{width:3.4cqw}
.tr-n{position:absolute;top:-.9cqw;left:-.6cqw;width:2.2cqw;height:2.2cqw;border-radius:50%;background:var(--v);border:1px solid var(--c);color:var(--c);font:700 1.05cqw/2cqw "Poppins",sans-serif;text-align:center;font-style:normal;transition:all .4s}
.tr-z.cur .tr-n{background:var(--c);color:var(--bg);box-shadow:0 0 0 .5cqw rgba(34,208,255,.25)}
.tr-a{display:flex;align-items:center;justify-content:center;color:var(--c);opacity:.18;transition:opacity .4s}
.tr-a svg{width:100%}.tr-a.on{opacity:1}
.tr-c{margin-top:.6cqw;font-size:.9cqw;font-weight:600;color:var(--amb);border:1px solid var(--amb);background:rgba(255,184,77,.1);border-radius:99cqw;padding:.2cqw .8cqw;opacity:0;transform:scale(.8);transition:all .4s;white-space:nowrap}
.tr-cs{display:flex;flex-wrap:wrap;gap:.4cqw;justify-content:center;margin-top:.5cqw;min-height:1.9cqw}
.tr-c.on{opacity:1;transform:none}
.tr-bw{position:relative;height:8.6cqw;margin-top:1.2cqw}
.tr-bub{position:absolute;top:.9cqw;width:36cqw;background:rgba(34,208,255,.14);border:1px solid var(--c);border-radius:1cqw;padding:1cqw 1.3cqw;transition:left .5s cubic-bezier(.4,0,.2,1)}
.tr-bub h4{font-size:1.45cqw;font-weight:700;color:#fff;margin-bottom:.2cqw}
.tr-bub p{font-size:1.15cqw;color:var(--l);line-height:1.4}
.tr-ptr{position:absolute;top:-.55cqw;width:1cqw;height:1cqw;background:#2a1a73;border-left:1px solid var(--c);border-top:1px solid var(--c);transform:rotate(45deg);margin-left:-.5cqw;transition:left .5s}
.tr-nav{display:flex;align-items:center;gap:.7cqw;margin-top:.4cqw}
.tr-nav button{width:2.4cqw;height:2.4cqw;border-radius:50%;border:1px solid rgba(255,255,255,.3);background:rgba(255,255,255,.08);color:#fff;font-size:1.5cqw;line-height:1;cursor:pointer}
.tr-nav button:hover{border-color:var(--c)}
#trd{display:flex;gap:.5cqw}
#trd button{font:600 1cqw "Poppins",sans-serif;color:var(--mut)}
#trd button.cur{background:var(--c);border-color:var(--c);color:var(--bg)}
#trd button.done{border-color:var(--c);color:var(--c)}
.tr-nav em{font-style:normal;font-size:1cqw;color:var(--mut);margin-left:.8cqw}
'''
TOUR_JS = r'''<script>
(function(){
var D=[
["El cliente tiene una necesidad","Un nuevo modelo de desarrollo, o una solución que está pidiendo.",[0],0,[]],
["El equipo transversal la identifica","Junto con el comercial que lleva la cuenta, entiende lo que el cliente necesita.",[0,1],1,[0]],
["Propuesta de alcance, tiempo y costo","Se la presentan al cliente, con el equipo y los conocimientos necesarios para implementarla.",[0,1],1,[0]],
["Insumos para el equipo que implementa","La arquitectura y el diseño de solución ya hechos para la propuesta, un harness para implementar sobre ese diseño y una breve inducción para usarlo bien.",[1,2],2,[1]],
["Claridad sobre el alcance","Entrega el diseño técnico de la solución y aclara qué se vendió y qué no se vendió.",[1,2],2,[1]],
["Un equipo pequeño implementa","Pocas personas con roles mixtos, apoyadas en el harness, en lugar de un equipo grande por rol.",[2],2,[]],
["Se revisa la adopción del harness","El equipo transversal verifica que se use bien e identifica gaps de conocimiento en su uso.",[1,2],2,[1]],
["Entrega a operación","Con el diseño técnico y el alcance claros, la operación recibe la solución para operarla.",[2,3],3,[2]]];
var root=document.getElementById('tour'),sec=root.closest('.s');
var Z=[].slice.call(root.querySelectorAll('.tr-z')),G=[].slice.call(root.querySelectorAll('.tr-a')),C=[].slice.call(root.querySelectorAll('.tr-c'));
var bub=document.getElementById('trb'),ptr=document.getElementById('trp'),dots=document.getElementById('trd');
var cur=0,auto=true;
for(var k=0;k<D.length;k++){(function(k){var b=document.createElement('button');b.textContent=k+1;b.onclick=function(e){e.stopPropagation();auto=false;go(k)};dots.appendChild(b)})(k)}
function go(n){
  cur=(n+D.length)%D.length;var d=D[cur];
  Z.forEach(function(z,j){z.classList.toggle('on',d[2].indexOf(j)>-1);z.classList.toggle('cur',j===d[3])});
  G.forEach(function(g,j){g.classList.toggle('on',d[4].indexOf(j)>-1)});
  C.forEach(function(c){var f=+c.dataset.f,t=c.dataset.t?+c.dataset.t:99;c.classList.toggle('on',cur+1>=f&&cur+1<=t)});
  [].forEach.call(dots.children,function(b,j){b.classList.toggle('cur',j===cur);b.classList.toggle('done',j<cur)});
  document.getElementById('trt').textContent=(cur+1)+'. '+d[0];document.getElementById('trx').textContent=d[1];
  var zr=Z[d[3]].getBoundingClientRect(),br=bub.parentNode.getBoundingClientRect(),bw=bub.offsetWidth,c=zr.left+zr.width/2-br.left;
  var left=Math.max(0,Math.min(br.width-bw,c-bw/2));bub.style.left=left+'px';ptr.style.left=(c-left)+'px'}
document.getElementById('trn').onclick=function(e){e.stopPropagation();auto=false;go(cur+1)};
document.getElementById('trv').onclick=function(e){e.stopPropagation();auto=false;go(cur-1)};
root.addEventListener('click',function(e){e.stopPropagation()});
var wasOn=false;
setInterval(function(){var on=sec.classList.contains('active');
  if(on&&!wasOn){auto=true;go(0)}else if(on&&auto){go(cur+1)}else if(!on&&wasOn){go(0)}
  wasOn=on},4800);
setTimeout(function(){go(0)},300);
})();
</script>
'''

B = []
B.append('''<!-- 1. Portada -->
<section class="s cover" style="padding:5cqw 6cqw 5.5cqw">
  <img class="clg r" style="--d:.1s" src="%%LOGO%%" alt="Tech and Solve">
  <div class="grow" style="justify-content:center">
    <p class="k r" style="--d:.3s;font-size:1.2cqw">Modelo operativo · Versión 6</p>
    <h1 class="r" style="--d:.6s;font-size:5.6cqw;line-height:1.3;font-weight:700;max-width:80cqw;margin-bottom:1.6cqw">Un equipo transversal entre <span class="hl">comercial y operaciones</span></h1>
    <div class="bar2 r" style="--d:1s"></div>
    <p class="sub r" style="--d:1.3s">IA para nuestros equipos, para el mercado y para las propuestas técnicas</p>
  </div>
  <div class="cf r" style="--d:1.7s"><span>Tech and Solve · Modelo operativo<br>Documento de uso interno</span><span style="text-align:right">Noviembre de 2026<br>Confidencial</span></div>
</section>

''')

DA = 'display:flex;flex-direction:column;align-items:center;gap:.5cqw;width:3.4cqw;color:var(--c)'
B.append(slide("El modelo", "Un equipo transversal que <em>conecta comercial y operaciones</em>",
f'''    <div style="display:grid;grid-template-columns:1fr auto 1.25fr auto 1fr;gap:1cqw;align-items:stretch">
      <div class="card r" style="--d:.5s"><div class="t">Comercial</div><h3>Lleva las propuestas al cliente</h3><p>Detecta la oportunidad y lleva la propuesta al cliente.</p></div>
      <div style="{DA}" class="r"><div class="ar" style="width:100%;--d:.9s">%%ARROW%%</div><div class="ar" style="width:100%;transform:scaleX(-1)">%%ARROW%%</div></div>
      <div class="card win r" style="--d:1.1s"><div class="t">Equipo transversal</div><h3>Es el dueño de la IA en Tech and Solve</h3><p>Toma la responsabilidad de las actividades de IA: en nuestra operación, en el mercado y los clientes, y en las propuestas técnicas.</p></div>
      <div style="{DA}" class="r"><div class="ar" style="width:100%;--d:1.5s">%%ARROW%%</div><div class="ar" style="width:100%;transform:scaleX(-1)">%%ARROW%%</div></div>
      <div class="card r" style="--d:1.7s"><div class="t">Operaciones</div><h3>Entrega con equipos compactos</h3><p>Ejecuta los proyectos y las implementaciones, con IA y harness.</p></div>
    </div>
    <p class="line r" style="--d:2.4s;text-align:center">Cada interacción <em>deja ganancia a las dos partes</em>.</p>
    <p class="fine r" style="--d:2.8s;text-align:center">Modelo propuesto por el equipo, en construcción. {H}</p>'''))

B.append(slide("Los tres enfoques", "El equipo trabaja en <em>tres enfoques</em>",
f'''    <div class="row c3">
      <div class="card win r" style="--d:.5s"><div class="t">A · Hacia adentro</div><h3>La operación de Tech and Solve</h3><p>El lineamiento de cómo trabajar bien con IA en el día a día, para cada rol de servicio.</p></div>
      <div class="card win r" style="--d:1s"><div class="t">B · Hacia afuera</div><h3>El mercado y los clientes</h3><p>Entender qué necesita el mercado, preparar a la compañía para ofrecerlo y detectar propuestas comerciales.</p></div>
      <div class="card hot r" style="--d:1.5s"><div class="t">C · Hacia la propuesta</div><h3>La propuesta técnica</h3><p>Orientar la propuesta que acompaña a comercial para operar un servicio con IA.</p></div>
    </div>
    <p class="line r" style="--d:2.2s">El equipo transversal <em>toma las decisiones y la responsabilidad</em> de las actividades de IA en los tres enfoques.</p>
    <p class="fine r" style="--d:2.6s">La división en tres enfoques es una propuesta para validar. {H}</p>'''))

B.append(slide("Dos usos de la IA", "La IA se usa de <em>dos maneras</em>",
f'''    <div class="row c2">
      <div class="card win r" style="--d:.5s"><div class="t">Uso 1 · IA como herramienta</div><h3>Acelera el trabajo de los equipos</h3><ul><li>Acelera la codificación de los desarrolladores</li><li>Harness, buenas prácticas, dojos</li><li>Equipos compactos con IA</li></ul></div>
      <div class="card hot r" style="--d:1s"><div class="t">Uso 2 · IA como solución</div><h3>Lo que el cliente necesita para su negocio</h3><ul><li>Soluciones agénticas para un motivo de negocio</li><li>Modelo de gobierno de la IA en la empresa cliente</li><li>Con qué arquitecturas y herramientas se llevan a producción</li></ul></div>
    </div>
    <p class="line r" style="--d:1.7s">El equipo debe <em>dar respuesta a las dos solicitudes</em>: cómo usar IA para desarrollar y qué solución de IA necesita el cliente.</p>
    <p class="fine r" style="--d:2.1s">Hay clientes que no saben cómo gobernar lo que desarrollan con IA: ahí el gobierno también es un servicio. {H}</p>'''))

B.append(slide("Primer alcance · Equipos de desarrollo", "Del cliente a la operación, <em>paso a paso</em>", TOUR))

B.append(slide("Enfoque A · Hacia adentro", "Cómo trabajar con IA en <em>cada rol de nuestros servicios</em>",
f'''    <div class="row c3">
      <div class="card win r" style="--d:.5s"><div class="t">1 · Lineamientos por rol</div><h3>Cómo se usa la IA en el día a día</h3><p>Una guía para cada rol de servicio, con harness y buenas prácticas.</p></div>
      <div class="card win r" style="--d:1s"><div class="t">2 · Gobierno y adopción</div><h3>Reglas y etapas</h3><p>Qué se usa, con qué datos y qué se espera de cada equipo en cada nivel.</p></div>
      <div class="card win r" style="--d:1.5s"><div class="t">3 · Capacitación y dojos</div><h3>Practicar con casos reales</h3><p>Formación y práctica guiada para cubrir varios roles.</p></div>
    </div>
    <div class="row c2 r" style="--d:2.1s;margin-top:1.6cqw">
      <div class="card hot"><div class="t">4 · Roles y conocimientos</div><p>Ajustar la definición de los roles y lo que cada uno debe saber para ofrecer servicios que incluyen IA.</p></div>
      <div class="card"><div class="t">Qué recibe operaciones</div><p>Un camino para que pocas personas senior hagan más con IA.</p></div>
    </div>
    <p class="fine r" style="--d:2.6s">Los cuatro puntos son la definición del modelo; su contenido se detalla con operaciones. {H}</p>'''))

B.append(slide("Enfoque B · Hacia afuera", "Entender el mercado y <em>preparar a Tech and Solve</em> para ofrecerlo",
f'''    <div class="row c3">
      <div class="step r" style="--d:.5s"><div class="n">1</div><div><h3>Entender el mercado</h3><p>Qué está necesitando y qué servicios con IA va a pedir.</p></div></div>
      <div class="step r" style="--d:1s"><div class="n">2</div><div><h3>Preparar a la compañía</h3><p>Para ofrecer ese tipo de servicios.</p></div></div>
      <div class="step r" style="--d:1.5s"><div class="n">3</div><div><h3>Conocer a los clientes</h3><p>Sus necesidades tecnológicas, para identificar posibles propuestas comerciales.</p></div></div>
    </div>
    <div class="row c2 r" style="--d:2.1s;margin-top:1.8cqw">
      <div class="card win"><div class="t">Cómo se prepara la compañía</div><ul><li>Certificaciones</li><li>Capacitaciones internas</li><li>Proyección de nuevas iniciativas de negocio para vender a los clientes</li></ul></div>
      <div class="card"><div class="t">Qué recibe comercial</div><p>Apoyo a la actividad de ventas: oportunidades identificadas y una compañía lista para ofrecerlas.</p></div>
    </div>
    <p class="fine r" style="--d:2.6s">Los tres pasos reflejan la visión del equipo; las actividades concretas son una propuesta inicial. {H}</p>'''))

B.append(slide("Enfoque C · La propuesta técnica", "Soporte para <em>trabajar la propuesta técnica</em> que acompaña a comercial",
f'''    <div class="row c3">
      <div class="step r" style="--d:.5s"><div class="n">1</div><div><h3>Comercial identifica la oportunidad</h3><p>Una necesidad del cliente, una conversación, una renovación.</p></div></div>
      <div class="step r" style="--d:1s"><div class="n">2</div><div><h3>El equipo trabaja la parte técnica</h3><p>Alcance, arquitectura y equipo, sea IA para desarrollar o una solución agéntica.</p></div></div>
      <div class="step r" style="--d:1.5s"><div class="n">3</div><div><h3>La propuesta llega al cliente</h3><p>Armada más rápido, con lo que ya sabemos y ya implementamos.</p></div></div>
    </div>
    <div class="row c2 r" style="--d:2.1s;margin-top:1.8cqw">
      <div class="card win"><div class="t">Qué define para operar el servicio</div><p>Los roles y conocimientos que exige un servicio con IA, y cómo se opera en el día a día.</p></div>
      <div class="card"><div class="t">Qué incluye el soporte</div><ul><li>Arquitecturas y herramientas de soluciones agénticas ya probadas</li><li>Estimación con equipos compactos</li><li>Lo ya implementado en otros clientes</li><li>Revisión técnica antes de entregar</li></ul></div>
    </div>
    <p class="fine r" style="--d:2.6s">El soporte a la propuesta técnica es la definición del modelo; el detalle de lo que incluye es una propuesta inicial. {H}</p>'''))

B.append(slide("Conocimiento que se queda", "Lo que se implementa <em>queda y se reutiliza</em> en otros clientes",
f'''    <div class="flow">
      <div class="card r" style="--d:.5s"><div class="t">1 · Un cliente</div><h3>Se implementa</h3><p>Una solución agéntica, o un proyecto trabajado con IA.</p></div>
      <div class="ar r" style="--d:.9s">%%ARROW%%</div>
      <div class="card win r" style="--d:1.1s"><div class="t">2 · Equipo transversal</div><h3>Captura cómo se hizo</h3><p>Arquitecturas, herramientas y decisiones, como conocimiento propio.</p></div>
      <div class="ar r" style="--d:1.5s">%%ARROW%%</div>
      <div class="card r" style="--d:1.7s"><div class="t">3 · Comercial</div><h3>Propone más rápido</h3><p>Apoyado en lo que ya sabemos y en el soporte del equipo transversal.</p></div>
      <div class="ar r" style="--d:2.1s">%%ARROW%%</div>
      <div class="card hot r" style="--d:2.3s"><div class="t">4 · Otro cliente</div><h3>Se reutiliza</h3><p>La implementación sirve de base, sin empezar de cero.</p></div>
    </div>
    <p class="line r" style="--d:2.9s;text-align:center">Tech and Solve se queda con <em>el conocimiento de cómo se hace</em>.</p>
    <p class="fine r" style="--d:3.2s;text-align:center">Flujo propuesto por el equipo, en construcción. {H}</p>'''))

B.append(slide("Qué gana cada parte", "Cada interacción <em>deja ganancia a las dos partes</em>",
f'''    <table class="tb r" style="--d:.5s">
      <thead><tr><th>Interacción</th><th>Qué gana la otra parte</th><th>Qué gana el equipo transversal</th></tr></thead>
      <tbody>
        <tr><td>Con comercial</td><td>Oportunidades identificadas, propuestas técnicas más sólidas y propuestas comerciales más rápidas.</td><td>Ve las necesidades reales del mercado y de los clientes, y su conocimiento se enriquece.</td></tr>
        <tr><td>Con operaciones</td><td>Uso ordenado de la IA, roles claros, equipos capacitados e implementaciones reutilizables.</td><td>Ve lo que pasa en los proyectos: casos reales para capacitar y conocimiento sobre cómo se hace.</td></tr>
        <tr class="us"><td>Para la compañía</td><td colspan="2">Un costo competitivo con equipos compactos, conocimiento propio sobre soluciones agénticas y margen reinvertido en nuevos servicios.</td></tr>
      </tbody>
    </table>
    <p class="fine r" style="--d:1.2s">Las ganancias se describen en términos cualitativos; cómo se miden se define más adelante. {H}</p>'''))

B.append(slide("Qué falta definir", "Para empezar a operarlo, <em>quedan estas definiciones</em>",
f'''    <table class="tb r" style="--d:.5s">
      <thead><tr><th>Definición</th><th>Pregunta</th><th>Estado</th></tr></thead>
      <tbody>
        <tr><td>Enfoques</td><td>¿Son estos tres los frentes correctos, y se atienden en paralelo o por etapas?</td><td>{P}</td></tr>
        <tr><td>Integrantes</td><td>¿Cuántas personas y con qué perfiles forman el equipo?</td><td>{P}</td></tr>
        <tr><td>Mandato</td><td>¿Qué decide por sí mismo sobre IA, a quién reporta y qué escala?</td><td>{P}</td></tr>
        <tr><td>Roles con IA</td><td>¿Quién define los roles y conocimientos: este equipo u operaciones con su insumo?</td><td>{P}</td></tr>
        <tr><td>Gobierno como servicio</td><td>¿Ofrecemos el gobierno de IA a clientes como servicio propio?</td><td>{P}</td></tr>
        <tr><td>Catálogo</td><td>¿Qué soluciones agénticas, arquitecturas y herramientas ya tenemos y dónde se documentan?</td><td>{P}</td></tr>
        <tr><td>Medición</td><td>¿Cómo se miden las ganancias de cada parte?</td><td>{P}</td></tr>
        <tr><td>Datos del cliente</td><td>¿Qué se puede capturar y reutilizar de cada cliente según su contrato?</td><td>{P}</td></tr>
      </tbody>
    </table>'''))

i = src.index("<!-- 1. Portada -->"); j = src.index('<div class="hint">')
out = src[:i] + "".join(B) + src[j:]
a = out.index("// ejercicio de ganancia"); b = out.index("var h=parseInt")
out = out[:a] + out[b:]
out = out.replace("</style>", TOUR_CSS + "</style>", 1)
out = out.replace("</body>", TOUR_JS + "</body>", 1)
out = out.replace("button,input,.card'", "button,input,.card,.tour'")
out = out.replace("<title>Tech and Solve - Enfoque comercial v6</title>", "<title>Tech and Solve - Modelo operativo v6</title>")
out = out.replace('"presentacion-ia-tech-v6.html"', '"modelo-operativo-v6.html"')
exec(compile(out, "gen_modelo_operativo_v6", "exec"))  # usa sys.argv: <html_con_logos> <carpeta_salida>
