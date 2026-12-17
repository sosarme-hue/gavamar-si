# ===== EXPERIENCIAS DESTACADAS
def _biz(*titles):
    out=[]
    for t in titles:
        for b in BIZ:
            if b['title']==t: out.append(b); break
    return fichas_cards(out) if out else ''
XP=[
('un-dia-en-gava-mar','Un día perfecto en Gavà Mar','pasarela-atardecer.webp','Atardecer en la pasarela de la playa',
 'Playa, pinar, arroz frente al mar y atardecer: la jornada perfecta en el barrio, paso a paso.',
 '''<p class="note">¿Buscas una ruta práctica con distancias y transporte? Mira <a href="/gava-mar-en-un-dia/">Gavà Mar en un día</a>.</p>
<ol class="steps">
<li><b>9:00 · Desayuno en la avenida del Mar.</b><p>Empieza con un café en las terrazas del final de la avenida del Mar, junto a la escultura de «La Vela». Es el punto de encuentro del barrio y donde para el bus.</p></li>
<li><b>10:00 · Paseo entre dunas.</b><p>Baja al paseo marítimo y camina hacia el norte, entre el pinar y las dunas protegidas, hasta l’Estany de la Murtra. Son unos 2 km por pasarelas de madera.</p></li>
<li><b>11:30 · Playa.</b><p>En temporada hay socorrismo, duchas y zonas de baño señalizadas. Fuera de temporada, la playa es casi tuya: ideal para caminar por la orilla.</p></li>
<li><b>14:00 · Arroz frente al mar.</b><p>Los restaurantes de la calle Tellinaires y del paseo tienen terraza sobre la arena. En fin de semana, reserva. Ideas en <a href="/experiencias/restaurantes-frente-al-mar/">Restaurantes frente al mar</a>.</p></li>
<li><b>16:30 · Bici o prehistoria.</b><p>Coge el carril bici del litoral hasta Castelldefels, o sube al centro de Gavà (bus GA2) para ver el Parc Arqueològic Mines de Gavà, con minas de hace 6.000 años.</p></li>
<li><b>18:00 · Atardecer.</b><p>Vuelve al paseo para ver cómo cae la luz sobre el pinar. Remata con algo en una terraza: <a href="/experiencias/mejores-terrazas/">las mejores terrazas</a>.</p></li></ol>
<div class="note">Con lluvia: cambia la playa por el Parc Arqueològic y el Museu de Gavà, y deja el paseo para un rato de claro.</div>''',
 ('Kai Gavà Mar','Xarc-Food Gavà Mar','Restaurant Quesada Platja, Gavà','Torreon Restaurant')),
('restaurantes-frente-al-mar','Restaurantes frente al mar','blog-platja-gava-mar.webp','La playa de Gavà Mar, frente a los restaurantes del paseo',
 'Arroces, pescado y marisco con los pies casi en la arena. Los restaurantes de primera línea de Gavà Mar.',
 '''<p>La primera línea de Gavà Mar se concentra en la <b>calle Tellinaires</b>, paralela al paseo marítimo, y en los accesos a la playa de las calles Premià y Calafell. Casi todos tienen terraza con vistas al mar y cocina mediterránea: arroces, paellas, pescado a la brasa y marisco.</p>
<h2>Consejos</h2><ul><li><b>Reserva</b> los fines de semana y todo el verano, sobre todo a mediodía.</li><li>El <b>arroz</b> suele pedirse para un mínimo de dos personas.</li><li>Muchos tienen <b>menú de mediodía</b> entre semana, bastante más económico que la carta.</li><li>Al <b>atardecer</b> las terrazas del lado norte tienen la mejor luz.</li></ul>
<h2>Dónde comer frente al mar</h2><p>Restaurantes con terraza en primera línea o con acceso directo desde la playa. Valoraciones de Google en diciembre de 2026.</p>''',
 ('Restaurant Quesada Platja, Gavà','El Calamar & Lobster Lounge, Gavà Mar','Restaurante Playa Grande','Lancaster Beach Club','Restaurant Victor´s','Bar Restaurant Miralmar','Cibum Espectacular Beach','Mamut Beach Club','Restaurant La Pineda Gava Mar')),
('mejores-terrazas','Las mejores terrazas','comer-el-torreon.webp','Terraza de El Torreón, entre pinos',
 'Terrazas bajo los pinos, chiringuitos sobre la arena y cafés al sol: dónde sentarse en Gavà Mar.',
 '''<p>En Gavà Mar hay tres tipos de terraza: las de <b>pinar</b>, a la sombra de los pinos del barrio; las de <b>chiringuito</b>, sobre la arena y solo en temporada; y las <b>de barrio</b>, en la avenida del Mar, perfectas para desayunar o tomar algo por la tarde.</p>
<h2>Bajo los pinos</h2><p>El Torreón es la más conocida, con mesas repartidas por el jardín. Mar de Pins, en la avenida Europa, también está rodeada de pinar y es muy familiar.</p>
<h2>Sobre la arena</h2><p>Los chiringuitos (guinguetas) abren de primavera a otoño. Horarios variables según el tiempo: si el día es dudoso, llama antes.</p>
<h2>Para desayunar o merendar</h2><p>Las cafeterías de la avenida del Mar tienen terraza al sol todo el año.</p>''',
 ('Torreon Restaurant','Mar de Pins','Catalina Gavà Mar','Kauai Gavà Mar','Babaua Chiringuito','Guingueta Paripé','Bar de platja Iguana','Guingueta Noraii','Kai Gavà Mar')),
('vivir-en-gava-mar','Cómo es vivir en Gavà Mar','inmobiliarias-primera-linea.webp','Viviendas junto a la playa de Gavà Mar',
 'Casas entre pinos, playa a la puerta y Barcelona a 30 minutos. Cómo es el día a día en el barrio.',
 '''<p class="note">Para trámites, escuelas, vivienda y servicios municipales, mira <a href="/vivir-en-gava-mar/">Vivir aquí</a>.</p>
<p>Gavà Mar es un barrio residencial de casas unifamiliares y bloques bajos entre el pinar y la playa. Es tranquilo casi todo el año y se anima mucho en verano.</p>
<h2>Lo mejor</h2><ul><li>Playa y pinar a pocos minutos a pie desde cualquier calle.</li><li>Muy cerca del aeropuerto y bien conectado en bus con Barcelona.</li><li>Clubs de tenis, pádel, gimnasios y el carril bici del litoral.</li></ul>
<h2>A tener en cuenta</h2><ul><li>El comercio del barrio es limitado: para muchas compras hay que ir al centro de Gavà o a Castelldefels.</li><li>El ruido de los aviones depende de la configuración de pistas del aeropuerto.</li><li>La vivienda es de las más caras del Baix Llobregat.</li></ul>
<h2>Para empezar</h2><div class="grid g2"><a class="plan" href="/vivir-en-gava-mar/"><b>Vivir aquí →</b><span>Trámites, escuelas y servicios</span></a><a class="plan" href="/inmobiliarias/"><b>Inmobiliarias →</b><span>Agencias del barrio</span></a><a class="plan" href="/educacion/"><b>Educación →</b><span>Escuelas e infancia</span></a><a class="plan" href="/salud/"><b>Salud →</b><span>CAP, hospital y farmacias</span></a></div>''',
 ()),
('paseos-entre-dunas','Paseos entre dunas','pasarela-dunas.webp','Pasarela de madera entre las dunas',
 'Pasarelas de madera, dunas protegidas, pinar y lagunas: las mejores rutas a pie y en bici.',
 '''<p>El litoral de Gavà Mar es uno de los tramos mejor conservados del delta del Llobregat. Las dunas están protegidas con cuerdas y se cruzan por pasarelas de madera: no las pises, ahí anidan aves como el chorlitejo patinegro.</p>
<h2>Rutas</h2><ol class="steps">
<li><b>Paseo marítimo completo · unos 4 km, llano.</b><p>De la Murtra hasta el límite con Castelldefels por el paseo, entre pinos y dunas. Apto para carritos.</p></li>
<li><b>Estany de la Murtra · unos 2 km ida y vuelta.</b><p>Laguna litoral con observatorio de aves. Mejor a primera hora o al atardecer.</p></li>
<li><b>Remolar-Filipines · media jornada.</b><p>Espacio natural del delta, ya en Viladecans, con itinerarios señalizados y aguaits para ver aves. Consulta antes los horarios de apertura.</p></li>
<li><b>En bici por el litoral.</b><p>El carril bici une Gavà Mar con Castelldefels y, hacia el norte, con el delta. Unos 20 minutos tranquilos hasta Castelldefels.</p></li></ol>
<div class="note">Lleva agua y gorra en verano: casi no hay sombra junto a las dunas. Los perros, solo con correa fuera de la playa para perros.</div>''',
 ()),
('gava-mar-con-ninos','Gavà Mar con niños','platja-gava.webp','La playa de Gavà, amplia y de arena fina',
 'Playa tranquila, parques, karts, patines y actividades: planes para ir con niños.',
 '''<p>La playa de Gavà Mar es ancha, de arena fina y con pendiente suave, y en temporada tiene socorrismo. Fuera del agua hay muchos planes para familias.</p>
<h2>Ideas</h2><ul>
<li><b>Picnic bajo los pinos:</b> la Pineda de Gavà y el berenador de la avenida Europa tienen mesas y sombra.</li>
<li><b>Karts y atracciones:</b> el parque recreativo Minilandia, en la autovía de Castelldefels.</li>
<li><b>Patines y skate:</b> la pista de patinaje de la Pineda y el skatepark de Gavà Mar.</li>
<li><b>Deporte:</b> campus y actividades multideporte en el barrio.</li>
<li><b>Prehistoria:</b> el Parc Arqueològic Mines de Gavà organiza talleres para familias. Consulta su agenda.</li>
<li><b>Fiestas:</b> los Reyes Magos llegan por mar el 5 de enero. Mira la <a href="/agenda/">agenda</a>.</li></ul>
<div class="note">En verano, ve a la playa temprano o a última hora: el sol pega fuerte y hay poca sombra en la arena.</div>''',
 ('Karting Minilandia - Parc Recreatiu','Patins Pineda Gavà','Skate Park Gavà Mar','FUNdamentales Multisport','Mar de Pins')),
('escapadas-romanticas','Escapadas románticas','dunas-gava-mar.webp','Dunas y mar en Gavà Mar',
 'Hotel frente al mar, paseo al atardecer y cena con vistas: una escapada en pareja a 20 minutos de Barcelona.',
 '''<p>Gavà Mar es un secreto bien guardado para una escapada en pareja: tranquilo, frente al mar y muy cerca de Barcelona y del aeropuerto.</p>
<h2>El plan</h2><ol class="steps">
<li><b>Hotel en primera línea.</b><p>Los hoteles de la calle Tellinaires están a un paso de la arena, varios con spa y piscina.</p></li>
<li><b>Paseo al atardecer.</b><p>Por las pasarelas entre dunas, con el sol cayendo detrás del Garraf.</p></li>
<li><b>Cena con vistas.</b><p>Un arroz o marisco frente al mar, o una cena bajo los pinos en El Torreón.</p></li>
<li><b>Algo diferente.</b><p>Un paseo en velero desde el litoral o una cena-espectáculo medieval en El Castillo de las Tinieblas.</p></li></ol>''',
 ('Sabàtic Gavà Mar, Barcelona, a Tribute Portfolio Hotel','Playa Grande by Tropical Hotel','Hotel Punt 14','El Calamar & Lobster Lounge, Gavà Mar','Torreon Restaurant','El Castillo de las Tinieblas','Catcharter')),
('deportes-al-aire-libre','Deportes al aire libre','playa-castelldefels.webp','Kitesurf en la playa de la Pineda',
 'Tenis, pádel, bici, patines, kitesurf, bodysurf o vela: Gavà Mar es para moverse.',
 '''<p>Con el mar delante, el pinar detrás y buen tiempo casi todo el año, Gavà Mar es ideal para el deporte al aire libre.</p>
<h2>En el agua</h2><p>Kitesurf y windsurf en los días de viento (sobre todo en el tramo de la Pineda, hacia Castelldefels), bodysurf con oleaje y salidas en velero. Respeta las zonas de baño balizadas en verano.</p>
<h2>En tierra</h2><ul><li><b>Tenis y pádel</b> en los clubs de la Pineda.</li><li><b>Bici y running</b> por el paseo y el carril bici del litoral.</li><li><b>Patines y skate</b> en la pista de la Pineda y el skatepark.</li><li><b>Calistenia</b> en el área de entrenamiento de la playa de la Murtra.</li></ul>
<p>Más clubs y gimnasios en <a href="/deportes/">Deportes</a>.</p>''',
 ('TENIS PINEDA GAVA','Prestige Tennis Academy','David Lloyd Gava Mar','Patins Pineda Gavà','Skate Park Gavà Mar','Bodysurf Spot','Catcharter','Kaicycles')),
]
for sl,t,img,cap,lead,body,biz in XP:
    HEADIMG['/experiencias/'+sl+'/']=(img,cap)
    extra=('<h2>Sitios recomendados</h2>'+_biz(*biz)) if biz and 'Dónde comer frente al mar' not in body else (_biz(*biz) if biz else '')
    others=''.join(f'<a class="plan" href="/experiencias/{s2}/"><b>{t2} →</b><span>{l2[:70]}…</span></a>' for s2,t2,_,_,l2,_,_ in XP if s2!=sl)
    page('/experiencias/'+sl+'/','Experiencias',f'{t} | Experiencias en Gavà Mar | Gavà Mar Sí',t.replace('Gavà Mar','<i>Gavà Mar</i>') if 'Gavà Mar' in t else f'{t.rsplit(" ",1)[0]} <i>{t.rsplit(" ",1)[1]}</i>',
         lead,body+extra+f'<h2>Más experiencias</h2><div class="grid g2">{others}</div>',kw='experiencia plan '+t.lower(),crumb=f'<a href="/experiencias/">Experiencias</a> › {t}')
HEADIMG['/experiencias/']=('pasarela-atardecer.webp','Atardecer en la playa de Gavà Mar')
XPCARDS=''.join(f'<a class="xp" href="/experiencias/{sl}/"><img src="/img/{img}" alt="{html.escape(cap)}" loading="lazy"><span><b>{t}</b><small>{lead[:80].rsplit(" ",1)[0]}…</small></span></a>' for sl,t,img,cap,lead,_,_ in XP)
page('/experiencias/','Planes','Experiencias destacadas en Gavà Mar | Gavà Mar Sí','Experiencias <i>destacadas</i>',
 'Ocho maneras de vivir Gavà Mar: un día completo, mesa frente al mar, terrazas, dunas, planes con niños, escapadas y deporte.',
 f'<div class="xpgrid">{XPCARDS}</div>',kw='experiencias planes que hacer ideas')
