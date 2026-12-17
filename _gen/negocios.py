# Directorio de negocios a partir de /tmp/gm-negocios.json (Google Business Profile vía OpenSEO, 16-12-2026)
import json as _j, re as _re, unicodedata as _u, urllib.parse as _up
RAW=_j.load(open(BASE+'/data/gm-negocios.json'))
def slug(s):
    s=_u.normalize('NFD',s.lower()); s=''.join(c for c in s if _u.category(c)!='Mn')
    return _re.sub(r'[^a-z0-9]+','-',s).strip('-')[:60]
SEC={ # sección: (título, ruta, icono)
 'comer':('Comer y beber','/comer-y-beber/','comer'),'dormir':('Dormir','/dormir/','dormir'),'inmo':('Inmobiliarias','/inmobiliarias/','casa'),
 'deporte':('Deportes','/deportes/','pino'),'salud':('Salud y bienestar','/salud-y-bienestar/','salud'),'tiendas':('Tiendas','/tiendas-y-servicios/','tienda'),
 'pro':('Profesionales y empresas','/profesionales/','dir'),'edu':('Educación e infancia','/educacion/','info'),'ocio':('Ocio','/ocio/','ver')}
CAT={ # categoría Google -> (nombre ES, sección)
'Mediterranean restaurant':('Restaurante mediterráneo','comer'),'Restaurant':('Restaurante','comer'),'Grill':('Brasa y barbacoa','comer'),'Bar & grill':('Bar restaurante','comer'),
'Catalonian restaurant':('Restaurante de cocina catalana','comer'),'Family restaurant':('Restaurante familiar','comer'),'Japanese restaurant':('Restaurante japonés','comer'),
'Pizza restaurant':('Pizzería','comer'),'Brasserie':('Brasserie','comer'),'Bar':('Bar','comer'),'Cafe':('Cafetería','comer'),'Espresso bar':('Cafetería y charcutería','comer'),
'Stand bar':('Chiringuito','comer'),'Bakery':('Panadería y cafetería','comer'),'Pastry shop':('Pastelería','comer'),'Ice cream shop':('Heladería','comer'),'Beach club':('Beach club','comer'),
'Hotel':('Hotel','dormir'),'Campground':('Camping','dormir'),'Holiday apartment rental':('Apartamento turístico','dormir'),'Holiday apartment':('Apartamento turístico','dormir'),
'Lodging':('Alojamiento','dormir'),'Cottage':('Casa de vacaciones','dormir'),'Vacation home rental agency':('Agencia de alquiler vacacional','dormir'),
'Real estate agency':('Agencia inmobiliaria','inmo'),'Real estate agent':('Agente inmobiliario','inmo'),'Real estate developer':('Promotora inmobiliaria','inmo'),
'Gym':('Gimnasio y club deportivo','deporte'),'Fitness center':('Centro de fitness','deporte'),'Tennis court':('Tenis y pádel','deporte'),'Tennis instructor':('Academia de tenis','deporte'),
'Sports club':('Club deportivo','deporte'),'Yoga studio':('Estudio de yoga','deporte'),'Yoga instructor':('Profesora de yoga','deporte'),'Pilates studio':('Estudio de pilates','deporte'),
'Horse riding school':('Hípica y escuela de equitación','deporte'),'Personal trainer':('Entrenadora personal','deporte'),'Skatepark':('Skatepark','deporte'),'Yacht club':('Chárter náutico','deporte'),
'Hiking area':('Rutas guiadas','deporte'),'Sports bar':('Patinaje y bar','deporte'),
'Pharmacy':('Farmacia','salud'),'Dental clinic':('Clínica dental','salud'),'Dentist':('Dentista','salud'),'Doctor':('Médico','salud'),'Chiropractor':('Quiropráctico','salud'),
'Urologist':('Urólogo','salud'),'Obstetrician-gynecologist':('Ginecólogo','salud'),'Psychotherapist':('Terapias','salud'),'Veterinarian':('Veterinario','salud'),
'Massage therapist':('Masajes','salud'),'Wellness center':('Centro de salud y bienestar','salud'),'Beauty salon':('Estética','salud'),'Beautician':('Medicina estética','salud'),
'Hairdresser':('Peluquería','salud'),'Hair salon':('Peluquería','salud'),'Health and beauty shop':('Centro de belleza','salud'),'Spa':('Spa','salud'),'Meditation instructor':('Meditación','salud'),
'Supermarket':('Supermercado','tiendas'),'Grocery store':('Alimentación','tiendas'),'Store':('Tienda','tiendas'),'General store':('Tienda','tiendas'),'Shopping mall':('Mercado','tiendas'),
'Traditional market':('Mercado','tiendas'),'Beauty product supplier':('Cosmética natural','tiendas'),'Gas station':('Gasolinera','tiendas'),'Butane gas supplier':('Butano','tiendas'),
'Architect':('Arquitectura','pro'),'Architecture firm':('Estudio de diseño y arquitectura','pro'),'Lawyer':('Abogado','pro'),'Electrician':('Electricista','pro'),'Contractor':('Reformas','pro'),
'Remodeler':('Reformas','pro'),'Property maintenance':('Mantenimiento y reformas','pro'),'Tree service':('Jardinería','pro'),'Lawn care service':('Jardinería','pro'),
'Translation service':('Traducción','pro'),'Website designer':('Diseño web e informática','pro'),'Graphic designer':('Diseño gráfico','pro'),'Wedding photographer':('Fotografía','pro'),
'DJ service':('DJ para eventos','pro'),'Event management company':('Organización de eventos','pro'),'Coworking space':('Coworking','pro'),'Auto repair shop':('Taller mecánico','pro'),
'Computer repair service':('Reparación de ordenadores','pro'),'Computer service':('Servicios informáticos','pro'),'Computer support and services':('Servicios informáticos','pro'),
'Human resource consulting':('Consultoría de RR. HH.','pro'),'Recruiter':('Selección de personal','pro'),'Business management consultant':('Consultoría','pro'),'Financial consultant':('Consultoría financiera','pro'),
'Engineering consultant':('Ingeniería','pro'),'Solar energy equipment supplier':('Energía solar','pro'),'Marketing agency':('Marketing','pro'),'Software company':('Software','pro'),
'Tour operator':('Agencia de viajes','pro'),'Air taxi':('Taxi','pro'),'Coaching center':('Coaching','pro'),'Children\'s party service':('Fiestas infantiles','edu'),'Photo booth':('Fotomatón para eventos','pro'),
'Combined primary and secondary school':('Escuela pública','edu'),'Private educational institution':('Colegio privado','edu'),'Child care agency':('Escuela infantil','edu'),
'Education center':('Centro de estimulación infantil','edu'),'Guitar instructor':('Clases de guitarra','edu'),
'Monument':('Monumento','ocio'),'Concert hall':('Eventos y música','ocio'),'Orchard':('Huertos de ocio','ocio'),'Vegetable wholesaler':('Huertos de ocio','ocio'),'Amusement park':('Parque recreativo','ocio'),
}
EXCL_T={'Les Marines Restaurant','La casa sigma de Ohio','Nada','Gava','Embajada S.M.Británica','Sweed Club','Cotxe','GAVA','Huertos de Ocio de Gavá'}
# Fichas duplicadas: el mismo negocio con dos perfiles. Se queda el de más opiniones y se redirige el otro.
MERGE={'Hotel Tropical Gavà Mar':'Playa Grande by Tropical Hotel',            # mismo hotel, mismo teléfono y dirección
 'Restaurant Tropical Beach by Singular\'s':'Restaurante Playa Grande',    # mismo restaurante, mismo teléfono y dirección
 'El Banquete Medieval':'El Castillo de las Tinieblas',                     # el espectáculo del mismo local
 'Sabàtic Gavà Mar, Barcelona, a Tribute Portfolio Hotel':'AC Hotel Gava Mar'}  # el AC Hotel pasó a llamarse Sabàtic
RENAME={'AC Hotel Gava Mar':'Sabàtic Gavà Mar (antes AC Hotel Gavà Mar)'}
REDIR={}
_best={}
for x in RAW:
    k=x['title']
    if k not in _best or (x.get('votes_count') or 0)>(_best[k].get('votes_count') or 0): _best[k]=x
BIZ=[];seen=set()
for x in RAW:
    if _best.get(x['title']) is not x:
        REDIR[slug(x['title'])+'-2']=slug(x['title']); continue
    if x['title'] in MERGE:
        REDIR[slug(x['title'])]=slug(RENAME.get(MERGE[x['title']],MERGE[x['title']])); continue
    if x['title'] in RENAME:
        REDIR[slug(x['title'])]=slug(RENAME[x['title']]); x=dict(x,title=RENAME[x['title']])
    a=x.get('address') or ''; c=x.get('category')
    if not(('08850' in a) or ('Gavà' in a)) or (x.get('latitude') or 99)>41.283: continue
    if c not in CAT or x['title'] in EXCL_T: continue
    if CAT[c][1]=='dormir' and c.startswith('Holiday') and (x.get('votes_count') or 0)<5: continue
    s=slug(x['title'])
    while s in seen: s+='-2'
    seen.add(s)
    BIZ.append(dict(x,slug=s,cat_es=CAT[c][0],sec=CAT[c][1]))
def tel(p):
    if not p: return ''
    p=p.replace('+34','');return ' '.join([p[0:3],p[3:5],p[5:7],p[7:9]]) if len(p)==9 else p
def clean_addr(a): return a.replace(', Barcelona','').replace(', Spain','').replace(', 바르셀로나','')
def fichas_cards(items):
    out=''
    for b in items:
        r=f'<span class="rt">★ {b["rating"]} · {b["votes_count"]} opiniones</span>' if b.get('rating') else ''
        out+=f'<a class="biz" href="/directorio/{b["slug"]}/"><span class="label" style="margin:0 0 4px">{b["cat_es"]}</span><b>{html.escape(b["title"])}</b><span>{html.escape(clean_addr(b.get("address") or ""))}</span>{r}</a>'
    return '<div class="grid bizg">'+out+'</div>'
def by_sec(k,sub=None):
    L=[b for b in BIZ if b['sec']==k and (sub is None or b['cat_es'] in sub)]
    return sorted(L,key=lambda b:-(b.get('votes_count') or 0))
SCHEMA_T={'Mediterranean restaurant':'Restaurant','Restaurant':'Restaurant','Catalonian restaurant':'Restaurant','Family restaurant':'Restaurant','Japanese restaurant':'Restaurant','Pizza restaurant':'Restaurant','Grill':'Restaurant','Bar & grill':'Restaurant','Brasserie':'Restaurant','Beach club':'Restaurant','Bar':'BarOrPub','Stand bar':'BarOrPub','Cafe':'CafeOrCoffeeShop','Espresso bar':'CafeOrCoffeeShop','Bakery':'Bakery','Pastry shop':'Bakery','Ice cream shop':'IceCreamShop','Hotel':'Hotel','Campground':'Campground','Holiday apartment rental':'LodgingBusiness','Pharmacy':'Pharmacy','Dental clinic':'Dentist','Dentist':'Dentist','Doctor':'Physician','Gym':'ExerciseGym','Fitness center':'ExerciseGym','Tennis court':'SportsActivityLocation','Supermarket':'GroceryStore','Grocery store':'GroceryStore','Hair salon':'HairSalon','Hairdresser':'HairSalon','Beauty salon':'BeautySalon','Spa':'DaySpa','Veterinarian':'VeterinaryCare','Lawyer':'Attorney','Electrician':'Electrician','Auto repair shop':'AutoRepair','Gas station':'GasStation','Amusement park':'AmusementPark','Real estate agency':'RealEstateAgent','Real estate agent':'RealEstateAgent'}
def ficha(b):
    path=f'/directorio/{b["slug"]}/'; st,su,_=SEC[b['sec']]
    a=clean_addr(b.get('address') or 'Gavà Mar'); ph=tel(b.get('phone')); url=b.get('url') or ''
    maps=f'https://www.google.com/maps?cid={b["cid"]}'
    dom=_re.sub(r'^https?://(www\.)?','',url).split('/')[0] if url else ''
    extra=[CAT.get(e,(None,))[0] for e in (b.get('additional_categories') or []) if e in CAT]
    extra=[e for e in dict.fromkeys(extra) if e and e!=b['cat_es']]
    rows=f'<tr><th>Categoría</th><td>{b["cat_es"]}{" · "+", ".join(extra) if extra else ""}</td></tr><tr><th>Dirección</th><td>{html.escape(a)}</td></tr>'
    if ph: rows+=f'<tr><th>Teléfono</th><td><a href="tel:{(b.get("phone") or "").replace(" ","")}">{ph}</a></td></tr>'
    if url: rows+=f'<tr><th>Web</th><td><a href="{html.escape(url)}" rel="noopener nofollow">{dom} ↗</a></td></tr>'
    if b.get('rating'): rows+=f'<tr><th>Valoración</th><td>★ {b["rating"]} de 5 en Google ({b["votes_count"]} opiniones, diciembre de 2026)</td></tr>'
    rows+=f'<tr><th>Horario</th><td>Consulta el horario actualizado en <a href="{maps}" rel="noopener">Google Maps ↗</a> o llamando al negocio.</td></tr>'
    rows+=f'<tr><th>Cómo llegar</th><td><a href="{maps}" rel="noopener">Ver en el mapa ↗</a></td></tr>'
    near=[o for o in by_sec(b['sec']) if o['slug']!=b['slug']][:4]
    ld={"@context":"https://schema.org","@type":"LocalBusiness","name":b['title'],"address":{"@type":"PostalAddress","streetAddress":a,"postalCode":"08850","addressLocality":"Gavà","addressCountry":"ES"},"geo":{"@type":"GeoCoordinates","latitude":b['latitude'],"longitude":b['longitude']}}
    ld['@type']=SCHEMA_T.get(b.get('category'),{'comer':'FoodEstablishment','dormir':'LodgingBusiness','inmo':'RealEstateAgent','deporte':'SportsActivityLocation','salud':'HealthAndBeautyBusiness','tiendas':'Store','pro':'ProfessionalService','edu':'EducationalOrganization','ocio':'TouristAttraction'}.get(b['sec'],'LocalBusiness'))
    ld['@id']=SITE+path; ld['hasMap']=maps; ld['areaServed']={"@type":"Place","name":"Gavà Mar"}
    if b.get('phone'): ld['telephone']=b['phone']
    if url: ld['url']=url; ld['sameAs']=[url]
    BC=[('Inicio','/'),('Directorio','/directorio/'),(st,su),(b['title'],path)]
    INDEX.append({'u':path,'t':b['title'],'d':b['cat_es']+' · '+a,'k':b['cat_es']+' '+b['sec']+' '+' '.join(extra)})
    body=f'''<section class="phead"><div class="w"><div class="crumbs"><a href="/">Inicio</a> › <a href="/directorio/">Directorio</a> › <a href="{su}">{st}</a></div><span class="label">{b["cat_es"]} · Gavà Mar</span><h1>{html.escape(b["title"])}</h1><p class="lead">{b["cat_es"]} en Gavà Mar, {html.escape(a.split(", 08850")[0])}.</p></div></section>
<div class="w page"><article class="prose"><h2>Ficha</h2><table class="tbl ficha">{rows}</table>
<iframe class="map" loading="lazy" title="Mapa de {html.escape(b["title"])}" src="https://maps.google.com/maps?q={b["latitude"]},{b["longitude"]}&z=16&output=embed"></iframe>
<div class="note">Datos recogidos de fuentes públicas en diciembre de 2026. ¿Es tu negocio? <a href="/anade-tu-negocio/">Completa o corrige tu ficha gratis</a>: horario, fotos, carta, idiomas…</div>
<p class="baja" style="font-size:14px;margin:-.4rem 0 1.4rem"><a href="/tu-opinion/?baja=1&amp;pagina={_up.quote(b["title"]+" — "+SITE+path)}" rel="nofollow" style="color:#5b6b75">¿Es tu negocio y prefieres no aparecer? Solicita la baja →</a></p>
{'<h2>Más en '+st+'</h2>'+fichas_cards(near) if near else ''}</article><aside class="aside">{ASIDE_STD}</aside></div>'''
    if 'ALT' in globals():
        ALT[path]={'es':path,'ca':'/ca'+path,'en':'/en'+path}; ALT['/ca'+path]=ALT[path]; ALT['/en'+path]=ALT[path]
    doc(path,f'{b["title"]} · {b["cat_es"]} en Gavà Mar | Gavà Mar Sí',f'{b["title"]}: {b["cat_es"].lower()} en Gavà Mar. Dirección, teléfono, web, valoración y mapa.',body,
        extra_head='<script type="application/ld+json">'+_j.dumps(ld,ensure_ascii=False)+'</script>'+bc_ld(BC))
    if 'ALT' in globals():
        for lg,i in (('ca',0),('en',1)):
            ct=CAT_T.get(b['cat_es'],(b['cat_es'],b['cat_es']))[i]
            ttl=f'{b["title"]} · {ct} '+('a' if lg=='ca' else 'in')+' Gavà Mar | Gavà Mar Sí'
            dsc=f'{b["title"]}: {ct.lower()} '+('a Gavà Mar. Adreça, telèfon, web, valoració i mapa.' if lg=='ca' else 'in Gavà Mar. Address, phone, website, rating and map.')
            st2=SEC_T.get(st,(st,st))[i]
            bc2=[({'ca':'Inici','en':'Home'}[lg],HOMES[lg]),({'ca':'Directori','en':'Directory'}[lg],'/directorio/'),(st2,su),(b['title'],'/'+lg+path)]
            doc('/'+lg+path,ttl,dsc,ficha_tr(body,lg),lang=lg,extra_head='<script type="application/ld+json">'+_j.dumps(ld,ensure_ascii=False)+'</script>'+bc_ld(bc2))
            TINDEX.append({'u':'/'+lg+path,'t':b['title'],'d':ct+' · '+a,'k':ct+' '+b['cat_es'],'l':lg})
