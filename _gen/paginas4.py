# ===== TRANSPORTE
drop('/moverse/')
def find(pred): return [b for b in RAW if pred(b)]
STOPS=sorted({b['title'] for b in RAW if b.get('category') in ('Bus stop','Transport hub') and '08850' in (b.get('address') or '')})
stops_html='<div class="tagrow">'+''.join(f'<a href="https://www.google.com/maps/search/?api=1&query={html.escape(s).replace(" ","+")}+Gav%C3%A0+parada+bus" rel="noopener">{html.escape(s)}</a>' for s in STOPS)+'</div>'
def mini(items):
    return '<table class="tbl"><tr><th>Nombre</th><th>Dirección</th><th>Teléfono</th></tr>'+''.join(f'<tr><td><a href="https://www.google.com/maps?cid={b["cid"]}" rel="noopener">{html.escape(b["title"])}</a></td><td>{html.escape(clean_addr(b.get("address") or ""))}</td><td>{tel(b.get("phone"))}</td></tr>' for b in items)+'</table>'
PARK=find(lambda b:b.get('category') in ('Parking lot','Public parking space','Airport parking lot') and ('08850' in (b.get('address') or '')))
EV=find(lambda b:b.get('category')=='Electric vehicle charging station' and '08850' in (b.get('address') or ''))
GAS=find(lambda b:b.get('category')=='Gas station')
TAXI=[b for b in BIZ if b['cat_es']=='Taxi']
HIFE=find(lambda b:'Hife' in b['title'])
page('/moverse/','Transporte','Transporte en Gavà Mar: autobuses, paradas, tren, aeropuerto, taxi y aparcamientos | Gavà Mar Sí','Transporte y <i>movilidad</i>',
'Gavà Mar no tiene tren, pero sí varias líneas de bus hacia Barcelona, el aeropuerto y Castelldefels. Aquí tienes las líneas, las paradas del barrio, los aparcamientos y los puntos de recarga.',
f'''<div class="toc"><b>En esta página:</b> <a href="#bus">Autobús</a><a href="#paradas">Paradas</a><a href="#noche">Bus nocturno</a><a href="#aeropuerto">Aeropuerto</a><a href="#tren">Tren</a><a href="#taxi">Taxi</a><a href="#coche">Coche y aparcar</a><a href="#bici">Bici</a></div>
<h2 id="bus">Líneas de autobús</h2><table class="tbl"><tr><th>Línea</th><th>Recorrido</th><th>En Gavà Mar</th></tr>
<tr><td><b>L95</b></td><td>Barcelona (Ronda Universitat, junto a plaça Catalunya) – L’Hospitalet – El Prat – Gavà – Castelldefels</td><td>Avenida Europa. Unos 40 min hasta Barcelona.</td></tr>
<tr><td><b>L94</b></td><td>Barcelona – L’Hospitalet – El Prat – Gavà Mar – Castelldefels</td><td>Avenida Europa (La Pava). Refuerzos los fines de semana y festivos de verano.</td></tr>
<tr><td><b>L77</b></td><td>Sant Feliu de Llobregat – Sant Boi – El Prat – Aeropuerto (T1) – Gavà Mar</td><td><b>La más útil desde el aeropuerto:</b> sale de la T1 en dirección Gavà Mar.</td></tr>
<tr><td><b>L99</b></td><td>Aeropuerto (T1) – Viladecans – Gavà – Castelldefels</td><td>Va por los centros urbanos, no por el barrio: consulta la parada más cercana antes de usarla para llegar a Gavà Mar.</td></tr>
<tr><td><b>L97</b></td><td>Barcelona (Maria Cristina) – Castelldefels</td><td>Por la autovía de Castelldefels.</td></tr>
<tr><td><b>GA2</b></td><td>Bus urbano de Gavà: Ca n’Espinós – centro – Gavà Mar</td><td>Avenida del Mar y avenida Europa, final en Av. Europa / Premià.</td></tr></table>
<p>Los recorridos, horarios y frecuencias cambian según la temporada. Consúltalos siempre en <a href="{AMBBUS}" rel="noopener">AMB ↗</a> o en la app AMB Mobilitat.</p>
<h2 id="paradas">Paradas de bus en Gavà Mar</h2><p>Estas son las paradas del barrio. Pulsa una para verla en el mapa.</p>{stops_html}
<h2 id="noche">Bus nocturno</h2><p>La línea <b>N16</b> une Barcelona (plaça Catalunya), L’Hospitalet, Viladecans, Gavà y Castelldefels por la noche. Comprueba horarios y paradas en AMB.</p>
<h2 id="aeropuerto">Aeropuerto de Barcelona-El Prat</h2><p>Está a unos 10 minutos en coche o taxi por la C-31. En bus, la opción directa es la <b>L77</b>, que sale de la T1 en dirección Gavà Mar (<a href="https://www.ambmobilitat.cat/Principales/DatosParada.aspx?CodParada=109197&amp;cerca=1" rel="noopener">parada de la T1 ↗</a>). Todas las líneas y horarios del aeropuerto, en la <a href="https://www.ambmobilitat.cat/Principales/Aeropuerto.aspx?idioma=2" rel="noopener">información oficial de AMB ↗</a>. En la C-31, a la altura de Gavà Mar, hay paradas de las lanzaderas de Hife hacia el aeropuerto.</p>{mini(HIFE) if HIFE else ''}
<h2 id="tren">Tren</h2><p>La estación de Rodalies más cercana es la de Gavà (línea R2 Sud), en el centro del municipio. Desde allí, el bus GA2 baja hasta la playa. También puedes usar la estación de Castelldefels.</p>
<h2 id="taxi">Taxi</h2><p>Hay taxis en la parada de la estación de Gavà y por teléfono.</p>{mini(TAXI) if TAXI else ''}
<h2 id="coche">Coche y aparcamientos</h2><p>Por la C-31 (autovía de Castelldefels), salidas de Gavà Mar, o por la C-32. En verano el aparcamiento se llena pronto: llega temprano y no aparques en los accesos ni en las dunas.</p>{mini(PARK)}
<h3>Gasolineras</h3>{mini(GAS)}<h3>Puntos de recarga eléctrica</h3>{mini(EV)}
<h2 id="bici">Bici y a pie</h2><p>El carril bici del litoral recorre el paseo marítimo y enlaza con Castelldefels. Hay aparcamientos para bicis junto a la playa y un Bicibox junto al Monumento de la Vela (calle Tellinaires). Todo el barrio es llano.</p>''',
src(('Autobús metropolitano (AMB)',AMBBUS),('Rodalies de Catalunya','https://rodalies.gencat.cat/'),('Aeropuerto de Barcelona-El Prat (Aena)','https://www.aena.es/es/josep-tarradellas-barcelona-el-prat.html')),
kw='transporte transportes bus autobus l94 l95 l97 l99 ga2 n16 nocturno paradas tren rodalies r2 aeropuerto hife taxi coche aparcar parking gasolinera recarga electrica bici')
# ===== SALUD Y CENTROS SANITARIOS
drop('/salud/')
PHARM=[b for b in BIZ if b['cat_es']=='Farmacia']
CLIN=[b for b in BIZ if b['sec']=='salud' and b['cat_es'] in ('Clínica dental','Dentista','Médico','Quiropráctico','Urólogo','Ginecólogo','Centro de salud y bienestar','Veterinario','Medicina estética')]
page('/salud/','Salud','Centros sanitarios y farmacias de guardia en Gavà Mar | Gavà Mar Sí','Centros sanitarios y <i>farmacias</i>',
'Urgencias, hospital de referencia, centros de atención primaria, farmacias del barrio y de guardia, y clínicas privadas de Gavà Mar.',
f'''<div class="guardbox" id="guardia-hoy"><h2>💊 Farmacia de guardia hoy en Gavà</h2><p>El turno cambia cada día. El único listado oficial y actualizado es el del Col·legi de Farmacèutics de Barcelona (Farmaguia), que es el que enlaza el propio Ajuntament de Gavà. Pulsa el botón, elige «Farmacias de guardia» y busca Gavà: verás la farmacia abierta más cercana, con su dirección y teléfono.</p><p><a class="btn big" href="https://www.farmaguia.net/" rel="noopener">Ver la farmacia de guardia en Farmaguia ↗</a> <a class="btn" href="https://www.cofb.org/es/que-oferim/ciutadans/farmacies-obertes/" rel="noopener" style="margin-left:6px">Farmacias abiertas (COFB) ↗</a></p><p class="small">De noche o si dudas: <b>061 Salut Respon</b>, gratis y 24 horas. Urgencias: <b>112</b>.</p></div><div class="toc"><b>En esta página:</b> <a href="#urgencias">Urgencias</a><a href="#hospital">Hospitales</a><a href="#cap">Atención primaria</a><a href="#guardia">Farmacias</a><a href="#clinicas">Clínicas privadas</a></div>
<h2 id="urgencias">Urgencias</h2><table class="tbl"><tr><td><b>112</b></td><td>Emergencias: ambulancia, bomberos, policía. Gratuito, 24 horas.</td></tr><tr><td><b>061</b></td><td>Salut Respon: consultas sanitarias y orientación, 24 horas.</td></tr><tr><td><b>Socorrismo</b></td><td>En temporada de baño, puestos de socorro en la playa.</td></tr></table>
<h2 id="hospital">Hospitales de referencia</h2><table class="tbl"><tr><th>Centro</th><th>Qué es</th></tr>
<tr><td><b>Hospital de Viladecans</b><br><small>Viladecans</small></td><td>Hospital general básico del ICS para Gavà, Castelldefels, Viladecans, Begues y Sant Climent. Urgencias 24 h. <a href="https://www.google.com/maps/search/?api=1&query=Hospital+de+Viladecans" rel="noopener">Mapa ↗</a></td></tr>
<tr><td><b>Hospital Universitari de Bellvitge</b><br><small>L’Hospitalet de Llobregat</small></td><td>Hospital de alta complejidad de referencia. <a href="https://www.google.com/maps/search/?api=1&query=Hospital+Universitari+de+Bellvitge" rel="noopener">Mapa ↗</a></td></tr></table>
<h2 id="cap">Atención primaria (CAP)</h2><p>Gavà tiene varios centros de atención primaria. Uno de ellos es el <b>CAP Gavà 1</b> (Riera de Sant Llorenç, s/n). Tu centro asignado figura en tu tarjeta sanitaria y en <a href="https://lamevasalut.gencat.cat/" rel="noopener">La Meva Salut</a>, donde también puedes pedir cita o hacer una consulta en línea.</p>
<div class="note">Gavà Mar tuvo un consultorio en el centro cívico de la calle Tellinaires, 55, que cerró en 2011. Su reapertura es una reivindicación vecinal. Si cambia, lo publicaremos aquí.</div>
<h2 id="guardia">Farmacias</h2><h3>En Gavà Mar</h3>{fichas_cards(PHARM)}
<p>La farmacia de guardia de hoy está en el recuadro del principio de esta página.</p>
<h2 id="clinicas">Clínicas y consultas privadas en Gavà Mar</h2>{fichas_cards(CLIN)}<p>Más en <a href="/salud-y-bienestar/">Salud y bienestar</a>: fisioterapia, masajes, estética y peluquerías.</p>
<div class="note">Esta página es informativa. Ante una urgencia, llama al 112.</div>''',
src(('La Meva Salut','https://lamevasalut.gencat.cat/'),('Farmacias de guardia (COF Barcelona)','https://www.farmaguia.net/'),('Canal Salut','https://canalsalut.gencat.cat/'),('Gerència Bellvitge i Viladecans (ICS)','https://bellvitgehospital.cat/')),
kw='salud centros sanitarios hospital viladecans bellvitge cap ambulatorio consultorio urgencias 112 061 farmacia guardia clinica dentista medico')
# ===== EL TIEMPO
page('/el-tiempo/','El tiempo','El tiempo en Gavà Mar: previsión, estado del mar y temperatura del agua | Gavà Mar Sí','El tiempo en <i>Gavà Mar</i>',
'Previsión para los próximos días, hora a hora, estado del mar, temperatura del agua, índice UV y horas de sol, actualizada al momento.',
'''<h2>Ahora y próximos días</h2><div id="wx" class="wx wx7" data-l="es" data-days="7"><div class="now" style="grid-column:1/-1">Cargando la previsión…</div></div>
<h2>Hora a hora (próximas 24 h)</h2><div id="wxh" class="wxh"></div>
<h2>Estado del mar</h2><div id="mar" class="wx"></div>
<h2>Sol y UV</h2><div id="sol" class="wx"></div>
<p style="font-size:13px">Datos de <a href="https://open-meteo.com/" rel="noopener">Open-Meteo</a> (modelos meteorológicos y marinos), sin cookies. Para avisos oficiales, consulta <a href="https://www.meteo.cat/prediccio/municipal/080898" rel="noopener">Meteocat ↗</a>. Banderas y estado del agua en la playa: puestos de socorro y <a href="'''+AMB+'''" rel="noopener">AMB ↗</a>.</p>
<h2>El clima de Gavà Mar</h2><p>Mediterráneo suave. Los inviernos son templados, con pocas heladas gracias al mar. Los veranos son calurosos y húmedos, con brisa marina por la tarde. Las lluvias se concentran en otoño, a veces en forma de tormentas intensas. El agua del mar suele pasar de 20 °C a finales de junio y alcanza sus máximos en agosto.</p>''',
kw='tiempo meteo prevision lluvia temperatura mar olas agua uv sol clima viento')
add_to('/informacion-practica/','<p><a class="btn" href="/el-tiempo/">Previsión completa y estado del mar →</a></p>')
