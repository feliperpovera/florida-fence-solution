# Spanish copy for every English page. Same facts and promises as the English data in cities.py, services.py and pages.py.
# Links use the ENGLISH paths (href="/fence-repair"); es.py maps them to the Spanish pages.
# Loaded by es.py (exec), so table(), more(), REVIEWS are available.

FECHA = '14 de diciembre de 2026'

CITIES_ES = {
 'hollywood': dict(
  angle='Hollywood es nuestra casa. Nuestro taller está en N 70th Way, así que la mayoría de cotizaciones en Hollywood se hacen la misma semana en que nos llama.',
  local='Cerca de la playa, el salitre acaba rápido con el acero sin tratar y los herrajes baratos. Al este de la US-1 casi siempre recomendamos aluminio o PVC con tornillería de acero inoxidable; al oeste de la I-95, las cercas de madera y de privacidad shadowbox son igual de populares.',
  hoods='Hollywood Lakes, Emerald Hills, Driftwood, Hollywood Hills y los barrios al oeste de la I-95',
  faq=[('¿Necesito permiso para una cerca en Hollywood, FL?', 'Sí. La mayoría de cercas nuevas en Hollywood necesitan permiso del departamento de construcción de la ciudad. Preparamos los planos, sacamos el permiso y programamos la inspección final por usted.'),
       ('¿Qué tan rápido pueden empezar en Hollywood?', 'Hollywood es nuestra sede, así que las cotizaciones suelen ser en pocos días. La instalación empieza cuando el permiso está aprobado.'),
       ('¿Dónde queda su taller en Hollywood?', '1331 N 70th Way, Hollywood, FL 33024. Abrimos de lunes a sábado, de 8 AM a 6 PM. Llame al (954) 371-4879 para pedir una cotización gratis en su propiedad.')],
  desc='Compañía de cercas en Hollywood, FL, con taller en N 70th Way: madera, PVC, aluminio, ciclón y Durafence. Permisos incluidos. Florida Fence Solution.',
  more=lambda: more('Guía de cercas en Hollywood', 'Su contratista de cercas local en Hollywood, FL', [
   '¿Busca un contratista de cercas en Hollywood? Florida Fence Solution es una compañía de cercas familiar, con licencia y seguro, con taller en 1331 N 70th Way, Hollywood, FL 33024. Medimos, cotizamos, sacamos el permiso e instalamos con nuestro propio equipo, y abrimos de lunes a sábado, de 8 AM a 6 PM.',
   '<h3>Qué cerca le conviene según su zona de Hollywood</h3>',
   table(['Zona', 'Lo que solemos recomendar', 'Por qué'], [
    ['Al este de la US-1, cerca de la playa', 'Aluminio, Durafence o vinil PVC con herrajes de acero inoxidable', 'El salitre oxida rápido el acero común y la tornillería barata.'],
    ['Hollywood Lakes, Emerald Hills', 'Cercas de privacidad de PVC, cercas de aluminio para piscina, estilos horizontales', 'Privacidad para el patio y barreras de piscina con puertas de cierre automático.'],
    ['Al oeste de la I-95, Hollywood Hills', 'Madera shadowbox o board-on-board, PVC, reemplazo de ciclón', 'Patios más grandes, donde el costo por pie pesa más.'],
    ['Lotes comerciales', 'Ciclón negra, aluminio, puertas con candado', 'Seguridad a menor costo por pie.']]),
   '<h3>Permisos con la ciudad de Hollywood</h3>',
   'La mayoría de cercas nuevas o de reemplazo en Hollywood necesitan permiso de construcción de la ciudad. Broward está en la Zona de Huracanes de Alta Velocidad de Florida, así que importan la profundidad de los postes, las bases de concreto y el sistema de paneles. Preparamos los planos, sacamos el permiso, nos encargamos de los papeles del HOA si tiene uno y programamos la inspección final. Más sobre <a href="/fence-permit-broward-county">permisos de cercas en el condado de Broward</a>.',
   '<h3>Reparaciones, no solo cercas nuevas</h3>',
   'Postes inclinados, una puerta que no cierra o unos paneles que se llevó una tormenta no siempre significan una cerca nueva. Vea nuestro servicio de <a href="/fence-repair">reparación de cercas</a>. ¿No sabe qué material escoger? Lea <a href="/wood-vs-vinyl-vs-aluminum-fence-florida">madera vs. vinil vs. aluminio en Florida</a>.',
   '<h3>Qué influye en el precio en Hollywood</h3>',
   'Los pies lineales, la altura, el material y el estilo, la cantidad de puertas y si hay que quitar una cerca vieja. Toda cotización es gratis y por escrito después de medir en su propiedad, con permiso, materiales, mano de obra y limpieza incluidos.'])),
 'fort-lauderdale': dict(
  angle='Desde casas frente a los canales hasta lotes comerciales sobre Broward Blvd, construimos cercas que pasan la inspección y aguantan el clima de la costa.',
  local='Muchas casas de Fort Lauderdale están sobre canales y cerca del mar, por eso preferimos aluminio, Durafence y PVC, que no se oxidan, y ponemos los postes más hondos en suelo arenoso. ¿Su cerca está dañada? Vea <a href="/fence-repair-fort-lauderdale-fl">reparación de cercas en Fort Lauderdale</a>.',
  hoods='Victoria Park, Coral Ridge, Rio Vista, Tarpon River, Imperial Point y Riverland',
  faq=[('¿Qué cerca aguanta mejor cerca del agua en Fort Lauderdale?', 'El aluminio y el Durafence no se oxidan y aguantan el salitre. El vinil PVC también es buena opción de privacidad con poco mantenimiento.'),
       ('¿Instalan cercas de piscina en Fort Lauderdale?', 'Sí. Instalamos cercas de seguridad para piscina y puertas de cierre automático, según los requisitos de barreras de piscina de Florida.'),
       ('¿Quién da los permisos de cercas en Fort Lauderdale?', 'Dentro de los límites de la ciudad, el permiso de construcción lo da la ciudad de Fort Lauderdale, no el condado de Broward. Preparamos los planos, sacamos el permiso y programamos la inspección final.'),
       ('¿Cuánto tarda instalar una cerca en Fort Lauderdale?', 'La mayoría de cercas residenciales toma de 1 a 3 días con el permiso aprobado. El permiso y la aprobación del HOA suelen tardar más que la instalación.')],
  desc='Compañía de cercas en Fort Lauderdale, FL: aluminio, Durafence, PVC, madera y ciclón para casas junto a canales. Con permiso. Florida Fence Solution.',
  more=lambda: more('Guía de cercas en Fort Lauderdale', 'Cómo escoger una compañía de cercas en Fort Lauderdale', [
   'Florida Fence Solution es un contratista de cercas familiar, con licencia y seguro, con sede justo al sur de Fort Lauderdale, en Hollywood. Instalamos cercas de aluminio, Durafence, vinil PVC, madera y ciclón en todo Fort Lauderdale con nuestro propio equipo, sacamos el permiso con la ciudad y programamos la inspección final. Contrate a quien contrate, pregunte tres cosas: quién saca el permiso, quién construye la cerca y qué incluye la cotización por escrito.',
   '<h3>Qué cerca aguanta mejor en Fort Lauderdale</h3>',
   table(['Material', 'Ideal para', 'Tenga en cuenta'], [
    ['Aluminio (barrotes)', 'Casas frente a canales y al agua, barreras de piscina, conservar la vista', 'No se oxida con el salitre. Diseño abierto, así que no da privacidad.'],
    ['Durafence (privacidad en aluminio)', 'Privacidad cerca del agua, estilos horizontales modernos', 'Resistencia del metal con aspecto sólido de privacidad. Cuesta más que el PVC.'],
    ['Vinil PVC', 'Privacidad en el patio en Victoria Park, Coral Ridge e Imperial Point', 'No se pinta. Instalamos paneles con protección UV hechos para el sol de Florida.'],
    ['Madera (pino tratado a presión)', 'Privacidad total al menor costo inicial', 'Hay que sellarla cada par de años; aquí dura unos 10 a 15 años.'],
    ['Ciclón negra', 'Lotes comerciales, laterales de la casa, seguridad económica', 'Agregue listones de privacidad si quiere tapar la vista.']]),
   '<h3>Permisos e inspecciones</h3>',
   'Las cercas dentro de los límites de Fort Lauderdale llevan permiso de la ciudad de Fort Lauderdale. El condado de Broward está en la Zona de Huracanes de Alta Velocidad de Florida, así que la ciudad revisa la profundidad de los postes, las bases y el sistema de paneles. Preparamos los planos, sacamos el permiso, le damos seguimiento con la ciudad y reservamos la inspección final, y el permiso va incluido en la cotización por escrito. Más sobre <a href="/fence-permit-broward-county">permisos de cercas en el condado de Broward</a>.',
   '<h3>Lotes frente a canales y al agua</h3>',
   'Rio Vista, Coral Ridge, Riverland y las islas de Las Olas tienen suelo arenoso y el agua subterránea muy alta. Allí ponemos los postes más hondos en concreto y usamos herrajes inoxidables o galvanizados para que nada suelte óxido. Para piscinas, construimos barreras con puertas que se cierran y se aseguran solas; vea los <a href="/pool-fence-requirements-florida">requisitos de cercas de piscina en Florida</a>.',
   '<h3>¿Ya tiene una cerca que necesita arreglo?</h3>',
   'Postes inclinados, paneles rotos, puertas caídas y daños por tormenta muchas veces salen más baratos de reparar que de reemplazar. Vea <a href="/fence-repair-fort-lauderdale-fl">reparación de cercas en Fort Lauderdale</a>.',
   '<h3>Qué influye en el precio</h3>',
   'Los pies lineales y la altura, el material y el estilo, la cantidad y el tamaño de las puertas, el retiro de una cerca vieja y el acceso al lote. Toda cotización es gratis y por escrito después de medir en su propiedad. Para comparar materiales primero, lea <a href="/wood-vs-vinyl-vs-aluminum-fence-florida">madera vs. vinil vs. aluminio en Florida</a> o <a href="/best-hurricane-fence-south-florida">la mejor cerca para huracanes en el sur de Florida</a>.'])),
 'pembroke-pines': dict(
  angle='Pembroke Pines tiene muchas comunidades con HOA. Trabajamos con las reglas de su HOA desde el principio para que su cerca se apruebe a la primera.',
  local='La mayoría de los HOA de Pembroke Pines fijan la altura, el color y el estilo de la cerca. Las cercas de privacidad de PVC blanco y el aluminio son las opciones aprobadas más comunes aquí.',
  hoods='Chapel Trail, Silver Lakes, Pembroke Falls, Pembroke Lakes y Towngate',
  faq=[('¿Me ayudan con la aprobación del HOA en Pembroke Pines?', 'Sí. Le damos las especificaciones, los planos y las muestras de material que pide su HOA, y construimos exactamente el diseño aprobado.'),
       ('¿Cuál es la cerca más popular en Pembroke Pines?', 'La cerca de privacidad de PVC blanco, seguida del aluminio alrededor de piscinas.')],
  desc='Contratista de cercas con licencia y seguro en Pembroke Pines, FL: madera, PVC, aluminio, ciclón y Durafence. Permisos y HOA. Florida Fence Solution.'),
 'miramar': dict(
  angle='Miramar está a minutos de nuestro taller en Hollywood. Instalamos cercas de privacidad, de piscina y de seguridad para casas y negocios en toda la ciudad.',
  local='Las comunidades más nuevas de Miramar suelen tener reglas del HOA sobre el estilo y el color de la cerca; los barrios más antiguos al este de University Dr muchas veces necesitan reemplazar cercas de ciclón o de madera.',
  hoods='Silver Shores, Monarch Lakes, Sunset Lakes, Riviera Isles y el Miramar histórico',
  faq=[('¿Reemplazan cercas de ciclón viejas en Miramar?', 'Sí. Quitamos la cerca vieja e instalamos una nueva de ciclón, madera, PVC o aluminio, según lo que necesite.'),
       ('¿Se encargan del permiso en Miramar?', 'Sí. Sacamos el permiso y programamos la inspección.')],
  desc='Contratista de cercas con licencia y seguro en Miramar, FL: madera, PVC, aluminio, ciclón y Durafence. Permisos y HOA resueltos. Florida Fence Solution.'),
 'davie': dict(
  angle='Davie tiene lotes más grandes y propiedades con caballos. Construimos tramos largos de cerca estilo rancho, cercas de privacidad de madera y puertas para entradas y potreros.',
  local='En los lotes grandes de Davie muchas veces combinamos cerca estilo rancho o de aluminio al frente con privacidad de madera o PVC atrás.',
  hoods='Long Lake Ranches, Shenandoah, Pine Island Ridge, Ivanhoe y las propiedades tipo rancho al oeste de Flamingo Rd',
  faq=[('¿Instalan cercas estilo rancho en Davie?', 'Sí. Construimos cercas estilo rancho y de poste y riel, además de puertas para entradas y potreros.'),
       ('¿Pueden cercar una propiedad grande?', 'Sí. Cotizamos los tramos largos por pie lineal y planeamos con usted dónde van las puertas.')],
  desc='Contratista de cercas con licencia y seguro en Davie, FL: madera, estilo rancho, PVC, aluminio y puertas para lotes grandes. Florida Fence Solution.'),
 'weston': dict(
  angle='Las comunidades de Weston tienen normas estrictas del HOA. Instalamos cercas limpias y de alta gama, como aluminio horizontal, Durafence y PVC, que van con el estilo del barrio.',
  local='En Weston la gente suele querer estilos modernos y de poco mantenimiento. El Durafence horizontal y las cercas de aluminio para piscina son los trabajos que más nos piden aquí.',
  hoods='Weston Hills, Savanna, Bonaventure, The Ridges, Windmill Ranch e Isles of Weston',
  faq=[('¿Los HOA de Weston permiten cercas horizontales?', 'Depende de la comunidad. Revisamos las reglas de su HOA y presentamos el diseño para aprobación antes de instalar.'),
       ('¿Qué necesita una cerca de piscina en Weston?', 'Una barrera de piscina con puertas que se cierran y se aseguran solas. Construimos según los requisitos de seguridad de piscinas de Florida.')],
  desc='Contratista de cercas con licencia y seguro en Weston, FL: aluminio, Durafence, PVC y cercas de piscina según las reglas del HOA. Florida Fence Solution.'),
 'coral-springs': dict(
  angle='Instalamos cercas de privacidad, de piscina y de seguridad en todo Coral Springs, según el código y las reglas de su comunidad.',
  local='Coral Springs tiene muchas familias con mascotas y piscina, así que nos piden mucho cercas de privacidad con la parte de abajo a prueba de excavación y puertas seguras para piscina.',
  hoods='Eagle Trace, Ramblewood, Turtle Run, Cypress Run, The Isles y Maplewood',
  faq=[('¿Pueden hacer una cerca para mascotas en Coral Springs?', 'Sí. Ponemos los paneles cerca del suelo y podemos agregar puertas con cerrojo seguro para perros.'),
       ('¿Instalan cercas de aluminio para piscina en Coral Springs?', 'Sí, en negro o blanco, con puertas de cierre automático.')],
  desc='Cercas en Coral Springs, FL, con licencia y seguro: cercas de privacidad, de piscina y para mascotas en madera, PVC y aluminio. Florida Fence Solution.'),
 'plantation': dict(
  angle='Desde los lotes grandes de Plantation Acres hasta las comunidades cerradas cerca de Central Park, construimos cercas que van con la propiedad y con el barrio.',
  local='Las propiedades de Plantation Acres muchas veces necesitan tramos largos de cerca y puertas anchas para la entrada; dentro de las comunidades cerradas, lo normal es PVC y aluminio.',
  hoods='Plantation Acres, Jacaranda, Central Park, Plantation Isles y Park East',
  faq=[('¿Instalan puertas de entrada para carro en Plantation?', 'Sí. Construimos puertas de entrada sencillas y dobles en madera, aluminio y PVC.'),
       ('¿Trabajan en Plantation Acres?', 'Sí. Cercamos lotes grandes en Plantation Acres con frecuencia.')],
  desc='Contratista de cercas con licencia y seguro en Plantation, FL: puertas de entrada, madera, PVC, aluminio y ciclón en lotes grandes. Florida Fence Solution.'),
}

# Services: keys override the English dicts in S + L
SVC_ES = {
 'vinyl-pvc-fence-installation': dict(name='Cercas de PVC (vinil)', nav='Cercas de PVC (ES)', label='Vinil y PVC', area='el condado de Broward',
  title='Cercas de PVC en Broward, FL | Florida Fence Solution',
  desc='Instalación de cercas de PVC (vinil) en el condado de Broward: privacidad, horizontales, tipo persiana, shadowbox y puertas. Florida Fence Solution.',
  kicker='Cercas de vinil &#183; Condado de Broward, FL',
  h1='Instalación de cercas de PVC y vinil <em>en el condado de Broward.</em>',
  sub='Cercas de privacidad de vinil blancas o beige con puertas a juego, medidas, con permiso e instaladas por nuestro propio equipo.',
  h2='Cercas de vinil para casas en Broward',
  faqh='Preguntas sobre cercas de PVC', quoteh='Pida su cotización de cerca de PVC',
  body=['Cerca de vinil y cerca de PVC son dos nombres para el mismo material. Una cerca de vinil le da privacidad total sin pintar ni sellar: no se pudre, y se mantiene limpia con manguera y jabón suave. Por eso es de las más escogidas en las comunidades con HOA de Pembroke Pines, Miramar, Weston y Coral Springs.',
   '<h3>Estilos de cerca de vinil que instalamos</h3>',
   table(['Estilo', 'Privacidad', 'Ideal para'], [
    ['Privacidad estándar', 'Total', 'Patios, piscinas y linderos compartidos'],
    ['PVC horizontal', 'Total', 'Casas modernas'],
    ['PVC tipo persiana (louvered)', 'Alta, deja pasar el aire', 'Lotes con mucho viento y áreas de equipos'],
    ['PVC shadowbox', 'Alta, se ve igual por ambos lados', 'Vecinos que comparten la cerca']]),
   'Los cuatro vienen en blanco o beige. Vea trabajos reales en las fotos de abajo.',
   '<h3>Puertas para cercas de vinil</h3>',
   'Instalamos puertas peatonales sencillas y puertas dobles para carro, a juego con la cerca. La puerta es la parte que más peso carga en una cerca de vinil, así que cuéntenos cómo la va a usar (personas, cortadora de césped, un bote o un carro) y la dimensionamos en su propiedad. Si la puerta es parte de la barrera de una piscina, debe cerrarse y asegurarse sola. Vea los <a href="/pool-fence-requirements-florida">requisitos de cercas de piscina en Florida</a>.',
   '<h3>¿Cuánto cuesta una cerca de vinil?</h3>',
   'El precio depende del largo total, la altura, el estilo, la cantidad de puertas y si primero hay que quitar una cerca vieja. El vinil suele costar más que la madera al inicio y necesita mucho menos mantenimiento después. Medimos y le damos el precio por escrito, gratis. Compárelo con <a href="/wood-vs-vinyl-vs-aluminum-fence-florida">la madera y el aluminio</a>.',
   '<h3>Permisos y aprobación del HOA</h3>',
   'La mayoría de ciudades de Broward exigen permiso para una cerca nueva, y muchos HOA limitan la altura, el color y el estilo. Sacamos el permiso y le damos los planos y las especificaciones para su HOA. Lea <a href="/fence-permit-broward-county">¿necesita permiso para una cerca en el condado de Broward?</a>'],
  styles=['Cerca de privacidad de vinil', 'PVC horizontal', 'PVC tipo persiana', 'PVC shadowbox', 'Blanco o beige', 'Puertas de vinil'],
  caps=['Cerca de privacidad de vinil', 'Cerca de vinil horizontal con puertas', 'Cerca de vinil beige tipo persiana', 'Cerca de vinil shadowbox', 'Puerta doble de vinil beige', 'Puerta de cerca de vinil'],
  cost=['Largo en pies lineales y altura', 'Estilo: estándar, horizontal, tipo persiana o shadowbox', 'Cantidad y tamaño de las puertas', 'Retiro de una cerca vieja, si la hay'],
  faq=[('¿Una cerca de vinil es lo mismo que una cerca de PVC?', 'Sí. El PVC es el plástico del que está hecha la cerca de vinil, y la gente usa los dos nombres para la misma cerca.'),
       ('¿Instalan puertas para cercas de vinil?', 'Sí. Puertas peatonales sencillas y puertas dobles para carro, a juego con la cerca, en blanco o beige.'),
       ('¿La cerca de vinil se pone amarilla con el sol?', 'Los paneles de vinil hechos para exterior traen protección UV que retrasa el amarillamiento. Pregúntenos por el panel y su garantía cuando le cotizamos.'),
       ('¿Mi HOA aprobará una cerca de vinil?', 'El vinil blanco y beige es común en los HOA de Broward, pero cada uno pone sus reglas. Le damos las especificaciones y los planos para la solicitud.'),
       ('¿Cuánto tarda la instalación?', 'La mayoría de casas toma de 1 a 3 días con el permiso aprobado.')]),
 'aluminum-pool-fence-installation': dict(name='Cercas de aluminio y metal', nav='Cercas de aluminio (ES)', label='Metal y aluminio', area='el condado de Broward',
  title='Cercas de Aluminio para Piscina | Florida Fence Solution',
  desc='Cercas de aluminio para piscina y de metal en Broward: aluminio, láminas de metal Durafence, ciclón galvanizada y puertas. Florida Fence Solution.',
  kicker='Cercas de metal &#183; Condado de Broward, FL',
  h1='Cercas de metal y de aluminio <em>en el condado de Broward.</em>',
  sub='Cercas de aluminio y de piscina, paneles de lámina de metal para privacidad y ciclón galvanizada, medidas, con permiso e instaladas por nuestro propio equipo.',
  h2='Cercas de metal en Broward: ¿cuál necesita?',
  faqh='Preguntas sobre cercas de metal y aluminio', quoteh='Pida su cotización de cerca de metal',
  body=['“Cerca de metal” puede significar cosas muy distintas: una cerca de aluminio que deja ver alrededor de la piscina, paneles sólidos de lámina de metal para privacidad o una cerca de alambre para seguridad. Así se comparan las cercas de metal que instalamos.',
   table(['Cerca de metal', 'Privacidad', 'Ideal para'], [
    ['Aluminio de barrotes', 'Abierta', 'Piscinas, frentes de casa y lotes junto al agua'],
    ['Aluminio de listones horizontales', 'Parcial', 'Casas modernas y puertas'],
    ['Paneles de lámina de metal Durafence', 'Total', 'Privacidad en el patio con estilo moderno'],
    ['Ciclón galvanizada o negra (malla de alambre)', 'Abierta, o parcial con listones', 'Seguridad, mascotas, lotes y negocios'],
    ['Puertas de metal a la medida', 'De abierta a total', 'Entradas de carro y pasillos']]),
   '<h3>Cerca de aluminio</h3>',
   'El aluminio no se oxida, por eso es el metal preferido cerca del mar y de los canales, de Hollywood a Fort Lauderdale. Instalamos cercas de aluminio de 4 pies en negro o blanco, aluminio de listones horizontales y puertas a juego.',
   '<h3>Cerca de privacidad de lámina de metal (Durafence)</h3>',
   'Si busca una cerca de lámina de metal, es esta: paneles sólidos de metal acanalado entre postes de metal, sin huecos para ver a través. Viene en Durafence estándar, horizontal y shadowbox. Abajo están las fotos de nuestros trabajos.',
   '<h3>Cerca de alambre, de malla y galvanizada</h3>',
   'Casi todos los que buscan una cerca de alambre o de malla necesitan una cerca de ciclón: alambre de acero tejido en forma de rombo. La cerca galvanizada tiene una capa de zinc que protege el acero y es la opción económica. La ciclón negra recubierta se pierde en el jardín, y los listones de privacidad tapan la vista. Vea la <a href="/chain-link-fence-installation">instalación de cercas de ciclón</a>. ¿Necesita malla electrosoldada, con los alambres soldados en cuadros en vez de tejidos? Díganos la altura y qué quiere cercar, y le confirmamos las opciones y el precio en su cotización.',
   '<h3>Cerca de metal para piscina</h3>',
   'En Florida, la barrera de una piscina debe medir al menos 4 pies por fuera, sin huecos por donde un niño pueda pasar o trepar, y con puertas que se cierran y se aseguran solas y abren hacia afuera de la piscina. Lo usual es aluminio de barrotes. Lea los <a href="/pool-fence-requirements-florida">requisitos de cercas de piscina en Florida</a>.',
   '<h3>Instalación de cercas de metal, paso a paso</h3>',
   'Medimos en su propiedad y cotizamos por escrito, sacamos el permiso con su ciudad, instalamos con nuestro propio equipo y programamos la inspección final de la ciudad. La mayoría de casas toma de 1 a 3 días con el permiso aprobado. Vea <a href="/fence-installation-process">el proceso completo</a>.'],
  styles=['Cerca de aluminio', 'Cerca de privacidad de lámina de metal', 'Cerca galvanizada', 'Malla de alambre / ciclón', 'Cerca de piscina', 'Puertas de metal a la medida'],
  caps=['Cerca de privacidad horizontal de lámina de metal (Durafence)', 'Cerca de privacidad de metal blanca (Durafence)', 'Cerca de aluminio negra de 4 pies', 'Cerca de aluminio frente al lago', 'Puerta de listones horizontales', 'Puerta doble de metal a la medida', 'Cerca de malla galvanizada (ciclón)', 'Cerca de malla negra (ciclón)'],
  cost=['Largo en pies lineales y altura', 'Tipo de cerca de metal: aluminio, paneles de lámina o ciclón galvanizada', 'Puertas y herrajes de cierre automático para piscina', 'Retiro de una cerca vieja, si la hay'],
  faq=[('¿Qué tipos de cerca de metal instalan?', 'Cercas de aluminio de barrotes y de listones, paneles de privacidad de lámina de metal Durafence, ciclón galvanizada y negra, cercas de piscina y puertas de metal a la medida.'),
       ('¿Qué es una cerca de privacidad de lámina de metal?', 'Una cerca de paneles sólidos de metal entre postes, sin huecos para ver a través. La instalamos como Durafence.'),
       ('¿Instalan cercas de alambre o de malla electrosoldada?', 'Instalamos ciclón, que es una malla de alambre tejida. Para malla electrosoldada, envíenos la altura y el tamaño que necesita y le confirmamos las opciones en su cotización gratis.'),
       ('¿Cerca galvanizada o de aluminio cerca de la playa?', 'El acero galvanizado está protegido por una capa de zinc, pero el salitre la desgasta con el tiempo. El aluminio no se oxida, así que es la opción más segura cerca del mar.'),
       ('¿Qué necesita una cerca de piscina en Florida?', 'Al menos 4 pies de alto por fuera, sin aberturas para trepar, y puertas que se cierran y se aseguran solas y abren hacia afuera de la piscina.'),
       ('¿Instalan puertas de metal?', 'Sí. Puertas peatonales, puertas dobles para entrada de carro y puertas de metal a la medida.')]),
 'wood-fence-installation': dict(name='Cercas de madera', nav='Cercas de madera (ES)', label='Madera', area='el condado de Broward',
  title='Cercas de Madera en Broward, FL | Florida Fence Solution',
  desc='Cercas de madera en el sur de Florida: horizontales, shadowbox, board-on-board y estilo rancho de pino tratado en Broward. Florida Fence Solution.',
  kicker='Cercas de madera &#183; Sur de Florida',
  h1='Compañía de cercas de madera <em>para casas del sur de Florida.</em>',
  sub='Cercas de pino horizontales, shadowbox, board-on-board y estilo rancho, medidas, con permiso y construidas en su propiedad por nuestro propio equipo en todo el condado de Broward.',
  h2='Cercas de madera que aguantan en Florida',
  faqh='Preguntas sobre cercas de madera', quoteh='Pida su cotización de cerca de madera',
  body=['La madera sigue siendo la forma más económica de tener una cerca de privacidad total en el sur de Florida. Construimos con pino tratado a presión apto para contacto con el suelo, ponemos cada poste en concreto y usamos tornillería galvanizada o de acero inoxidable para que la cerca no se manche de óxido.',
   'Los estilos más pedidos en Broward son la madera horizontal moderna, el shadowbox (se ve bien por los dos lados), el board-on-board para privacidad total y el estilo rancho para lotes grandes en Davie y Plantation Acres.',
   '<h3>Qué estilo de cerca de madera escoger</h3>',
   table(['Estilo', 'Privacidad', 'Ideal para'], [
    ['Madera horizontal', 'Total o casi total', 'Casas modernas y áreas de piscina'],
    ['Shadowbox', 'Alta, se ve igual por ambos lados', 'Linderos compartidos y muchas comunidades con HOA'],
    ['Board-on-board', 'Total, sin huecos', 'Patios donde la privacidad es lo principal'],
    ['Notch picket / stockade', 'Alta', 'Estilo clásico al menor costo por pie'],
    ['Estilo rancho', 'Abierta', 'Lotes grandes, propiedades con caballos y tramos largos']]),
   '<h3>Cómo construimos una cerca de madera para el sol, la lluvia y los huracanes</h3>',
   'En el sur de Florida la madera falla en sitios predecibles: los postes se pudren a ras del suelo, la tornillería se oxida y mancha las tablas, y las puertas se caen. Ponemos los postes en concreto, reforzamos los postes de puertas y esquinas y usamos herrajes que no se oxidan. Broward está en la Zona de Huracanes de Alta Velocidad de Florida, así que cada cerca que instalamos lleva permiso y está hecha para vientos fuertes. Vea <a href="/best-hurricane-fence-south-florida">la mejor cerca para huracanes en el sur de Florida</a>.',
   '<h3>Cómo mantener bonita una cerca de madera</h3>',
   'El pino tratado nuevo se seca en las primeras semanas y después se puede sellar o teñir. Cuente con volver a sellarla cada par de años para protegerla del sol y la lluvia. Nuestra guía sobre <a href="/how-to-clean-a-fence-in-florida">cómo limpiar una cerca en Florida</a> explica cómo quitar el moho y las algas.',
   '<h3>¿Madera, PVC o aluminio?</h3>',
   'La madera cuesta menos al inicio y se ve cálida y natural. El vinil PVC cuesta más pero casi no necesita mantenimiento, y el aluminio es la mejor opción cerca del agua salada. Compárelos en <a href="/wood-vs-vinyl-vs-aluminum-fence-florida">madera vs. vinil vs. aluminio en Florida</a>, o vea las <a href="/vinyl-pvc-fence-installation">cercas de PVC</a> y las <a href="/aluminum-pool-fence-installation">cercas de aluminio</a>.'],
  styles=['Madera horizontal', 'Shadowbox', 'Board-on-board', 'Notch picket', 'Estilo rancho', 'Con remate y a la medida'],
  caps=['Madera horizontal', 'Shadowbox con puerta', 'Board-on-board', 'Estilo rancho', 'Madera con remate a la medida', 'Board-on-board con puerta'],
  cost=['Largo en pies lineales y altura', 'Estilo: horizontal, shadowbox, board-on-board o rancho', 'Puertas y herrajes', 'Tinte o sellador, si lo quiere'],
  faq=[('¿Cuánto dura una cerca de madera en el sur de Florida?', 'El pino tratado a presión dura de 10 a 15 años aquí si se sella cada par de años. Los postes en concreto son los que más duran.'),
       ('¿La madera es más barata que el PVC?', 'Sí, la madera suele costar menos al inicio. El PVC cuesta más pero casi no necesita mantenimiento.'),
       ('¿Sellan o tiñen las cercas de madera?', 'Sí, podemos sellar o teñir la cerca después de instalarla para protegerla del sol y la lluvia.'),
       ('¿Construyen cercas de madera horizontales?', 'Sí. La madera horizontal es uno de los estilos modernos que más nos piden.'),
       ('¿Dónde instalan cercas de madera en el sur de Florida?', 'En todo el condado de Broward, incluidos Hollywood, Fort Lauderdale, Pembroke Pines, Miramar, Davie, Weston, Coral Springs y Plantation.'),
       ('¿Necesito permiso para una cerca de madera?', 'En casi todas las ciudades de Broward, sí. Sacamos el permiso y programamos la inspección final. <a href="/fence-permit-broward-county">Más sobre permisos de cercas</a>.')]),
 'chain-link-fence-installation': dict(name='Cercas de ciclón', nav='Cercas de ciclón (ES)', label='Ciclón', area='el condado de Broward',
  title='Cercas de Ciclón en Broward, FL | Florida Fence Solution',
  desc='Instalación de cercas de ciclón negras y galvanizadas en el condado de Broward, con listones de privacidad, para casas y negocios. Florida Fence Solution.',
  kicker='Cercas de ciclón &#183; Condado de Broward, FL',
  h1='Instalación de cercas de ciclón <em>para casas y negocios.</em>',
  sub='Ciclón negra recubierta de vinil o galvanizada, con listones de privacidad opcionales. Rápida, segura y económica.',
  h2='Cercas de ciclón seguras y económicas',
  faqh='Preguntas sobre cercas de ciclón', quoteh='Pida su cotización de cerca de ciclón',
  body=['La cerca de ciclón (chain-link) es la forma más económica de asegurar un patio, el área de equipos de la piscina o un lote comercial. La ciclón negra recubierta de vinil se pierde entre las plantas y resiste la corrosión mejor que la galvanizada sencilla.',
   'Instalamos ciclón residencial y comercial con puertas peatonales, puertas dobles para carro y listones de privacidad cuando quiere tapar la vista. También reemplazamos cercas de ciclón viejas y oxidadas en Miramar, Hollywood y el resto del condado de Broward.'],
  styles=['Negra recubierta de vinil', 'Galvanizada', 'Listones de privacidad', 'Puertas peatonales y de carro', 'Lotes comerciales', 'Reemplazo de cerca vieja'],
  caps=['Ciclón negra', 'Ciclón negra con listones de privacidad', 'Listones de privacidad', 'Ciclón galvanizada'],
  cost=['Largo en pies lineales y altura', 'Negra recubierta o galvanizada', 'Listones de privacidad', 'Puertas y retiro de la cerca vieja'],
  faq=[('¿Ciclón negra o galvanizada?', 'La negra recubierta de vinil se ve mejor y resiste el óxido por más tiempo. La galvanizada es la más económica.'),
       ('¿Se le puede dar privacidad a una cerca de ciclón?', 'Sí. Ponemos listones de privacidad de varios colores en ciclón nueva o existente.'),
       ('¿Instalan ciclón comercial?', 'Sí. Cercamos lotes, bodegas y negocios, con puertas para vehículos y opciones de seguridad.'),
       ('¿Pueden reemplazar mi cerca de ciclón vieja?', 'Sí. Quitamos y nos llevamos la cerca vieja e instalamos la nueva.')]),
 'fence-repair': dict(name='Reparación de cercas', nav='Reparación de cercas (ES)', label='Reparación', area='el condado de Broward', alt_verb='reparada',
  title='Reparación de Cercas en Broward | Florida Fence Solution',
  desc='Reparación de cercas en Broward, FL: daños por tormenta, postes inclinados, paneles rotos y puertas de madera, PVC y aluminio. Florida Fence Solution.',
  kicker='Reparación de cercas &#183; Condado de Broward, FL',
  h1='Reparación de cercas <em>después de tormentas, desgaste o accidentes.</em>',
  sub='Postes inclinados, paneles rotos, puertas caídas y daños por tormenta. Reparamos cercas de madera, PVC, aluminio y ciclón.',
  h2='Repárela bien en vez de reemplazarla toda',
  faqh='Preguntas sobre reparación de cercas', quoteh='Pida su cotización de reparación',
  body=['La mayoría de cercas dañadas no necesitan un reemplazo completo. Después de una tormenta o de años de sol y lluvia, los problemas típicos son unos cuantos paneles rotos, postes podridos o inclinados y puertas que ya no cierran. Cambiamos solo lo necesario y lo igualamos con el material que ya tiene.',
   'Reparamos cercas de madera, vinil PVC, aluminio, Durafence y ciclón, volvemos a fijar los postes en concreto y reinstalamos o cambiamos puertas y herrajes. Si una reparación no va a durar, se lo decimos y le cotizamos el reemplazo.',
   '¿Vive cerca de la costa? Vea nuestra página de <a href="/fence-repair-fort-lauderdale-fl">reparación de cercas en Fort Lauderdale</a> para reparaciones junto a canales y con salitre.'],
  styles=['Daños por tormenta', 'Postes inclinados o podridos', 'Paneles y tablas rotas', 'Puertas caídas', 'Herrajes y cerrojos', 'Reparación de puertas de piscina'],
  caps=['Puerta de madera reconstruida', 'Puerta de PVC', 'Durafence con puerta', 'Ciclón'],
  cost=['Cantidad de postes y paneles a cambiar', 'Material: madera, PVC, aluminio o ciclón', 'Reparación o reemplazo de la puerta', 'Igualar estilos descontinuados'],
  faq=[('¿Reparan cercas que ustedes no instalaron?', 'Sí. Reparamos cualquier cerca de madera, PVC, aluminio o ciclón.'),
       ('¿Pueden enderezar una cerca inclinada?', 'Sí. Volvemos a fijar o cambiamos los postes en concreto para que la cerca quede derecha otra vez.'),
       ('¿Reparan daños por tormenta?', 'Sí. Después de huracanes y tormentas reparamos paneles, postes y puertas, y podemos documentar el daño para su seguro.'),
       ('¿Reparar o reemplazar? ¿Cómo sé?', 'Si la mayoría de los postes están podridos o la cerca ya cumplió su vida útil, reemplazarla sale más barato a largo plazo. Se lo decimos con honestidad después de verla.')]),
 'fence-repair-fort-lauderdale-fl': dict(name='Reparación de cercas en Fort Lauderdale', nav='Reparación de cercas Fort Lauderdale (ES)', label='Reparación', area='Fort Lauderdale, FL', alt_verb='reparada',
  title='Reparar Cercas en Fort Lauderdale | Florida Fence Solution',
  desc='Reparación de cercas en Fort Lauderdale, FL: postes, paneles rotos, puertas caídas y daños por tormenta en madera, PVC y aluminio. Florida Fence Solution.',
  kicker='Reparación de cercas &#183; Fort Lauderdale, FL',
  h1='Reparación de cercas en Fort Lauderdale, FL <em>después de tormentas, salitre y desgaste.</em>',
  sub='Postes inclinados, paneles rotos, puertas que no cierran y daños por tormenta. Reparamos cercas de madera, vinil PVC, aluminio, Durafence y ciclón en todo Fort Lauderdale.',
  h2='Reparación de cercas en Fort Lauderdale, hecha para durar',
  faqh='Preguntas sobre reparación de cercas', quoteh='Pida su cotización de reparación',
  body=['Fort Lauderdale es duro con las cercas. Los lotes frente a canales, el suelo arenoso, el salitre y la temporada de huracanes van en contra de los postes, los paneles y los herrajes. La mayoría de cercas dañadas que vemos aquí no necesitan un reemplazo completo: unos postes se movieron, unos paneles se rajaron con el viento o una puerta se cayó y dejó de cerrar. Reparamos lo que está roto, igualamos el material que ya tiene y dejamos el resto de la cerca como está.',
   '<h3>Postes</h3>',
   'Una cerca inclinada casi siempre empieza en el poste. Los postes de madera se pudren a ras del suelo, y los postes poco profundos en suelo arenoso se mueven después de lluvias fuertes o viento. Sacamos el poste dañado, ponemos uno nuevo en concreto y vamos más hondo donde el suelo es blando, algo común cerca del Intracoastal y de los canales de Coral Ridge, Rio Vista y Riverland.',
   '<h3>Paneles y tablas</h3>',
   'Las tablas rotas, los paneles de vinil PVC rajados, las secciones de aluminio dobladas y la malla de ciclón rota casi siempre se pueden cambiar sección por sección. Igualamos el PVC blanco o beige, el aluminio de barrotes y Durafence, el pino tratado a presión y la ciclón negra o galvanizada para que la reparación no se note.',
   '<h3>Puertas</h3>',
   'Las puertas son las que más sufren. Puertas caídas, que arrastran, bisagras gastadas y cerrojos rotos son de las reparaciones que más nos piden en Victoria Park, Tarpon River e Imperial Point. Volvemos a colgar o reconstruimos la puerta, reforzamos el poste de la puerta y cambiamos los herrajes. En cercas de piscina, dejamos otra vez las puertas cerrándose y asegurándose solas, como lo exigen las reglas de seguridad de piscinas de Florida.',
   '<h3>Daños por tormenta</h3>',
   'Después de un huracán o una tormenta fuerte, reparamos paneles arrancados, postes partidos o inclinados y puertas dañadas, y podemos documentar el daño para su reclamo al seguro. Si una sección se construyó con postes poco profundos o paneles débiles, arreglamos la causa, no solo la parte que se cayó, para que aguante mejor la próxima temporada.',
   '<h3>¿Reparar o reemplazar?</h3>',
   'Si la mayoría de los postes están podridos o la cerca ya cumplió su vida útil, una reparación no va a durar y reemplazarla cuesta menos a largo plazo. Se lo decimos con honestidad después de verla, y le cotizamos las dos opciones cuando tiene sentido. Vea nuestro servicio general de <a href="/fence-repair">reparación de cercas</a> para todo el condado de Broward, o nuestra página de <a href="/fence-company-fort-lauderdale-fl">compañía de cercas en Fort Lauderdale</a> si está pensando en una cerca nueva.'],
  styles=['Postes inclinados o podridos', 'Paneles y tablas rotas', 'Puertas caídas', 'Bisagras y cerrojos', 'Reparación de puertas de piscina', 'Daños por tormenta', 'Madera, PVC, aluminio y ciclón'],
  caps=['Puerta de madera reconstruida', 'Puerta de PVC', 'Durafence con puerta', 'Ciclón'],
  cost=['Cantidad de postes y paneles a cambiar', 'Material: madera, vinil PVC, aluminio, Durafence o ciclón', 'Reparación o reemplazo completo de la puerta', 'Igualar un estilo viejo o descontinuado', 'Suelo y acceso en lotes frente a canales'],
  faq=[('¿Reparan cercas en Fort Lauderdale que ustedes no instalaron?', 'Sí. Reparamos cualquier cerca de madera, vinil PVC, aluminio, Durafence o ciclón en Fort Lauderdale, sin importar quién la construyó.'),
       ('¿Pueden enderezar una cerca inclinada en un lote frente a un canal?', 'Sí. Volvemos a fijar o cambiamos los postes en concreto, más hondos en suelo arenoso, para que la cerca quede derecha otra vez.'),
       ('¿Reparan daños por huracanes y tormentas?', 'Sí. Reparamos paneles, postes y puertas después de tormentas y podemos documentar el daño para su reclamo al seguro.'),
       ('¿Pueden reparar la puerta de mi cerca de piscina?', 'Sí. Arreglamos o cambiamos puertas y herrajes de piscina para que vuelvan a cerrarse y asegurarse solos.'),
       ('¿Cuánto cuesta reparar una cerca en Fort Lauderdale?', 'Depende de cuántos postes, paneles o puertas hay que arreglar y del material. La cotización es gratis y por escrito después de ver la cerca.')]),
}


POSTS_ES = {
 'how-to-clean-a-fence-in-florida': dict(tag='Mantenimiento', nav='Cómo limpiar una cerca en Florida (ES)',
  title='Cómo Limpiar una Cerca en Florida | Florida Fence Solution',
  desc='Cómo limpiar cercas de vinil, madera, aluminio y ciclón en el sur de Florida: moho, hongos y algas verdes paso a paso. Consejos de Florida Fence Solution.',
  h1='Cómo limpiar una cerca en el sur de Florida <em>sin dañarla.</em>',
  sub='La humedad, la lluvia y la sombra ponen verdes las cercas muy rápido. Así se limpia cada material de la forma correcta.',
  body='''<p>En el condado de Broward, el moho y las algas verdes pueden aparecer en una cerca a los pocos meses de instalada, sobre todo en el lado de sombra. La buena noticia: casi todo sale con productos suaves y un cepillo blando. Los productos equivocados, o una hidrolavadora muy cerca, pueden hacer más daño que la suciedad.</p>
<h2>Antes de empezar</h2>
<ul><li>Escoja una mañana nublada para que el limpiador no se seque sobre la cerca.</li><li>Moje primero las plantas cercanas con agua sola y enjuáguelas otra vez al final.</li><li>Pruebe cualquier limpiador en un lugar pequeño y escondido.</li><li>Aproveche para revisar si hay postes flojos, paneles rajados o madera podrida.</li></ul>
<h2>Cómo limpiar una cerca de vinil (PVC)</h2>
<ol><li>Enjuague la cerca con la manguera.</li><li>Mezcle agua tibia con unas gotas de jabón de lavar platos. Para el moho, agregue una parte de vinagre blanco por tres de agua.</li><li>Talle con un cepillo suave o una esponja, de arriba hacia abajo.</li><li>Enjuague bien. Si usa hidrolavadora, póngala en baja presión, con boquilla de abanico ancho y a por lo menos 2 pies de distancia.</li></ol>
<p>Evite las fibras abrasivas, los solventes y los químicos fuertes: opacan el acabado y hacen que los paneles se ensucien más rápido.</p>
<h2>Cómo limpiar una cerca de madera</h2>
<ol><li>Barra la basura suelta y las telarañas.</li><li>Use un limpiador de madera con blanqueador de oxígeno (percarbonato de sodio), mezclado como dice la etiqueta. Quita el moho sin comerse la madera como puede hacerlo el cloro.</li><li>Déjelo actuar de 10 a 15 minutos, talle con un cepillo de nylon duro a lo largo de la veta y enjuague.</li><li>Deje secar la madera por lo menos 48 horas y luego aplique sellador o tinte para retrasar la próxima aparición de moho.</li></ol>
<p>Lavar la madera a alta presión levanta la veta y deja marcas. Si usa hidrolavadora, quédese en baja presión y siga moviéndola.</p>
<h2>Cómo limpiar una cerca de aluminio o Durafence</h2>
<p>El aluminio con pintura en polvo solo necesita jabón suave, agua y un trapo o cepillo blando. Enjuague bien. Nunca use fibra de acero, polvo limpiador ni limpiadores ácidos, porque rayan la capa que protege el metal.</p>
<h2>Cómo limpiar una cerca de ciclón</h2>
<p>Mójela con la manguera, talle las manchas difíciles con agua jabonosa y un cepillo, y enjuague. En la ciclón negra recubierta de vinil, use el mismo método suave que en el aluminio.</p>
<h2>¿Cada cuánto hay que limpiar una cerca en Florida?</h2>
<p>Una o dos veces al año basta para la mayoría de casas. Las cercas en sombra total, cerca de los aspersores o cerca de la playa pueden necesitarlo cada pocos meses. Un enjuague rápido después de la temporada fuerte de polen también ayuda.</p>
<h2>Cuando limpiar no es suficiente</h2>
<p>Si al limpiar encuentra madera blanda o podrida, postes inclinados, vinil rajado o puertas que ya no cierran, la cerca necesita una reparación, no una lavada. Vea nuestro servicio de <a href="/fence-repair">reparación de cercas</a>, o si la cerca ya cumplió su vida útil, compare el <a href="/vinyl-pvc-fence-installation">vinil PVC</a> y el <a href="/aluminum-pool-fence-installation">aluminio</a>, que son los que menos mantenimiento necesitan en Florida.</p>''',
  faq=[('¿Puedo usar cloro en una cerca de vinil?', 'Una mezcla diluida puede quitar el moho difícil, pero pruébela primero, proteja sus plantas y enjuague muy bien. El vinagre con agua o un limpiador para cercas de vinil son opciones más suaves.'),
       ('¿La hidrolavadora daña la cerca?', 'La alta presión de cerca puede marcar el vinil y astillar la madera. Use baja presión, boquilla de abanico ancho y mantenga la distancia.')]),
 'fence-permit-broward-county': dict(tag='Permisos', nav='Permiso de cerca en Broward (ES)',
  title='Permiso de Cerca en Broward, FL | Florida Fence Solution',
  desc='¿Necesita permiso para construir una cerca en el condado de Broward, FL? Qué piden las ciudades, el HOA, inspecciones y tiempos. Florida Fence Solution.',
  h1='¿Necesita permiso para una cerca <em>en el condado de Broward?</em>',
  sub='Respuesta corta: casi siempre. Esto es lo que implica el permiso y cómo lo tramitamos por usted.',
  body='''<p>En casi todas las ciudades de Broward, incluidas Hollywood, Fort Lauderdale, Pembroke Pines, Miramar, Davie, Weston, Coral Springs y Plantation, una cerca nueva necesita permiso de construcción. Las zonas no incorporadas tramitan con el condado de Broward. Reemplazar una cerca existente casi siempre también lo necesita.</p>
<h2>Lo que la ciudad suele pedir</h2>
<ul><li>Una copia del survey (plano de su propiedad) con la línea de la cerca dibujada.</li><li>La altura, el material y el estilo de la cerca, y dónde van las puertas.</li><li>Información del producto o planos que muestren cómo se ponen los postes.</li><li>La aprobación del HOA, si su comunidad tiene HOA.</li><li>Para piscinas, prueba de que la cerca y las puertas cumplen las reglas de barreras de piscina.</li></ul>
<h2>Reglas de altura y ubicación</h2>
<p>Cada ciudad pone sus propios límites. Muchas permiten cercas de privacidad más altas en el patio de atrás y los lados, y más bajas al frente, y los lotes de esquina suelen tener reglas de visibilidad cerca de la calle. Las servidumbres y las líneas de servicios también pueden limitar dónde van los postes. Revisamos el código de su ciudad antes de cotizar, para que el diseño se apruebe a la primera.</p>
<h2>Altura permitida de la cerca por ciudad en Broward</h2>
<div class="cmp-wrap"><table class="cmp"><tr><th>Ciudad</th><th>Altura residencial</th><th>También revise</th></tr>
<tr><td><a href="https://www.westonfl.org/home/showpublisheddocument/7109/638652800139200000" target="_blank" rel="noopener">Weston</a></td><td>6 pies; 8 pies junto a terreno no residencial</td><td>Sin cerca delante de la línea de la casa</td></tr>
<tr><td><a href="https://codelibrary.amlegal.com/codes/pembrokepines/latest/pembrokepines_fl/0-0-0-81669" target="_blank" rel="noopener">Pembroke Pines</a></td><td>6 pies; 8 pies junto a terreno no residencial</td><td>Por lo general, sin cerca en el retiro del frente; límite de 2 pies cerca de las esquinas</td></tr>
<tr><td><a href="https://www.coralsprings.gov/Government/Departments/Community-Development/Property-Guidelines/Fences/Fence-Guidelines" target="_blank" rel="noopener">Coral Springs</a></td><td>6 pies; 4 pies decorativa al frente</td><td>Sin ciclón al frente; 2.5 pies hacia adentro en lados con calle o canal</td></tr>
<tr><td><a href="https://miramarfl.gov/files/assets/public/v/3/buildingplanningzoning/documents/application-and-forms/fence-application-package-fbc-2023.pdf" target="_blank" rel="noopener">Miramar</a></td><td>6 pies</td><td>Inspección final obligatoria</td></tr>
<tr><td><a href="https://www.davie-fl.gov/DocumentCenter/View/8478/Fences---Zoning-Requirements" target="_blank" rel="noopener">Davie</a></td><td>6 pies a los lados y atrás, 4 pies al frente en el plano de ejemplo</td><td>Hoja de 2019; los lotes rurales tienen reglas propias</td></tr>
<tr><td><a href="https://www.fortlauderdale.gov/files/assets/public/v/1/development-services/documents/docs-forms/fence_wall_gate-permit-package.pdf" target="_blank" rel="noopener">Fort Lauderdale</a></td><td>Pregunte a la ciudad</td><td>3 pies hacia adentro del lindero que da a la calle, con plantas</td></tr>
<tr><td><a href="https://library.municode.com/fl/broward_county/codes/code_of_ordinances?nodeId=PTIICOOR_CH39ZO_ARTXVIREZODI_S39-275GEPR" target="_blank" rel="noopener">Broward no incorporado</a></td><td>6 pies; 8 pies junto a terreno comercial o industrial</td><td>Límite de 30 pulgadas para cercas sólidas cerca de las esquinas</td></tr></table></div>
<p>Leímos cada fuente oficial el 22 de diciembre de 2026. No pudimos confirmar los límites actuales de Hollywood y Plantation: pregunte directamente a esas ciudades. Los códigos cambian y su HOA puede ser más estricto.</p>
<p>Para piscinas, la ley de Florida pide una barrera de al menos 4 pies, con puertas que abran hacia afuera, se cierren y se aseguren solas (<a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0500-0599/0515/0515.html" target="_blank" rel="noopener">capítulo 515</a>). Broward no incorporado pide 5 pies. Vea nuestra <a href="/pool-fence-requirements-florida">guía de cercas de piscina</a>.</p>
<h2>Por qué el viento importa en Broward</h2>
<p>El condado de Broward está en la Zona de Huracanes de Alta Velocidad de Florida. Las cercas con permiso deben construirse para vientos fuertes: la profundidad de los postes, las bases de concreto, la separación y el sistema de paneles importan. Esa es una razón por la que una cerca barata y sin permiso muchas veces se cae en la primera tormenta fuerte.</p>
<h2>Aprobación del HOA</h2>
<p>Si vive en una comunidad con HOA, normalmente necesita la aprobación por escrito antes de que la ciudad dé el permiso. Los HOA suelen fijar el color, la altura y el estilo. Le damos los planos y las especificaciones para presentar.</p>
<h2>Inspecciones</h2>
<p>Después de la instalación, la ciudad inspecciona la cerca. Cuando pasa, el permiso se cierra. Un permiso abierto o rechazado puede dar problemas al vender o refinanciar, así que vale la pena hacerlo bien.</p>
<h2>¿Cuánto tarda?</h2>
<p>Depende de la ciudad y de qué tan ocupada esté. Con el permiso aprobado, la mayoría de cercas residenciales toma de 1 a 3 días en instalarse. Vea nuestro <a href="/fence-installation-process">proceso de instalación de cercas</a> completo.</p>
<h2>Nosotros nos encargamos</h2>
<p>Florida Fence Solution prepara los papeles, saca el permiso, le da seguimiento con la ciudad y programa la inspección final. Usted escoge la cerca; nosotros tratamos con la ciudad.</p>''',
  faq=[('¿Puedo construir una cerca sin permiso en Broward?', 'Se arriesga a multas, a una orden de parar la obra o a tener que quitar la cerca, y puede darle problemas al vender la casa. Nosotros siempre sacamos el permiso.'),
       ('¿Necesito permiso para reemplazar una cerca vieja?', 'En la mayoría de ciudades de Broward, sí. Reemplazar toda la cerca se trata como construcción nueva.')]),
 'best-hurricane-fence-south-florida': dict(tag='Huracanes', nav='Mejor cerca para huracanes (ES)',
  title='Mejor Cerca para Huracanes en FL | Florida Fence Solution',
  desc='¿Qué cerca aguanta mejor los huracanes del sur de Florida? Aluminio, Durafence, vinil PVC, madera y ciclón comparados por Florida Fence Solution.',
  h1='La mejor cerca para huracanes <em>en el sur de Florida.</em>',
  sub='Ninguna cerca es a prueba de tormentas, pero algunos materiales y formas de instalar aguantan mucho mejor la temporada de huracanes.',
  body='''<p>Cada temporada de huracanes vemos lo mismo: las cercas bien construidas siguen en pie, y las que tienen postes poco profundos o paneles débiles terminan en el piso del patio. El material importa, pero la instalación importa igual.</p>
<h2>1. Aluminio y Durafence</h2>
<p>El aluminio no se oxida, no se pudre y se mantiene fuerte por décadas. El aluminio de barrotes deja pasar el viento, así que carga menos los postes. Durafence es un sistema de privacidad en aluminio diseñado para vientos fuertes, por eso es de las mejores opciones cuando quiere privacidad y resistencia a tormentas. <a href="/aluminum-pool-fence-installation">Vea aluminio y Durafence</a>.</p>
<h2>2. Ciclón</h2>
<p>El viento pasa derecho por la ciclón, así que rara vez se cae. Los listones de privacidad le suman carga de viento, por eso los postes deben ir bien puestos. <a href="/chain-link-fence-installation">Vea las cercas de ciclón</a>.</p>
<h2>3. Vinil PVC</h2>
<p>Los paneles sólidos de privacidad agarran mucho viento. Una cerca de PVC bien instalada, con postes reforzados en concreto, aguanta bien; los paneles baratos y los postes poco profundos no. Los estilos tipo persiana y shadowbox dejan pasar algo de aire. <a href="/vinyl-pvc-fence-installation">Vea las cercas de PVC</a>.</p>
<h2>4. Madera</h2>
<p>Las cercas de privacidad de madera son económicas, pero funcionan como una vela con el viento fuerte, y los postes se debilitan con los años al pudrirse a ras del suelo. Las buenas bases de concreto y el mantenimiento ayudan. <a href="/wood-fence-installation">Vea las cercas de madera</a>.</p>
<div class="cmp-wrap"><table class="cmp"><tr><th>Material</th><th>Resistencia al viento</th><th>Óxido / pudrición</th><th>Mantenimiento</th></tr>
<tr><td>Aluminio / Durafence</td><td>Muy buena</td><td>No se oxida ni se pudre</td><td>Muy bajo</td></tr>
<tr><td>Ciclón</td><td>Muy buena (sin listones)</td><td>Galvanizada o recubierta</td><td>Bajo</td></tr>
<tr><td>Vinil PVC</td><td>Buena si está reforzada</td><td>No se pudre</td><td>Bajo</td></tr>
<tr><td>Madera</td><td>Regular</td><td>Se puede pudrir</td><td>Medio a alto</td></tr></table></div>
<h2>Lo que hace más fuerte cualquier cerca</h2>
<ul><li>Postes hondos en concreto, no solo en tierra apisonada.</li><li>Postes reforzados en puertas y esquinas.</li><li>La separación correcta de postes para el sistema de paneles.</li><li>Herrajes inoxidables o galvanizados que no se oxiden.</li><li>Una instalación con permiso, hecha para la Zona de Huracanes de Alta Velocidad de Broward.</li></ul>
<h2>Después de una tormenta</h2>
<p>Revise si hay postes inclinados, paneles rajados y pruebe los cerrojos de las puertas, sobre todo las de la piscina. Si algo no está bien, nuestro equipo de <a href="/fence-repair">reparación de cercas</a> puede arreglarlo antes de la próxima tormenta.</p>''',
  faq=[('¿Cuál es la cerca de privacidad más resistente a huracanes?', 'Los sistemas de privacidad en aluminio como Durafence están entre las opciones más fuertes para privacidad con vientos fuertes.'),
       ('¿Debo quitar los paneles de la cerca antes de un huracán?', 'Por lo general, no. Asegure los objetos sueltos y las puertas. Una cerca bien instalada está hecha para quedarse en su lugar.')]),
 'wood-vs-vinyl-vs-aluminum-fence-florida': dict(tag='Materiales', nav='Madera vs PVC vs aluminio (ES)',
  title='Cerca de Madera, PVC o Aluminio | Florida Fence Solution',
  desc='Cerca de madera vs. vinil (PVC) vs. aluminio en el sur de Florida: costo, duración, mantenimiento, privacidad y huracanes. Florida Fence Solution.',
  h1='Madera vs. vinil vs. aluminio: <em>¿qué cerca le conviene a su casa en Florida?</em>',
  sub='Una comparación directa de un contratista de cercas de Broward que instala los tres.',
  body='''<p>La cerca correcta depende de lo que más necesita: privacidad, presupuesto, poco mantenimiento, seguridad de la piscina o un estilo moderno. Así se comparan los tres materiales más populares con el calor, la humedad y las tormentas del sur de Florida.</p>
<div class="cmp-wrap"><table class="cmp"><tr><th></th><th>Madera</th><th>Vinil PVC</th><th>Aluminio</th></tr>
<tr><td>Costo inicial</td><td>El más bajo</td><td>Medio</td><td>Medio a alto</td></tr>
<tr><td>Duración típica aquí</td><td>10 a 15 años</td><td>Más de 20 años</td><td>Décadas</td></tr>
<tr><td>Mantenimiento</td><td>Sellar o teñir cada pocos años</td><td>Enjuagar de vez en cuando</td><td>Enjuagar de vez en cuando</td></tr>
<tr><td>Privacidad</td><td>Total</td><td>Total</td><td>Barrotes: baja. Durafence: total</td></tr>
<tr><td>Salitre</td><td>Bien con buenos herrajes</td><td>Buena</td><td>Excelente</td></tr>
<tr><td>Ideal para</td><td>Privacidad económica, aspecto natural</td><td>Comunidades con HOA, privacidad</td><td>Piscinas, casas junto al agua, estilo moderno</td></tr></table></div>
<h2>Madera: aspecto cálido, precio más bajo</h2>
<p>El pino tratado a presión es la forma más económica de tener una cerca de privacidad total. Estilos como horizontal, shadowbox y board-on-board se ven muy bien. A cambio, pide mantenimiento: en Florida, la madera necesita sellador para resistir el sol, la lluvia y el moho. <a href="/wood-fence-installation">Instalación de cercas de madera</a>.</p>
<h2>Vinil PVC: privacidad sin pintar</h2>
<p>El vinil nunca necesita pintura y no se pudre, por eso la mayoría de los HOA de Broward lo aprueban. Los colores comunes son blanco y beige. Cuesta más que la madera al inicio, pero menos con el tiempo. <a href="/vinyl-pvc-fence-installation">Instalación de cercas de PVC</a>.</p>
<h2>Aluminio y Durafence: hechos para la costa</h2>
<p>El aluminio no se oxida, por eso es la opción cerca de la playa, los canales y las piscinas. El aluminio de barrotes es la cerca de piscina estándar; Durafence agrega privacidad total con un marco de aluminio hecho para vientos fuertes. <a href="/aluminum-pool-fence-installation">Cercas de aluminio y de piscina</a>.</p>
<h2>Nuestra recomendación rápida</h2>
<ul><li>Presupuesto ajustado y quiere privacidad: madera.</li><li>Comunidad con HOA y nada de mantenimiento: vinil PVC.</li><li>Piscina, casa junto al agua o estilo moderno: aluminio o Durafence.</li><li>Seguridad con poco presupuesto: <a href="/chain-link-fence-installation">ciclón</a>.</li></ul>''',
  faq=[('¿Qué cerca dura más en Florida?', 'El aluminio, seguido del vinil PVC. Los dos resisten la pudrición y la humedad mucho mejor que la madera.'),
       ('¿Vale la pena el vinil en vez de la madera?', 'Si piensa quedarse en la casa, casi siempre sí: no hay que pintar ni sellar y dura más.')]),
 'pool-fence-requirements-florida': dict(tag='Seguridad de piscinas', nav='Requisitos cerca de piscina (ES)',
  title='Requisitos de Cercas de Piscina FL | Florida Fence Solution',
  desc='Requisitos de cercas de piscina en Florida: altura, huecos y puertas que se cierran y aseguran solas para pasar la inspección. Florida Fence Solution.',
  h1='Requisitos de cercas de piscina <em>en Florida, explicados.</em>',
  sub='Lo que necesita una barrera de piscina para pasar la inspección en el condado de Broward, en palabras sencillas.',
  body='''<p>Florida se toma en serio la seguridad de las piscinas. La Ley de Seguridad de Piscinas Residenciales (capítulo 515 de los Estatutos de Florida) y el Código de Construcción de Florida fijan lo mínimo para las piscinas residenciales nuevas, y su ciudad inspecciona la barrera antes de aprobar la piscina.</p>
<h2>Lo básico de una barrera de piscina que cumple</h2>
<ul><li>Al menos 4 pies de alto, medidos por el lado de afuera de la barrera.</li><li>Sin huecos ni aberturas por donde pase una esfera de 4 pulgadas.</li><li>Sin puntos de apoyo para pies o manos que le faciliten a un niño trepar.</li><li>Ubicada de forma que no sirva para trepar hacia el área de la piscina, y lejos de objetos fijos que se puedan usar para pasarla por encima.</li></ul>
<h2>Puertas</h2>
<ul><li>Las puertas abren hacia afuera, lejos de la piscina.</li><li>Se cierran y se aseguran solas.</li><li>Los cerrojos van lo bastante altos para que los niños pequeños no los alcancen, como indica el código.</li></ul>
<p>Su ciudad puede agregar sus propios requisitos, y también pueden aplicar otras medidas de seguridad (como alarmas en las puertas que dan a la piscina). Revisamos las reglas vigentes de su ciudad antes de diseñar la barrera.</p>
<h2>Los mejores materiales para cercas de piscina</h2>
<p>El aluminio de barrotes es la cerca de piscina más común en el sur de Florida: no se oxida con los químicos de la piscina ni con el salitre, deja ver y la separación está hecha para cumplir el código. El vinil PVC y Durafence sirven cuando también quiere privacidad. <a href="/aluminum-pool-fence-installation">Vea las cercas de aluminio y de piscina</a>.</p>
<h2>Permisos e inspección</h2>
<p>Una cerca de piscina necesita permiso e inspección. Preparamos los papeles, construimos según el código y programamos la inspección. Lea más sobre <a href="/fence-permit-broward-county">permisos de cercas en el condado de Broward</a>.</p>''',
  faq=[('¿Qué altura debe tener una cerca de piscina en Florida?', 'Al menos 4 pies, medidos por fuera. Muchos propietarios la escogen más alta para tener privacidad.'),
       ('¿Mi cerca actual puede servir como barrera de la piscina?', 'A veces, si cumple las reglas de altura, huecos y puertas. Podemos revisarla y mejorar las puertas y los herrajes si hace falta.')]),
}

PAGES_ES = {
 'residential-fence-solutions': dict(nav='Cercas residenciales (ES)', kicker='Cercas &#183; Sur de Florida',
  title='Cercas Residenciales en Broward, FL | Florida Fence Solution',
  desc='Cercas residenciales y a la medida en el condado de Broward y el sur de Florida: vinil PVC, aluminio, Durafence, madera y ciclón. Florida Fence Solution.',
  h1='Cercas residenciales <em>para casas del sur de Florida.</em>',
  sub='Privacidad, seguridad de la piscina, protección o buena presencia: diseñamos, tramitamos el permiso e instalamos la cerca correcta para su casa.',
  body=lambda: f'''<p>Florida Fence Solution es un contratista de cercas familiar con sede en Hollywood, FL. Instalamos cercas residenciales y a la medida en todo el condado de Broward y el sur de Florida, con nuestro propio equipo, el permiso resuelto y el lugar limpio cuando terminamos.</p>
<h2>Tipos de cerca que instalamos</h2><ul>{svc_list_es()}</ul>
<h2>Cercas a la medida</h2>
<p>No todos los patios caben en un catálogo. Construimos puertas a la medida, cercas de materiales mixtos (por ejemplo, aluminio al frente y privacidad de PVC atrás), diseños horizontales, tramos estilo rancho para lotes grandes y barreras de piscina que hacen juego con el resto de la cerca.</p>
<h2>Cómo escoger</h2>
<p>¿Quiere privacidad sin mantenimiento? Vinil PVC. ¿Cerca del agua o alrededor de una piscina? Aluminio o Durafence. ¿Presupuesto ajustado? Madera o ciclón. Lea la <a href="/wood-vs-vinyl-vs-aluminum-fence-florida">comparación de madera, vinil y aluminio</a> o la guía de la <a href="/best-hurricane-fence-south-florida">mejor cerca para huracanes</a>.</p>
<div class="cat-grid" style="margin-top:24px">{gal_es()}</div>''',
  faq=[('¿También instalan cercas para negocios?', 'Sí. La mayoría de nuestro trabajo es residencial, pero también instalamos cercas de ciclón, aluminio y privacidad para negocios y lotes.'),
       ('¿Hacen puertas a la medida?', 'Sí. Puertas peatonales, puertas dobles para entrada de carro y puertas de metal a la medida.')]),
 'fence-company-reviews': dict(nav='Reseñas (ES)', kicker=f'Reseñas &#183; 5.0 en Google',
  title='Reseñas de Cercas en Broward | Florida Fence Solution',
  desc='Reseñas en Google de nuestra compañía de cercas familiar en Hollywood, que atiende Fort Lauderdale y todo Broward. 5.0 estrellas. Florida Fence Solution.',
  h1='5.0 estrellas en Google. <em>En cada reseña.</em>',
  sub='Lo que dicen los propietarios de Hollywood, Fort Lauderdale y todo Broward de trabajar con nuestra empresa familiar.',
  body=lambda: f'''<p>¿Busca la mejor compañía de cercas en Fort Lauderdale, Hollywood o cualquier parte de Broward? No lo crea solo porque lo decimos. Estas son reseñas reales de nuestros clientes en Google, tal como las escribieron (en inglés).</p>
<div class="rv-grid">{''.join(f'<div class="rv"><span class="st" aria-label="5 estrellas">&#9733;&#9733;&#9733;&#9733;&#9733;</span><p lang="en">&#8220;{t}&#8221;</p><b>{n}</b><span class="meta">Reseña en Google</span></div>' for n, t in REVIEW_QUOTES)}</div>
<p style="margin-top:24px"><a href="https://maps.google.com/?cid=273622298774698385" target="_blank" rel="noopener">Lea las {REVIEWS} reseñas en Google Maps &#8594;</a></p>
<h2>Por qué nos recomiendan</h2>
<ul><li><b>Empresa familiar.</b> Usted trata directamente con los dueños, Ethan y su papá.</li><li><b>Respuesta rápida.</b> Cotizaciones muchas veces la misma semana, a veces el mismo día.</li><li><b>Trabajo limpio y profesional.</b> La mayoría de instalaciones toma de 1 a 3 días.</li><li><b>Permisos resueltos.</b> Tramitamos con su ciudad y construimos según el código.</li></ul>
<p>¿Listo para ser nuestra próxima reseña de 5 estrellas? Vea el <a href="/fence-installation-process">proceso de instalación</a> o <a href="/residential-fence-solutions">las cercas que instalamos</a>.</p>''',
  faq=[('¿Florida Fence Solution tiene licencia y seguro?', 'Sí. Tenemos licencia y seguro, somos una empresa familiar y tenemos nuestra sede en Hollywood, FL.'),
       ('¿Dónde puedo dejar una reseña?', 'En nuestro perfil de empresa en Google. Leemos cada una.')]),
 'fence-installation-process': dict(nav='Proceso de instalación (ES)', kicker='Proceso &#183; De la cotización a la inspección',
  title='Proceso de Instalación de Cercas | Florida Fence Solution',
  desc='Instalación de cercas paso a paso: cotización gratis, diseño, permiso y HOA, instalación en 1 a 3 días e inspección final. Florida Fence Solution.',
  h1='De la cotización gratis <em>a la inspección final.</em>',
  sub='Cuatro pasos claros. Nos encargamos del permiso, los papeles del HOA y la inspección de la ciudad.',
  body=lambda: '''<ol class="reasons" style="margin-top:0">
<li><span class="n" aria-hidden="true">1</span><div><h3>Cotización gratis</h3><p>Vamos a su casa, medimos la línea de la cerca, hablamos de estilos y puertas, y le damos una cotización por escrito. Sin presión y sin compromiso.</p></div></li>
<li><span class="n" aria-hidden="true">2</span><div><h3>Diseño y permiso</h3><p>Usted escoge el material y el estilo. Preparamos los planos, dejamos listos los papeles para la aprobación del HOA y sacamos el permiso con su ciudad.</p></div></li>
<li><span class="n" aria-hidden="true">3</span><div><h3>Instalación</h3><p>Con el permiso aprobado, nuestro propio equipo instala la cerca. La mayoría de casas toma de 1 a 3 días. Los postes van en concreto y limpiamos al terminar.</p></div></li>
<li><span class="n" aria-hidden="true">4</span><div><h3>Inspección final</h3><p>La ciudad inspecciona la cerca y cierra el permiso. Luego la revisamos con usted para asegurarnos de que todo quedó bien.</p></div></li></ol>
<h2>¿Cuánto tarda todo el proceso?</h2>
<p>La instalación en sí suele tomar de 1 a 3 días. Lo que más tarda casi siempre es el permiso y la aprobación del HOA, que dependen de su ciudad y su comunidad. Le mantenemos al tanto en cada paso.</p>
<h2>Lo que conviene tener listo</h2>
<ul><li>El survey (plano) de su propiedad; si no lo tiene, le decimos cómo conseguirlo.</li><li>Las reglas de su HOA, si tiene HOA.</li><li>Una idea de dónde quiere las puertas.</li></ul>
<p>Más detalle: <a href="/fence-permit-broward-county">¿Necesita permiso para una cerca en el condado de Broward?</a></p>''',
  faq=[('¿Tengo que estar en casa durante la instalación?', 'No todo el tiempo. Necesitamos acceso al patio y hablar con usted al inicio y en la revisión final.'),
       ('¿Quitan la cerca vieja?', 'Sí. Podemos quitar y llevarnos su cerca vieja como parte del trabajo.')]),
 'service-areas': dict(nav='Áreas de servicio (ES)', kicker='Áreas &#183; Condado de Broward',
  title='Áreas de Servicio en Broward, FL | Florida Fence Solution',
  desc='Contratista de cercas local en Hollywood, Fort Lauderdale, Pembroke Pines, Miramar, Davie, Weston, Coral Springs y Plantation. Florida Fence Solution.',
  h1='Su contratista de cercas local <em>en el sur de Florida.</em>',
  sub='Con sede en Hollywood, FL. Atendemos todo el condado de Broward.',
  body=lambda: f'''<p>Somos una compañía de cercas local, no un servicio nacional que vende contactos. Nuestro taller está en 1331 N 70th Way, en Hollywood, y nuestro propio equipo instala cada cerca. Así las cotizaciones son rápidas y la calidad es la misma en todo el sur de Florida.</p>
<h2>Ciudades con página propia</h2><div class="city-list">{''.join(f'<a href="{u}">Compañía de cercas en {n}</a>' for n, u in CITY.items())}</div>
<h2>También atendemos</h2><div class="city-list">{''.join(f'<span>{n}</span>' for n in ['Parkland', 'Sunrise', 'Cooper City', 'Southwest Ranches', 'Lauderhill', 'Pompano Beach', 'Deerfield Beach'])}</div>
<p style="margin-top:16px">¿No está en la lista? Si está en el condado de Broward o cerca, llámenos al <a href="tel:+19543714879">(954) 371-4879</a>.</p>
<a class="map-static" href="https://maps.google.com/?cid=273622298774698385" target="_blank" rel="noopener" aria-label="Abrir Florida Fence Solution en Google Maps"><img src="{B}img/map-hollywood.webp" srcset="{B}img/map-hollywood.webp 1280w, {B}img/map-hollywood-2560.webp 2560w" sizes="(max-width:1280px) 100vw, 1280px" width="1280" height="420" loading="lazy" decoding="async" alt="Mapa: Florida Fence Solution, 1331 N 70th Way, Hollywood, FL 33024"></a>
<p class="meta">Datos del mapa &#169; colaboradores de OpenStreetMap</p>''',
  faq=[('¿Cobran extra por el traslado?', 'No dentro del condado de Broward. Las cotizaciones son gratis.'),
       ('¿Qué ciudades cubren?', 'Todo el condado de Broward. Si está cerca del límite del condado, llámenos y le decimos.')]),
 'fence-faq': dict(nav='Preguntas frecuentes (ES)', kicker='Preguntas &#183; Respuestas claras',
  title='Preguntas Frecuentes sobre Cercas | Florida Fence Solution',
  desc='Preguntas sobre cercas en el condado de Broward: permisos, HOA, tiempos, materiales para Florida, piscinas y reparaciones. Florida Fence Solution.',
  h1='Preguntas sobre cercas, <em>respuestas claras.</em>',
  sub='Todo lo que los propietarios de Broward nos preguntan antes de instalar una cerca.',
  body=lambda: '<p>¿No encuentra su pregunta? Llame al <a href="tel:+19543714879">(954) 371-4879</a> o escríbanos por WhatsApp. Le atendemos en español.</p>',
  faq=[('¿Ustedes sacan el permiso de la cerca?', 'Sí. Sacamos el permiso con su ciudad y construimos según el código, incluidas las reglas del HOA. <a href="/fence-permit-broward-county">Más sobre permisos</a>.'),
       ('¿Cuánto tarda la instalación?', 'La mayoría de casas toma de 1 a 3 días con el permiso aprobado.'),
       ('¿Cuánto cuesta una cerca?', 'Depende del material, la altura, el largo, las puertas y si hay que quitar una cerca vieja. Le damos una cotización gratis por escrito después de medir en su propiedad.'),
       ('¿Qué material aguanta mejor en el sur de Florida?', 'El aluminio, el vinil PVC y Durafence aguantan la humedad, el salitre y las tormentas con poco mantenimiento. La madera se ve más cálida y cuesta menos al inicio. <a href="/wood-vs-vinyl-vs-aluminum-fence-florida">Compare los materiales</a>.'),
       ('¿Cuál es la mejor cerca para huracanes?', 'Aluminio y Durafence, con postes en concreto. <a href="/best-hurricane-fence-south-florida">Lea la guía</a>.'),
       ('¿Me ayudan con la aprobación del HOA?', 'Sí. Le damos las especificaciones y los planos que pide su HOA.'),
       ('¿Instalan cercas de piscina?', 'Sí, según las reglas de barreras de piscina de Florida, con puertas que se cierran y se aseguran solas. <a href="/pool-fence-requirements-florida">Requisitos de cercas de piscina</a>.'),
       ('¿Reparan cercas?', 'Sí, de madera, PVC, aluminio y ciclón. <a href="/fence-repair">Reparación de cercas</a>.'),
       ('¿Cómo limpio mi cerca?', 'Jabón suave, agua y un cepillo blando sirven para la mayoría de materiales. <a href="/how-to-clean-a-fence-in-florida">Guía de limpieza</a>.'),
       ('¿Quitan la cerca vieja?', 'Sí, la quitamos y nos la llevamos.'),
       ('¿Qué zonas atienden?', 'Todo el condado de Broward. <a href="/service-areas">Áreas de servicio</a>.'),
       ('¿Tienen licencia y seguro?', 'Sí. Licencia y seguro, empresa familiar con sede en Hollywood, FL.'),
       ('¿Hablan español?', 'Sí. Atendemos en español y en inglés.')]),
}

BLOG_ES = dict(nav='Blog (ES)', kicker='Blog &#183; Guías de cercas',
  title='Blog de Cercas en el Sur de Florida | Florida Fence Solution',
  desc='Guías de cercas para el sur de Florida: permisos en Broward, cercas de piscina, cercas para huracanes, limpieza y materiales. Florida Fence Solution.',
  h1='Guías de cercas <em>para propietarios del sur de Florida.</em>',
  sub='Respuestas prácticas de un contratista de cercas familiar de Broward.',
  faq=[('¿Pueden escribir sobre mi pregunta?', 'Envíenosla por WhatsApp. Agregamos guías nuevas según lo que preguntan los propietarios.')])

HOME_ES = dict(nav='Inicio (ES)',
  title='Compañía de Cercas en Broward, FL | Florida Fence Solution',
  desc='Compañía de cercas en el condado de Broward: PVC, aluminio, madera y ciclón con permisos y HOA incluidos. Hablamos español. Florida Fence Solution.')
