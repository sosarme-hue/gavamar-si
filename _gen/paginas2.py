# --- Páginas nuevas: playas con ficha, deportes, inmobiliarias, secciones del directorio, historia ampliada y blog
def drop(path):
    PAGES[:]=[p for p in PAGES if p[0]!=path]; INDEX[:]=[i for i in INDEX if i['u']!=path]
def add_to(path,extra):
    for i,p in enumerate(PAGES):
        if p[0]==path: PAGES[i]=p[:5]+(p[5]+extra,)+p[6:]
IMG=lambda f,alt:f'<img class="ph-img" src="/img/{f}" alt="{alt}" loading="lazy">'
# ===== PLAYAS
drop('/playas/')
PLAYAS=[
('platja-de-gava','Platja de Gavà','La playa principal de Gavà Mar','pasarela-dunas.webp',[
 ('Municipio','Gavà (Baix Llobregat)'),('Longitud','2.700 m'),('Anchura media','61 m'),('Arena','Grano medio, pendiente moderada'),('Orientación','Sur-sudeste'),
 ('Límites','De la riera dels Canyars (límite con Castelldefels) a la calle Llançà, donde empieza la Platja de l’Estany'),('Entorno','Urbano-natural: dunas, pinar y paseo marítimo de casi 2 km'),
 ('Distintivos','Bandera Azul · Compromiso por la sostenibilidad Biosphere (2018) · Q de Calidad Turística y Ecoplayas, según el Ayuntamiento'),
 ('Calidad del agua','Excelente en los controles quincenales de la ACA durante la temporada de baño'),
 ('Servicios','Socorrismo, duchas, lavapiés, rampas, silla anfibia, áreas de juego infantil, biblioplaya, chiringuitos y aparcamiento'),
 ('Perros','Espacio de unos 1.000 m² entre las calles Vandellós y Tamarit, de 8.30 a 20.30 h en temporada (consulta las fechas de cada año)'),
 ('Arte','«La Vela», escultura de Antoni Roselló al final de la avenida del Mar'),('Cómo llegar','Bus L94, L95 y GA2 (avenida Europa). Aparcamientos en la calle Premià y la avenida Europa')],
 '<p>Es la playa de la «Pineda»: el pinar llega desde la autovía casi hasta la arena. Aquí se hizo el primer proyecto de recuperación de dunas del área metropolitana de Barcelona, y el paseo marítimo, de Imma Jansana, ganó el premio FAD de arquitectura exterior. Ancha, tranquila entre semana y muy familiar.</p>'),
('platja-de-l-estany','Platja de l’Estany','La playa más natural de Gavà','dunas-gava-mar.webp',[
 ('Municipio','Gavà'),('Longitud','270 m'),('Anchura media','55 m'),('Arena','Grano medio, pendiente moderada'),('Límites','Entre la calle Llançà y el canal de la Murtra, frontera con Viladecans'),
 ('Protección','Dentro de la Reserva Natural del Delta del Llobregat y de la red Natura 2000'),('Calidad del agua','Excelente según la ACA'),
 ('Servicios','Socorrismo, duchas, accesos adaptados, actividades náuticas y alquiler de sombrillas en temporada'),('Junto a','El último camping de primera línea que queda en el delta del Llobregat')],
 '<p>Pequeña y salvaje, al lado de l’Estany de la Murtra. Ideal para quien busca menos gente y paisaje de delta: dunas, carrizo y aves.</p>'),
('platja-de-la-murtra','Platja de la Murtra','Vecina, ya en Viladecans','platja-murtra.webp',[
 ('Municipio','Viladecans'),('Ubicación','Al este del canal de la Murtra, junto al Estany de la Murtra'),('Entorno','Natural, en el delta del Llobregat'),('Servicios','Chiringuitos y aparcamiento en temporada'),('Cómo llegar','Por la autovía de Castelldefels (C-31), desvío de la Murtra')],
 '<p>La continuación natural de la playa de Gavà hacia el aeropuerto. Ambiente tranquilo, con chiringuitos de temporada.</p>'),
('platja-de-les-filipines','Platja de les Filipines','Viento, kitesurf y espacio protegido','platja-filipines-senal.webp',[
 ('Municipio','Viladecans'),('Entorno','Junto a los espacios naturales del Remolar-Filipines, en el delta del Llobregat'),('Deportes','Muy popular para windsurf y kitesurf'),('Otros','Tiene una zona naturista'),('Cómo llegar','C-31, desvío Viladecans playa; aparcamiento de temporada')],
 '<p>Para los amantes del viento y de la observación de aves. Respeta las zonas protegidas y la señalización.</p>'),
('platja-de-castelldefels','Playa de Castelldefels','Cinco kilómetros más hacia el Garraf','playa-castelldefels.webp',[
 ('Municipio','Castelldefels'),('Ubicación','Al oeste de la riera dels Canyars, continuación de la playa de Gavà'),('Entorno','Urbana, con paseo marítimo y mucha oferta de restaurantes'),('Más información','<a href="https://castelldefels.si/">castelldefels.si ↗</a>')],
 '<p>Si sigues el paseo hacia el oeste, entras en Castelldefels sin darte cuenta. Más ambiente, más chiringuitos y el Port Ginesta al final.</p>')]
cards=''
for s,n,sub,img,rows,txt in PLAYAS:
    path=f'/playas/{s}/'; tb='<table class="tbl ficha">'+''.join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a,b in rows)+'</table>'
    page(path,'Playas',f'{n}: ficha completa, servicios y cómo llegar | Gavà Mar Sí',n,sub+'. Ficha completa con medidas, servicios, distintivos y accesos.',
      (IMG(img,n) if img else '')+txt+'<h2>Ficha de la playa</h2>'+tb+'<div class="note">Banderas: verde, baño libre · amarilla, precaución · roja, prohibido bañarse. En temporada, atiende siempre al personal de socorrismo.</div>',
      src(('Playas de Gavà (AMB)',AMB),('Platja de Gavà (Viquipèdia)','https://ca.wikipedia.org/wiki/Platja_de_Gav%C3%A0'),('Ajuntament de Gavà',AJ)),kw='playa platja beach '+n.lower(),crumb='<a href="/playas/">Playas</a> › '+n)
    ph=f'<div class="ph"><img src="/img/{img}" alt="" loading="lazy"></div>' if img else f'<div class="ph">{svg("playa")}</div>'
    cards+=f'<a class="card" href="{path}">{ph}<div class="bd"><h3>{n}</h3><p>{sub}</p></div></a>'
page('/playas/','Playas','Playas de Gavà Mar y alrededores: fichas completas | Gavà Mar Sí','Las playas de <i>Gavà Mar</i>',
'Unos cuatro kilómetros de arena entre dunas y pinos, y a cada lado playas vecinas con carácter propio. Elige la tuya.',
'<div class="grid">'+cards+'''</div><h2>Lo que hay que saber</h2><ul><li>Temporada de baño con socorrismo: aproximadamente de junio a septiembre.</li><li>Respeta las dunas: entra solo por los accesos y pasarelas.</li><li>Zona para perros en temporada en la Platja de Gavà (entre las calles Vandellós y Tamarit).</li><li>Uso regulado por la Ordenanza municipal de uso de la playa de Gavà.</li></ul>''',
src(('Playas de Gavà (AMB)',AMB),('Perfil de la playa (ACA)','https://info.aca.gencat.cat/ca/aca/informacio/platgescat/perfils-platges/08089C.pdf')),kw='playas platges beaches bañarse perros socorrismo bandera azul')
# ===== DEPORTES
page('/deportes/','Deportes','Deportes en Gavà Mar: playa, tenis, pádel, hípica, yoga y más | Gavà Mar Sí','Deportes en <i>Gavà Mar</i>',
'El paseo, la arena y el viento convierten Gavà Mar en un gimnasio al aire libre. Y además hay clubes de tenis y pádel, hípica, gimnasios y estudios de yoga y pilates.',
IMG('pasarela-atardecer.webp','Pasarela de madera en la playa de Gavà al atardecer')+'''<h2>Al aire libre</h2><div class="grid g2">
<div class="panel"><h3>Correr y caminar</h3><p>Casi 2 km de paseo marítimo llano entre dunas, que continúa hacia Castelldefels.</p></div>
<div class="panel"><h3>Bici y patines</h3><p>Carril bici del litoral y zona de roller junto a la playa. Hay aparcamiento Bicibox junto al Monumento de la Vela.</p></div>
<div class="panel"><h3>Deportes de playa</h3><p>Vóley playa, pádel surf y baño. En las playas de Viladecans (Filipines), windsurf y kitesurf.</p></div>
<div class="panel"><h3>Calistenia y skate</h3><p>Parque de calistenia en la calle Tellinaires y skatepark en Gavà Mar.</p></div></div>
<h2>Clubes, gimnasios y escuelas</h2>'''+fichas_cards(by_sec('deporte')),
src(('Ajuntament de Gavà · Esports',AJ)),kw='deportes deporte tenis padel pádel gimnasio yoga pilates hipica caballos bici correr kitesurf surf calistenia skate')
# ===== INMOBILIARIAS
page('/inmobiliarias/','Inmobiliarias','Inmobiliarias en Gavà Mar: agencias y agentes | Gavà Mar Sí','Inmobiliarias en <i>Gavà Mar</i>',
'Agencias para comprar, vender o alquilar en Gavà Mar, casi todas en la avenida del Mar. Fichas con dirección, teléfono y web.',
'''<h2>Consejos antes de firmar</h2><ul><li>Comprueba que la agencia esté inscrita en el Registro de Agentes Inmobiliarios de Cataluña (AICAT).</li><li>Pide la cédula de habitabilidad y el certificado energético.</li><li>En alquiler, la fianza se deposita en el INCASÒL.</li><li>Para vivienda protegida y ayudas: servicios municipales de vivienda.</li></ul><h2>Agencias</h2>'''+fichas_cards(by_sec('inmo')),
src(('Registro de agentes inmobiliarios (Generalitat)','https://habitatge.gencat.cat/'),('Gavà Habitatge','https://www.gavahabitatge.cat/')),kw='inmobiliaria inmobiliarias pisos casas comprar vender alquilar alquiler vivienda agencia')
# ===== SECCIONES DEL DIRECTORIO
page('/salud-y-bienestar/','Directorio','Salud, belleza y bienestar en Gavà Mar | Gavà Mar Sí','Salud y <i>bienestar</i>','Farmacias, dentistas, médicos, veterinarios, peluquerías, estética, masajes y spa en Gavà Mar.',
'<p>Para urgencias y centros públicos, mira <a href="/salud/">Salud y farmacias</a>.</p>'+fichas_cards(by_sec('salud')),kw='farmacia dentista medico veterinario peluqueria estetica masaje spa belleza')
page('/profesionales/','Directorio','Profesionales y empresas de Gavà Mar | Gavà Mar Sí','Profesionales y <i>empresas</i>','Arquitectos, reformas, informática, jardinería, abogados, consultoras, traductores, fotógrafos y más, con sede en Gavà Mar.',
fichas_cards(by_sec('pro')),kw='profesionales empresas arquitecto abogado reformas electricista informatica jardineria taller taxi traduccion fotografo coworking')
page('/educacion/','Directorio','Escuelas y educación en Gavà Mar | Gavà Mar Sí','Educación e <i>infancia</i>','Escuelas, escuela infantil, actividades para niños y clases en Gavà Mar.',
'<p>La preinscripción escolar se hace cada primavera en la web del Departament d’Educació.</p>'+fichas_cards(by_sec('edu')),kw='escuela colegio instituto guarderia escuela infantil niños clases british')
page('/ocio/','Directorio','Ocio en Gavà Mar | Gavà Mar Sí','Ocio en <i>Gavà Mar</i>','Monumentos, huertos de ocio, música y planes diferentes en el barrio.',fichas_cards(by_sec('ocio')),kw='ocio planes huertos monumento musica')
add_to('/comer-y-beber/','<h2>Restaurantes, chiringuitos y cafés</h2>'+fichas_cards(by_sec('comer')))
add_to('/dormir/','<h2>Alojamientos en Gavà Mar</h2>'+fichas_cards(by_sec('dormir')))
add_to('/tiendas-y-servicios/','<h2>Tiendas</h2>'+fichas_cards(by_sec('tiendas'))+'<p>Más servicios en <a href="/profesionales/">Profesionales</a>, <a href="/salud-y-bienestar/">Salud y bienestar</a> e <a href="/inmobiliarias/">Inmobiliarias</a>.</p>')
drop('/directorio/')
secs=''.join(f'<a class="plan" href="{u}"><b>{t} →</b><span>{len(by_sec(k))} fichas</span></a>' for k,(t,u,_) in SEC.items())
page('/directorio/','Directorio','Directorio de negocios de Gavà Mar | Gavà Mar Sí','Directorio de <i>Gavà Mar</i>',
f'{len(BIZ)} negocios y profesionales del barrio, cada uno con su ficha: dirección, teléfono, web, valoración y mapa.',
'<div class="grid g4">'+secs+'</div><div class="note ok" style="margin-top:22px">¿Falta tu negocio o quieres completar tu ficha con horario, fotos y carta? <a href="/anade-tu-negocio/">Es gratis</a>.</div>'+''.join(f'<h2 id="{k}">{t}</h2>'+fichas_cards(by_sec(k)) for k,(t,u,_) in SEC.items()),
kw='directorio negocios fichas listado empresas comercios')
