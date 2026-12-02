# Visión del equipo transversal (v6)

Documento interno. Recoge cómo imagina Didier el equipo transversal de Tech and Solve, en sus palabras y ordenado. Es la base de la presentación `modelo-operativo-v6.html`. Todo lo que está aquí es propuesta en construcción, no decisión tomada.

Marcas: **[Didier]** lo dijo Didier. **[Claude]** lo propone Claude para ordenar o completar, por validar.

## 1. Qué es

Un equipo transversal entre comercial y operaciones. **Es el dueño de las actividades de IA de Tech and Solve: toma la responsabilidad y las decisiones sobre ellas** [Didier]. No es un equipo de entrega: es el que sabe de IA y lleva ese conocimiento hacia adentro (operación de Tech and Solve), hacia el mercado y los clientes, y hacia las propuestas técnicas. Sus interacciones dejan ganancia a las dos partes. [Didier]

## 2. Los dos usos de la IA que maneja

El equipo trabaja con la IA en dos enfoques distintos. [Didier]

| Uso | Qué es | Ejemplo |
|---|---|---|
| **IA como herramienta** | Acelera el trabajo de los equipos, sobre todo la codificación de los desarrolladores. Es lo que hacemos con harness, equipos compactos y Claude. | Un arquitecto y un QA con IA entregan lo que antes hacía un equipo de cinco. |
| **IA como solución** | Sistemas basados en IA (soluciones agénticas) que un cliente necesita para su negocio. | Un cliente quiere un agente que atienda un proceso suyo. |

Hay un caso intermedio que Didier mencionó: clientes que **no saben cómo llevar un modelo de gobierno** sobre todo lo que desarrollan con IA. Ahí el equipo ofrece el gobierno de IA como servicio, no solo como práctica interna. [Didier]

## 3. Los tres enfoques del equipo

Didier pidió validar si estos son los frentes correctos. Su descripción cae en tres. [Didier, ordenado por Claude]

### Enfoque A: hacia adentro, la operación de Tech and Solve

Dar el lineamiento de cómo trabajar adecuadamente con IA en el día a día, para los distintos roles de servicio que tenemos.

- Lineamientos de uso de IA por rol.
- Gobierno de IA y buenas prácticas (harness).
- Modelos de adopción.
- Capacitaciones internas y dojos.
- Ajustes en los conocimientos y la definición de los roles, para ofrecer servicios que incluyen IA.

### Enfoque B: hacia el mercado y los clientes

Entender qué está necesitando el mercado y preparar a Tech and Solve para ofrecerlo; apoyar la actividad de ventas.

- Entender el mercado y lo que demanda.
- Preparar a la compañía: certificaciones, capacitaciones internas.
- Proyectar nuevas iniciativas de negocio para vender a los clientes.
- Conocer a los clientes y sus necesidades tecnológicas, para identificar posibles propuestas comerciales.

### Enfoque C: la propuesta técnica

Orientar la propuesta técnica que acompaña al comercial para operar un servicio.

- Soporte técnico a cada propuesta: alcance, arquitectura, equipo.
- Cubre los dos usos de IA: cómo se usa IA para desarrollar y cómo llega una solución de IA al cliente.
- Define qué roles y conocimientos exige el servicio con IA.
- Parte de lo que ya sabemos y hemos implementado, para proponer más rápido.

## 4. Conocimiento que se reutiliza

Tech and Solve se queda con el conocimiento de cómo se hace: con qué arquitecturas y herramientas. Ese conocimiento acelera propuestas comerciales y las implementaciones se reutilizan en otros clientes. [Didier]

## 5. Cómo se conectan los tres enfoques [Claude]

- B detecta qué necesita el mercado y el cliente. Eso alimenta a C, que lo convierte en propuesta técnica.
- C, al ver qué exige el servicio, dice qué hay que cambiar en roles y conocimientos. Eso alimenta a A.
- A prepara a los equipos (capacitación, certificaciones). Eso permite que B ofrezca con respaldo.
- Lo que se implementa en clientes vuelve a las tres: queda como conocimiento reutilizable.

## 6. Dudas y propuestas de Claude

1. **¿Son tres los enfoques correctos?** Mi lectura: sí, pero hay solapes. «Certificaciones y capacitaciones» aparece en A (para operar) y en B (para poder ofrecer). Propongo dejarlo en B cuando el objetivo es poder vender un servicio nuevo, y en A cuando es mejorar cómo se trabaja hoy.
2. **¿El gobierno de IA para clientes es un servicio aparte?** Lo trato como oferta que nace del enfoque A (lo que ya hacemos adentro) y se vende por B y C. ¿Estás de acuerdo?
3. **¿Qué decide el equipo por sí mismo?** Si es el dueño de la IA, falta fijar su mandato: qué decide, a quién reporta y qué escala.
4. **¿Quién define los roles con IA?** Lo puse en A y C. ¿Lo decide este equipo o recursos humanos y operaciones con su insumo?
5. **¿Hay soluciones de IA para clientes ya implementadas?** El Orbe no forma parte de este modelo. ¿Hay clientes con soluciones agénticas en producción que sirvan como primer catálogo?
6. **¿Cuántas personas y con qué perfiles?** Los tres enfoques son mucho para un solo equipo pequeño; ¿se atienden en paralelo o por etapas?

## 7. Primer alcance: reconformar los equipos de desarrollo [Didier]

Pasar de equipos grandes (como en la presentación IA Tech) a equipos pequeños con roles mixtos, apoyados en un harness que el equipo transversal entrega a quien implementa. Recorrido (slide 5 del modelo operativo, interactiva):

1. El cliente tiene una necesidad: un nuevo modelo de desarrollo o una solución.
2. El equipo transversal la identifica, junto con el comercial de la cuenta.
3. Propuesta de alcance, tiempo y costo al cliente, con el equipo y los conocimientos necesarios.
4. Operaciones recibe del equipo transversal un paquete de arranque: diseño de solución (arquitectura) ya hecho para la propuesta, harness e inducción breve.
5. Diseño técnico y claridad sobre qué se vendió y qué no.
6. Operaciones implementa con un equipo pequeño de roles mixtos y el harness (el equipo de implementación es parte de operaciones).
7. El equipo transversal revisa la adopción del harness e identifica gaps de conocimiento.
8. La solución pasa a operarse.

Pedido de formato: gráficos orientados a la interacción (personas, recorrido guiado con tooltips) para mostrar todo en una sola slide.

## 8. La presentación pasa a un modelo por casos [Didier]

`modelo-operativo-v6.html` (10 slides) ahora cuenta el modelo con cinco casos, cada uno un recorrido guiado e interactivo (personas, tooltip por paso, el usuario avanza):

1. Un cliente pide un equipo de desarrollo (equipos pequeños de roles mixtos + harness).
2. Un cliente pide una solución de IA (la solución agéntica y el conocimiento que queda para reutilizar).
3. Un cliente no sabe gobernar la IA (gobierno, capacitación y dojos en el cliente).
4. Nuestros equipos adoptan la IA (enfoque A: hacia adentro).
5. El mercado pide un servicio nuevo (enfoque B: hacia afuera).

Los textos de las slides anteriores por enfoque (A, B, C y los dos usos) ya no están en la presentación; quedan en las secciones 2 y 3 de este documento y en el historial de git.

## 9. La primera interacción [Didier]

Entre comercial, operaciones y el equipo transversal, que apoya ambos mundos: une la expectativa comercial con la operación y con lo que se requiere para lograr un equilibrio. Es la slide 2 del modelo operativo (recorrido de 6 pasos): comercial trae la expectativa, operaciones sabe lo que se requiere, el equipo transversal escucha a ambos, los une, se logra el equilibrio y cada interacción deja ganancia.

## 10. Propósitos del equipo [Didier, sintetizados por Claude]

Didier planteó cinco ("es capaz de..."). Se fusionaron los que se solapaban y se agregaron dos. Es la slide 3 del modelo operativo.

| # | Nombre | Qué incluye | Origen |
|---|---|---|---|
| 1 | Una operación ligera y competitiva | Reorientar el modelo de servicios de IA y llevar a Tech and Solve los modelos operativos que alivianan la estructura de equipos y la hacen costo eficiente | Didier (1 y 5 fusionados) |
| 2 | Referente en inteligencia artificial | Modelo de madurez que haga destacar a Tech por su experticia en IA | Didier (2) |
| 3 | Propuestas que convencen | Propuestas técnicas junto con comercial que captan la atención de los clientes | Didier (3) |
| 4 | Productividad y talento | Servicios de uso interno que agilizan el desarrollo de software y mejoran la capacidad de las personas | Didier (4) |
| 5 | Gobierno de IA y buenas prácticas | Uso con criterio de la IA en Tech and Solve y en clientes que no saben gobernarla | Agregado por Claude, de lo que Didier dijo antes |
| 6 | Oportunidades y conocimiento que se reutiliza | Alimentarse del conocimiento de los clientes para identificar servicios a vender de forma proactiva, y convertir lo implementado en conocimiento propio | Agregado por Claude, de lo que Didier dijo antes |

## 11. Qué hace el equipo: dojos y harness [Didier]

- **Dojos de uso de la IA según los propósitos.** Claude los derivó de los propósitos (equipos compactos con IA, propuestas técnicas, productividad y talento, gobierno y buenas prácticas); por validar.
- **Harness por caso de negocio.** Se entrega al equipo implementador un harness base junto con los skills que puede utilizar, para no empezar de cero en cada proyecto. Primeros casos: infraestructura en AWS, infraestructura en Azure, aplicación web en Next.js, API en NestJS, integración cloud native, y más. Es la slide 4 del modelo operativo, con un selector por caso.

## 12. Servicios proactivos [Didier]

El equipo se alimenta del conocimiento que tienen los clientes y puede identificar de forma proactiva posibles servicios a vender, antes de que el cliente los pida. El caso 5 del modelo operativo (slide 9) ahora cuenta ese recorrido: los clientes comparten lo que viven, el equipo aprende, identifica un servicio, proyecta la iniciativa, prepara a la compañía, comercial lo ofrece y nace una propuesta concreta.

## 13. Propuestas a la medida [Didier]

El equipo también aprende a reutilizar el conocimiento que tiene de cada cliente y entrega propuestas técnicas ajustadas a la realidad de cada cliente y al modelo operativo contratado. Se refleja en el propósito 3 (slide 3), en los pasos 2 y 3 de los casos 1 y 2, en el paso 2 del caso 5 y en el paso 4 de la primera interacción.

## 14. Sección: reconformación de equipos [Didier]

Objetivo: mayor costo-eficiencia. Cómo se logra: menos personas requeridas para operar un servicio con un harness. El equipo transversal le entrega al equipo un harness que agiliza la configuración del ambiente y del desarrollo (conocimiento en metodología de trabajo y buenas prácticas según el objetivo del servicio) y define los perfiles de conocimientos requeridos para prestar el servicio. Son las dos últimas slides del modelo operativo (ahora 13): portada de sección y "Cómo lo logramos".

## 15. Ejemplo: Viva schedule-payment [Didier]

Slide 14 del modelo operativo, con recorrido de 7 pasos. Solución de integración de pagos programados de reservas. El equipo transversal diseña la arquitectura y hace la propuesta técnica; el equipo pasa de todos los roles (devops AWS, QA, developer, líder técnico, scrum master) a un software engineer y un QA. Al aceptar el cliente, el equipo transversal prepara un harness base con el contexto completo de la necesidad y la solución, lineamientos de buenas prácticas, y herramientas y lenguajes a utilizar. El equipo de desarrollo implementa con menos preocupaciones, apoyado en el harness para iterar.

## 16. Dueño de la preventa técnica [Didier]

El equipo transversal es el dueño de la preventa técnica. Se refleja en el propósito 3 (slide 3, ahora "Dueño de la preventa técnica"), en la zona del equipo transversal de la primera interacción y de los casos 1 y 2, y en el ejemplo de Viva. La definición de mandato (slide 11) incluye ahora la preventa técnica.

## 17. Ejemplo Viva: paso del harness en Nx [Didier]

Se agregó un paso al ejemplo (ahora 8). El equipo de arquitectura plantea una arquitectura híbrida con Fargate y serverless, y se prepara un harness como solución Nx: un monorepo con todo lo necesario, skills para iniciar el servicio en local junto con LocalStack para desplegarlo también en local, y el conocimiento de las buenas prácticas de implementación para este tipo de solución y el propósito del servicio. El contexto del ejemplo se tomó de `viva/propuestas/scheduled-payment/v3` (es el pago programado de la TUA, Tarifa de Uso de Aeropuerto; dos servicios en AWS; stack NestJS/TypeScript, Lambda, Terraform y Datadog). De ahí no se tomaron cifras de precio ni plazo.

## 18. Ejemplo Viva: el conocimiento centralizado en las herramientas de Tech and Solve [Didier]

Dos pasos más al ejemplo (ahora 10): lo aprendido del cliente en la propuesta (contexto, configuraciones y procesos de negocio) alimenta el conocimiento centralizado en las herramientas de Tech and Solve del equipo transversal, y en la próxima propuesta para el mismo cliente ese conocimiento centralizado le da opciones de cómo ofrecer la arquitectura y le recuerda qué configuraciones y procesos de negocio ya se conocen. Por validar: dónde vive el conocimiento centralizado, quién lo alimenta y qué datos del cliente se pueden guardar según su contrato.

## 19. Modelos de harness [Didier]

Slide 15 del modelo operativo: qué trae todo harness (contexto, metodología, buenas prácticas, herramientas y lenguajes, skills, ambiente local) y seis modelos: infraestructura en AWS, infraestructura en Azure, aplicación web (Next.js), API (NestJS), integración cloud native e híbrido Fargate + serverless (solución Nx con LocalStack, el del ejemplo de Viva). La anatomía común es propuesta de Claude, por validar.

**Reorganización (Didier):** cada harness creado para un cliente pasa a un catálogo que considera el perfil del cliente: restricciones tecnológicas, cómo le gusta que se presenten sus propuestas, estrategias y tipos de solución que prefiere, dolores y presiones de tiempo. La slide 15 pasó a "Cada harness deja un catálogo por cliente": flujo de tres pasos (se crea, entra al catálogo, se reutiliza), los seis modelos y el perfil del cliente agrupado en técnico, comercial y negocio (agrupación propuesta por Claude).

**Corrección (Didier):** el eje de la slide 15 no es el catálogo de harness sino que cada propuesta comercial deja un conocimiento preparado del cliente que luego se reutiliza. La slide quedó como "Cada propuesta deja al cliente conocido": propuesta, conocimiento preparado, reutilización; qué queda preparado (técnico, comercial, negocio) y lo que se le entregó (arquitectura y alternativas, harness, configuraciones y procesos). El catálogo de modelos de harness queda como un detalle.

## 20. Conocimiento del cliente: lo que se guarda y cómo se usa [Claude, por validar]

La slide 15 es ahora un recorrido de 7 pasos con cuatro zonas (cliente, equipo transversal, conocimiento centralizado en las herramientas de Tech and Solve, operaciones). Incluye: procesos de negocio y sistemas, contrato y restricciones, perfil (soluciones y estrategias preferidas, cómo presentar propuestas, dolores y presiones de tiempo), historial de propuestas (aceptó, rechazó y por qué), lo entregado (arquitectura y harness), lecciones, quién lo alimenta y cuándo, y cómo se consulta.

Quedan fuera de la slide, para una versión posterior: personas y decisores, estándares y herramientas obligatorias del cliente como ítem propio, oportunidades detectadas y vigencia de cada dato (esta última aparece solo mencionada en el paso 5).

## 21. Sección: arquitectura agéntica como servicio [Didier]

Objetivo: un servicio a ofrecer. Cómo: personas certificadas en áreas de conocimiento de IA puestas a disposición de los clientes en las fases de definición de arquitectura, refinamiento de diseño, toma de decisiones estratégicas, etc. Beneficio: los clientes empiezan a reconocernos como expertos técnicos. Son las slides 16 (portada de sección) y 17 del modelo operativo. Por definir: alcance, modalidad, precio y qué certificaciones.

**Beneficio adicional (Didier):** al estar en las fases de decisión, conocemos al cliente desde un enfoque estratégico, entendemos hacia dónde se mueve e identificamos proactivamente servicios para ofrecerle. Se suma al beneficio de ser reconocidos como expertos técnicos (slide 17).

## 22. Recorrido del servicio de arquitectura agéntica [Claude, por validar]

Slide 18: recorrido de 7 pasos. El cliente llega a una fase de decisión; se ponen expertos a su disposición (modalidades: por horas, sesiones de revisión o acompañamiento continuo); se trabaja la arquitectura (entregables: recomendación de arquitectura, registro de decisiones, diseño refinado); el cliente decide con respaldo; conocemos su estrategia y alimenta el conocimiento centralizado; se detectan servicios proactivamente y pasan a comercial; nos reconocen como expertos técnicos. Pendiente: certificaciones, cuántas personas y disponibilidad, y cómo evitar conflicto entre asesor y ejecutor.

## 23. Conocimiento del cliente desde el servicio [Didier]

Slide 19, análoga a la 15: cada servicio presta conocimiento del cliente, y los de arquitectura agéntica dan mucho más contexto técnico y de negocio. Recorrido de 7 pasos: se presta el servicio, se aprende el contexto técnico, el de negocio, hacia dónde se mueve; queda preparado en el conocimiento centralizado en las herramientas de Tech and Solve; comercial recibe lo aprendido; la próxima propuesta arranca más lejos.

**Beneficio adicional (Didier):** las futuras propuestas ya salen alineadas a las restricciones tecnológicas del cliente. Reflejado en el paso 7 de las slides 15 y 19 y en los beneficios de la slide 17.

**Objetivo de la sección (Didier, ajustado):** "un servicio a ofrecer" es el medio, no el objetivo. La portada (slide 16) ahora lista tres objetivos: ser reconocidos como expertos técnicos en IA, pasar de proveedor a asesor estratégico y abrir nuevas oportunidades de negocio.

## 24. Reorganización de la sección de arquitectura agéntica y ejemplo SURA [Didier + Claude]

La sección (slides 16 a 21) quedó así: portada con dos objetivos (reconocidos como expertos técnicos, de proveedor a asesor estratégico); cómo lo hacemos, con qué recibe el cliente y qué gana Tech and Solve; recorrido del servicio hasta la decisión del cliente; ejemplo SURA; conocimiento que deja cada servicio; qué falta definir.

**Ejemplo SURA [Didier]:** se empezó con una consultoría en arquitectura agéntica para un nuevo sistema de procesamiento de solicitudes de autorización con agentes que toman decisiones para agilizar la atención. Después el cliente pidió apoyar la ejecución, con implementación y arquitectura transversal entre todas las soluciones implicadas. Contexto leído de `SURA/` (notas de arquitectura de gestores, torre de control y arquitectura transversal); no se usaron cifras del cliente. El paso 2 y 3 del ejemplo resumen lo que hay en esas notas y se marcan como hipótesis a revisar.

## 25. Auditoría del deck y correcciones [Claude]

Se auditaron las slides (desbordes por paso y coherencia de contenido) y se corrigió todo:
- Slide 13 alineada con el ejemplo de Viva (2 personas) y con costo mensual de referencia: $55,2 M del equipo de cinco roles frente a $37,3 M con arquitecto y QA con IA (32 % menos). Sale del ejercicio de costos del deck de IA (`presentacion-ia-tech-v6.html`); las tarifas siguen por validar y asumen tarifa = costo.
- Ejemplo SURA: la zona pasó a "Operaciones · ejecución". Etiquetas de evidencia: Viva y SURA van como Observado más Hipótesis; las tarifas, Por validar.
- Teclado: en las slides con recorrido, las flechas avanzan pasos y al terminar pasan a la siguiente slide.
- Portada y slide 3 actualizadas; slide 4 con el harness híbrido; el caso 1 apunta al ejemplo de Viva.
- Estructura: nueva slide "Qué falta definir · Reconformación"; el conocimiento del cliente pasó a su propia sección (portada + propuesta + servicio) con títulos unificados. El deck tiene 23 slides.

## 26. Cómo arrancamos: reducción de equipo [Didier]

Slide 15 del modelo operativo: ofrecer el servicio con menos personas y elegir cómo conformarlo, con talento senior disponible en Tech o contratando talento nuevo. Los pros y contras de cada opción son propuesta de Claude. Se agregó la definición "Talento" a las pendientes de reconformación. El deck tiene 24 slides.

## 27. Reestructura: de casos genéricos a cuatro secciones [Didier + Claude]

Los cinco casos genéricos y la slide "Qué hace el equipo" se absorbieron en secciones, con los ejemplos reales (Viva y SURA) como eje. El deck tiene 22 slides:

1-3. Portada, primera interacción, propósitos (cada uno apunta a su sección).
4-9. **Reconformación de equipos:** portada, cómo lo logramos, cómo arrancamos, ejemplo Viva (absorbe el caso 1: alcance claro y revisión de adopción), dojos y harness, qué falta definir.
10-14. **Arquitectura agéntica como servicio:** portada, cómo lo hacemos, recorrido, ejemplo SURA (absorbe el caso 2), qué falta definir.
15-17. **Gobierno y adopción de la IA:** portada, gobierno en clientes (antes caso 3), adopción en nuestros equipos (antes caso 4).
18-20. **Conocimiento del cliente:** portada, por propuesta, por servicio (absorbe el caso 5).
21-22. Qué gana cada parte y qué falta definir (fila "Casos" pasó a "Secciones").

## 28. Propósitos reordenados (slide 3) [Didier + Claude]

Quedaron cinco, en el orden de las secciones del deck: 1 operación ligera y con talento (fusiona operación ligera y productividad y talento), 2 referente en IA, 3 gobierno de IA y buenas prácticas, 4 oportunidades y conocimiento que se reutiliza, 5 dueño de la preventa técnica (atraviesa todo, por eso va al final). Se quitó el pie sobre adiciones propuestas.

**Ajuste de textos (slide 3):** "Referente" pasó a "Posicionamiento · Expertos reconocidos en IA", atado a personas certificadas y modelo de madurez. Los cinco textos ahora describen lo que el equipo hace, con la misma estructura: verbo de acción más resultado.

## 29. Costos del ejemplo (slide 8) [Didier]

Se reutilizó la slide de costos del deck de IA (`presentacion-ia-tech-v6.html`): un mes de trabajo, equipo de 5 ($55.170.072) frente a equipo compacto ($37.268.000), $17.902.072 menos al mes (32,4 
## 29. Costos del ejemplo (slide 8) [Didier]

Se reutilizó la slide de costos del deck de IA (`presentacion-ia-tech-v6.html`): un mes de trabajo, equipo de 5 ($55.170.072) frente a equipo compacto ($37.268.000), $17.902.072 menos al mes (32,4 %). Va después del ejemplo de Viva, dentro de reconformación. Se toma del mismo generador, así que se actualiza sola si cambian las tarifas, que siguen por validar. El deck tiene 23 slides.

**Ajuste (Didier):** en la slide 7 (ejemplo de Viva) se quitaron los indicadores de costo del paso 3 y la etiqueta "Por validar" del pie. Los costos quedan en las slides 5 y 8.

## 30. Lenguaje: conocimiento centralizado en vez de RAG [Didier]

En el deck ya no se usa el término RAG. Se habla de conocimiento del cliente centralizado en las herramientas de conocimiento de Tech and Solve, que el equipo transversal consulta en cada propuesta. En este documento, las menciones anteriores a RAG se leen con ese sentido. Cuál es la herramienta concreta queda por definir (pregunta "Catálogo" en las definiciones pendientes).

**Ajuste de diseño (Didier):** en los recorridos, el contenido se alinea desde arriba para no subir sobre el título, y la slide 7 (Viva) agrupa los chips para que el pie no choque con la ayuda de navegación. Se verificó cada paso de cada recorrido contra el título, el pie y la ayuda.

## 31. Economía de escala (slide 9) [Didier + Claude]

Slide interactiva con un deslizador de 1 a 20 equipos de servicio con el modelo compacto. Muestra personas (de 5 a 2 por equipo), ahorro mensual, ahorro anual y las barras de costo hoy frente a compacto. La base es el ahorro por equipo del ejemplo de Viva ($17.902.072 al mes, 32,4 %).

**Límite importante:** el cálculo es lineal (el mismo ahorro por equipo). La economía de escala real vendría de reutilizar los harness entre equipos, pero no hay cifras de cuánto cuesta crear y mantener cada harness, y por eso la slide lo declara como no incluido y por validar. Con ese dato se podría mostrar el ahorro neto y el punto de equilibrio.

## 32. Economía de escala con margen de ganancia [Didier]

La slide 9 pasó a "Si lo replicamos, la ganancia escala", con dos deslizadores: equipos (1 a 20) y margen de ganancia sobre el costo (10 a 50 %, por defecto 30 %). Muestra la ganancia mensual hoy, la ganancia mensual con el modelo compacto cobrando lo mismo, la ganancia adicional al año y las barras de precio, costo hoy y costo compacto. Mismas premisas del deck de IA: tarifa igual a costo, margen sobre el costo, mismo precio al cliente que hoy. La ganancia adicional no depende del margen (es igual al ahorro de costo), pero la ganancia total y su proporción sobre el costo sí.

## 33. Léxico financiero y margen sobre ingresos [Didier]

Las slides 8 y 9 hablan como un C level: ingresos, costo del servicio, utilidad bruta y margen bruto. El margen se calcula sobre los ingresos (ingresos = costo / (1 - margen)), no como recargo sobre el costo. Con 30 %, el equipo de hoy genera una utilidad bruta de $23,6 M al mes por equipo y el compacto, cobrando lo mismo, $41,5 M (margen bruto de 52,7 %). La reducción de costo ($17,9 M, 32,4 %) es igual a la utilidad adicional. Pendiente por validar: que las tarifas por rol sean el costo del servicio y que los ingresos de hoy se calculen con ese margen. Esto difiere del ejercicio del deck de IA (recargo sobre el costo), que no se tocó.

## 34. Presión de precio [Didier]

**Dato del cliente (observado, relato del equipo):** los clientes no están dispuestos a pagar el costo del equipo completo; casi obligan a vender al precio del equipo reducido. Es el panorama actual con Viva: aun llevando el precio al nivel del equipo reducido, piden más descuento.

La slide 9 pasó de "la utilidad escala" a "Precio presionado, margen protegido", con tres controles: equipos, margen bruto objetivo (sobre ingresos) y precio que acepta el cliente como porcentaje del precio de lista del equipo completo (50 a 100 %, por defecto 70 %). Resultado con los valores por defecto: al 70 % el equipo completo queda sin utilidad (margen 0 %) y el compacto sostiene 32,4 % de margen bruto ($89,5 M de utilidad con 5 equipos). El compacto resiste un descuento de hasta 32,4 % sobre el precio de lista y mantiene el margen objetivo de 30 %. Por debajo de ese precio, ninguno de los dos mantiene el margen. Los textos de las slides 5 (portada de la sección y "Cómo lo logramos") y 7 (Viva) mencionan la presión del cliente.

**Límite:** el precio de lista se deriva de la tarifa por rol más el margen objetivo; no es el precio real que se le ofreció a Viva. Con el precio real de Viva, la slide mostraría su caso exacto.

## 35. Slide 9 con el precio al cliente explícito [Didier]

La slide mostraba un porcentaje del precio de lista, sin decir cuánto paga el cliente. Ahora el precio al cliente por equipo, al mes, es el indicador principal, en pesos, con un deslizador de $30 M a $80 M y el costo del equipo compacto ($37,3 M) y del completo ($55,2 M) como referencias. Con el precio inicial supuesto de $45 M: el equipo completo pierde $10,2 M (margen -22,6 %) y el compacto gana $7,7 M (margen 17,2 %). Las tarjetas muestran además el precio mínimo para un margen bruto objetivo (30 %: $53,2 M el compacto y $78,8 M el completo) y la utilidad total con N equipos. **Falta el precio real ofrecido a Viva**; el de $45 M es un supuesto declarado en la slide.

**Orden de la slide 9 (Didier):** quedó como un estado de resultados. Arriba, tres controles: precio por equipo al mes (valor visible), margen bruto objetivo y número de equipos. En el centro, una tabla por equipo y por mes con equipo completo frente a compacto: precio al cliente, costo del servicio, utilidad bruta, margen bruto y precio mínimo para el margen objetivo. Abajo, la utilidad bruta mensual total de N equipos completos frente a N compactos. Los negativos salen en rojo.

**Ajuste (Didier):** en la slide 9 se recuperó el recuadro grande "Lo que el cliente está dispuesto a pagar", con el valor en pesos por equipo al mes y su deslizador al lado, con el costo compacto y el completo como referencias. Debajo van los controles de margen objetivo y de equipos, la tabla comparativa y las dos tarjetas de utilidad total.

## 36. Precio real del cliente: US$10.000 al mes por equipo [Didier]

El cliente está dispuesto a pagar "10 usd al mes". Se interpretó como **US$10.000 al mes por equipo** (por validar con Didier: literalmente son 10 dólares). A la TRM de $3.170 del deck son **$31.700.000**. La TRM de hoy (1 dic 2026) no se pudo confirmar: la búsqueda solo devolvió cifras de 2025, que no se usaron; por validar en la Superfinanciera o el Banco de la República.

Resultado a ese precio: el equipo completo pierde $23.470.072 por equipo al mes (margen -74,0 %) y el compacto pierde $5.568.000 (margen -17,6 %). Para un margen bruto de 30 % el compacto necesitaría $53,24 M, o US$16.795 a la misma TRM. La slide 9 pasó a "Con el precio real, el costo decide" porque ya no se puede decir que el compacto protege el margen a ese precio. Implicación: con un precio así, el costo de $37,3 M del compacto sigue siendo mayor que el precio; la conversación sube a bajar más el costo, subir el alcance o el precio.

**Ajuste (Didier):** el precio es un dato fijo, no dinámico: el cliente solo está dispuesto a pagar US$10.000 al mes por equipo ($31.700.000 a TRM $3.170). En la slide 9 se quitó el deslizador del precio; quedan los de margen bruto objetivo y número de equipos. Confirmado: US$10.000 (no 10 dólares).

## 37. Dos slides: el modelo y el caso real [Didier]

Se separó el análisis financiero en dos slides, que ahora son las 9 y 10 (el deck tiene 25):
- **9. Modelo · Economía de escala ("Si lo replicamos, la utilidad escala"):** el planteamiento original. Premisa: se cobra lo mismo que hoy (ingresos constantes). Deslizadores de equipos y margen bruto objetivo. Con 5 equipos y 30 %: utilidad bruta de hoy $118,2 M, compacto $207,7 M y utilidad adicional anual de $1.074 M.
- **10. Caso real · Viva ("Con el precio real, el costo decide"):** el cliente paga un precio fijo de US$10.000 al mes por equipo ($31,7 M a TRM $3.170). A ese precio ni el equipo completo ni el compacto cubren su costo.

Las dos cuentas usan el mismo costo, pero cambian la premisa de ingresos: en el modelo, los ingresos son los de hoy; en el caso real, lo que Viva acepta pagar. Conviene presentarlas en ese orden y decir que la distancia entre ambas es la presión de precio.

## 38. Slide 10: veredicto sobre el caso real [Didier]

La slide 10 se reorganizó como un veredicto: "A este precio, ningún equipo es viable". Arriba, un aviso rojo: Viva acepta US$10.000 al mes ($31,7 M) por equipo y eso no cubre el costo ni del equipo completo ni del compacto. En el centro, la evidencia por equipo y por mes: precio, costo ($55,2 M y $37,3 M), utilidad bruta (-$23,5 M y -$5,6 M), margen bruto (-74,0 % y -17,6 %), cuánto del costo cubre el precio (57,5 % y 85,1 %) y el precio necesario para un margen de 30 % ($78,8 M, US$24.863, y $53,2 M, US$16.795), con el veredicto "No viable" en las dos columnas. Abajo, la conclusión: con este cliente solo encaja un modelo de staffing, no nuestros servicios de equipo. Se quitaron los deslizadores porque el precio es un dato fijo.

**Por validar:** que staffing sea viable a ese precio. La slide no calcula el margen de staffing (faltan las tarifas por persona); es una conclusión de Didier, marcada como hipótesis.

**Orden (Didier):** la slide "Dojos y harness" pasó de la posición 11 al final del deck (25). Las definiciones pendientes de reconformación son ahora la slide 11, y las referencias numéricas a slides posteriores a la 10 en este documento se desplazan una posición.

**Orden (Didier):** la sección Gobierno y adopción de la IA pasó a ser la última del deck (slides 20 a 22), después de Conocimiento del cliente y antes de las slides de cierre (Qué gana cada parte y Qué falta definir) y del anexo de dojos y harness. En la slide de propósitos, el 3 es ahora Conocimiento y el 4 Gobierno, para seguir el orden de las secciones.

## Ajuste del objetivo de la sección Conocimiento del cliente

El objetivo anterior ("que cada propuesta y cada servicio dejen conocimiento que se reutiliza") describía el mecanismo y repetía el propósito 3. Ahora la sección declara el resultado: **vender con precisión a clientes que ya conocemos**, con tres beneficios: propuestas ajustadas a las restricciones y al modelo operativo de cada cliente, servicios identificados antes de que el cliente los pida, y menos esfuerzo de preventa en cada propuesta nueva.

## Gobierno y adopción de IA se separa en dos secciones

La sección única se divide en dos temas distintos (el deck pasa a 27 slides, las dos al final de las secciones, antes de "Qué gana cada parte"):

1. **Uso de la IA en talento tech** (slides 20 y 21, interno). El equipo habilita conocimiento y herramientas: promueve la expertiz técnica en IA como asistente de codificación, capacita al talento en Claude, MCP, skills y harness, y le prepara los harness que optimizan su día a día.
2. **Gestión y gobierno de IA como servicio** (slides 22 a 24, hacia el cliente). Apoya al cliente a establecer su modelo de gobierno, operarlo y llevar la IA a su organización desde todos los puntos de vista (estrategia y negocio, personas y cultura, tecnología, datos y riesgos). Incluye su slide "Qué falta definir · Gobierno" (alcance, relación con arquitectura agéntica, marcos de referencia citados desde fuente oficial, modalidades y precio, capacidad, medición).

Propósitos pasan de 5 a 6: 4 Talento, 5 Gobierno (servicio), 6 Preventa. "Gobierno como servicio" sale de la tabla general de definiciones (ya es servicio) y entra "Talento con IA". La tabla de secciones dice "cinco".

## Se quita el anexo "Dojos y harness"

Se elimina la última slide (Reconformación · Dojos y harness, selector de modelos de harness). El deck queda en 26 slides y termina en "Qué falta definir".

## Se quitan todas las slides "Qué falta definir"

Se eliminan las cuatro tablas de definiciones pendientes (Reconformación, Servicio de arquitectura, Gobierno y la general). El deck queda en 22 slides y termina en "Qué gana cada parte". Las preguntas abiertas siguen vigentes como lista de trabajo interna; sus temas principales: tarifas reales y TRM, costo de harness, perfiles y tamaño por servicio, certificaciones y capacidad, modalidades y precio de los servicios, mandato e integrantes del equipo, medición y datos del cliente según contrato.

## Versión 7

Versión 7 parte de la 6 en su estado final (22 slides, sin las slides "Qué falta definir"). La v6 queda intacta como punto de retorno. Generadores: `generador/gen_v7.py` y `generador/gen_modelo_operativo_v7.py`.

## Se parte del problema (versión 7)

La v7 añade dos slides al inicio, sin tocar lo que hace el equipo:

- **Punto de partida · "Hoy todos estamos en la operación"** (recorrido de 6 pasos). Todo el talento especializado está implementando soluciones para clientes. Se quiere estar a la vanguardia con la IA (por ejemplo, un modelo de gobierno interno), pero las sesiones se interrumpen, asisten personas distintas cada vez, se gasta el tiempo en dar contexto a quien llega y a quien salió, y cada persona trae su propio mapa mental. Resultado: poca continuidad, pérdida de objetividad y de contexto, y las iniciativas no llegan a la operación porque no hay talento disponible.
- **La respuesta · "Un equipo con tiempo dedicado"**. Tres rasgos: transversal entre comercial y operaciones; con tiempo dedicado y fuera de la operación; y con el norte claro, sin liderar proyectos puntuales de clientes (así se conservan la estructura del equipo y la objetividad). Lo que cambia frente a hoy: las mismas personas con el mismo contexto, con continuidad.

Queda abierta la tensión señalada en "Cómo arrancamos": la opción de usar talento senior disponible choca con que ese talento está en la operación.

## Servicios del equipo, por cliente (slide 6)

Nueva slide después de "Propósitos" que ordena lo que el equipo ofrece según a quién se lo da. Tres clientes: el área comercial (preventa técnica, servicios proactivos, conocimiento del cliente reutilizado, costo competitivo con equipos compactos), el área de operaciones (reconformación de equipos, paquete por proyecto con diseño de solución, harness e inducción, claridad de alcance, talento con IA, revisión de adopción) y los clientes de Tech and Solve (arquitectura agéntica, gestión y gobierno de IA, propuestas ajustadas junto con comercial). Todo sale de lo ya descrito en el deck; el deck queda en 25 slides.

## Beneficio base: una sola forma de trabajar, dentro del harness (slides 4 y 5)

Se identifica como la base de lo que cambia al tener el equipo transversal. Al definir los lineamientos en un solo lugar y dejarlos dentro del harness, todos los implementadores prestan un servicio muy similar: la herramienta sustituye gran parte de la carga cognitiva que cada persona tendría que mantener. No garantiza el conocimiento de las personas, pero sí que lo esencial se haga igual. Beneficios para la empresa: calidad homogénea, equipos compactos viables, rotación e inducción ágiles, estimaciones más confiables, menos retrabajo y mejora continua que llega a todos los proyectos. Tiene dos slides propias (recorrido y beneficios) justo después de "La respuesta", y se refleja en el propósito 1, en los servicios a operaciones y en "Qué gana cada parte".

## Se afirma, sin hipótesis

Se eliminan de todo el deck las etiquetas "Hipótesis" y "Por validar", y los pies que matizaban ("propuesto por el equipo", "por definir", "en construcción"). Se conservan las etiquetas "Observado" y los supuestos factuales de las slides de costos (tarifas igual a costo, sin costo de harness, TRM por confirmar). El deck queda en 27 slides.

## Perfiles y competencias: el equipo los define (slide 11)

Otro beneficio del equipo: define los perfiles adecuados para conformar los equipos de cada tipo de servicio y orienta cómo se reúnen esas competencias, no solo cómo se reestructuran los equipos. La slide no lista cuáles son los perfiles; muestra la actividad del equipo en un recorrido de 6 pasos: cada servicio con IA (desarrollo con IA, sistemas agénticos, arquitectura con IA) exige algo distinto; el equipo transversal define el perfil y las competencias; orienta la conformación del equipo (roles, tamaño y mezcla); orienta cómo se reúnen las competencias (formación del talento actual, certificaciones o talento nuevo); operaciones conforma el equipo; y se ajusta con lo aprendido. Se refleja también en "Cómo lo logramos", en los servicios a operaciones y en "Qué gana cada parte". Deck de 28 slides.

## Reordenamiento del hilo conductor

Se reordena el deck (28 slides) para que el inicio cuente una historia en secuencia: problema (2), quién es el equipo (3), dónde se ubica entre comercial y operaciones (4), para qué existe (5), qué ofrece y a quién (6), y lo que más cambia, una sola forma de trabajar con harness y sus beneficios (7 y 8). Después entran las secciones, ahora ordenadas de lo interno a lo externo y cerrando con el ciclo de aprendizaje: Reconformación, Talento, Arquitectura agéntica, Gobierno y Conocimiento del cliente. Los propósitos se renumeran en ese mismo orden (1 Operación, 2 Talento, 3 Posicionamiento, 4 Gobierno, 5 Conocimiento, 6 Preventa). La portada cambia su subtítulo a "Tiempo dedicado para llevar la IA a la operación y a los clientes", y la slide 8 pasa a llamarse "Qué gana la empresa con el harness" para no confundirse con "Qué gana cada parte" del final. Queda pendiente, si se quiere, una slide de cierre con el próximo paso.

## Slide 5 enriquecida: propósito y beneficio juntos

La slide de propósitos pasa a llamarse "Para qué existe y qué gana Tecansol". Cada propósito suma una línea "Qué gana Tecansol", para que el propósito y su beneficio vivan juntos en una sola slide: 1 Operación (costo competitivo y calidad homogénea), 2 Talento (talento con expertiz en IA y herramientas listas), 3 Posicionamiento (reconocimiento como experto técnico; de proveedor a asesor estratégico), 4 Gobierno (un servicio más y una relación más estratégica), 5 Conocimiento (propuestas más rápidas y a la medida, y servicios antes de que los pidan) y 6 Preventa (propuestas más sólidas; comercial promete lo que operaciones entrega). Los textos de cada tarjeta se acortaron para que quepa. Queda pendiente, si se quiere, un cierre en formato antes y después que vuelva al problema de la slide 2.

## Nombre de la empresa y revisión gramatical

La empresa es **Tech and Solve** (nunca "Tecansol", que viene del dictado). Se corrige en toda la presentación, incluida la slide 5. Revisión gramatical de las 28 slides: "expertiz" pasa a "expertise" (la expertise técnica); "poner al día a quien llega" (sin "lo" ambiguo); "las iniciativas no llegan a la operación" (concordancia); "una vez que la acepta"; "involucradas" en lugar de "implicadas"; "se pierde dinero" en lugar de "se pierde plata"; "Talento senior de la compañía" en lugar de "de Tech", que era ambiguo; los textos de beneficio tras los dos puntos van en minúscula; y se quita el pie "Las ganancias se describen en términos cualitativos". El título de la slide 28 pasa a "Cada interacción beneficia a ambas partes".

## Coherencia en Talento: usa la IA, no "domina"

El propósito de Talento y su sección hablan de talento que **usa** la IA con expertise como asistente de codificación, no de talento que "domina" la IA. Se ajustan el título del propósito 2 (slide 5: "Talento que usa la IA"), el título de la slide 18 ("El talento tech usa la IA con expertise") y el paso 2 del recorrido.

## Ajuste general de la presentación (auditoría)

Correcciones aplicadas a las 28 slides: la fecha de las portadas pasa a "Diciembre de 2026"; los rótulos de sección quedan alineados con su nombre (Reconformación y Arquitectura, en lugar de "Primer alcance" y "Servicio"); la slide 20 pasa a "Cómo lo logramos · Servicio", igual que la 10; el pie de la slide 5 usa el nombre exacto de la sección de talento; la voz del deck pasa a tercera persona ("el equipo", "se aprende") en lugar de primera persona plural, salvo en la slide 2, donde el equipo narra su propio problema; los títulos de las slides 26 y 27 pasan a "da a conocer mejor al cliente"; "Se actualiza al cierre de cada etapa"; "un nuevo servicio" en el propósito de gobierno; y el objetivo de la sección de arquitectura queda como "Objetivo: posicionar a Tech and Solve en IA".

También se define "harness" en la slide 5 (herramienta con los lineamientos, las buenas prácticas, el ambiente y el contexto del servicio); la opción A de "Cómo arrancamos" ahora habla de liberar a personas de otros proyectos, en lugar de "talento disponible", para no contradecir la slide 2; y la slide 16 afirma una TRM de referencia de $3.170.

Propósito 3 reformulado: "Expertos que crean con IA", con personas certificadas que saben de IA y crean soluciones basadas en ella (antes hablaba de reconocimiento). Se acortaron los títulos de la slide 5 para que quepan en una línea. Siguen pendientes de decisión: el cierre en formato antes y después, el solapamiento de la slide 28 con la 5 y la 8, y de dónde sale el propio equipo transversal.

## Posicionamiento: referentes técnicos en IA (slide 5)

El propósito 3 se redacta así: personas con conocimiento profundo de IA, los referentes técnicos, posicionan a Tech and Solve en el mercado en el que compite. Se evita repetir "referente" en título, descripción y beneficio. Título de la tarjeta: "Referentes técnicos en IA". Beneficio: mayor reconocimiento en su mercado y paso de proveedor a asesor estratégico. Se alinea también la sección de arquitectura: el objetivo dice "Ser referentes técnicos en IA en el mercado", la slide 20 habla de "Posicionamiento como referente técnico en IA" y la 21 de "referente técnico".

- Riesgo (v7, slides 14 y 15): el equipo compacto lleva un riesgo como sobrecosto sobre su costo. En la 14 es fijo en 20 % (costo compacto $44.721.600, reducción 18,9 %). En la 15 es un slider de 0 a 50 % que arranca en 20 %. La slide 16 (Viva) sigue sin riesgo.
- Riesgo también en la slide 16 (Viva) y en la nota de costo de la slide de ejemplo Viva schedule-payment: el costo compacto incluye 20 % de riesgo ($44.721.600).
- Slide 14: el riesgo pasó de fijo a slider dinámico (0 a 50 %, inicia en 20 %) que recalcula la fila de riesgo, el costo mensual y la reducción.
