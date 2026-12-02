# Presentación "Modelo operativo": reutiliza el motor visual (CSS y JS de navegación) de gen_v7.py con cuerpo propio.
# Uso: python3 -I gen_modelo_operativo_v7.py <html_con_logos> <carpeta_salida>
import os, sys, re
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "gen_v7.py"), encoding="utf-8").read()
LOGO = '<img class="logo" src="%%LOGO%%" alt="Tech and Solve">'
V='<span class="ev v">Verificado</span>'; O='<span class="ev o">Observado</span>'
H=''; P=''
# Costos de referencia del ejercicio de costos del deck de IA (tarifas por validar)
_R5 = 14717426 + 10331512 + 13462814 + 9232591 + 7425729
_R2 = (23000000 + 13000000 + 2 * 200 * 3170) * 1.2  # incluye 20 % de riesgo
_m = lambda v: "$" + f"{v/1e6:.1f}".replace(".", ",") + " M"
def slide(k, title, body):
    return f'<section class="s">\n  {LOGO}\n  <p class="k r">{k}</p>\n  <h2 class="r" style="--d:.15s">{title}</h2>\n  <div class="grow">\n{body}\n  </div>\n</section>\n\n'

# ---------- Recorridos interactivos por caso ----------
import json, html as _html
def person(cls="", mix=False):
    return f'<svg class="pp {cls}" viewBox="0 0 24 34"><use href="#{"pm" if mix else "pp0"}"/></svg>'
ARR = '<svg viewBox="0 0 40 16"><path d="M4 8H36M4 8l5-5M4 8l5 5M36 8l-5-5M36 8l-5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
DEFS = '''    <svg width="0" height="0" style="position:absolute"><defs>
      <linearGradient id="mixg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22D0FF"/><stop offset="1" stop-color="#FFB84D"/></linearGradient>
      <symbol id="pp0" viewBox="0 0 24 34"><circle cx="12" cy="7" r="6" fill="currentColor"/><path d="M2 33C2 21 7 16.5 12 16.5S22 21 22 33Z" fill="currentColor"/></symbol>
      <symbol id="pm" viewBox="0 0 24 34"><circle cx="12" cy="7" r="6" fill="url(#mixg)"/><path d="M2 33C2 21 7 16.5 12 16.5S22 21 22 33Z" fill="url(#mixg)"/></symbol>
    </defs></svg>
'''
_first = [True]
def tour(zones, steps, note="", tags=None):
    """zones: (label, small, [personas 'cls' o 'mx'], [(chip, desde, hasta)], ...) ; steps: (titulo, texto, [zonas activas], zona del tooltip, [flechas activas])"""
    cols = []; z = []
    for k, (lab, small, ppl, chips) in enumerate(zones):
        if k: cols.append("3.6cqw"); z.append(f'<div class="tr-a" data-g="{k-1}">{ARR}</div>')
        cols.append("1fr")
        def _pp(x):
            if x == "db": return '<svg class="pp db" viewBox="0 0 24 34"><g fill="none" stroke="currentColor" stroke-width="2"><ellipse cx="12" cy="9" rx="9" ry="4"/><path d="M3 9v16c0 2.2 4 4 9 4s9-1.8 9-4V9"/><path d="M3 17c0 2.2 4 4 9 4s9-1.8 9-4"/></g></svg>'
            if "@" not in x: return person(x, x == "mx")
            c, r = x.split("@"); f, t = r.split("-")
            return f'<span class="tr-ps" data-f="{f}" data-t="{t}">{person(c, c == "mx")}</span>'
        pe = "".join(_pp(c) for c in ppl)
        ch = "".join(f'<span class="tr-c{" tr-cap" if x.endswith(":") else ""}" data-f="{f}" data-t="{t}">{x}</span>' for x, f, t in chips)
        z.append(f'<div class="tr-z" data-z="{k}"><div class="tr-p">{pe}</div><b>{lab}</b><small>{small}</small><div class="tr-cs">{ch}</div></div>')
    data = _html.escape(json.dumps([list(s) for s in steps], ensure_ascii=False), quote=True)
    d = DEFS if _first[0] else ""; _first[0] = False
    return f'''{d}    <div class="tour" data-steps="{data}">
      <div class="tr-row" style="grid-template-columns:{" ".join(cols)}">{"".join(z)}</div>
      <div class="tr-bw"><div class="tr-bub"><span class="tr-ptr"></span><h4></h4><p></p></div></div>
      <div class="tr-nav"><button class="tr-pv" aria-label="Paso anterior">&#8249;</button><span class="tr-d"></span><button class="tr-nx" aria-label="Paso siguiente">&#8250;</button><em>Avanza tú: flechas del teclado, botones o toca un paso</em></div>
    </div>
    <p class="fine r" style="--d:1.2s">{note} {tags or H}</p>'''
def ZP(*a): return list(a)

CASES = {}
CASES[1] = tour([
 ("Cliente","Necesita un nuevo modelo de desarrollo o una solución",["cl"],[]),
 ("Comercial + equipo transversal","Dueño de la preventa técnica: identifican la necesidad, arman la propuesta y preparan a operaciones",["tx","tx","co"],[("Conocimiento del cliente",2,3),("Alcance, tiempo y costo a la medida",3,3),("Revisa adopción y gaps",7,7)]),
 ("Operaciones","El equipo de implementación: pocas personas con roles mixtos",["mx","mx","mx"],[("Recibe del equipo transversal:",4,8),("Diseño de solución",4,8),("Harness",4,8),("Inducción",4,8),("Alcance claro: qué se vendió y qué no",5,8)]),
],[
 ("El cliente tiene una necesidad","Un nuevo modelo de desarrollo, o una solución que está pidiendo.",[0],0,[]),
 ("El equipo transversal la identifica","Como dueño de la preventa técnica, con comercial entiende la necesidad y reutiliza lo que sabe del cliente.",[0,1],1,[0]),
 ("Propuesta de alcance, tiempo y costo","Ajustada a la realidad del cliente y al modelo operativo contratado, con el equipo necesario.",[0,1],1,[0]),
 ("Operaciones recibe el paquete","El equipo transversal le entrega el diseño de solución ya hecho para la propuesta, un harness para implementar sobre ese diseño y una breve inducción para usarlo bien.",[1,2],2,[1]),
 ("Y la claridad sobre el alcance","Le entrega también el diseño técnico y le aclara qué se vendió y qué no se vendió.",[1,2],2,[1]),
 ("Operaciones implementa con un equipo pequeño","Pocas personas con roles mixtos, apoyadas en el harness, en lugar de un equipo grande por rol.",[2],2,[]),
 ("Se revisa la adopción del harness","El equipo transversal verifica que se use bien e identifica gaps de conocimiento en su uso.",[1,2],2,[1]),
 ("La solución pasa a operarse","Con el diseño técnico y el alcance claros, operaciones opera la solución.",[2],2,[])],
 note="Un ejemplo real, el de Viva, está en la sección de reconformación de equipos.")

CASES[2] = tour([
 ("Cliente","Quiere una solución de IA para un motivo de negocio",["cl"],[]),
 ("Comercial + equipo transversal","Dueño de la preventa técnica: entienden el caso, proponen la solución y preparan a operaciones",["tx","tx","co"],[("Qué ya sabemos hacer",2,2),("Ajustada al cliente",3,3),("Conocimiento reutilizable",6,7)]),
 ("Operaciones","El equipo de implementación: pocas personas con roles mixtos",["mx","mx","mx"],[("Recibe del equipo transversal:",4,7),("Diseño de solución",4,7),("Harness",4,7),("Inducción",4,7),("Solución agéntica",5,7)]),
],[
 ("El cliente quiere una solución de IA","Un sistema basado en inteligencia artificial para un motivo de negocio que ellos tienen.",[0],0,[]),
 ("Se entiende el caso y lo que ya sabemos","El equipo transversal y comercial entienden el caso, y revisan qué arquitecturas y herramientas ya conocemos para algo parecido.",[0,1],1,[0]),
 ("Propuesta de la solución","Alcance, tiempo y costo ajustados a la realidad del cliente y al modelo operativo contratado, con la arquitectura propuesta y el equipo necesario.",[0,1],1,[0]),
 ("Operaciones recibe el paquete","El diseño de solución, un harness y una breve inducción para implementar sobre esa arquitectura.",[1,2],2,[1]),
 ("Operaciones implementa la solución agéntica","Un equipo pequeño de roles mixtos la lleva a producción en el cliente.",[2],2,[]),
 ("Se captura cómo se hizo","Se documentan la arquitectura, las herramientas y las decisiones: queda como conocimiento de Tech and Solve.",[1,2],1,[1]),
 ("La solución pasa a operarse","Operaciones la opera, y lo aprendido queda listo para reutilizarse con otros clientes.",[1,2],2,[1])])

CASES[3] = tour([
 ("Cliente","Quiere llevar la IA a toda su organización",["cl","cl"],[("Punto de partida",1,2)]),
 ("Equipo transversal","Expertos que apoyan el gobierno de IA",["tx","tx"],[("Diagnóstico",2,6),("Modelo de gobierno",3,6),("Cómo operarlo",4,6)]),
 ("Organización del cliente","La IA llega a todas las áreas",["op","op","op"],[("Estrategia y negocio",5,6),("Personas y cultura",5,6),("Tecnología, datos y riesgos",5,6)]),
],[
 ("El cliente quiere llevar la IA a su organización","Necesita un modelo de gobierno y saber cómo operarlo, no solo herramientas.",[0],0,[]),
 ("Se diagnostica su punto de partida","Cómo usa hoy la IA, quién decide y qué riesgos asume, desde lo estratégico hasta lo técnico.",[0,1],1,[0]),
 ("Se establece el modelo de gobierno","Roles, decisiones, lineamientos y criterios sobre cómo se usa y se aprueba la IA en la organización.",[1],1,[]),
 ("Se define cómo operarlo","Quién lo opera, con qué rituales e indicadores, y cómo evoluciona con el tiempo.",[0,1],1,[0]),
 ("La IA llega a toda la organización","Se acompaña desde todos los puntos de vista: estrategia y negocio, personas y cultura, tecnología, datos y riesgos.",[1,2],2,[1]),
 ("El cliente opera y el equipo aprende","El gobierno queda funcionando en el cliente y lo aprendido suma a su conocimiento y a las próximas propuestas.",[0,1,2],1,[0,1])],
 note="")

CASES[4] = tour([
 ("Equipo transversal","Habilita conocimiento y herramientas",["tx","tx"],[("Conocimiento",1,6),("Herramientas",1,6),("Harness a medida",4,6)]),
 ("Talento tech","Usa la IA como asistente de codificación",["dv","dv","dv"],[("Expertise técnica",2,6),("Claude y MCP",3,6),("Skills y harness",3,6)]),
],[
 ("El equipo habilita conocimiento y herramientas","El equipo transversal pone a disposición del talento lo que necesita para usar la IA en su día a día.",[0],0,[]),
 ("Se promueve la expertise técnica","La meta es que cada persona use la IA como asistente de codificación con expertise técnica, no solo que la tenga disponible.",[0,1],1,[0]),
 ("Se capacita al talento","Formación en Claude, MCP, skills, harness y demás herramientas que usa el talento.",[0,1],1,[0]),
 ("El equipo prepara los harness","Con cada rol y tipo de proyecto, el equipo transversal deja listos los harness que su día a día necesita.",[0,1],0,[0]),
 ("El talento trabaja con su harness","Su día a día se optimiza con el uso de la IA, sin partir de cero en cada proyecto.",[0,1],1,[0]),
 ("Se ajusta lo que se enseña y se prepara","El equipo ve qué funciona en el día a día y actualiza la capacitación y los harness.",[0,1],0,[0])],
 note="")

CASES[5] = tour([
 ("Clientes","Su conocimiento alimenta al equipo",["cl","cl","cl"],[("Conocimiento del cliente",1,7)]),
 ("Equipo transversal","Aprende de los clientes y detecta servicios",["tx","tx"],[("Servicio identificado",3,7),("Iniciativa de negocio",4,7)]),
 ("Compañía","Se prepara para ofrecerlo",["dv","dv","dv"],[("Certificaciones",5,7),("Capacitaciones internas",5,7)]),
 ("Comercial","Ofrece el nuevo servicio",["co","co"],[("Servicio en oferta",6,7)]),
],[
 ("Los clientes comparten lo que viven","Sus proyectos, sus necesidades tecnológicas y cómo trabajan hoy.",[0],0,[]),
 ("El equipo se alimenta de ese conocimiento","Aprende de cada cliente y reutiliza lo que sabe de él, junto con comercial y operaciones.",[0,1],1,[0]),
 ("Identifica un servicio de forma proactiva","Detecta qué servicio con IA podría necesitar un cliente antes de que lo pida.",[1],1,[]),
 ("Proyecta la iniciativa de negocio","Cómo sería el servicio, para quién y qué lo hace competitivo.",[1],1,[]),
 ("Prepara a la compañía","Certificaciones y capacitaciones internas para poder ofrecerlo con respaldo.",[1,2],2,[1]),
 ("Comercial lo ofrece","Con el servicio listo, comercial lo lleva a los clientes y el equipo transversal apoya la propuesta técnica.",[1,3],3,[2]),
 ("Nace una propuesta concreta","Si el cliente se interesa, se sigue el recorrido de los casos 1 y 2.",[0,3],0,[2])],
 note="")

CASES["ej"] = tour([
 ("Cliente · Viva","Quiere cobrar la TUA de sus reservas de forma programada",["cl"],[("Pago programado de la TUA",1,9),("Propuesta aceptada",4,10)]),
 ("Equipo transversal","Dueño de la preventa técnica",["tx","tx"],[("Arquitectura y propuesta técnica",2,7),("Harness base",5,9),("Fargate + serverless",6,9),("Monorepo Nx · Skills · LocalStack",6,9),("Conocimiento centralizado",9,10)]),
 ("Operaciones · desarrollo","Equipo de desarrollo",["gh@3-3","gh@3-3","gh@3-3","gh@3-3","gh@3-3","mx@3-9","mx@3-9"],[("Software engineer + QA",3,10),("Harness con contexto completo",7,10)]),
],[
 ("Viva necesita el pago programado de la TUA","Una solución de integración que cobra de forma automática la Tarifa de Uso de Aeropuerto de las reservas con pago programado. Viva presiona el precio: pide un valor al nivel de un equipo reducido y, aun así, más descuento.",[0],0,[]),
 ("El equipo transversal hace la propuesta","Como dueño de la preventa técnica, diseña la arquitectura (dos servicios en AWS que identifican y cobran) y la propuesta técnica para el cliente.",[0,1],1,[0]),
 ("De cinco roles a dos personas","En lugar de un equipo con devops AWS, QA, developer, líder técnico y scrum master, propone un software engineer y un QA.",[1,2],2,[1]),
 ("El cliente acepta la propuesta","Una vez que la acepta, el equipo transversal empieza a preparar el harness base.",[0,1],1,[0]),
 ("Se prepara el harness base","Ya trae el contexto completo de la necesidad y la solución, los lineamientos de buenas prácticas, y las herramientas y lenguajes a utilizar.",[1],1,[]),
 ("Arquitectura híbrida, harness en Nx","Con Fargate y serverless, el harness es una solución Nx: un monorepo con todo lo necesario, skills para levantar el servicio en local con LocalStack y buenas prácticas para implementar cada feature.",[1],1,[]),
 ("El equipo de desarrollo recibe el harness","Con todo el contexto de la solución desde el primer día.",[1,2],2,[1]),
 ("Implementa con menos preocupaciones","El software engineer y el QA iteran su solución con el harness. El equipo transversal aclara qué se vendió y qué no, y revisa la adopción del harness para detectar gaps de conocimiento.",[1,2],2,[1]),
 ("El conocimiento queda centralizado","Todo lo aprendido del cliente en esta propuesta se guarda en las herramientas de conocimiento de Tech and Solve: su contexto, configuraciones y procesos de negocio.",[1,2],1,[1]),
 ("La próxima propuesta parte de lo que ya sabemos","Si Viva pide otra propuesta, el conocimiento centralizado da al equipo transversal opciones para ofrecer la arquitectura y le recuerda qué configuraciones y procesos de negocio ya se conocen de Viva.",[0,1],1,[0])],
 note="Caso real de Viva.", tags=O+" "+H)

TOUR_CSS = r'''
.hx .card{padding:1.3cqw 1.5cqw}.hx .card h3{font-size:1.5cqw;margin-bottom:.5cqw}.hx li,.hx p{font-size:1.15cqw;line-height:1.4}.hx li{margin-bottom:.4cqw}
.hbs{display:flex;flex-wrap:wrap;gap:.6cqw;margin-bottom:1cqw}
.hb{font:600 1.1cqw "Poppins",sans-serif;color:var(--l);background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.25);border-radius:99cqw;padding:.45cqw 1cqw;cursor:pointer;transition:all .3s}
.hb:hover{border-color:var(--amb)}.hb.on{background:var(--amb);border-color:var(--amb);color:var(--bg)}
.hm{font-size:1.05cqw;color:var(--mut);align-self:center;margin-left:.3cqw}
.hp{border-top:1px solid rgba(255,184,77,.35);padding-top:.9cqw}
.hpt{font-size:1.4cqw;font-weight:700;margin-bottom:.3cqw}
.hpc{display:flex;flex-wrap:wrap;gap:.5cqw;align-items:center;margin-top:.7cqw}.hpc .tr-c{margin:0}.hpe{color:var(--amb);font-size:1.3cqw}.hpg{font-size:1.1cqw;font-weight:600}
.hm2 .card{padding:1.1cqw 1.3cqw}.hm2 h3{font-size:1.35cqw;line-height:1.25;margin-bottom:.3cqw}.hm2 li,.hm2 p{font-size:1.05cqw;line-height:1.4}.hm2 li{margin-bottom:.3cqw}
.cg{display:grid;grid-template-columns:1fr 3.2cqw 1fr 3.2cqw 1fr;align-items:stretch}
.cg .card{padding:1.1cqw 1.3cqw}.cg h3{font-size:1.4cqw;line-height:1.25;margin-bottom:.3cqw}.cg p{font-size:1.1cqw;line-height:1.4}
.cg .ar{display:flex;align-items:center;justify-content:center;color:var(--c)}.cg .ar svg{width:100%}
.sm li{font-size:1.05cqw;line-height:1.4;margin-bottom:.3cqw}
.pf{display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:1cqw;margin-top:.3cqw}
.pf b{display:block;font-size:1.05cqw;color:var(--c);text-transform:uppercase;letter-spacing:.08em;margin-bottom:.3cqw}
.pf span{display:block;font-size:1.05cqw;line-height:1.35;margin-bottom:.25cqw}
.tr-c.hl2{border-color:var(--c);color:var(--c);background:rgba(34,208,255,.1)}
.es th,.es td{padding:.3cqw .9cqw!important;white-space:nowrap;font-size:1.25cqw!important}.es th{font-size:1cqw!important}
.esc .card{padding:.6cqw 1.3cqw}.esc .card .big{line-height:1.1}
.grow:has(.esc){justify-content:flex-start}
.pr .card{padding:1.1cqw 1.3cqw}.pr .card h3{font-size:1.5cqw;line-height:1.25;margin-bottom:.3cqw}.pr .card p{font-size:1.1cqw;line-height:1.4}.pr .card .fine{font-size:.95cqw;color:var(--c)}
.grow:has(.tour){justify-content:flex-start}
.tour{margin-top:.4cqw}
.tr-p{height:4.2cqw}
.tr-row{display:grid;align-items:stretch}
.tr-z{position:relative;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:1.2cqw;padding:1.3cqw 1.2cqw 1.1cqw;text-align:center;opacity:.5;transition:all .45s;display:flex;flex-direction:column;align-items:center}
.tr-z.on{opacity:1;border-color:var(--c);background:rgba(34,208,255,.12);transform:translateY(-.4cqw)}
.tr-z b{font-size:1.25cqw;font-weight:700;line-height:1.25;margin-top:.5cqw}
.tr-z small{font-size:.98cqw;color:var(--mut);line-height:1.35;margin-top:.3cqw}
.tr-p{display:flex;gap:.5cqw;justify-content:center;align-items:flex-end;height:5.4cqw}
.pp{width:3.2cqw;height:auto;color:var(--l)}.pp.cl{color:var(--mut)}.pp.tx{color:var(--c)}.pp.co{color:#9B8CFF}.pp.op{color:var(--mut)}.pp.dv{color:var(--l)}.pp.mx{width:3.4cqw}
.tr-a{display:flex;align-items:center;justify-content:center;color:var(--c);opacity:.18;transition:opacity .4s}
.tr-a svg{width:100%}.tr-a.on{opacity:1}
.tr-c{margin-top:.1cqw;font-size:1cqw;font-weight:600;color:var(--amb);border:1px solid var(--amb);background:rgba(255,184,77,.1);border-radius:99cqw;padding:.2cqw .8cqw;opacity:0;transform:scale(.8);transition:all .4s;white-space:nowrap}
.tr-c.on{opacity:1;transform:none}
.pp.db{width:3.6cqw;color:var(--c)}
.tr-ps{display:none;align-items:flex-end}.tr-ps.on{display:flex}.pp.gh{width:2.1cqw;color:var(--mut);opacity:.7}
.tr-cap{width:100%;text-align:center;border:0!important;background:none!important;color:var(--mut)!important;font-weight:500;padding:0}
.tr-cs{display:flex;flex-wrap:wrap;gap:.3cqw;justify-content:center;margin-top:.4cqw;min-height:1.7cqw}
.tr-bw{position:relative;height:10.6cqw;margin-top:.8cqw}
.tr-bub{position:absolute;top:.9cqw;width:46cqw;background:rgba(34,208,255,.14);border:1px solid var(--c);border-radius:1cqw;padding:1cqw 1.3cqw;transition:left .5s cubic-bezier(.4,0,.2,1)}
.tr-bub h4{font-size:1.45cqw;font-weight:700;color:#fff;margin-bottom:.2cqw}
.tr-bub p{font-size:1.15cqw;color:var(--l);line-height:1.4}
.tr-ptr{position:absolute;top:-.55cqw;width:1cqw;height:1cqw;background:#2a1a73;border-left:1px solid var(--c);border-top:1px solid var(--c);transform:rotate(45deg);margin-left:-.5cqw;transition:left .5s}
.tr-nav{display:flex;align-items:center;gap:.7cqw;margin-top:.2cqw}
.tr-nav button{width:2.4cqw;height:2.4cqw;border-radius:50%;border:1px solid rgba(255,255,255,.3);background:rgba(255,255,255,.08);color:#fff;font-size:1.5cqw;line-height:1;cursor:pointer}
.tr-nav button:hover{border-color:var(--c)}
.tr-d{display:flex;gap:.5cqw}
.tr-d button{font:600 1cqw "Poppins",sans-serif;color:var(--mut)}
.tr-d button.cur{background:var(--c);border-color:var(--c);color:var(--bg)}
.tr-d button.done{border-color:var(--c);color:var(--c)}
.tr-nav em{font-style:normal;font-size:1cqw;color:var(--mut);margin-left:.8cqw}
'''
EA_JS = r'''<script>
(function(){var r=document.getElementById('asl');if(!r)return;var g=document.getElementById('agl');var k=document.getElementById('arl');var root=document.querySelector('.eas');var T5=+root.dataset.t5,T2b=+root.dataset.t2,T2=T2b;
function cop(n){return '$'+Math.round(n).toLocaleString('es-CO')}
function pc(x){return x.toFixed(1).replace('.',',')+' %'}
function set(i,t){document.getElementById(i).textContent=t}
function upd(){var n=+r.value,m=+g.value/100;T2=T2b*(1+k.value/100);var P=T5/(1-m),g5=P-T5,g2=P-T2;
 set('an',n);set('ag',g.value+' %');set('arv',k.value+' %');
 set('a5',cop(g5*n));set('a5p','Al mes · margen bruto '+pc(m*100));
 set('a2',cop(g2*n));set('a2p','Al mes · margen bruto '+pc(g2/P*100));
 set('aa',cop((g2-g5)*n*12));set('aap',cop((g2-g5)*n)+' más de utilidad al mes');
 set('ap',cop(P*n));set('ac5',cop(T5*n));set('ac2',cop(T2*n));
 document.getElementById('ab5').style.width=(T5/P*100)+'%';document.getElementById('ab2').style.width=(T2/P*100)+'%'}
[r,g,k].forEach(function(e){e.addEventListener('input',upd)});upd()})();
</script>
'''
ES_JS = r'''<script>
(function(){var r=document.getElementById('esl');if(!r)return;var g=document.getElementById('esgl');var root=document.querySelector('.esc');var T5=+root.dataset.t5,T2=+root.dataset.t2;
function cop(n){return (n<0?'-':'')+'$'+Math.abs(Math.round(n)).toLocaleString('es-CO')}
function pc(x){return x.toFixed(1).replace('.',',')+' %'}
function set(i,t){document.getElementById(i).textContent=t}
function col(i,v){document.getElementById(i).style.color=v}
function upd(){var TRM=+root.dataset.trm,P=+root.dataset.usd*TRM,n=+r.value,m=+g.value/100,g5=P-T5,g2=P-T2;
 set('espr',cop(P));set('esg',g.value+' %');set('esn',n);
 [].forEach.call(document.querySelectorAll('.en'),function(e){e.textContent=n});
 set('t1a',cop(P));set('t1b',cop(P));set('t2a',cop(T5));set('t2b',cop(T2));
 set('t3a',cop(g5));set('t3b',cop(g2));col('t3a',g5<0?'#FF6B6B':'#fff');col('t3b',g2<0?'#FF6B6B':'#22D0FF');
 set('t4a',pc(g5/P*100));set('t4b',pc(g2/P*100));col('t4a',g5<0?'#FF6B6B':'#fff');col('t4b',g2<0?'#FF6B6B':'#fff');
 set('t5a',cop(T5/(1-m)));set('t5b',cop(T2/(1-m)));
 set('etotA',cop(g5*n)+' al mes');set('etotB',cop(g2*n)+' al mes');col('etotA',g5<0?'#FF6B6B':'#fff');col('etotB',g2<0?'#FF6B6B':'#22D0FF')}
[r,g].forEach(function(e){e.addEventListener('input',upd)});upd()})();
</script>
'''
HX_JS = r'''<script>
(function(){var bs=[].slice.call(document.querySelectorAll('.hb'));if(!bs.length)return;
function pick(b){bs.forEach(function(x){x.classList.toggle('on',x===b)});
document.getElementById('hpt').textContent='Harness: '+b.dataset.t;
document.getElementById('hpx').textContent='Un harness base para '+b.dataset.x+', con los skills que el equipo puede utilizar.'}
bs.forEach(function(b){b.onclick=function(e){e.stopPropagation();pick(b)}});pick(bs[0])})();
</script>
'''
TOUR_JS = r'''<script>
(function(){
var tours=[].slice.call(document.querySelectorAll('.tour')).map(function(root){
  var D=JSON.parse(root.dataset.steps),sec=root.closest('.s'),cur=0;
  var Z=[].slice.call(root.querySelectorAll('.tr-z')),G=[].slice.call(root.querySelectorAll('.tr-a')),C=[].slice.call(root.querySelectorAll('.tr-c,.tr-ps'));
  var bub=root.querySelector('.tr-bub'),ptr=root.querySelector('.tr-ptr'),dots=root.querySelector('.tr-d');
  D.forEach(function(_,k){var b=document.createElement('button');b.textContent=k+1;b.onclick=function(e){e.stopPropagation();go(k)};dots.appendChild(b)});
  function go(n){
    cur=(n+D.length)%D.length;var d=D[cur];
    Z.forEach(function(z,j){z.classList.toggle('on',d[2].indexOf(j)>-1)});
    G.forEach(function(g,j){g.classList.toggle('on',d[4].indexOf(j)>-1)});
    C.forEach(function(c){var f=+c.dataset.f,t=+c.dataset.t;c.classList.toggle('on',cur+1>=f&&cur+1<=t)});
    [].forEach.call(dots.children,function(b,j){b.classList.toggle('cur',j===cur);b.classList.toggle('done',j<cur)});
    bub.querySelector('h4').textContent=(cur+1)+'. '+d[0];bub.querySelector('p').textContent=d[1];
    var zr=Z[d[3]].getBoundingClientRect(),br=bub.parentNode.getBoundingClientRect(),bw=bub.offsetWidth,c=zr.left+zr.width/2-br.left;
    var left=Math.max(0,Math.min(br.width-bw,c-bw/2));bub.style.left=left+'px';ptr.style.left=(c-left)+'px'}
  root.querySelector('.tr-nx').onclick=function(e){e.stopPropagation();go(cur+1)};
  root.querySelector('.tr-pv').onclick=function(e){e.stopPropagation();go(cur-1)};
  root.addEventListener('click',function(e){e.stopPropagation()});
  return {sec:sec,go:go,on:false,n:D.length,cur:function(){return cur}}});
document.addEventListener('keydown',function(e){var t=tours.filter(function(x){return x.sec.classList.contains('active')})[0];if(!t)return;var f=['ArrowRight','ArrowDown','PageDown',' ','Enter'].indexOf(e.key)>-1,b=['ArrowLeft','ArrowUp','PageUp','Backspace'].indexOf(e.key)>-1;if(f&&t.cur()<t.n-1){e.preventDefault();e.stopPropagation();t.go(t.cur()+1)}else if(b&&t.cur()>0){e.preventDefault();e.stopPropagation();t.go(t.cur()-1)}},true);
setInterval(function(){tours.forEach(function(t){var on=t.sec.classList.contains('active');
  if(on!==t.on){t.go(0);t.on=on}})},300);
setTimeout(function(){tours.forEach(function(t){t.go(0)})},300);
})();
</script>
'''

B = []
B.append('''<!-- 1. Portada -->
<section class="s cover" style="padding:5cqw 6cqw 5.5cqw">
  <img class="clg r" style="--d:.1s" src="%%LOGO%%" alt="Tech and Solve">
  <div class="grow" style="justify-content:center">
    <p class="k r" style="--d:.3s;font-size:1.2cqw">Modelo operativo · Versión 7</p>
    <h1 class="r" style="--d:.6s;font-size:5.6cqw;line-height:1.3;font-weight:700;max-width:80cqw;margin-bottom:1.6cqw">Un equipo transversal entre <span class="hl">comercial y operaciones</span></h1>
    <div class="bar2 r" style="--d:1s"></div>
    <p class="sub r" style="--d:1.3s">Tiempo dedicado para llevar la IA a la operación y a los clientes</p>
  </div>
  <div class="cf r" style="--d:1.7s"><span>Tech and Solve · Modelo operativo<br>Documento de uso interno</span><span style="text-align:right">Diciembre de 2026<br>Confidencial</span></div>
</section>

''')

DA = 'display:flex;flex-direction:column;align-items:center;gap:.5cqw;width:3.4cqw;color:var(--c)'
INTRO = tour([
 ("Comercial","Lleva las propuestas al cliente",["co","co"],[("Expectativa del cliente",1,6)]),
 ("Equipo transversal","Apoya a ambos mundos y es dueño de la preventa técnica",["tx","tx"],[("Equilibrio",4,6)]),
 ("Operaciones","Entrega los proyectos",["op","op","op"],[("Lo que se requiere",2,6)]),
],[
 ("Comercial trae la expectativa","Lo que el cliente espera: alcance, plazo y precio. Es lo que comercial necesita poder prometer.",[0],0,[]),
 ("Operaciones sabe lo que se requiere","El equipo, los conocimientos y el tiempo que hacen falta para entregar de verdad.",[2],2,[]),
 ("El equipo transversal escucha a las dos","Está entre ambos mundos: conoce la expectativa comercial y la realidad de la operación.",[0,1,2],1,[0,1]),
 ("Une expectativa y operación","Traduce lo que el cliente espera en lo que se requiere, según el modelo operativo contratado: equipo, conocimientos y herramientas.",[0,1,2],1,[0,1]),
 ("Se logra el equilibrio","Comercial promete lo que operaciones puede entregar, con un costo competitivo.",[0,1,2],1,[0,1]),
 ("Cada interacción deja ganancia","Lo que ocurre en la operación vuelve a comercial y viceversa: las dos partes ganan y el equipo transversal aprende.",[0,1,2],1,[0,1])],
 note="")
B.append(slide("La primera interacción", "Comercial y operaciones, <em>en equilibrio</em>", INTRO))

B.append(slide("Propósitos", "Para qué existe y <em>qué gana Tech and Solve</em>",
f'''    <div class="row c3 pr" style="gap:1.3cqw">
      <div class="card win r" style="--d:.4s"><div class="t">1 · Operación</div><h3 style="font-size:1.55cqw">Operación ligera y homogénea</h3><p>Reconforma los equipos con menos personas y un harness que unifica la forma de trabajar.</p><p style="margin-top:.5cqw;color:var(--amb);font-weight:600">Qué gana Tech and Solve: costo competitivo y calidad homogénea.</p><p class="fine" style="margin-top:.5cqw">Sección Reconformación de equipos</p></div>
      <div class="card win " style="--d:.7s"><div class="t">2 · Talento</div><h3 style="font-size:1.55cqw">Talento que usa la IA</h3><p>Capacita al talento en Claude, MCP, skills y harness, y le prepara los harness de su día a día.</p><p style="margin-top:.5cqw;color:var(--amb);font-weight:600">Qué gana Tech and Solve: talento con expertise en IA y herramientas listas.</p><p class="fine" style="margin-top:.5cqw">Sección Uso de la IA en el talento tech</p></div>
      <div class="card win r" style="--d:1.0s"><div class="t">3 · Posicionamiento</div><h3 style="font-size:1.55cqw">Referentes técnicos en IA</h3><p>Personas con conocimiento profundo de IA que posicionan a Tech and Solve en el mercado en el que compite.</p><p style="margin-top:.5cqw;color:var(--amb);font-weight:600">Qué gana Tech and Solve: mayor reconocimiento en su mercado y paso de proveedor a asesor estratégico.</p><p class="fine" style="margin-top:.5cqw">Sección Arquitectura agéntica como servicio</p></div>
    </div>
    <div class="row c3 pr r" style="--d:1.3s;gap:1.3cqw;margin-top:1.3cqw">
      <div class="card win " style="--d:1.3s"><div class="t">4 · Gobierno</div><h3 style="font-size:1.55cqw">Gestión y gobierno de IA</h3><p>Apoya al cliente a establecer su gobierno de IA, operarlo y llevarla a su organización.</p><p style="margin-top:.5cqw;color:var(--amb);font-weight:600">Qué gana Tech and Solve: un nuevo servicio y una relación más estratégica.</p><p class="fine" style="margin-top:.5cqw">Sección Gestión y gobierno de IA</p></div>
      <div class="card win r" style="--d:1.6s"><div class="t">5 · Conocimiento</div><h3 style="font-size:1.55cqw">Conocimiento que se reutiliza</h3><p>Aprende de cada cliente, guarda lo aprendido y lo reutiliza en cada propuesta.</p><p style="margin-top:.5cqw;color:var(--amb);font-weight:600">Qué gana Tech and Solve: propuestas más rápidas y a la medida, y servicios antes de que los pidan.</p><p class="fine" style="margin-top:.5cqw">Sección Conocimiento del cliente</p></div>
      <div class="card win " style="--d:1.9s"><div class="t">6 · Preventa</div><h3 style="font-size:1.55cqw">Dueño de la preventa técnica</h3><p>Con comercial, arma propuestas a la medida de cada cliente y de su modelo operativo.</p><p style="margin-top:.5cqw;color:var(--amb);font-weight:600">Qué gana Tech and Solve: propuestas más sólidas; comercial promete lo que operaciones entrega.</p><p class="fine" style="margin-top:.5cqw">Primera interacción y ejemplos de Viva y SURA</p></div>
    </div>
    <p class="fine r" style="--d:2.4s">Harness: herramienta con los lineamientos, las buenas prácticas, el ambiente y el contexto del servicio. {H}</p>'''))

B.append(slide("Qué hace el equipo", "Dojos y harness: <em>lo que el equipo entrega</em>",
f'''    <div class="hx" style="display:grid;grid-template-columns:1fr 1.45fr;gap:1.6cqw">
      <div class="card win r" style="--d:.5s"><div class="t">Dojos de uso de la IA</div><h3>Según los propósitos</h3>
        <ul><li><b>Equipos compactos con IA:</b> trabajar con roles mixtos</li><li><b>Propuestas técnicas:</b> armarlas con IA junto a comercial</li><li><b>Productividad y talento:</b> desarrollar software con IA</li><li><b>Buenas prácticas:</b> usarla con criterio</li></ul></div>
      <div class="card hot r" style="--d:1s"><div class="t">Harness por caso de negocio</div><h3>Elige un caso y mira lo que se entrega</h3>
        <div class="hbs"><button class="hb" data-t="Infraestructura en AWS" data-x="crear la infraestructura en AWS">Infraestructura en AWS</button><button class="hb" data-t="Infraestructura en Azure" data-x="crear la infraestructura en Azure">Infraestructura en Azure</button><button class="hb" data-t="Aplicación web en Next.js" data-x="desarrollar una aplicación web en Next.js">Aplicación web en Next.js</button><button class="hb" data-t="API en NestJS" data-x="desarrollar una aplicación API en NestJS">API en NestJS</button><button class="hb" data-t="Integración cloud native" data-x="desarrollar una integración cloud native">Integración cloud native</button><button class="hb" data-t="Híbrido: Fargate + serverless" data-x="una solución híbrida con Fargate y serverless, en un monorepo Nx que se corre en local con LocalStack">Híbrido: Fargate + serverless</button><span class="hm">y más…</span></div>
        <div class="hp"><div class="hpt" id="hpt"></div><p id="hpx"></p>
          <div class="hpc"><span class="tr-c on">Harness base</span><span class="tr-c on">Skills</span><span class="hpe">&#8594;</span><span class="hpg">El equipo no empieza de cero en cada proyecto</span></div></div></div>
    </div>
    <p class="fine r" style="--d:1.6s">Los dojos se derivan de los propósitos; los harness son los primeros casos de un catálogo que crece. {H}</p>'''))

B.append(slide("Caso 1 · Equipos de desarrollo con IA", "Del cliente a la operación, <em>paso a paso</em>", CASES[1]))
B.append(slide("Caso 2 · IA como solución", "Un cliente pide <em>una solución de IA</em>", CASES[2]))
B.append(slide("Gobierno · Servicio", "Llevamos la IA a la organización <em>del cliente</em>", CASES[3]))
B.append(slide("Talento · Uso de la IA", "El talento tech <em>usa la IA con expertise</em>", CASES[4]))
B.append(slide("Caso 5 · Hacia afuera", "Un servicio nuevo, <em>antes de que lo pidan</em>", CASES[5]))

B.append(slide("Qué gana cada parte", "Cada interacción <em>beneficia a ambas partes</em>",
f'''    <table class="tb r" style="--d:.5s">
      <thead><tr><th>Interacción</th><th>Qué gana la otra parte</th><th>Qué gana el equipo transversal</th></tr></thead>
      <tbody>
        <tr><td>Con comercial</td><td>Servicios identificados de forma proactiva, propuestas técnicas más sólidas y propuestas comerciales más rápidas.</td><td>Ve las necesidades reales del mercado y de los clientes, y su conocimiento se enriquece.</td></tr>
        <tr><td>Con operaciones</td><td>Calidad homogénea, uso ordenado de la IA, roles y competencias claros, equipos capacitados e implementaciones reutilizables.</td><td>Ve lo que pasa en los proyectos: casos reales para capacitar y conocimiento sobre cómo se hace.</td></tr>
        <tr class="us"><td>Para la compañía</td><td colspan="2">Un costo competitivo con equipos compactos, conocimiento propio sobre soluciones agénticas y margen reinvertido en nuevos servicios.</td></tr>
      </tbody>
    </table>
    <p class="fine r" style="--d:1.2s"> {H}</p>'''))

B.append(slide("Qué falta definir", "Para empezar a operarlo, <em>quedan estas definiciones</em>",
f'''    <table class="tb r" style="--d:.5s">
      <thead><tr><th>Definición</th><th>Pregunta</th><th>Estado</th></tr></thead>
      <tbody>
        <tr><td>Secciones</td><td>¿Estas cinco secciones cubren lo que debe hacer el equipo, y se atienden en paralelo o por etapas?</td><td>{P}</td></tr>
        <tr><td>Integrantes</td><td>¿Cuántas personas y con qué perfiles forman el equipo?</td><td>{P}</td></tr>
        <tr><td>Mandato</td><td>¿Qué decide por sí mismo sobre IA y preventa técnica, a quién reporta y qué escala?</td><td>{P}</td></tr>
        <tr><td>Roles con IA</td><td>¿Quién define los roles y conocimientos: este equipo u operaciones con su insumo?</td><td>{P}</td></tr>
        <tr><td>Talento con IA</td><td>¿Quién imparte la capacitación y cómo medimos que el talento usa bien la IA?</td><td>{P}</td></tr>
        <tr><td>Catálogo</td><td>¿Qué harness, skills, soluciones agénticas y arquitecturas ya tenemos y dónde se documentan?</td><td>{P}</td></tr>
        <tr><td>Medición</td><td>¿Cómo se miden las ganancias de cada parte?</td><td>{P}</td></tr>
        <tr><td>Datos del cliente</td><td>¿Qué se puede capturar y reutilizar de cada cliente según su contrato?</td><td>{P}</td></tr>
      </tbody>
    </table>'''))

B.append('''<!-- Sección: Reconformación de equipos -->
<section class="s cover" style="padding:5cqw 6cqw 5.5cqw">
  <img class="clg r" style="--d:.1s" src="%%LOGO%%" alt="Tech and Solve">
  <div class="grow" style="justify-content:center">
    <p class="k r" style="--d:.3s;font-size:1.2cqw">Sección · Reconformación</p>
    <h1 class="r" style="--d:.6s;font-size:5.6cqw;line-height:1.3;font-weight:700;max-width:80cqw;margin-bottom:1.6cqw">Reconformación de <span class="hl">equipos</span></h1>
    <div class="bar2 r" style="--d:1s"></div>
    <p class="sub r" style="--d:1.3s">Objetivo: mayor costo-eficiencia, porque los clientes ya no pagan el equipo completo</p>
  </div>
  <div class="cf r" style="--d:1.7s"><span>Tech and Solve · Modelo operativo<br>Documento de uso interno</span><span style="text-align:right">Diciembre de 2026<br>Confidencial</span></div>
</section>

''')

COSTO13 = f"Ejemplo mensual con las tarifas del ejercicio de costos: equipo de cinco roles {_m(_R5)} frente a {_m(_R2)} con un arquitecto de software y un QA con IA, con 20 % de riesgo ({(1-_R2/_R5)*100:.0f} % menos). La cantidad de personas es ilustrativa."
B.append(slide("Cómo lo logramos", "Menos personas, <em>con un harness</em>",
f'''    <div style="display:grid;grid-template-columns:1fr 3.6cqw 1.5fr 3.6cqw 1fr;align-items:stretch">
      <div class="card r" style="--d:.5s;text-align:center"><div class="t">Hoy</div><div class="tr-p" style="height:5.4cqw">{person("cl")}{person("cl")}{person("cl")}{person("cl")}{person("cl")}</div><h3 style="margin-top:.6cqw">Más personas por servicio</h3><p style="font-size:1.15cqw">Un equipo grande, con un rol por persona. El cliente ya no quiere pagar ese costo.</p></div>
      <div class="tr-a on r" style="--d:.9s">{ARR}</div>
      <div style="display:flex;flex-direction:column;gap:1cqw">
        <div class="card win r" style="--d:1.1s"><div class="t">El equipo transversal entrega · Harness</div><h3 style="font-size:1.5cqw">Agiliza la configuración del ambiente y del desarrollo</h3><ul style="font-size:1.15cqw"><li>Conocimiento en metodología de trabajo</li><li>Buenas prácticas según el objetivo del servicio</li></ul></div>
        <div class="card hot r" style="--d:1.5s"><div class="t">El equipo transversal define · Perfiles y competencias</div><h3 style="font-size:1.5cqw">Lo que se requiere para prestar el servicio</h3></div>
      </div>
      <div class="tr-a on r" style="--d:1.9s">{ARR}</div>
      <div class="card win r" style="--d:2.1s;text-align:center"><div class="t">Con harness</div><div class="tr-p" style="height:5.4cqw">{person("mx",True)}{person("mx",True)}</div><h3 style="margin-top:.6cqw">Menos personas requeridas</h3><p style="font-size:1.15cqw">Roles mixtos para operar el servicio.</p></div>
    </div>
    <p class="line r" style="--d:2.7s;text-align:center">El resultado: <em>mayor costo-eficiencia</em>.</p>
    <p class="fine r" style="--d:3s;text-align:center">{COSTO13} {H} {P}</p>'''))

B.append(slide("Ejemplo del caso 1 · Viva schedule-payment", "Del equipo completo a <em>dos personas</em>", CASES["ej"]))
B.append(slide("Cómo arrancamos", "Ofrecer el servicio <em>con menos personas</em>",
f'''    <div class="cg">
      <div class="card r" style="--d:.5s"><div class="t">1 · Se define el servicio</div><h3>Un servicio con menos personas</h3><p>El equipo transversal define el perfil y los conocimientos que exige.</p></div>
      <div class="ar r" style="--d:.9s">%%ARROW%%</div>
      <div class="card hot r" style="--d:1.1s"><div class="t">2 · Se elige cómo conformarlo</div><h3>Talento senior de la compañía o talento nuevo</h3><p>Según disponibilidad, perfil requerido, tiempo y costo.</p></div>
      <div class="ar r" style="--d:1.5s">%%ARROW%%</div>
      <div class="card win r" style="--d:1.7s"><div class="t">3 · Arranca con harness</div><h3>El equipo recibe su harness</h3><p>Con el contexto, las buenas prácticas y una breve inducción.</p></div>
    </div>
    <div class="row c2 r" style="--d:2.2s;margin-top:1.4cqw">
      <div class="card win"><div class="t">Opción A · Talento senior de la compañía</div>
        <ul class="sm"><li>Ya conoce la compañía y sus prácticas</li><li>Arranca más rápido</li><li>Requiere liberar a personas de otros proyectos, que pueden quedar con un vacío</li></ul></div>
      <div class="card"><div class="t">Opción B · Contratar talento nuevo</div>
        <ul class="sm"><li>Perfil a la medida del servicio</li><li>Amplía la capacidad de la compañía</li><li>Requiere tiempo de contratación, inducción y costo adicional</li></ul></div>
    </div>
    <p class="fine r" style="--d:2.8s">La decisión depende de cada servicio. {H}</p>'''))

B.append(slide("Qué falta definir · Reconformación", "Para reconformar, <em>quedan estas definiciones</em>",
f'''    <table class="tb r" style="--d:.5s">
      <thead><tr><th>Definición</th><th>Pregunta</th><th>Estado</th></tr></thead>
      <tbody>
        <tr><td>Perfiles</td><td>¿Qué perfiles y conocimientos exige cada tipo de servicio con IA?</td><td>{P}</td></tr>
        <tr><td>Tamaño</td><td>¿Con cuántas personas se presta cada tipo de servicio?</td><td>{P}</td></tr>
        <tr><td>Talento</td><td>¿Qué personas senior hay disponibles en Tech para cada servicio y cuándo conviene contratar talento nuevo?</td><td>{P}</td></tr>
        <tr><td>Costos</td><td>¿Cuáles son las tarifas reales por rol, el costo de las licencias de IA y la TRM de referencia?</td><td>{P}</td></tr>
        <tr><td>Harness</td><td>¿Quién crea, mantiene y versiona cada harness, y con qué skills base?</td><td>{P}</td></tr>
        <tr><td>Calidad</td><td>¿Cómo garantizamos calidad y continuidad con equipos más pequeños?</td><td>{P}</td></tr>
        <tr><td>Medición</td><td>¿Cómo medimos la costo-eficiencia y la adopción del harness?</td><td>{P}</td></tr>
      </tbody>
    </table>'''))



CASES["ck"] = tour([
 ("Cliente","Cada propuesta suma conocimiento sobre él",["cl"],[("Procesos y sistemas",2,2),("Contrato y restricciones",3,3)]),
 ("Equipo transversal","Dueño de la preventa técnica",["tx","tx"],[("Perfil del cliente",3,3),("Consulta el conocimiento",6,7),("Alineada a sus restricciones",7,7)]),
 ("Conocimiento centralizado","Herramientas de Tech and Solve",["db"],[("Historial de propuestas",4,7),("Lo entregado",4,7),("Lecciones",4,7)]),
 ("Operaciones","Implementa y aprende",["op","op"],[("Aporta lecciones",5,5)]),
],[
 ("Se trabaja una propuesta para el cliente","El equipo transversal, con comercial, hace la preventa técnica.",[0,1],1,[0]),
 ("Se aprenden sus procesos y sistemas","Qué hace el negocio y con qué sistemas lo hace: por ejemplo, Navitaire, Adyen y SendGrid en Viva.",[0,1],0,[0]),
 ("Se aprenden el contrato y sus restricciones","Qué datos se pueden guardar, qué ambientes hay y qué estándares exige. Además, el perfil: qué soluciones prefiere, cómo le gusta que se presenten las propuestas, qué dolores y presiones de tiempo tiene.",[0,1],1,[0]),
 ("Queda preparado y centralizado","El historial de propuestas (qué se aceptó, qué se rechazó y por qué), lo que se le entregó (arquitectura y harness) y las lecciones de cada caso.",[1,2],2,[1]),
 ("Se actualiza al cierre de cada etapa","Al cerrar cada propuesta y cada proyecto se actualiza. Operaciones aporta lo que aprendió al implementar, y cada dato lleva su fecha.",[1,2,3],2,[1,2]),
 ("La próxima propuesta consulta el conocimiento","Se consulta en las herramientas de Tech and Solve qué se le ofreció antes, qué arquitectura prefiere y qué configuraciones y procesos ya se conocen.",[1,2],1,[1]),
 ("Arranca más lejos","El equipo parte de lo que ya sabe de ese cliente y propone más rápido, a su medida y ya alineado a sus restricciones tecnológicas.",[0,1],1,[0])],
 note="Lo que se guarda de cada cliente depende de lo que permita su contrato.")

B.append('''<!-- Sección: Arquitectura agéntica como servicio -->
<section class="s cover" style="padding:5cqw 6cqw 5.5cqw">
  <img class="clg r" style="--d:.1s" src="%%LOGO%%" alt="Tech and Solve">
  <div class="grow" style="justify-content:center">
    <p class="k r" style="--d:.3s;font-size:1.2cqw">Sección · Arquitectura</p>
    <h1 class="r" style="--d:.6s;font-size:4.4cqw;line-height:1.3;font-weight:700;max-width:88cqw;margin-bottom:1.4cqw">Arquitectura agéntica <span class="hl">como servicio</span></h1>
    <div class="bar2 r" style="--d:1s"></div>
    <p class="sub r" style="--d:1.3s;margin-bottom:.8cqw">Objetivo: posicionar a Tech and Solve en IA</p>
    <ul class="r" style="--d:1.6s;list-style:none;font-size:1.8cqw;line-height:1.6;font-weight:600"><li><span class="hl">1</span>&nbsp; Ser referentes técnicos en IA en el mercado</li><li><span class="hl">2</span>&nbsp; Pasar de proveedor a asesor estratégico</li></ul>
  </div>
  <div class="cf r" style="--d:1.7s"><span>Tech and Solve · Modelo operativo<br>Documento de uso interno</span><span style="text-align:right">Diciembre de 2026<br>Confidencial</span></div>
</section>

''')

B.append(slide("Cómo lo logramos · Servicio", "Expertos certificados <em>para el cliente</em>",
f'''    <div class="cg" style="grid-template-columns:1fr 3.2cqw 1.5fr">
      <div class="card win r" style="--d:.5s"><div class="t">1 · Personas certificadas</div><div class="tr-p" style="height:4.2cqw">{person("tx")}{person("tx")}{person("tx")}</div><h3>Certificadas en áreas de conocimiento de IA</h3></div>
      <div class="ar r" style="--d:.9s">%%ARROW%%</div>
      <div class="card r" style="--d:1.1s"><div class="t">2 · A disposición del cliente, en las fases donde se decide</div><ul class="sm" style="columns:2;column-gap:2cqw"><li>Definición de arquitectura</li><li>Refinamiento de diseño</li><li>Toma de decisiones estratégicas</li><li>Y otras fases que el cliente necesite</li></ul></div>
    </div>
    <div class="row c2 r" style="--d:1.7s;margin-top:1.4cqw">
      <div class="card win"><div class="t">Qué recibe el cliente</div><ul class="sm"><li>Decisiones mejor sustentadas</li><li>Menos riesgo en la arquitectura</li><li>Criterio experto sin contratar ese perfil</li></ul></div>
      <div class="card hot"><div class="t">Qué gana Tech and Solve</div><ul class="sm"><li>Posicionamiento como referente técnico en IA</li><li>Conocimiento estratégico del cliente y de hacia dónde se mueve</li><li>Identificación proactiva de servicios para ofrecerle</li><li>Propuestas alineadas a sus restricciones tecnológicas</li></ul></div>
    </div>
    <p class="fine r" style="--d:2.4s"> {H}</p>'''))

CASES["aa"] = tour([
 ("Cliente","En una fase donde debe decidir",["cl"],[("Definición de arquitectura",1,3),("Decisión con respaldo",4,5)]),
 ("Expertos certificados","Personas certificadas en IA, del equipo transversal",["tx","tx"],[("Modalidades",2,2),("Recomendación · Decisiones · Diseño",3,3),("Asesor estratégico",5,5)]),
],[
 ("El cliente llega a una fase de decisión","Define su arquitectura agéntica, refina un diseño o toma una decisión estratégica sobre IA.",[0],0,[]),
 ("Se ponen expertos a su disposición","Personas certificadas en IA acompañan al cliente. Puede ser por horas, por sesiones de revisión o como acompañamiento continuo durante un proyecto.",[0,1],1,[0]),
 ("Se trabaja la arquitectura","El servicio deja entregables: una recomendación de arquitectura, un registro de decisiones y un diseño refinado.",[0,1],1,[0]),
 ("El cliente decide con respaldo","Decisiones mejor sustentadas, menos riesgo en la arquitectura y criterio experto sin tener que contratar ese perfil.",[0],0,[]),
 ("De proveedor a asesor estratégico","El cliente ve al equipo como referente técnico en IA y lo suma a sus decisiones.",[0,1],1,[0])],
 note="")
B.append(slide("Servicio · Arquitectura agéntica", "Del acompañamiento <em>al asesor estratégico</em>", CASES["aa"]))

CASES["ex"] = tour([
 ("Cliente · SURA","Procesamiento de solicitudes de autorización",["cl"],[("Agentes que deciden",1,7)]),
 ("Expertos certificados","Consultoría en arquitectura agéntica",["tx","tx"],[("Notas de arquitectura",2,3),("Arquitectura transversal",5,7)]),
 ("Operaciones · ejecución","Implementación de las soluciones",["mx","mx","mx"],[("Implementación",4,7)]),
 ("Conocimiento centralizado","Herramientas de Tech and Solve",["db"],[("Contexto técnico y de negocio",3,7)]),
],[
 ("SURA necesita agilizar la atención","Un nuevo sistema para procesar solicitudes de autorización, con agentes que toman decisiones para atender más rápido a sus clientes.",[0],0,[]),
 ("Empieza con una consultoría","Expertos certificados en IA dan consultoría en arquitectura agéntica: dónde está la solución, qué se decide ahora y cómo se gobiernan los agentes.",[0,1],1,[0]),
 ("Se entregan notas de arquitectura","El cliente decide con respaldo sobre la arquitectura agéntica y sobre cómo medir y controlar a los agentes.",[0,1],1,[0]),
 ("Se aprende mucho de SURA","Su negocio, sus lineamientos y sus restricciones técnicas quedan centralizados en las herramientas de conocimiento de Tech and Solve.",[1,3],3,[2]),
 ("El cliente pide apoyar la ejecución","De la consultoría pasa a pedir apoyo en la implementación de las soluciones.",[0,2],2,[1]),
 ("Y la arquitectura transversal","Se aporta la arquitectura transversal entre todas las soluciones involucradas.",[1,2],1,[1]),
 ("Del consejo a un servicio mayor","El servicio de arquitectura abrió la puerta a la ejecución, con el conocimiento del cliente ya preparado.",[0,1,2,3],1,[0,1])],
 note="Caso real de SURA; los pasos 2 y 3 se resumen de las notas de arquitectura.", tags=O+" "+H)
B.append(slide("Ejemplo · SURA", "De la consultoría <em>a la ejecución</em>", CASES["ex"]))

CASES["ak"] = tour([
 ("Cliente","Cada servicio suma conocimiento sobre él",["cl"],[("Contexto técnico",2,2),("Contexto de negocio",3,3),("Hacia dónde se mueve",4,4)]),
 ("Expertos certificados","Acompañan las decisiones del cliente",["tx","tx"],[("Perfil actualizado",5,5),("Consulta el conocimiento",7,7),("Alineada a sus restricciones",7,7)]),
 ("Conocimiento centralizado","Herramientas de Tech and Solve",["db"],[("Arquitectura y decisiones",5,7),("Estrategia y prioridades",5,7),("Lecciones",5,7)]),
 ("Comercial","Recibe lo que se aprende",["co","co"],[("Oportunidades",6,7)]),
],[
 ("Se presta el servicio","Los expertos certificados acompañan al cliente en una decisión de arquitectura, de diseño o estratégica.",[0,1],1,[0]),
 ("Se aprende su contexto técnico","Su arquitectura actual, sus sistemas, sus restricciones y estándares, y qué soluciones prefiere.",[0,1],1,[0]),
 ("Se aprende su contexto de negocio","Sus procesos, sus dolores, sus presiones de tiempo y cómo toma decisiones.",[0,1],1,[0]),
 ("Se entiende hacia dónde se mueve","Al estar en las decisiones estratégicas, vemos sus prioridades y su rumbo, más allá del proyecto puntual.",[0,1],1,[0]),
 ("Queda preparado y centralizado","La arquitectura y las decisiones tomadas, su estrategia y prioridades, y las lecciones del servicio, cada dato con su fecha.",[1,2],2,[1]),
 ("Comercial recibe lo aprendido","Las oportunidades detectadas pasan a comercial, que ya conoce mejor al cliente.",[2,3],3,[2]),
 ("La próxima propuesta arranca más lejos","El equipo consulta el conocimiento centralizado y propone a la medida. Las propuestas ya salen alineadas a las restricciones tecnológicas del cliente, con más contexto técnico y de negocio que con un proyecto de entrega.",[1,2],1,[1])],
 note="Lo que se guarda de cada cliente depende de lo que permita su contrato.")

B.append(slide("Qué falta definir · Servicio", "Para ofrecerlo, <em>quedan estas definiciones</em>",
f'''    <table class="tb r" style="--d:.5s">
      <thead><tr><th>Definición</th><th>Pregunta</th><th>Estado</th></tr></thead>
      <tbody>
        <tr><td>Certificaciones</td><td>¿Qué certificaciones tienen hoy las personas y cuáles necesitamos?</td><td>{P}</td></tr>
        <tr><td>Capacidad</td><td>¿Cuántas personas hay y qué disponibilidad tienen para el servicio?</td><td>{P}</td></tr>
        <tr><td>Independencia</td><td>¿Cómo evitamos ser asesor y ejecutor del mismo proyecto sin restar credibilidad al consejo?</td><td>{P}</td></tr>
        <tr><td>Modalidades y precio</td><td>¿Por horas, por sesiones de revisión o acompañamiento continuo, y a qué precio?</td><td>{P}</td></tr>
        <tr><td>Medición</td><td>¿Cómo medimos que nos reconocen como expertos y que dejamos de ser solo proveedor?</td><td>{P}</td></tr>
      </tbody>
    </table>'''))

B.append('''<!-- Sección: Conocimiento del cliente -->
<section class="s cover" style="padding:5cqw 6cqw 5.5cqw">
  <img class="clg r" style="--d:.1s" src="%%LOGO%%" alt="Tech and Solve">
  <div class="grow" style="justify-content:center">
    <p class="k r" style="--d:.3s;font-size:1.2cqw">Sección · Conocimiento</p>
    <h1 class="r" style="--d:.6s;font-size:4.4cqw;line-height:1.3;font-weight:700;max-width:88cqw;margin-bottom:1.4cqw">Conocimiento <span class="hl">del cliente</span></h1>
    <div class="bar2 r" style="--d:1s"></div>
    <p class="sub r" style="--d:1.3s;margin-bottom:.8cqw">Objetivo: vender con precisión a clientes ya conocidos</p>
    <ul class="r" style="--d:1.6s;list-style:none;font-size:1.8cqw;line-height:1.6;font-weight:600"><li><span class="hl">1</span>&nbsp; Propuestas ajustadas a las restricciones y al modelo operativo de cada cliente</li><li><span class="hl">2</span>&nbsp; Servicios identificados antes de que el cliente los pida</li><li><span class="hl">3</span>&nbsp; Menos esfuerzo de preventa en cada propuesta nueva</li></ul>
  </div>
  <div class="cf r" style="--d:1.7s"><span>Tech and Solve · Modelo operativo<br>Documento de uso interno</span><span style="text-align:right">Diciembre de 2026<br>Confidencial</span></div>
</section>

''')

B.append(slide("Conocimiento · Propuesta", "Cada propuesta <em>da a conocer mejor al cliente</em>", CASES["ck"]))

B.append(slide("Conocimiento · Servicio", "Cada servicio <em>da a conocer mejor al cliente</em>", CASES["ak"]))

B.append('''<!-- Sección: Uso de la IA en talento tech -->
<section class="s cover" style="padding:5cqw 6cqw 5.5cqw">
  <img class="clg r" style="--d:.1s" src="%%LOGO%%" alt="Tech and Solve">
  <div class="grow" style="justify-content:center">
    <p class="k r" style="--d:.3s;font-size:1.2cqw">Sección · Talento</p>
    <h1 class="r" style="--d:.6s;font-size:4.4cqw;line-height:1.3;font-weight:700;max-width:88cqw;margin-bottom:1.4cqw">Uso de la IA <span class="hl">en el talento tech</span></h1>
    <div class="bar2 r" style="--d:1s"></div>
    <p class="sub r" style="--d:1.3s;margin-bottom:.8cqw">Objetivo: que el talento tech use la IA con expertise técnica en su día a día</p>
    <ul class="r" style="--d:1.6s;list-style:none;font-size:1.8cqw;line-height:1.6;font-weight:600"><li><span class="hl">1</span>&nbsp; Promover la expertise técnica en la IA como asistente de codificación</li><li><span class="hl">2</span>&nbsp; Capacitar al talento en Claude, MCP, skills y harness</li><li><span class="hl">3</span>&nbsp; Preparar los harness que optimizan su día a día</li></ul>
  </div>
  <div class="cf r" style="--d:1.7s"><span>Tech and Solve · Modelo operativo<br>Documento de uso interno</span><span style="text-align:right">Diciembre de 2026<br>Confidencial</span></div>
</section>

''')

B.append('''<!-- Sección: Gestión y gobierno de IA como servicio -->
<section class="s cover" style="padding:5cqw 6cqw 5.5cqw">
  <img class="clg r" style="--d:.1s" src="%%LOGO%%" alt="Tech and Solve">
  <div class="grow" style="justify-content:center">
    <p class="k r" style="--d:.3s;font-size:1.2cqw">Sección · Gobierno</p>
    <h1 class="r" style="--d:.6s;font-size:4.4cqw;line-height:1.3;font-weight:700;max-width:88cqw;margin-bottom:1.4cqw">Gestión y gobierno <span class="hl">de la IA</span></h1>
    <div class="bar2 r" style="--d:1s"></div>
    <p class="sub r" style="--d:1.3s;margin-bottom:.8cqw">Objetivo: un servicio para que los clientes lleven la IA a su organización con criterio</p>
    <ul class="r" style="--d:1.6s;list-style:none;font-size:1.8cqw;line-height:1.6;font-weight:600"><li><span class="hl">1</span>&nbsp; Establecer su modelo de gobierno de IA</li><li><span class="hl">2</span>&nbsp; Operarlo en el día a día</li><li><span class="hl">3</span>&nbsp; Llevar la IA a la organización desde todos los puntos de vista</li></ul>
  </div>
  <div class="cf r" style="--d:1.7s"><span>Tech and Solve · Modelo operativo<br>Documento de uso interno</span><span style="text-align:right">Diciembre de 2026<br>Confidencial</span></div>
</section>

''')

B.append(slide("Qué falta definir · Gobierno", "Para ofrecerlo, <em>quedan estas definiciones</em>",
f'''    <table class="tb r" style="--d:.5s">
      <thead><tr><th>Definición</th><th>Pregunta</th><th>Estado</th></tr></thead>
      <tbody>
        <tr><td>Alcance</td><td>¿Qué incluye: diagnóstico, modelo de gobierno, operación y acompañamiento?</td><td>{P}</td></tr>
        <tr><td>Relación con arquitectura agéntica</td><td>¿Es un servicio aparte o parte del acompañamiento de arquitectura?</td><td>{P}</td></tr>
        <tr><td>Marcos de referencia</td><td>¿En qué marcos y estándares nos apoyamos, citados desde su fuente oficial?</td><td>{P}</td></tr>
        <tr><td>Modalidades y precio</td><td>¿Por proyecto, por acompañamiento continuo o por horas, y a qué precio?</td><td>{P}</td></tr>
        <tr><td>Capacidad</td><td>¿Quiénes lo prestan y con qué disponibilidad?</td><td>{P}</td></tr>
        <tr><td>Medición</td><td>¿Cómo medimos que el cliente gobierna y adopta la IA mejor que antes?</td><td>{P}</td></tr>
      </tbody>
    </table>'''))

def _f(t): return next(x for x in B if t in x)
_ci = src.index("Forma 2 · Cuánto vale cada equipo en un mes")

_RK = 0.20
_T5v = 14717426 + 10331512 + 13462814 + 9232591 + 7425729
_T2v = 23000000 + 13000000 + 2 * 200 * 3170
_fm = lambda n: "$" + f"{round(n):,}".replace(",", ".")
_T2r = _T2v * (1 + _RK); _NETr = _T5v - _T2r
_SAVEr = f"{_NETr/_T5v*100:.1f}".replace(".", ",")
_co = src[src.rfind('<section class="s">', 0, _ci):src.index("</section>", _ci) + len("</section>")] + "\n\n"
_co = _co.replace("Forma 2 · Cuánto vale cada equipo en un mes", "Ejemplo · Cuánto cuesta cada equipo").replace('<p class="fine r" style="--d:2s;text-align:center">Tarifas mensuales por rol aportadas por Tech and Solve, por confirmar si son costo o tarifa al cliente. Premisa de igual alcance. <span class="ev p">Por validar</span></p>', "").replace("equipo de 5 frente a equipo compacto", "5 personas frente a 2").replace(">Costo mensual<", ">Costo del servicio · mensual<").replace('<p class="line r" style="--d:1.6s;text-align:center">El equipo compacto cuesta <em>%%NETC%% menos al mes</em> (%%SAVEPCTC%% %).</p>', "").replace('<div class="card win r" style="--d:1s">', '<div class="card win r" style="--d:1s;position:relative"><div style="position:absolute;bottom:1.5cqw;right:1.5cqw;text-align:right;border:1px solid var(--c);background:rgba(34,208,255,.14);border-radius:1cqw;padding:.5cqw 1cqw"><div style="font-size:.95cqw;letter-spacing:.1em;text-transform:uppercase;color:var(--mut);font-weight:600">Reducción de costo</div><div style="display:flex;align-items:center;justify-content:flex-end;gap:.5cqw;color:var(--c)"><svg viewBox="0 0 24 24" style="width:1.9cqw;height:1.9cqw" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M5 12l7-7 7 7" transform="rotate(180 12 12)"/></svg><span style="font-size:2.4cqw;font-weight:800;line-height:1.1">%%SAVEPCTC%% %</span></div><div style="font-size:1.05cqw;font-weight:600">%%NETC%% menos al mes</div></div>', 1)
_row = 'display:flex;justify-content:space-between;font-size:1.35cqw;padding:.55cqw 0;border-bottom:1px solid rgba(255,255,255,.14)'
_co = _co.replace('<p style="margin-top:1.4cqw;font-size:1.2cqw">Desarrollo', '<div style="' + _row + '"><span>Riesgo del equipo compacto (<span id="crp">20 %</span>)</span><b id="crc">' + _fm(_T2v * _RK) + '</b></div><p style="margin-top:1.4cqw;font-size:1.2cqw">Desarrollo', 1)
_co = _co.replace('<div class="grow">\n    <div class="row c2">', '<div class="grow cos" data-t5="' + str(_T5v) + '" data-t2="' + str(_T2v) + '">\n    <div class="r" style="--d:.3s;margin-bottom:1.2cqw;max-width:40cqw"><div class="sl-l">Riesgo del equipo compacto: <b id="crv" style="color:var(--amb)">20 %</b></div><input type="range" id="crl" min="0" max="50" step="5" value="20"></div>\n    <div class="row c2">', 1)
_co = _co.replace('<div class="big" style="font-size:3.6cqw;color:var(--c)">%%T2C%%</div>', '<div class="big" id="ct2" style="font-size:3.6cqw;color:var(--c)">' + _fm(_T2r) + '</div>', 1).replace('<span style="font-size:2.4cqw;font-weight:800;line-height:1.1">%%SAVEPCTC%% %</span>', '<span id="csp" style="font-size:2.4cqw;font-weight:800;line-height:1.1">' + _SAVEr + ' %</span>', 1).replace('<div style="font-size:1.05cqw;font-weight:600">%%NETC%% menos al mes</div>', '<div style="font-size:1.05cqw;font-weight:600"><span id="cnt">' + _fm(_NETr) + '</span> menos al mes</div>', 1)
CO_JS = r'''<script>
(function(){var k=document.getElementById('crl');if(!k)return;var root=document.querySelector('.cos'),T5=+root.dataset.t5,T2=+root.dataset.t2;
function cop(n){return '$'+Math.round(n).toLocaleString('es-CO')}
function set(i,t){document.getElementById(i).textContent=t}
function upd(){var r=k.value/100,t=T2*(1+r),n=T5-t;
 set('crv',k.value+' %');set('crp',k.value+' %');set('crc',cop(T2*r));set('ct2',cop(t));
 set('csp',(n/T5*100).toFixed(1).replace('.',',')+' %');set('cnt',cop(Math.abs(n)));var m=document.getElementById('cnt').nextSibling;m.textContent=n<0?' más al mes':' menos al mes'}
k.addEventListener('input',upd);upd()})();
</script>
'''

_ea = slide("Modelo · Economía de escala", "Si lo replicamos, <em>la utilidad escala</em>",
f'''    <div class="eas" data-t5="%%T5%%" data-t2="%%T2%%">
      <div class="row c3 r" style="--d:.4s;gap:1.8cqw">
        <div><div class="sl-l">Equipos con el modelo compacto: <b id="an" style="color:var(--c)">5</b></div><input type="range" id="asl" min="1" max="20" step="1" value="5"></div>
        <div><div class="sl-l">Margen bruto objetivo sobre ingresos: <b id="ag" style="color:var(--c)">30 %</b></div><input type="range" id="agl" min="10" max="50" step="5" value="30"></div>
        <div><div class="sl-l">Riesgo del equipo compacto: <b id="arv" style="color:var(--amb)">20 %</b></div><input type="range" id="arl" min="0" max="50" step="5" value="20"></div>
      </div>
      <div class="row c3 r" style="--d:.8s;margin-top:1.2cqw">
        <div class="card"><div class="t">Utilidad bruta · hoy</div><div class="big" style="font-size:3cqw" id="a5">-</div><p class="fine" style="margin-top:.3cqw" id="a5p">-</p></div>
        <div class="card win"><div class="t">Utilidad bruta · compacto</div><div class="big" style="font-size:3cqw;color:var(--c)" id="a2">-</div><p class="fine" style="margin-top:.3cqw" id="a2p">-</p></div>
        <div class="card hot"><div class="t">Utilidad adicional · anual</div><div class="big" style="font-size:3cqw;color:var(--amb)" id="aa">-</div><p class="fine" style="margin-top:.3cqw" id="aap">-</p></div>
      </div>
      <div class="r" style="--d:1.2s;margin-top:1.4cqw">
        <div style="display:grid;grid-template-columns:15cqw 1fr 14cqw;align-items:center;gap:1cqw;margin-bottom:.5cqw"><span style="font-size:1.15cqw">Ingresos mensuales</span><div style="background:rgba(255,255,255,.1);border-radius:99cqw;height:1.4cqw"><div style="height:100%;border-radius:99cqw;background:var(--amb);width:100%"></div></div><b id="ap" style="text-align:right;font-size:1.3cqw;color:var(--amb)">-</b></div>
        <div style="display:grid;grid-template-columns:15cqw 1fr 14cqw;align-items:center;gap:1cqw;margin-bottom:.5cqw"><span style="font-size:1.15cqw">Costo del servicio hoy</span><div style="background:rgba(255,255,255,.1);border-radius:99cqw;height:1.4cqw"><div id="ab5" style="height:100%;border-radius:99cqw;background:var(--mut)"></div></div><b id="ac5" style="text-align:right;font-size:1.3cqw">-</b></div>
        <div style="display:grid;grid-template-columns:15cqw 1fr 14cqw;align-items:center;gap:1cqw"><span style="font-size:1.15cqw">Costo del servicio compacto, con riesgo</span><div style="background:rgba(255,255,255,.1);border-radius:99cqw;height:1.4cqw"><div id="ab2" style="height:100%;border-radius:99cqw;background:var(--c)"></div></div><b id="ac2" style="text-align:right;font-size:1.3cqw;color:var(--c)">-</b></div>
      </div>
      <p class="fine r" style="--d:1.6s;margin-top:1cqw">Mensual, sumando todos los equipos. Premisas: ingresos constantes (mismo precio al cliente que hoy), margen bruto sobre ingresos y costo del servicio igual a la tarifa por rol, y el riesgo como sobrecosto sobre el costo del equipo compacto. No incluye el costo de los harness. {H} {P}</p>
    </div>''')

_P, _TRM = 31700000, 3170
_c = lambda n: ("-" if n < 0 else "") + "$" + f"{abs(round(n)):,}".replace(",", ".")
_u = lambda n: "US$" + f"{round(n/_TRM):,}".replace(",", ".")
_pc = lambda x: f"{x:.1f}".replace(".", ",") + " %"
_ng = lambda txt: f'<span style="color:var(--red);font-weight:800">{txt}</span>'
_tr = lambda lab, a, b, w="": f'<tr><td{w}>{lab}</td><td style="text-align:right">{a}</td><td style="text-align:right;background:rgba(34,208,255,.08)">{b}</td></tr>'
_X = '<svg viewBox="0 0 24 24" style="width:2.6cqw;height:2.6cqw;flex:none" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><circle cx="12" cy="12" r="10"/><path d="M8 8l8 8M16 8l-8 8"/></svg>'
_es = slide("Caso real · Viva", "A este precio, <em>ningún equipo es viable</em>",
f'''    <div class="r" style="--d:.3s;display:flex;align-items:center;gap:1.2cqw;border:1px solid var(--red);background:rgba(255,107,107,.12);border-radius:1.2cqw;padding:.8cqw 1.5cqw;color:var(--red)">{_X}<div style="color:#fff"><div style="font-size:1.7cqw;font-weight:800;line-height:1.2">Viva acepta pagar <span style="color:var(--amb)">US$10.000 al mes ({_c(_P)})</span> por equipo</div><div style="font-size:1.2cqw;color:var(--l)">Ese valor no cubre el costo del equipo completo ni el del compacto: se pierde dinero con cualquiera de los dos.</div></div></div>
    <table class="tb es r" style="--d:.7s;margin-top:1.1cqw">
      <thead><tr><th>Por equipo, al mes</th><th style="text-align:right">Equipo completo · 5 personas</th><th style="text-align:right;color:var(--c)">Equipo compacto · 2 personas</th></tr></thead>
      <tbody>
        {_tr("Precio que paga el cliente", f'<span style="color:var(--amb)">{_c(_P)}</span>', f'<span style="color:var(--amb)">{_c(_P)}</span>')}
        {_tr("Costo del servicio", _c(_R5), _c(_R2))}
        {_tr("Utilidad bruta", _ng(_c(_P-_R5)), _ng(_c(_P-_R2)), ' style="font-weight:800"')}
        {_tr("Margen bruto", _ng(_pc((_P-_R5)/_P*100)), _ng(_pc((_P-_R2)/_P*100)))}
        {_tr("El precio cubre este porcentaje del costo", _ng(_pc(_P/_R5*100)), _ng(_pc(_P/_R2*100)))}
        {_tr("Precio necesario para un margen bruto de 30 %", f"{_c(_R5/0.7)} · {_u(_R5/0.7)}", f"{_c(_R2/0.7)} · {_u(_R2/0.7)}")}
        {_tr("Veredicto", _ng("No viable"), _ng("No viable"), ' style="font-weight:800"')}
      </tbody>
    </table>
    <div class="card hot r" style="--d:1.2s;margin-top:1.1cqw;padding:.8cqw 1.5cqw"><div class="t" style="margin-bottom:.2cqw">Conclusión</div><div style="font-size:1.55cqw;font-weight:800;line-height:1.25">Con este cliente solo encaja un modelo de <span style="color:var(--amb)">staffing</span>, no los servicios de equipo de Tech and Solve</div><p style="font-size:1.1cqw;margin-top:.3cqw;color:var(--l)">Un servicio de equipo exige costo, harness y gestión, y el precio no alcanza ni para el equipo compacto.</p></div>
    <p class="fine r" style="--d:1.6s;margin-top:.7cqw">Precio fijo de US$10.000 por equipo al mes, a una TRM de referencia de $3.170. Costo = tarifa por rol, sin harness; el compacto incluye 20 % de riesgo. {O} {H} {P}</p>''')

_vi = _f(">Ejemplo del caso 1 ·").replace("Ejemplo del caso 1 · Viva schedule-payment","Ejemplo · Viva schedule-payment")

# ---------- Punto de partida: el problema y la respuesta ----------
PROB = tour([
 ("Talento técnico","Implementando soluciones para clientes",["dv","dv","dv"],[("Inmerso en la operación",1,6),("Sin tiempo para la IA",2,6)]),
 ("Sesiones de IA","Gobierno interno e iniciativas",["gh@3-3","gh@3-3","gh@3-3","gh@4-4","gh@4-4","gh@5-6","gh@5-6","gh@5-6","gh@5-6"],[("Contexto repetido",5,6),("Mapas mentales distintos",5,6),("Sin continuidad",6,6)]),
],[
 ("Todos estamos en la operación","El talento técnico especializado implementa soluciones para clientes. Es lo que nos mantiene ocupados.",[0],0,[]),
 ("Queremos estar a la vanguardia con la IA","Modernizarnos, tener buenos servicios y, por ejemplo, un modelo de gobierno interno. Pero la operación no deja tiempo.",[0,1],1,[0]),
 ("Se convocan sesiones para sacar las iniciativas","Se intenta avanzar con quien pueda conectarse en ese momento.",[1],1,[]),
 ("Cada vez se conectan personas distintas","Las sesiones se interrumpen por la operación y el grupo cambia de una sesión a otra, con poca recurrencia.",[0,1],1,[0]),
 ("Se gasta el tiempo en dar contexto","Hay que poner al día a quien llega y a quien salió, y cada persona trae su propio mapa mental de cómo afrontar la necesidad.",[1],1,[]),
 ("No avanzamos y las iniciativas no llegan a la operación","Se pierde objetividad y continuidad, y las iniciativas se quedan rezagadas porque no hay talento disponible para llevarlas adelante.",[0,1],1,[0])],
 note="Situación que vive hoy el equipo.", tags=O)
B.append(slide("Punto de partida", "Hoy todos estamos <em>en la operación</em>", PROB))

B.append(slide("La respuesta", "Un equipo con <em>tiempo dedicado</em>",
f'''    <div class="row c3 pr" style="gap:1.3cqw">
      <div class="card win r" style="--d:0.4s"><div class="t">1 · Transversal</div><h3>Entre comercial y operaciones</h3><p>Une lo que el cliente espera con lo que la operación puede entregar, y apoya a los dos lados.</p></div>
      <div class="card win r" style="--d:0.7s"><div class="t">2 · Tiempo dedicado</div><h3>Fuera de la operación</h3><p>No está comprometido en ejecutar proyectos de clientes. Tiene tiempo propio para sacar las iniciativas de IA y llevarlas a la operación.</p></div>
      <div class="card win r" style="--d:1.0s"><div class="t">3 · Con el norte claro</div><h3>Sin liderar proyectos puntuales</h3><p>Quien lleva el norte no lidera un proyecto de cliente: así se conservan la estructura del equipo y la objetividad sobre los logros que se buscan.</p></div>
    </div>
    <div class="card hot r" style="--d:1.4s;margin-top:1.3cqw"><div class="t">Lo que cambia frente a hoy</div><h3>Las mismas personas, con el mismo contexto</h3><p>Sin reconstruir el contexto en cada sesión: las iniciativas avanzan con continuidad y llegan a la operación.</p></div>
    <p class="fine r" style="--d:1.8s">Lo que hace el equipo se detalla en las secciones siguientes. {H}</p>'''))


# ---------- Servicios del equipo, por cliente ----------
B.append(slide("Servicios del equipo", "Qué ofrece el equipo <em>a cada cliente</em>",
f'''    <div class="row c3 pr" style="gap:1.3cqw">
      <div class="card win r" style="--d:0.4s"><div class="t">Cliente interno</div><h3>Área comercial</h3>
        <ul><li><b>Preventa técnica:</b> propuestas a la medida de cada cliente</li><li><b>Servicios proactivos:</b> identificados desde lo que ya se sabe del cliente</li><li><b>Conocimiento del cliente:</b> reutilizado en cada propuesta</li><li><b>Costo competitivo:</b> propuestas con equipos compactos</li></ul>
        <p class="fine" style="margin-top:.6cqw">Primera interacción y Conocimiento del cliente</p></div>
      <div class="card win r" style="--d:0.7s"><div class="t">Cliente interno</div><h3>Área de operaciones</h3>
        <ul><li><b>Reconformación de equipos:</b> perfiles, competencias y tamaño de cada servicio</li><li><b>Paquete por proyecto:</b> diseño de solución, harness e inducción</li><li><b>Claridad de alcance:</b> qué se vendió y qué no</li><li><b>Talento con IA:</b> capacitación y harness a medida</li><li><b>Calidad homogénea:</b> lineamientos en el harness y revisión de su adopción</li></ul>
        <p class="fine" style="margin-top:.6cqw">Reconformación de equipos y Talento</p></div>
      <div class="card win r" style="--d:1.0s"><div class="t">Cliente externo</div><h3>Clientes de Tech and Solve</h3>
        <ul><li><b>Arquitectura agéntica:</b> expertos certificados en sus decisiones</li><li><b>Gestión y gobierno de IA:</b> modelo, operación y adopción en su organización</li><li><b>Propuestas ajustadas:</b> a su realidad y a su modelo operativo, junto con comercial</li></ul>
        <p class="fine" style="margin-top:.6cqw">Arquitectura agéntica, Conocimiento y Gobierno</p></div>
    </div>
    <p class="fine r" style="--d:1.6s">Cada servicio se desarrolla en la sección que indica. {H}</p>'''))


# ---------- Lo que cambia: una sola forma de trabajar ----------
FT = tour([
 ("Equipo transversal","Define la forma de trabajar",["tx","tx"],[("Lineamientos",2,6)]),
 ("Harness","La forma de trabajar, dentro de la herramienta",["db"],[("Buenas prácticas",3,6),("Ambiente y despliegue",3,6),("Contexto del servicio",3,6)]),
 ("Implementadores","Cada uno con su criterio, todos con la misma base",["mx","mx","mx"],[("Menos carga cognitiva",4,6),("Servicio similar",5,6)]),
],[
 ("Sin harness, cada persona carga con todo","Cada implementador recuerda por su cuenta las convenciones, las buenas prácticas y la forma de configurar, probar y desplegar, y las interpreta a su manera.",[2],2,[]),
 ("El equipo transversal define la forma de trabajar","Los lineamientos de calidad y de arquitectura quedan definidos en un solo lugar.",[0],0,[]),
 ("Y la deja dentro del harness","Las buenas prácticas, el ambiente, las pruebas y el despliegue, junto con el contexto del servicio, viven en la herramienta.",[0,1],1,[0]),
 ("La herramienta sustituye la carga cognitiva","El implementador ya no mantiene todo en la cabeza: el harness lo guía en cada paso.",[1,2],2,[1]),
 ("Todos prestan un servicio similar","Quien ejecute el servicio lo hace con los mismos lineamientos. El harness no reemplaza el conocimiento de las personas: garantiza que lo esencial se haga igual.",[2],2,[]),
 ("Cambia la forma de trabajar de toda la operación","La calidad deja de depender de quién ejecuta y pasa a depender de lineamientos claros y compartidos, apoyados en el harness.",[0,1,2],1,[0,1])],
 note="")
B.append(slide("Lo que cambia", "Una sola forma <em>de trabajar</em>", FT))

B.append(slide("Lo que cambia · Beneficios", "Qué gana la empresa <em>con el harness</em>",
f'''    <div class="row c3 pr" style="gap:1.3cqw">
      <div class="card win r" style="--d:0.4s"><div class="t">1 · Calidad</div><h3>Calidad homogénea</h3><p>El resultado deja de depender de quién ejecute: el cliente recibe el mismo nivel de servicio en cada proyecto.</p></div>
      <div class="card win r" style="--d:0.6s"><div class="t">2 · Equipos compactos</div><h3>Menos personas, mismo servicio</h3><p>Dos personas cubren lo que cinco repartían porque el harness carga con lo que antes cargaba el resto.</p></div>
      <div class="card win r" style="--d:0.8s"><div class="t">3 · Movilidad</div><h3>Rotación e inducción ágiles</h3><p>Cambiar a alguien de proyecto, cubrir una ausencia o incorporar a alguien nuevo cuesta menos: todos trabajan sobre la misma base.</p></div>
    </div>
    <div class="row c3 pr r" style="--d:1s;gap:1.3cqw;margin-top:1.3cqw">
      <div class="card win " style="--d:1s"><div class="t">4 · Predecibilidad</div><h3>Estimaciones más confiables</h3><p>Una ejecución parecida hace predecibles el esfuerzo y el tiempo, y comercial promete con más respaldo.</p></div>
      <div class="card win " style="--d:1.2s"><div class="t">5 · Menos retrabajo</div><h3>Menos errores por omisión</h3><p>Con los lineamientos dentro de la herramienta, hay menos fallas y las revisiones son más ágiles.</p></div>
      <div class="card win " style="--d:1.4s"><div class="t">6 · Mejora continua</div><h3>Una lección sirve a todos</h3><p>Cada mejora entra al harness una sola vez y llega a todos los proyectos.</p></div>
    </div>
    <div class="card hot r" style="--d:1.7s;margin-top:1.3cqw"><h3 style="margin:0">El harness no sustituye el conocimiento de las personas: sustituye la carga de tener que recordarlo todo.</h3></div>'''))


# ---------- Perfiles y competencias: el equipo los define ----------
PF = tour([
 ("Servicios con IA","Cada uno exige algo distinto",["cl"],[("Desarrollo con IA",1,6),("Sistemas agénticos",1,6),("Arquitectura con IA",1,6)]),
 ("Equipo transversal","Define los perfiles y orienta la conformación",["tx","tx"],[("Perfil por servicio",2,6),("Competencias",2,6),("Conformación del equipo",3,6)]),
 ("Operaciones","Conforma los equipos de servicio",["mx","mx","mx"],[("Competencias reunidas",4,6),("Equipo con el perfil adecuado",5,6)]),
],[
 ("Cada servicio exige algo distinto","Desarrollar con IA, construir sistemas agénticos o apoyar el diseño de arquitecturas con IA requieren perfiles y competencias diferentes.",[0],0,[]),
 ("El equipo transversal define el perfil","Para cada tipo de servicio define el perfil adecuado y las competencias que debe reunir quien lo preste.",[0,1],1,[0]),
 ("Orienta la conformación del equipo","Qué roles, cuántas personas y qué mezcla de perfiles necesita cada servicio, apoyados en el harness.",[1],1,[]),
 ("Orienta cómo se reúnen las competencias","Con formación del talento actual, certificaciones o talento nuevo, según lo que cada servicio requiera.",[1,2],2,[1]),
 ("Operaciones conforma el equipo","Con el perfil claro, conforma el equipo de cada servicio con las personas y las competencias adecuadas.",[1,2],2,[1]),
 ("Se ajusta con lo que se aprende","Con lo que ve en los proyectos, el equipo transversal actualiza los perfiles y las competencias de cada servicio.",[1,2],1,[1])],
 note="")
B.append(slide("Perfiles y competencias", "El equipo define <em>los perfiles</em>", PF))

B = [_f("<!-- 1. Portada -->"), _f('">Punto de partida</p>'), _f('">La respuesta</p>'), _f(">La primera interacción<"), _f(">Propósitos<"), _f('">Servicios del equipo</p>'),
     _f('">Lo que cambia</p>'), _f('">Lo que cambia · Beneficios</p>'),
     _f("<!-- Sección: Reconformación de equipos -->"), _f(">Cómo lo logramos<"), _f('">Perfiles y competencias</p>'), _f(">Cómo arrancamos<"), _vi, _co, _ea, _es,
     _f("<!-- Sección: Uso de la IA en talento tech -->"), _f(">Talento · Uso de la IA<"),
     _f("<!-- Sección: Arquitectura agéntica como servicio -->"), _f(">Cómo lo logramos · Servicio<"), _f(">Servicio · Arquitectura agéntica<"), _f(">Ejemplo · SURA<"),
     _f("<!-- Sección: Gestión y gobierno de IA como servicio -->"), _f(">Gobierno · Servicio<"),
     _f("<!-- Sección: Conocimiento del cliente -->"), _f(">Conocimiento · Propuesta<"), _f(">Conocimiento · Servicio<"),
     _f(">Qué gana cada parte<")]

i = src.index("<!-- 1. Portada -->"); j = src.index('<div class="hint">')
out = src[:i] + "".join(B) + src[j:]
a = out.index("// ejercicio de ganancia"); b = out.index("var h=parseInt")
out = out[:a] + out[b:]
out = out.replace("</style>", TOUR_CSS + "</style>", 1)
out = out.replace('<div class="hint">', DEFS + '<div class="hint">', 1)
out = out.replace("</body>", TOUR_JS + HX_JS + ES_JS + EA_JS + CO_JS + "</body>", 1)
out = out.replace("button,input,.card'", "button,input,.card,.tour'")
out = out.replace("<title>Tech and Solve - Enfoque comercial v7</title>", "<title>Tech and Solve - Modelo operativo v7</title>")
out = out.replace('"presentacion-ia-tech-v7.html"', '"modelo-operativo-v7.html"')
exec(compile(out, "gen_modelo_operativo_v7", "exec"))  # usa sys.argv: <html_con_logos> <carpeta_salida>
