# ===== AGENDA completa (programa oficial Sant Nicasi, Nadal i Reis 2026-2027 + calendario anual)
drop('/agenda/')
PROG='https://www.gavaciutat.cat/ciutat/cultura/cicle-festiu/sant-nicasi-nadal-i-reis'
def ev(hora,titulo,lugar,texto,precio='Gratis',gm=False):
    b=' <span class="tag gm">Gavà Mar</span>' if gm else ''
    return f'<div class="ev"><div class="evh">{hora}</div><div><h4>{titulo}{b}</h4><p class="evl">📍 {lugar} · <b>{precio}</b></p><p>{texto}</p></div></div>'
def dia(fecha_iso,nombre,*evs):
    return f'<section class="dia" data-fin="{fecha_iso}"><h3>{nombre}</h3>{"".join(evs)}</section>'
DIAS=[
dia('2026-12-18','Viernes 18 de diciembre',
 ev('17 h','Concierto homenaje al Sr. Pedret','Espai Maragall','Concierto en recuerdo de una figura muy querida de la vida musical de Gavà.')),
dia('2026-12-19','Sábado 19 de diciembre',
 ev('9–17 h','2.ª Beach Series de vóley playa','Playa de Can Torelló','Torneo organizado por el Club Voleibol Gavà en la arena de Gavà Mar. Se puede ir a mirar sin inscripción.',gm=True),
 ev('10–12 h','Ruleta de Navidad del MercaGavà','Mercat Municipal','Los clientes del mercado giran la ruleta y ganan premios y vales de compra.'),
 ev('11 h','Taller de tions','MercaGavà','Taller infantil para decorar el tió, el tronco que «caga» regalos en Nochebuena.'),
 ev('11.30–14 h','Nadal a Trías Gaudí','Calle Trías Gaudí','Actividades navideñas organizadas por los comercios de la zona.'),
 ev('18 h','Villancicos','Plaça Batista i Roca','Canto de nadales abierto a todo el mundo.'),
 ev('19 h','Concierto de Navidad del Cor SAFA','Iglesia o sala indicada en el programa','Un concierto coral inspirado en el «Cuento de Navidad» de Dickens.')),
dia('2026-12-20','Domingo 20 de diciembre',
 ev('9–14 h','Mercado extraordinario de paradistas','Rambla Maria Casas','Mercado ambulante especial de Navidad, ideal para los últimos regalos.'),
 ev('Todo el día','Beach Series de vóley playa (2.ª jornada)','Playa de Can Torelló','Segunda jornada del torneo en la playa.',gm=True),
 ev('18 h','Concierto de la Coral Sellarès','Iglesia de Sant Pere','Programa con obras de Vivaldi y Saint-Saëns.'),
 ev('18.45 h','Cantada de villancicos','Plaça Major','Gran cantada popular en el centro de Gavà.'),
 ev('19 h','Cine Club: «¡Qué bello es vivir!»','Espai Maragall','El clásico navideño de Frank Capra en pantalla grande.','4,50 €')),
dia('2026-12-22','Martes 22 de diciembre',
 ev('12 h','«La Venus de Gavà al teu arbre»','Parc Arqueològic Mines de Gavà','Taller familiar para hacer un adorno de Navidad con la forma de la Venus de Gavà, la figura neolítica más famosa de la ciudad. Reserva en el 932 639 650.','3,70 €'),
 ev('16–20 h','Toca-toca de Mossos y Policía Local','Centro comercial Barnasud','Los niños pueden subir a los vehículos y conocer a los agentes.'),
 ev('17–19 h','Adornos con corte láser','Unió de Cooperadors','Taller para crear adornos navideños con tecnología de corte láser.'),
 ev('Mañana','Visita de Papá Noel','Mercat Municipal','Papá Noel pasa por el mercado a recoger cartas.')),
dia('2026-12-23','Miércoles 23 de diciembre',
 ev('9.30 h','Galletas solidarias','MercaGavà','Venta de galletas con el Club Bàsquet Gavà.'),
 ev('11–14 h','Toca-toca de Mossos y Policía Local','Centro comercial Barnasud','Segunda jornada para conocer los vehículos policiales.'),
 ev('12 h','«Enfanga\'t amb la Venus»','Parc Arqueològic Mines de Gavà','Taller de barro para modelar tu propia Venus, como hacían los habitantes del Neolítico.','3,70 €'),
 ev('17.30 h','Fem cagar el tió','Parc Torre Lluc','La tradición catalana más esperada por los niños: golpear el tió con un palo cantando para que «cague» regalos.')),
dia('2026-12-27','Domingo 27 de diciembre',
 ev('10–14 h','12.º Torneo de Catan','Nou Espai Sant Jordi','Torneo del famoso juego de mesa, abierto a jugadores de todos los niveles.'),
 ev('12 h','«El Grinch» (Los Spartanos)','Espai Maragall','Espectáculo familiar sobre el personaje que quería robar la Navidad.','8 € (6 € anticipada)')),
dia('2026-12-29','Martes 29 de diciembre',
 ev('12 h','Taller de joyería prehistórica','Parc Arqueològic Mines de Gavà','Los niños crean collares como los que se hacían con la variscita, la piedra verde que se extraía en las minas de Gavà hace 6.000 años.','3,70 €')),
dia('2026-12-30','Miércoles 30 de diciembre',
 ev('Mañana','Galletas solidarias','MercaGavà','Nueva venta solidaria en el mercado.'),
 ev('18.30–20 h','Festival de Navidad de Gimnasia Rítmica','Pavelló Can Tintorer','Exhibición de los clubes de rítmica de la ciudad.')),
dia('2026-12-31','Jueves 31 de diciembre · Nochevieja',
 ev('11–13 h','Campanadas infantiles (novedad)','Parc Torre Lluc','Una Nochevieja a medida de los más pequeños: a las 12 del mediodía suenan las doce campanadas, con uvas o gominolas, para que los niños celebren el año nuevo sin trasnochar.'),
 ev('23.45 h','Fiesta de Fin de Año','Parc Torre Lluc','Campanadas en la calle y fiesta hasta las 3 h con Los Titis y después el DJ Mark Clark. Habrá Punto Lila contra las agresiones sexistas.')),
dia('2027-01-02','Sábado 2 de enero',
 ev('9–21 h','3x3 XMAS de baloncesto','Pavelló Can Tintorer','Torneo de baloncesto tres contra tres durante todo el día.'),
 ev('10–13.30 h y 16.30–18.30 h','Visita a la llave de la ciudad','Sala de Plens del Ajuntament','Los Reyes Magos recibirán la llave mágica que abre todas las casas de Gavà. Se puede ver antes de que se la lleven.'),
 ev('15.45 h','Llegada de los Carteros Reales','Desde la estación de Renfe','Los carteros de los Reyes llegan en tren y recorren las calles hasta su campamento.'),
 ev('16.30–21 h','Abre el Campamento de los Carteros Reales','Jardines del Museu de Gavà','Ver la explicación del campamento más abajo.')),
dia('2027-01-03','Domingo 3 de enero',
 ev('10–13.30 h','Visita a la llave de la ciudad','Sala de Plens del Ajuntament','Última mañana para verla.'),
 ev('Tarde','Campamento de los Carteros Reales','Jardines del Museu de Gavà','Segunda jornada del campamento.'),
 ev('17.30–20 h','Gimnasia Rítmica','Pavelló Can Tintorer','Nueva exhibición de rítmica.')),
dia('2027-01-04','Lunes 4 de enero',
 ev('Tarde','Campamento de los Carteros Reales (último día)','Jardines del Museu de Gavà','Última oportunidad para entregar la carta.'),
 ev('17 h','Chocolate con melindros','Plaça Major','Chocolatada organizada por la asociación de comerciantes Wow Gavà.')),
dia('2027-01-05','Martes 5 de enero · Llegan los Reyes',
 ev('17.15 h','Los Reyes Magos desembarcan en Gavà Mar','Playa, junto al monumento de la Vela','Sus Majestades llegan por el mar a la playa de Gavà Mar. Es el momento más mágico del año en el barrio: conviene llegar con tiempo para coger sitio cerca del paseo.',gm=True),
 ev('18.15 h','Bienvenida y Cabalgata','Plaça Jaume Balmes y recorrido por Gavà','Recepción oficial (con intérprete de lengua de signos) y salida de la Cabalgata. Ver el recorrido más abajo.')),
dia('2027-01-09','Sábado 9 de enero',
 ev('18.30 h','Concierto de Año Nuevo','Espai Maragall','La Banda Pau Casals abre el año con valses y marchas.','12 €')),
dia('2027-01-10','Domingo 10 de enero',
 ev('9–21 h','Torneo de Gimnasia Rítmica','Pavelló Can Tintorer','Competición de clubes.'),
 ev('18 h','«El Cascanueces»','Espai Maragall','El ballet de Chaikovski por la International Ballet Company. Cierra el ciclo navideño.','35 €')),
]
CAL=[('Enero','5 de enero','Cabalgata de Reyes','Los Reyes llegan por mar a la playa de Gavà Mar, junto a la Vela, y recorren Gavà.'),
('Febrero','Semana de Carnaval (en 2027, del 4 al 10 de febrero)','Carnaval','Rúa de comparsas, fiesta infantil y entierro de la sardina.'),
('Abril','23 de abril','Sant Jordi','Paradas de libros y rosas en la Rambla y el centro. Es el día de los enamorados en Cataluña.'),
('Abril – mayo','Finales de abril y principios de mayo','Fira de l\'Espàrrec','La gran feria de Gavà desde 1932, dedicada al espárrago del delta, con mercado, gastronomía (GastroGavà) y música en la plaça Jaume Balmes. La 71.ª edición fue del 30 de abril al 3 de mayo de 2026.'),
('Junio – septiembre','Temporada de baño','Verano en la playa','Socorrismo, chiringuitos, actividades deportivas y cine o música al aire libre en Gavà Mar.'),
('Junio','23 de junio','Revetlla de Sant Joan','La noche más corta: hogueras, petardos y coca. La playa se llena de gente; hay normas especiales de seguridad.'),
('Junio','29 de junio y días cercanos','Festa Major de Sant Pere','La fiesta mayor de Gavà: conciertos, sardanas, gigantes, castells, correfoc y fuegos artificiales.'),
('Septiembre','11 de septiembre','Diada Nacional de Catalunya','Actos institucionales y ofrenda floral.'),
('Octubre','Finales de octubre','Castaween','Mezcla de la Castanyada catalana (castañas y panellets) y Halloween, con actividades para los niños.'),
('Diciembre','14 de diciembre','Sant Nicasi','El patrón de Gavà. Se reparten los panets de Sant Nicasi, una tradición del siglo XVII, y hay mercado de Sant Nicasi el fin de semana anterior.'),
('Diciembre – enero','Del 9 de diciembre al 6 de enero','Navidad y Reyes','Bosque Encantado, mercados, conciertos y el programa que tienes arriba.')]
cal=''.join(f'<tr><td><b>{m}</b><br><small>{f}</small></td><td><b>{t}</b><br>{d}</td></tr>' for m,f,t,d in CAL)
page('/agenda/','Agenda','Agenda de Gavà y Gavà Mar: Navidad, Reyes y fiestas del año | Gavà Mar Sí','Agenda de <i>Gavà y Gavà Mar</i>',
'Todo lo que pasa en la ciudad esta Navidad, día a día, con horarios, lugares y precios, y las fiestas fijas del resto del año.',
f'''<div class="toc"><b>En esta página:</b> <a href="#destacados">Lo más destacado</a><a href="#bosque">Bosque Encantado</a><a href="#dia">Día a día</a><a href="#campamento">Campamento Real</a><a href="#reyes">Reyes y Cabalgata</a><a href="#expos">Exposiciones</a><a href="#comercio">Comercio</a><a href="#anual">Calendario del año</a></div>
<p>Esta agenda sale del programa oficial <b>«Sant Nicasi, Nadal i Reis 2026-2027»</b> del Ajuntament de Gavà. Los actos que ya han pasado desaparecen solos de la lista. Si cambia algún horario por lluvia o por otro motivo, manda siempre lo que diga la web municipal.</p>
<h2 id="destacados">Lo más destacado</h2>
<ul>
<li><b>5 de enero, 17.15 h: los Reyes Magos llegan por mar a Gavà Mar</b>, junto al monumento de la Vela. Es la cita grande del barrio.</li>
<li><b>Hasta el 5 de enero: el Bosque Encantado</b> del parque Torre Lluc, con más de 100.000 luces.</li>
<li><b>31 de diciembre:</b> campanadas infantiles a mediodía y fiesta de Fin de Año por la noche, las dos en el parque Torre Lluc.</li>
<li><b>Del 2 al 4 de enero:</b> campamento de los Carteros Reales para entregar la carta.</li>
<li><b>19 y 20 de diciembre:</b> torneo de vóley playa en la playa de Can Torelló, en Gavà Mar.</li>
</ul>
<h2 id="bosque">Bosque Encantado</h2>
<p>El <b>parque Torre Lluc y el Jardí Botànic</b> se transforman en un bosque de luces con más de <b>100.000 puntos LED</b> y unos <b>1.500 elementos decorativos</b>. Es un paseo gratuito que gusta a pequeños y mayores, y se recorre en unos 30 o 40 minutos.</p>
<table class="tbl"><tr><th>Días</th><th>Horario</th></tr>
<tr><td>Hasta el 5 de enero (en general)</td><td>17.30 – 22 h</td></tr>
<tr><td>24 y 31 de diciembre</td><td>Cerrado</td></tr>
<tr><td>2, 3 y 4 de enero</td><td>16.30 – 22 h</td></tr>
<tr><td>5 de enero</td><td>17.30 – 19.30 h</td></tr></table>
<p><b>Cómo ir:</b> hay aparcamiento gratuito en la calle Girona, la calle Sant Lluís, al norte del cementerio y en Ca n\'Horta. Desde Gavà Mar, el bus te deja en el centro en unos 15 minutos (ver <a href="/moverse/">Transporte</a>). Hay un <b>acceso adaptado sin colas</b> para personas con movilidad reducida.</p>
<p>Además, la ciudad tiene <b>seis grandes árboles de Navidad</b>; uno de ellos está en la <b>avenida del Mar, en Gavà Mar</b>.</p>
<h2 id="dia">Día a día</h2>
<p class="pasados" hidden>Los actos de días anteriores ya no se muestran.</p>
{''.join(DIAS)}
<h2 id="campamento">Campamento de los Carteros Reales (2, 3 y 4 de enero)</h2>
<p>Los carteros de los Reyes Magos montan su campamento en los <b>jardines del Museu de Gavà</b> de 16.30 a 21 h. Allí los niños pueden entregar su carta en persona. Hay dos maneras de entrar:</p>
<ul>
<li><b>Visita libre (sin reserva):</b> se entra por el Museu y se deja la carta en la <b>Bústia Màgica</b>, el buzón mágico.</li>
<li><b>Visita con reserva:</b> se entra por el parque Torre Lluc y se habla con un cartero. Las reservas se abren en línea el <b>22 de diciembre para las personas empadronadas en Gavà</b> y el <b>27 de diciembre para todo el mundo</b>. Máximo 6 personas por grupo, con al menos un niño. Hay que llegar 15 minutos antes. Quedan algunas plazas presenciales en el punto de información.</li>
<li><b>Horario de bajo estímulo:</b> de 17 a 18 h, con menos ruido y luces, pensado para niños con autismo o hipersensibilidad.</li>
</ul>
<h2 id="reyes">Llegada de los Reyes y Cabalgata (5 de enero)</h2>
<p>A las <b>17.15 h</b> Melchor, Gaspar y Baltasar <b>desembarcan en la playa de Gavà Mar, junto al monumento de la Vela</b>. Después van a la <b>plaça Jaume Balmes</b>, donde a las <b>18.15 h</b> se hace la bienvenida oficial, con intérprete de lengua de signos, y empieza la Cabalgata.</p>
<p><b>Recorrido de la Cabalgata:</b> pl. Jaume Balmes, av. Diagonal, c. Guifré el Pelós, c. Sant Lluís, pl. Catalunya, av. Eramprunyà, rambla Maria Casas, c. Centre, c. Sant Nicasi, c. Rectoria, pl. Església, pg. Joan Maragall, c. Montflorit, c. Sant Pere y vuelta a la pl. Jaume Balmes.</p>
<p><b>Tramo de bajo estímulo:</b> desde el final de la av. Joan XXIII, la pl. Catalunya y la av. Eramprunyà hasta la escuela Eramprunyà. En este tramo no se tiran caramelos y hay menos ruido.</p>
<p><b>Consejo:</b> si quieres ver el desembarco en la playa y también la Cabalgata, no te dará tiempo a ir andando. Elige una de las dos o ve en coche o bus hacia el centro justo después del desembarco.</p>
<h2 id="expos">Exposiciones</h2>
<table class="tbl"><tr><th>Exposición</th><th>Dónde y cuándo</th></tr>
<tr><td><b>Univers Lego al Nadal</b><br>Escenas navideñas construidas con piezas de Lego.</td><td>Unió de Cooperadors · del 15 de diciembre al 4 de enero</td></tr>
<tr><td><b>Pesebre del Casal Torre Lluc</b><br>El belén tradicional de la ciudad.</td><td>Casal Torre Lluc · hasta el 6 de enero · laborables 10–13 h y 16–20 h, sábados 16–20 h</td></tr>
<tr><td><b>Espai (Humà) Maragall</b></td><td>Espai Maragall · hasta el 10 de enero</td></tr>
<tr><td><b>Cafè de les arts</b></td><td>Biblioteca · hasta el 31 de enero</td></tr></table>
<h2 id="comercio">Comercio y campañas</h2>
<ul>
<li><b>Barnasud Express:</b> trenecito navideño del centro comercial Barnasud, del 11 de diciembre al 5 de enero, de 16 a 20 h (no funciona el 25 y 26 de diciembre ni el 1 de enero).</li>
<li><b>«Compra, Rasca i Guanya»:</b> del 15 al 31 de diciembre, en las tiendas de Wow Gavà te dan rascas con premio al comprar.</li>
<li><b>MercaGavà:</b> bolsas de regalo y 5.000 € en vales de compra repartidos entre los clientes del mercado.</li>
</ul>
<h2 id="anual">Calendario del año</h2>
<p>Las fiestas que se repiten cada año. Las fechas exactas de cada edición se publican unas semanas antes.</p>
<table class="tbl"><tr><th>Cuándo</th><th>Qué</th></tr>{cal}</table>
<h2>¿Organizas algo en Gavà Mar?</h2><p>Envíanos tu evento y lo publicaremos en la guía después de revisarlo.</p><a class="btn" href="/colabora/#evento">Envía un evento</a>
<script>(function(){{var t=new Date();t.setHours(0,0,0,0);var n=0;document.querySelectorAll('.dia[data-fin]').forEach(function(s){{if(new Date(s.dataset.fin+'T23:59:59')<t){{s.remove();n++}}}});if(n){{var p=document.querySelector('.pasados');if(p)p.hidden=false}}}})();</script>''',
src(('Programa oficial Sant Nicasi, Nadal i Reis 2026-2027',PROG),('Agenda del Ajuntament de Gavà',AJ),('Fira d\'Espàrrecs de Gavà (Fem Turisme)','https://femturisme.cat/agenda/fira-d-esparrecs-de-gava'),('Festa Major de Sant Pere (Fem Turisme)','https://femturisme.cat/es/agenda/fiesta-mayor-de-sant-pere-en-gava')),
kw='agenda eventos navidad reyes cabalgata campamento bosque encantado nochevieja fin de año fiestas festa major sant pere sant joan espàrrec carnaval conciertos')
