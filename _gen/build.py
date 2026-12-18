import os, json, shutil, html
import os as _os, tempfile as _tf
BASE=_os.path.dirname(_os.path.abspath(__file__)); ROOT=_os.path.dirname(BASE)
OUT=_tf.mkdtemp(prefix='gavamar-')+'/site'
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT+'/assets',exist_ok=True)
shutil.copy(BASE+'/estilo.css',OUT+'/assets/estilo.css'); shutil.copy(BASE+'/guia.js',OUT+'/assets/guia.js'); shutil.copy(BASE+'/enviar-negocio.php',OUT+'/enviar-negocio.php')
shutil.copytree(BASE+'/img',OUT+'/img')
SITE='https://gavamar.si'; AJ='https://www.gavaciutat.cat/'
AMB='https://www.amb.cat/en/web/territori/espai-public/platges/consulta-de-platges/detall/-/platja/platges-de-gava/452113/11656'
AMBBUS='https://www.amb.cat/s/web/mobilitat/mobilitat.html'
MAIL='info@guias.ai'
LOGO='<svg width="44" height="44" viewBox="0 0 50 50" aria-hidden="true"><path d="M3 41q11-9 22-5t22-2" fill="none" stroke="#d9a25c" stroke-width="3.4" stroke-linecap="round"/><path d="M21 37q4-7 3-16" fill="none" stroke="#7a4a2a" stroke-width="3" stroke-linecap="round"/><path d="M23 22q-3-7 -10-6q-9 1-9 6q0 3 6 3q4 3 9 0q4 2 6-3z M23 21q2-9 12-9q11 1 11 7q0 4-6 4q-4 3-9 0q-5 2-8-2z" fill="#0b6e5f"/><path d="M2 47q6-4 12 0t12 0t12 0t10 0" fill="none" stroke="#0a6d8c" stroke-width="3" stroke-linecap="round"/></svg>'
IC={ # iconos lineales 24x24
'playa':'M2 17q3-3 6 0t6 0t7 0M2 21q3-3 6 0t6 0t7 0M5 13a7 7 0 1 1 14 0M12 1v2',
'comer':'M4 2v7q3 4 6 0V2M7 2v20M19 22V2q-6 4-5 12h5',
'dormir':'M2 20V5m0 12h20v3m0-3v-6H10v6M5 11a2 2 0 1 0 4 0a2 2 0 1 0-4 0',
'pino':'M12 22V13M4 20l5-8H6l6-10 6 10h-3l5 8z',
'tienda':'M3 9l2-6h14l2 6q-2 5-6 1-3 4-6 0-4 4-6-1M5 12v9h14v-9M10 21v-6h4v6',
'agenda':'M4 5h16v15H4zM8 2v6m8-6v6M4 10h16M8 15h3',
'bus':'M4 18V5q0-2 3-2h10q3 0 3 2v13zM4 12h16M7 18v3m10-3v3M7 15h1m8 0h1',
'casa':'M2 11l10-9 10 9M5 10v11h14V10M10 21v-7h4v7',
'salud':'M9 3h6v6h6v6h-6v6H9v-6H3V9h6z',
'historia':'M4 21h16M6 21V10m4 11V10m4 11V10m4 11V10M3 10l9-7 9 7z',
'ver':'M12 22Q-3 5 12 2q15 3 0 20M9 10a3 3 0 1 0 6 0a3 3 0 1 0-6 0',
'dir':'M4 4h16v16H4zM8 9h8M8 13h8M8 17h5',
'info':'M12 22a10 10 0 1 1 0-20a10 10 0 0 1 0 20M12 11v6M12 7v1',
}
def svg(k): return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="'+IC[k]+'"/></svg>'

MENU=[('Descubrir','/visitar/',[('Qué ver','/visitar/'),('Playas','/playas/'),('Naturaleza','/naturaleza/'),('Historia','/historia/'),('Gavà Mar en un día','/gava-mar-en-un-dia/')]),
('Comer y dormir','/comer-y-beber/',[('Restaurantes y terrazas','/comer-y-beber/'),('Hoteles','/dormir/'),('Apartamentos','/dormir/#apartamentos')]),
('Planes','/experiencias/',[('Experiencias destacadas','/experiencias/'),('Agenda','/agenda/'),('Deportes','/deportes/'),('Ocio','/ocio/'),('Paseos y excursiones','/experiencias/paseos-entre-dunas/')]),
('Servicios','/salud/',[('Salud','/salud/'),('Farmacia de guardia','/salud/#guardia-hoy'),('Transporte','/moverse/'),('Educación','/educacion/'),('El tiempo','/el-tiempo/'),('Información práctica','/informacion-practica/')]),
('Vivir aquí','/vivir-en-gava-mar/',[('Vivir en Gavà Mar','/vivir-en-gava-mar/'),('Inmobiliarias','/inmobiliarias/'),('Profesionales','/profesionales/'),('Comercios','/tiendas-y-servicios/')]),
('Directorio','/directorio/',[]),
('Blog','/blog/',[])]
MENU_T={'Descubrir':('Descobrir','Discover'),'Qué ver':('Què veure','What to see'),'Playas':('Platges','Beaches'),'Naturaleza':('Natura','Nature'),'Historia':('Història','History'),'Gavà Mar en un día':('Gavà Mar en un dia','Gavà Mar in a day'),
'Comer y dormir':('Menjar i dormir','Eat & stay'),'Restaurantes y terrazas':('Restaurants i terrasses','Restaurants & terraces'),'Hoteles':('Hotels','Hotels'),'Apartamentos':('Apartaments','Apartments'),
'Planes':('Plans','Things to do'),'Experiencias destacadas':('Experiències destacades','Featured experiences'),'Agenda':('Agenda','What’s on'),'Deportes':('Esports','Sports'),'Ocio':('Lleure','Leisure'),'Paseos y excursiones':('Passejades i excursions','Walks & trips'),
'Servicios':('Serveis','Services'),'Salud':('Salut','Health'),'Farmacia de guardia':('Farmàcia de guàrdia','Pharmacy on duty'),'Transporte':('Transport','Transport'),'Educación':('Educació','Education'),'El tiempo':('El temps','Weather'),'Información práctica':('Informació pràctica','Practical info'),
'Vivir aquí':('Viure-hi','Living here'),'Vivir en Gavà Mar':('Viure a Gavà Mar','Living in Gavà Mar'),'Inmobiliarias':('Immobiliàries','Real estate'),'Profesionales':('Professionals','Professionals'),'Comercios':('Comerços','Shops'),
'Directorio':('Directori','Directory'),'Blog':('Blog','Blog')}
def _lkx(u,lang):
    a=ALT.get(u.split('#')[0]) if 'ALT' in globals() else None
    return (a[lang]+('#'+u.split('#')[1] if '#' in u else '')) if a and lang in a else u
def _mt(n,lang): return n if lang=='es' else MENU_T.get(n,(n,n))[0 if lang=='ca' else 1]
NAV=[(n,u) for _,_,subs in MENU for n,u in subs]+[(n,u) for n,u,subs in MENU if not subs]
SIS=[('Castelldefels','castelldefels'),('Sitges','sitges'),('Vilanova i la Geltrú','vilanova'),('Garraf','garraf'),('Sant Pere de Ribes','santperederibes'),('Sant Cugat del Vallès','santcugat'),('Vilafranca del Penedès','vilafranca'),('Calafell','calafell'),('Salou','salou'),('Cadaqués','cadaques'),('Eivissa','eivissa')]
INDEX=[]

T={'es':dict(sub='La guía ciudadana de Gavà Mar',biz='Para empresas',add='Añade tu negocio',menu='Menú',
  netT='Esta guía forma parte de Guias.ai',netP='Guías locales independientes y servicios digitales para negocios.',netB='Servicios para empresas',netL='Otras guías de la red',
  fP='Web independiente y ciudadana. No es la web del Ajuntament: la información oficial está en gavaciutat.cat.',who='Quiénes somos →',
  c1='La guía',c2='Participa',c3='Legal',
  l2=[('Tu opinión','/tu-opinion/'),('Añade tu negocio','/anade-tu-negocio/'),('Envía un evento','/colabora/#evento'),('Normas de la comunidad','/normas/'),('Colabora con el proyecto','/colabora/')],
  l3=[('Aviso legal','/aviso-legal/'),('Privacidad','/politica-de-privacidad/'),('Cookies','/politica-de-cookies/'),('Créditos de las fotos','/creditos-de-las-fotos/')],
  cr='Contenido bajo licencia CC BY-NC 4.0 salvo indicación. Datos orientativos: confirma siempre en las fuentes oficiales.'),
 'ca':dict(sub='La guia ciutadana de Gavà Mar',biz='Per a empreses',add='Afegeix el teu negoci',menu='Menú',
  netT='Aquesta guia forma part de Guias.ai',netP='Guies locals independents i serveis digitals per a negocis.',netB='Serveis per a empreses',netL='Altres guies de la xarxa',
  fP='Web independent i ciutadana. No és la web de l’Ajuntament: la informació oficial és a gavaciutat.cat.',who='Qui som →',c1='La guia',c2='Participa',c3='Legal',
  l2=[('La teva opinió','/tu-opinion/'),('Afegeix el teu negoci','/anade-tu-negocio/'),('Col·labora','/colabora/')],
  l3=[('Avís legal','/aviso-legal/'),('Privacitat','/politica-de-privacidad/'),('Galetes','/politica-de-cookies/')],
  cr='Contingut sota llicència CC BY-NC 4.0 llevat d’indicació. Dades orientatives: confirma-les sempre a les fonts oficials.'),
 'en':dict(sub='The local guide to Gavà Mar',biz='For businesses',add='List your business',menu='Menu',
  netT='This guide is part of Guias.ai',netP='Independent local guides and digital services for businesses.',netB='Business services',netL='Other guides in the network',
  fP='An independent community website, not the Town Council’s. Official information: gavaciutat.cat.',who='About us →',c1='The guide',c2='Get involved',c3='Legal',
  l2=[('Your feedback','/tu-opinion/'),('List your business','/anade-tu-negocio/'),('Contribute','/colabora/')],
  l3=[('Legal notice','/aviso-legal/'),('Privacy','/politica-de-privacidad/'),('Cookies','/politica-de-cookies/')],
  cr='Content licensed CC BY-NC 4.0 unless stated. Information is indicative: always check official sources.')}
HOMES={'es':'/','ca':'/ca/','en':'/en/'}

def HS(lang):
    return f'''<form class="hs" role="search" action="{"/buscar/" if lang=="es" else HOMES[lang]+"buscar/"}" method="get"><input type="search" name="q" placeholder="{ {'es':'Buscar: restaurantes, farmacia, bus, playa…','ca':'Cerca: restaurants, farmàcia, bus, platja…','en':'Search: restaurants, pharmacy, bus, beach…'}[lang] }" aria-label="{ {'es':'Buscar en la guía','ca':'Cercar a la guia','en':'Search the guide'}[lang] }" autocomplete="off"><button type="submit" aria-label="{ {'es':'Buscar','ca':'Cercar','en':'Search'}[lang] }">⌕</button><div class="results hres" aria-live="polite"></div></form>'''
def header(path,lang):
    t=T[lang]
    _a=(ALT.get(path) if 'ALT' in globals() else None) or HOMES
    langs=''.join('<a href="%s"%s hreflang="%s">%s</a>'%(_a.get(l,HOMES[l]),' class="on" aria-current="true"' if l==lang else '',l,l.upper()) for l in ('es','ca','en'))
    def _on(u): u=u.split('#')[0]; return path==u or (u!='/' and path.startswith(u))
    nav=''
    for n,u,subs in MENU:
        cur=' aria-current="page"' if (_on(u) or any(_on(x) for _,x in subs)) else ''
        if subs:
            sub=''.join(f'<li><a href="{_lkx(x,lang)}">{_mt(m,lang)}</a></li>' for m,x in subs)
            nav+=f'<li class="dd"><a href="{u}"{cur} aria-haspopup="true">{_mt(n,lang)}<span class="car" aria-hidden="true">▾</span></a><ul class="sub">{sub}</ul></li>'
        else: nav+=f'<li><a href="{u}"{cur}>{_mt(n,lang)}</a></li>'
    return f'''<a class="skip" href="#main">Saltar al contenido</a>
<header class="top"><div class="w bar"><a class="brand" href="{HOMES[lang]}">{LOGO}<span>Gavà Mar <em>Sí</em><small>{t['sub']}</small></span></a>
{'' if path in HOMES.values() else HS(lang)}
<div class="acts"><a class="pill" href="https://guias.ai/es/servicios/?origen=gavamar.si" rel="noopener">{t['biz']}</a><nav class="lang" aria-label="Idioma">{langs}</nav><a class="btn" href="/anade-tu-negocio/">{t['add']}</a><button class="menu-t" aria-expanded="false" aria-controls="nav">☰ {t['menu']}</button></div></div>
<nav class="nav" id="nav" aria-label="Principal"><ul class="w">{nav}</ul></nav></header>'''

def footer(lang):
    t=T[lang]
    sis=''.join(f'<a href="https://{d}.si/">{n}</a>' for n,d in SIS)
    l1=''.join(f'<li><a href="{u}">{n}</a></li>' for n,u in NAV[:8]+[('Salud y farmacias','/salud/'),('Directorio','/directorio/')])
    l2=''.join(f'<li><a href="{u}">{n}</a></li>' for n,u in t['l2'])
    l3=''.join(f'<li><a href="{u}">{n}</a></li>' for n,u in t['l3'])
    return f'''<section class="net"><div class="w"><h2 style="font-size:24px;margin-bottom:6px">{t['netT']}</h2><p>{t['netP']}</p><a class="btn" href="https://guias.ai/es/?origen=gavamar.si" rel="noopener">{t['netB']}</a><div class="lbl">{t['netL']}</div><nav class="tagrow" aria-label="Otras guías .si">{sis}</nav></div></section>
<footer class="foot"><div class="w"><div class="fcols"><div><a class="brand" href="{HOMES[lang]}" style="color:#fff">{LOGO}<span>Gavà Mar <em>Sí</em></span></a><p style="margin-top:12px">{t['fP']}</p><a href="/quienes-somos/">{t['who']}</a></div>
<nav><h4>{t['c1']}</h4><ul>{l1}</ul></nav><nav><h4>{t['c2']}</h4><ul>{l2}</ul></nav><nav><h4>{t['c3']}</h4><ul>{l3}</ul></nav></div>
<div class="legal"><span>© <span class="yr">2026</span> Gavà Mar Sí · gavamar.si · {t['cr']}</span><span><a href="/">Español</a> · <a href="/ca/">Català</a> · <a href="/en/">English</a></span></div>
<div class="legal" style="border:0;margin-top:0;padding-top:0"><span>Gavamar.si © <span class="yr">2026</span> — Creado y administrado por Alejandro Rosás Navarro · Contacto: <a href="mailto:{MAIL}">{MAIL}</a></span></div></div></footer>'''

def doc(path,title,desc,body,lang='es',extra_head='',index_kw=None,search=False):
    can=SITE+path
    _alt=HOMES if path in HOMES.values() else (ALT.get(path) if 'ALT' in globals() else None)
    alts=(''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{u}">' for l,u in _alt.items())+f'<link rel="alternate" hreflang="x-default" href="{SITE}{_alt["es"]}">') if _alt else ''
    s=''
    h=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{can}">{alts}
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{can}"><meta property="og:image" content="{SITE}/img/platja-gava-1100.webp"><meta property="og:locale" content="{ {'es':'es_ES','ca':'ca_ES','en':'en_GB'}[lang] }">
<meta name="theme-color" content="#065f5c"><link rel="icon" href="/img/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/estilo.css?v={ASSET_V}">{extra_head}</head>
<body>{header(path,lang)}<main id="main">{body}</main>{footer(lang)}{s}<script src="/assets/guia.js?v={ASSET_V}" defer></script></body></html>'''
    if lang!='es' and '_segtx' in globals():
        _i=h.index('<main id="main">'); _j=h.index('</main>')
        h=h[:_i]+_segtx(h[_i:_j],lang)+h[_j:]
    if lang!='es' and '_lkall' in globals():
        import re as _rr
        h=_rr.sub(r'<a href="(/[^"]*)"(?! hreflang)',lambda m:'<a '+_lkall('href="'+m.group(1)+'"',lang),h)
    d=OUT+path; os.makedirs(d,exist_ok=True)
    open(d+'index.html','w').write(h)

def page(path,label,title,h1,lead,prose,aside='',kw='',desc=None,crumb=None):
    INDEX.append({'u':path,'t':h1.replace('<i>','').replace('</i>',''),'d':lead[:110],'k':kw})
    PAGES.append((path,label,title,h1,lead,prose,aside,desc or lead,crumb))

HEADIMG={'/visitar/':('como-llegar-paseo.webp','El paseo marítimo de Gavà Mar'),
'/playas/':('pasarela-atardecer.webp','Pasarela de acceso a la playa al atardecer'),
'/playas/platja-de-gava/':('blog-platja-gava-mar.webp','La Platja de Gavà, en Gavà Mar'),
'/playas/platja-de-l-estany/':('murtra-pasarela.webp','Pasarela junto a l’Estany de la Murtra'),
'/playas/platja-de-la-murtra/':('platja-murtra.webp','Acceso a la Platja de la Murtra'),
'/playas/platja-de-les-filipines/':('platja-filipines-senal.webp','Camino a las playas de la Murtra y la Pineda, junto a les Filipines'),
'/playas/platja-de-castelldefels/':('playa-castelldefels.webp','Playa de Castelldefels, tramo de la Pineda, con kitesurf'),
'/naturaleza/':('dunas-gava-mar.webp','Dunas protegidas en la playa de Gavà Mar'),
'/comer-y-beber/':('comer-el-torreon.webp','Terraza del restaurante El Torreón, entre pinos en Gavà Mar'),
'/dormir/':('dormir-hotel-playafels.webp','Hotel Playafels, en el paseo marítimo de Castelldefels, a unos 2 km de Gavà Mar'),
'/tiendas-y-servicios/':('mercat-gava.webp','Mercat Municipal de Gavà, en la plaça Major'),
'/directorio/':('tiendas-fruteria-gava.webp','Frutería de barrio en Gavà'),
'/profesionales/':('mercat-gava.webp','Mercat Municipal de Gavà'),
'/agenda/':('agenda-centro-gava.webp','Paseo y terrazas en el centro de Gavà (2023)'),
'/moverse/':('transporte-bus-gava.webp','Autobús metropolitano con los colores del AMB en Gavà'),
'/informacion-practica/':('como-llegar-estacio-gava.webp','Estación de Rodalies de Gavà'),
'/salud/':('hospital-viladecans.webp','Entrada del nuevo Hospital de Viladecans (2024), hospital de referencia de Gavà'),
'/salud-y-bienestar/':('salud-cami-gava.webp','Camí de l’Arbre, un paseo entre pinos'),
'/el-tiempo/':('platja-gava-1100.webp','Cielo y mar en la playa de Gavà'),
'/vivir-en-gava-mar/':('pasarela-dunas.webp','Pasarela entre las dunas de Gavà Mar'),
'/deportes/':('paseo-limite-castelldefels.webp','El paseo y el carril bici del litoral'),
'/inmobiliarias/':('inmobiliarias-viviendas-gava.webp','Edificios de viviendas en Gavà (2023)'),
'/ocio/':('murtra-pasarela.webp','Pasarela en la Murtra'),
'/educacion/':('torre-lluch-museu-gava.webp','Museu de Gavà, en Can Lluch'),
'/gava-mar-en-un-dia/':('pasarela-atardecer.webp','Atardecer en la playa de Gavà Mar'),
'/historia/':('historia-mina-neolitica.webp','Mina neolítica de variscita en el Parc Arqueològic Mines de Gavà'),
'/historia/minas-de-variscita/':('historia-mina-neolitica.webp','Mina neolítica de variscita en el Parc Arqueològic Mines de Gavà'),
'/historia/gava-a-traves-de-los-siglos/':('torre-lluch-museu-gava.webp','Can Lluch, sede del Museu de Gavà'),
'/historia/el-delta/':('remolar-filipines.webp','Cañizares del delta en el Remolar-Filipines'),
'/historia/ciutat-de-repos-i-vacances/':('blog-platja-gava-mar.webp','La playa que soñó el GATCPAC'),
'/historia/los-campings/':('dormir-avinguda-del-mar.webp','Arbolado de Gavà Mar, donde estuvieron los campings'),
'/historia/las-urbanizaciones/':('inmobiliarias-primera-linea.webp','Las urbanizaciones de Gavà Mar, junto a la playa'),
'/historia/el-restaurante-gavamar/':('blog-platja-gava-mar.webp','La playa de Gavà Mar'),
'/historia/el-aeropuerto/':('inmobiliarias-gava-mar.webp','Gavà Mar y el delta del Llobregat desde el aire'),
'/historia/paseo-maritimo-y-dunas/':('pasarela-dunas.webp','Pasarela entre las dunas del paseo marítimo'),
'/historia/estany-de-la-murtra/':('estany-murtra.webp','L’Estany de la Murtra'),
'/historia/el-barrio-de-hoy/':('como-llegar-paseo.webp','El paseo de Gavà Mar hoy'),
'/blog/':('blog-platja-gava-mar.webp','La playa de Gavà Mar'),
'/normas/':('dunas-gava-mar.webp','Dunas protegidas con cuerda en la playa'),
'/creditos-de-las-fotos/':('pasarela-dunas.webp','Pasarela entre las dunas de Gavà Mar')}
def bc_ld(items):
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+u} for i,(n,u) in enumerate(items)]},ensure_ascii=False)+'</script>'
def page_ld(path,h1,desc):
    name=h1.replace('<i>','').replace('</i>','')
    parts=[('Inicio','/')]
    segs=[x for x in path.strip('/').split('/') if x]
    for i in range(1,len(segs)):
        u='/'+'/'.join(segs[:i])+'/'
        t=next((p[3] for p in PAGES if p[0]==u),None)
        if t: parts.append((t.replace('<i>','').replace('</i>',''),u))
    parts.append((name,path))
    out=bc_ld(parts)
    if path.startswith('/playas/platja-'):
        out+='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"Beach","name":name,"description":desc,"url":SITE+path,"containedInPlace":{"@type":"City","name":"Gavà"}},ensure_ascii=False)+'</script>'
    elif path.startswith('/experiencias/') and path!='/experiencias/' or path.startswith('/historia/'):
        out+='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"Article","headline":name,"description":desc,"url":SITE+path,"inLanguage":"es","about":{"@type":"Place","name":"Gavà Mar"},"publisher":{"@type":"Organization","name":"Gavà Mar Sí","url":SITE}},ensure_ascii=False)+'</script>'
    elif path=='/experiencias/':
        out+='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"ItemList","name":name,"itemListElement":[{"@type":"ListItem","position":i+1,"url":SITE+'/experiencias/'+x[0]+'/',"name":x[1]} for i,x in enumerate(XP)]},ensure_ascii=False)+'</script>'
    return out
def head_img(path):
    if path.startswith('/blog/') and path!='/blog/': return None
    return HEADIMG.get(path,('platja-gava-1100.webp','La playa de Gavà'))
import hashlib as _h
ASSET_V=_h.md5((open(BASE+'/estilo.css','rb').read()+open(BASE+'/guia.js','rb').read())).hexdigest()[:8]
PAGES=[]
def render_pages():
    for path,label,title,h1,lead,prose,aside,desc,crumb in PAGES:
        cr=f'<div class="crumbs"><a href="/">Inicio</a> › {crumb or h1.replace("<i>","").replace("</i>","")}</div>'
        hi=head_img(path)
        fig=f'<figure class="phfig"><img src="/img/{hi[0]}" alt="{html.escape(hi[1])}" fetchpriority="high"><figcaption>{html.escape(hi[1])}</figcaption></figure>' if hi else ''
        body=f'''<section class="phead{' hi' if hi else ''}"><div class="w"><div class="phtx">{cr}<span class="label">{label}</span><h1>{h1}</h1><p class="lead">{lead}</p></div>{fig}</div></section>
<div class="w page"><article class="prose">{prose}</article><aside class="aside">{aside}{ASIDE_STD}</aside></div>'''
        lang=LANGPAGE.get(path,'es') if 'LANGPAGE' in globals() else 'es'
        if lang!='es':
            body=_tr(body.replace('<a href="/">Inicio</a>',f'<a href="{HOMES[lang]}">Inicio</a>'),lang)
        doc(path,title,desc,body,lang=lang,extra_head=page_ld(path,h1,desc))

ASIDE_STD=f'''<div class="panel"><h3>¿Falta algo o ha cambiado?</h3><p>Esta guía la mejoramos entre todos. Si ves un dato que no es correcto, avísanos.</p><a class="btn" href="/tu-opinion/">Corregir un dato</a></div>
<div class="panel"><h3>Información oficial</h3><p>Horarios, normas y trámites pueden cambiar. Confírmalos siempre en la web del Ajuntament de Gavà.</p><a href="{AJ}" rel="noopener">gavaciutat.cat ↗</a></div>'''
def src(*items): return '<div class="panel"><h3>Fuentes y enlaces útiles</h3><ul class="list">'+''.join(f'<li><a href="{u}" rel="noopener">{n} ↗</a></li>' for n,u in items)+'</ul></div>'
MAPS=lambda q:'https://www.google.com/maps/search/?api=1&query='+q.replace(' ','+')+'+Gav%C3%A0+Mar'
# ---------- QUÉ VER
page('/visitar/','Qué ver','Qué ver en Gavà Mar: paseo, pinar, dunas y alrededores | Gavà Mar Sí','Qué ver en <i>Gavà Mar</i>',
'El barrio marinero de Gavà no tiene monumentos de postal: tiene algo mejor, kilómetros de playa con dunas, un pinar que llega hasta la arena y un paseo para recorrerlo a pie o en bici.',
f'''<figure class="fig"><img src="/img/blog-platja-gava-mar.webp" alt="La playa de Gavà Mar en un día de verano" loading="lazy"><figcaption>La playa de Gavà Mar en un día de verano</figcaption></figure>
<div class="toc"><b>En esta página:</b> <a href="#imprescindible">Lo imprescindible</a> <a href="#naturaleza">Naturaleza cerca</a> <a href="#gava">En Gavà, a pocos minutos</a> <a href="#rutas">Rutas a pie y en bici</a> <a href="#temporada">Según la temporada</a> <a href="#cerca">Muy cerca</a> <a href="#consejos">Consejos</a></div>
<h2 id="imprescindible">Lo imprescindible</h2>
<h3>1. El Passeig Marítim</h3><figure class="fig"><img src="/img/como-llegar-paseo.webp" alt="El paseo marítimo a su paso por Gavà Mar" loading="lazy"><figcaption>El paseo marítimo a su paso por Gavà Mar</figcaption></figure><p>Recorre el frente litoral de punta a punta, entre dunas y pinos. Es llano y accesible, y une Gavà Mar con Castelldefels por un lado y con la zona de la Murtra por el otro. El proyecto del paseo ha recibido premios de arquitectura por la forma en que se integra en el sistema dunar: en lugar de una muralla de hormigón frente al mar, el recorrido serpentea entre la vegetación. A lo largo del paseo hay chiringuitos, restaurantes, zonas de juego y aparcamientos. A primera hora y al atardecer es cuando mejor se disfruta.</p>
<h3>2. La Vela de Antoni Roselló</h3><figure class="fig port"><img src="/img/la-vela-rosello.webp" alt="La Vela (1998), escultura de Antoni Roselló en la avenida del Mar" loading="lazy"><figcaption>La Vela (1998), escultura de Antoni Roselló en la avenida del Mar</figcaption></figure><p>Al final de la avenida del Mar, donde la ciudad se encuentra con el paseo, se levanta <b>La Vela</b>, la escultura de Antoni Roselló inaugurada en 1998. Sus planchas de acero evocan una vela henchida de viento y se han convertido en el símbolo del litoral de Gavà.</p>
<h3>3. Las dunas y el pinar</h3><figure class="fig"><img src="/img/pasarela-dunas.webp" alt="Pasarela de madera entre las dunas de Gavà Mar" loading="lazy"><figcaption>Pasarela de madera entre las dunas de Gavà Mar</figcaption></figure><p>Gavà conserva uno de los sistemas dunares mejor cuidados del litoral metropolitano: dunas móviles con su vegetación pionera, dunas fijas y pequeños humedales entre ellas, un conjunto de hábitats costeros cada vez más raro en el Mediterráneo. El pinar se extiende casi hasta la primera línea de mar; por eso a esta playa también se la conoce como «la playa de la Pineda». Las pasarelas de madera permiten cruzar las dunas sin pisarlas. Circula siempre por los accesos señalizados y respeta los cordones de protección.</p>
<h3>4. La playa</h3><figure class="fig"><img src="/img/pasarela-atardecer.webp" alt="Pasarela de acceso a la playa al atardecer" loading="lazy"><figcaption>Pasarela de acceso a la playa al atardecer</figcaption></figure><p>Unos cuatro kilómetros de arena fina y ancha, con servicios de temporada (socorrismo, duchas, lavapiés, accesos adaptados) y espacio de sobra incluso en agosto. En la ficha de <a href="/playas/">Playas</a> encontrarás cada tramo con sus servicios, el acceso más cómodo y dónde aparcar.</p>
<h3>5. L’Estany de la Murtra</h3><figure class="fig"><img src="/img/estany-murtra.webp" alt="L’Estany de la Murtra, laguna litoral al norte de la playa" loading="lazy"><figcaption>L’Estany de la Murtra, laguna litoral al norte de la playa</figcaption></figure><p>En el extremo norte de la playa, la laguna de la Murtra es uno de los humedales más antiguos del delta del Llobregat. Es zona de paso de miles de aves migratorias: garzas, cormoranes, ánades y limícolas según la época. Fuera de temporada es un paseo muy tranquilo; lleva prismáticos y guarda silencio en los observatorios.</p><figure class="fig"><img src="/img/murtra-pasarela.webp" alt="Pasarela de madera en el entorno de la Murtra" loading="lazy"><figcaption>Pasarela de madera en el entorno de la Murtra</figcaption></figure>
<h2 id="naturaleza">Naturaleza cerca</h2>
<h3>Espai natural del Remolar-Filipines</h3><figure class="fig"><img src="/img/remolar-filipines.webp" alt="Cañizares del espacio natural del Remolar-Filipines" loading="lazy"><figcaption>Cañizares del espacio natural del Remolar-Filipines</figcaption></figure><p>Ya en Viladecans, a pocos minutos en bici, este espacio protegido del delta combina lagunas, cañizares y pinar. Tiene itinerarios señalizados y observatorios de aves, y es una de las mejores salidas para ver fauna del delta sin coche.</p>
<h3>El macizo del Garraf y Eramprunyà</h3><figure class="fig"><img src="/img/castell-eramprunya.webp" alt="Las ruinas del castillo de Eramprunyà, en lo alto del macizo" loading="lazy"><figcaption>Las ruinas del castillo de Eramprunyà, en lo alto del macizo</figcaption></figure><p>Detrás de Gavà se levanta el macizo del Garraf. En lo alto, las ruinas del <b>castillo de Eramprunyà</b>, de origen medieval, dominan toda la llanura del delta. Se llega a pie por senderos desde Gavà o por pista; las vistas sobre el mar y el aeropuerto compensan la subida. Lleva agua y evita las horas centrales en verano.</p>
<h2 id="gava">En Gavà, a pocos minutos</h2>
<h3>Parc Arqueològic Mines de Gavà</h3><figure class="fig"><img src="/img/historia-mines-gava.webp" alt="Exposición «Objectiu: Neolític» en el Parc Arqueològic Mines de Gavà" loading="lazy"><figcaption>Exposición «Objectiu: Neolític» en el Parc Arqueològic Mines de Gavà</figcaption></figure><p>Las minas de galería más antiguas de Europa: hace unos 6.000 años se extraía aquí la variscita, una piedra verde con la que se hacían collares y cuentas. El parque, abierto en 2007, permite bajar a una mina reconstruida, ver la exposición «Objectiu: Neolític» y recorrer un jardín con las plantas que conocían aquellos primeros agricultores. Está declarado Bé Cultural d’Interès Nacional y es una visita excelente con niños (c/ Jaume I, 7).</p>
<h3>Museu de Gavà (Torre Lluch)</h3><figure class="fig"><img src="/img/torre-lluch-museu-gava.webp" alt="Can Lluch, la casa señorial que acoge el Museu de Gavà" loading="lazy"><figcaption>Can Lluch, la casa señorial que acoge el Museu de Gavà</figcaption></figure><p>Instalado en una casa señorial de inspiración neoclásica rodeada de un jardín que desde 1975 es parque público. Su exposición permanente, <i>Gavà, les veus del paisatge</i>, recorre la historia del territorio en seis espacios, desde la geología hasta hoy, con piezas originales de las minas prehistóricas y del puerto romano de Les Sorres.</p><figure class="fig port"><img src="/img/venus-de-gava.webp" alt="La Venus de Gavà, figura neolítica expuesta en el museo" loading="lazy"><figcaption>La Venus de Gavà, figura neolítica expuesta en el museo</figcaption></figure><p>La pieza estrella es la <b>Venus de Gavà</b>, una figura femenina de cerámica de época neolítica encontrada en las minas, una de las piezas más conocidas del Neolítico catalán.</p>
<h3>El centro de Gavà</h3><p>Mercado municipal, comercio de proximidad, la Rambla y los equipamientos culturales del municipio. Desde Gavà Mar se llega en coche en unos 10 minutos o en el bus urbano GA2. Combina bien con la visita al museo y a las minas.</p>
<h2 id="rutas">Rutas a pie y en bici</h2>
<ul><li><b>Paseo completo de Gavà Mar</b> (unos 4 km de ida): de la Murtra al límite con Castelldefels, siempre junto a las dunas.</li><li><b>Gavà Mar – playa de Castelldefels</b> (unos 11 km ida y vuelta): sigue el paseo hacia el sur. En algunos tramos de Castelldefels la bici no está permitida; respeta la señalización.</li><li><b>Carril bici del delta</b>: desde la Murtra, hacia el Remolar-Filipines y Viladecans por caminos llanos entre campos y lagunas.</li></ul><figure class="fig"><img src="/img/paseo-limite-castelldefels.webp" alt="El paseo en el límite entre Castelldefels y Gavà" loading="lazy"><figcaption>El paseo en el límite entre Castelldefels y Gavà</figcaption></figure>
<h2 id="temporada">Según la temporada</h2>
<table class="tbl"><tr><th>Época</th><th>Qué hacer</th></tr><tr><td>Primavera</td><td>Aves migratorias en la Murtra y el Remolar, flores en las dunas, paseos sin calor.</td></tr><tr><td>Verano</td><td>Playa con servicios, chiringuitos, deportes náuticos y cenas frente al mar.</td></tr><tr><td>Otoño</td><td>Mar todavía templado, playa casi vacía y buenas puestas de sol.</td></tr><tr><td>Invierno</td><td>Paseos largos, museo y minas, subida a Eramprunyà con el aire limpio.</td></tr></table>
<h2 id="cerca">Muy cerca</h2><ul><li><a href="https://castelldefels.si/">Castelldefels</a>: el castillo, el Canal Olímpic y el resto del paseo marítimo.</li><li><a href="https://sitges.si/">Sitges</a>, a unos 20 minutos por la C-32.</li><li>Barcelona, a unos 25 minutos en coche o en bus.</li><li>Los espacios naturales del delta del Llobregat, hacia Viladecans y El Prat.</li></ul>
<h2 id="consejos">Consejos para la visita</h2>
<ul><li>En verano, llega pronto: los aparcamientos junto al paseo suelen llenarse a media mañana.</li><li>Las dunas están protegidas: no se puede acampar, hacer fuego ni cruzarlas fuera de las pasarelas.</li><li>Consulta en <a href="/el-tiempo/">El tiempo</a> el viento y el oleaje antes de bajar a la playa.</li><li>Con perro, revisa las normas y la zona habilitada en el blog: <a href="/blog/playa-para-perros-gava/">Playa para perros</a>.</li></ul>
<div class="note ok">¿Solo tienes un día? Mira la propuesta <a href="/gava-mar-en-un-dia/">Gavà Mar en un día</a>.</div>''',
src(('Parc Arqueològic Mines de Gavà (Agenda Cultura)','https://agenda.cultura.gencat.cat/ca/activitat.html/20240522037/parc-arqueologic-mines-de-gava'),('Museu de Gavà (Visitmuseum)','https://visitmuseum.gencat.cat/en/museum/museu-de-gava'),('Playas de Gavà (AMB)',AMB),('Parc de les Dunes (Turisme Baix Llobregat)','https://turisme.elbaixllobregat.cat/en/park-garden/parc-de-les-dunes'),('Ajuntament de Gavà',AJ)),
kw='ver visitar paseo maritimo pinar dunas murtra minas variscita museo turismo')

page('/gava-mar-en-un-dia/','Plan','Gavà Mar en un día: ruta práctica con distancias y transporte | Gavà Mar Sí','Gavà Mar <i>en un día</i>',
'Una propuesta sencilla, sin coche si quieres, para conocer la playa, el pinar y el patrimonio de Gavà en una sola jornada.',
'''<p class="note">¿Prefieres un plan con horarios y sitios recomendados? Lee <a href="/experiencias/un-dia-en-gava-mar/">Un día perfecto en Gavà Mar</a>.</p>
<ol class="steps">
<li><b>Mañana · Paseo y desayuno frente al mar.</b><p>Empieza en la avenida Europa y baja al Passeig Marítim. Camina hacia el norte entre pinos y dunas hasta l’Estany de la Murtra.</p></li>
<li><b>Mediodía · Baño y arroz.</b><p>En temporada, playa con socorrismo y servicios. Para comer, un arroz o pescado en alguno de los restaurantes del frente marítimo. En fin de semana, reserva.</p></li>
<li><b>Tarde · La prehistoria en Gavà.</b><p>Sube al centro (bus GA2 o 10 minutos en coche) para visitar el Parc Arqueològic Mines de Gavà. Comprueba antes horarios y visitas guiadas.</p></li>
<li><b>Atardecer · Vuelta al mar.</b><p>Termina en el paseo, con la luz baja sobre el pinar. Si vas en bici, el carril del litoral te lleva hasta Castelldefels.</p></li></ol>
<h2>Distancias y transporte</h2><table><tr><th>Tramo</th><th>Distancia o tiempo</th><th>Cómo</th></tr><tr><td>Avenida del Mar → Estany de la Murtra</td><td>Unos 2 km</td><td>A pie, por el paseo y las pasarelas</td></tr><tr><td>Paseo marítimo completo</td><td>Unos 4 km, llano</td><td>A pie o en bici</td></tr><tr><td>Gavà Mar → Parc Arqueològic Mines de Gavà</td><td>Unos 10 minutos</td><td>En coche, o bus urbano GA2</td></tr><tr><td>Gavà Mar → Castelldefels</td><td>Unos 20 minutos</td><td>En bici, por el carril del litoral</td></tr><tr><td>Barcelona (plaça Catalunya) → Gavà Mar</td><td>Unos 40 minutos</td><td>Bus L95</td></tr><tr><td>Aeropuerto T1 → Gavà Mar</td><td>Unos 10 minutos en coche</td><td>Taxi o coche por la C-31, o bus L77</td></tr></table><p>Horarios de bus y aparcamientos en <a href="/moverse/">Transporte</a>.</p>
<div class="note">Con lluvia: cambia la playa por el Parc Arqueològic y el centro de Gavà, y deja el paseo para un rato de claro.</div>''',
kw='un dia ruta itinerario plan visita')

# ---------- PLAYA
page('/playas/','Playa','La playa de Gavà Mar: servicios, normas, perros y accesos | Gavà Mar Sí','La playa de <i>Gavà Mar</i>',
'Unos cuatro kilómetros de frente litoral con arena fina, dunas y pinar. Amplia, tranquila entre semana y con servicios completos en temporada de baño.',
f'''<h2>Datos básicos</h2>
<table class="tbl"><tr><th>Qué</th><th>Detalle</th></tr>
<tr><td>Frente litoral</td><td>Unos 4 km con dunas y pinar (la zona de baño oficial «Platja de Gavà» mide unos 2,7 km según la ACA).</td></tr>
<tr><td>Distintivos</td><td>Según el Ayuntamiento, Bandera Azul, Q de Calidad Turística y Bandera Ecoplayas. Comprueba la temporada vigente.</td></tr>
<tr><td>Socorrismo</td><td>Servicio de vigilancia y salvamento en temporada de baño (aprox. junio–septiembre).</td></tr>
<tr><td>Servicios</td><td>Duchas, lavapiés, papeleras selectivas, accesos adaptados y chiringuitos en temporada.</td></tr>
<tr><td>Estado del mar y del agua</td><td>Banderas en los puestos de socorro y consulta diaria en la web de playas del AMB.</td></tr></table>
<h2>Playa para perros</h2><p>En temporada de baño hay un espacio delimitado para perros. En 2025 estaba entre el acceso de la calle Tamarit y el de la calle Vandellós, con bozal obligatorio para los perros que deban llevarlo. Revisa cada año la resolución municipal antes de ir.</p>
<h2>Normas que conviene saber</h2><ul><li>Respeta las dunas: entra y sal solo por los accesos señalizados.</li><li>La playa se rige por la Ordenanza municipal de uso de la playa de Gavà.</li><li>Fuera de la zona de perros, los animales no pueden acceder a la arena en temporada.</li><li>Recoge tus residuos; en las dunas anidan aves y crece flora protegida.</li></ul>
<h2>Cómo llegar a la arena</h2><p>Desde la avenida Europa hay accesos peatonales a lo largo de todo el barrio. En verano el aparcamiento se llena pronto: lo más cómodo es el bus (L94, L95 o el urbano GA2). Detalles en <a href="/moverse/">Moverse</a>.</p>
<div class="note">Banderas: verde, baño libre · amarilla, precaución · roja, prohibido bañarse. Atiende siempre al personal de socorrismo.</div>''',
src(('Playas de Gavà (AMB)',AMB),('Perfil de la playa (ACA)','https://info.aca.gencat.cat/ca/aca/informacio/platgescat/perfils-platges/08089C.pdf'),('Ajuntament de Gavà',AJ)),
kw='playa platja beach bañarse socorrismo bandera azul perros chiringuito duchas arena')

# ---------- NATURALEZA
page('/naturaleza/','Naturaleza','Naturaleza en Gavà Mar: dunas, pinar y l’Estany de la Murtra | Gavà Mar Sí','Dunas, pinos y <i>lagunas</i>',
'Gavà Mar es uno de los pocos tramos del litoral metropolitano donde el paisaje natural de la costa sigue a la vista: dunas vivas, pinar y humedales.',
'''<h2>El sistema dunar</h2><p>Las dunas de Gavà son una barrera natural frente a los temporales y un hábitat para plantas y animales adaptados a la arena. Se han hecho aportes de arena y trabajos de restauración en la última década, y por eso hay zonas cercadas. Respeta las pasarelas.</p>
<h2>El pinar</h2><p>El bosque de pino piñonero llega desde la autovía casi hasta la playa y da sombra al paseo y a muchas calles del barrio. Es el rasgo más reconocible de Gavà Mar.</p>
<h2>L’Estany de la Murtra y la riera dels Canyars</h2><p>Laguna litoral y riera que forman parte de los humedales del entorno del delta del Llobregat. Aves acuáticas, carrizo y vegetación de marisma. Lleva prismáticos y camina en silencio.</p>
<h2>Buenas prácticas</h2><ul><li>No pises la vegetación ni las dunas.</li><li>Perros siempre atados fuera de la zona habilitada.</li><li>Nada de fuego ni barbacoas en el pinar.</li><li>Bici solo por el carril y los caminos señalizados.</li></ul>''',
src(('Playas de Gavà (AMB)',AMB),('Soluciones basadas en la naturaleza (Diputació de Barcelona)','https://parcs.diba.cat/documents/10534/220382657/Ajuntament+de+Gav%C3%A0.pdf/54e52642-b0e3-48da-9798-b1e44a07b9bc')),
kw='naturaleza dunas pinar pinos murtra estany laguna aves canyars delta rutas bici')

# ---------- COMER
page('/comer-y-beber/','Comer y beber','Dónde comer en Gavà Mar: arroces, chiringuitos y terrazas | Gavà Mar Sí','Comer y beber en <i>Gavà Mar</i>',
'Arroces y pescado frente al mar, chiringuitos de temporada, terrazas a la sombra del pinar y cafeterías de barrio.',
f'''<div class="note ok">¿Tienes un restaurante, bar o chiringuito en Gavà Mar? <a href="/anade-tu-negocio/">Añádelo gratis a la guía</a>.</div>''',
kw='comer restaurante arroz paella pescado chiringuito bar cafe terraza heladeria cenar')

page('/dormir/','Dormir','Dónde dormir en Gavà Mar: hoteles y apartamentos junto al mar | Gavà Mar Sí','Dónde dormir en <i>Gavà Mar</i>',
'Hoteles frente al mar, apartamentos turísticos y alojamientos cerca del aeropuerto de Barcelona, a pocos pasos de la playa.',
f'''<h2>Por qué alojarse aquí</h2><ul><li>Playa y pinar a la puerta.</li><li>Muy cerca del aeropuerto de Barcelona-El Prat.</li><li>Conexión directa en bus con el centro de Barcelona.</li><li>Más tranquilo que la ciudad, también en verano.</li></ul>
<div class="note" id="apartamentos">Si alquilas un apartamento turístico, comprueba que tenga número de registro de turismo (HUT) de la Generalitat.</div>
<div class="note">Consejo: en verano y en congresos de Barcelona los precios suben mucho. Reserva con antelación.</div>''',
kw='dormir hotel apartamento alojamiento hostal aeropuerto reservar')

page('/tiendas-y-servicios/','Tiendas y servicios','Tiendas y servicios en Gavà Mar | Gavà Mar Sí','Tiendas y <i>servicios</i>',
'Supermercados, comercio de barrio, servicios profesionales y todo lo necesario para el día a día en Gavà Mar.',
f'''<h2>En el barrio</h2><figure class="fig"><img src="/img/tiendas-fruteria-gava.webp" alt="Frutería de barrio en Gavà" loading="lazy"><figcaption>Frutería de barrio en Gavà. <a href="/creditos-de-las-fotos/">Créditos</a></figcaption></figure><p>Gavà Mar es sobre todo residencial: el comercio se concentra en la avenida Europa y sus alrededores. Para compras más grandes, el centro de Gavà y los centros comerciales de la zona están a pocos minutos.</p>
<h2>Categorías del directorio</h2><div class="tagrow"><a href="{MAPS('supermercado')}">Supermercados</a><a href="{MAPS('farmacia')}">Farmacias</a><a href="{MAPS('panaderia')}">Panaderías</a><a href="{MAPS('peluqueria')}">Peluquerías</a><a href="{MAPS('inmobiliaria')}">Inmobiliarias</a><a href="{MAPS('gimnasio')}">Gimnasios y deporte</a><a href="{MAPS('veterinario')}">Veterinarios</a><a href="{MAPS('escuela de vela')}">Deportes náuticos</a></div>
<div class="note ok">¿Tienes un negocio en Gavà Mar? <a href="/anade-tu-negocio/">Aparece en la guía</a>.</div>''',
kw='tiendas comprar supermercado comercio servicios peluqueria inmobiliaria gimnasio veterinario')

page('/directorio/','Directorio','Directorio de negocios de Gavà Mar | Gavà Mar Sí','Directorio de <i>Gavà Mar</i>',
'Todos los negocios y servicios del barrio, uno a uno y con datos comprobados. Lo estamos construyendo ahora.',
'''<h2>Cómo funciona</h2><p>Cada ficha incluye dirección, teléfono, web y horario, y la revisamos antes de publicarla. Las fichas son gratuitas para cualquier negocio de Gavà Mar.</p>
<div class="grid g2"><a class="plan" href="/comer-y-beber/"><b>Comer y beber →</b><span>Restaurantes, chiringuitos y cafés</span></a><a class="plan" href="/dormir/"><b>Dormir →</b><span>Hoteles y apartamentos</span></a><a class="plan" href="/tiendas-y-servicios/"><b>Tiendas y servicios →</b><span>Comercio y profesionales</span></a><a class="plan" href="/salud/"><b>Salud →</b><span>Farmacias y centros sanitarios</span></a></div>
<div class="note ok" style="margin-top:22px">Sé de los primeros: <a href="/anade-tu-negocio/">añade tu negocio</a>.</div>''',
kw='directorio negocios fichas listado empresas')

# ---------- AGENDA
page('/agenda/','Agenda','Agenda de Gavà y Gavà Mar: fiestas y eventos | Gavà Mar Sí','Agenda de <i>Gavà</i>',
'Las citas del año en Gavà y en el barrio marítimo. Para fechas y horarios exactos, consulta siempre la agenda municipal.',
f'''<h2>El año en Gavà</h2><table class="tbl"><tr><th>Cuándo</th><th>Qué</th></tr>
<tr><td>5 de enero</td><td>Cabalgata de Reyes. Recorrido y horario en la web municipal.</td></tr>
<tr><td>Febrero</td><td>Carnaval.</td></tr>
<tr><td>23 de abril</td><td>Sant Jordi: libros y rosas en las calles.</td></tr>
<tr><td>Junio – septiembre</td><td>Temporada de baño: socorrismo, chiringuitos y actividades en la playa.</td></tr>
<tr><td>23 de junio</td><td>Revetlla de Sant Joan.</td></tr>
<tr><td>Finales de junio</td><td><b>Festa Major de Sant Pere</b> (29 de junio): conciertos, sardanas, gigantes, castells, correfoc y fuegos artificiales.</td></tr>
<tr><td>11 de septiembre</td><td>Diada Nacional de Catalunya.</td></tr>
<tr><td>Diciembre</td><td>Navidad: mercados y actividades familiares.</td></tr></table>
<h2>¿Organizas algo en Gavà Mar?</h2><p>Envíanos tu evento y lo publicaremos en la guía después de revisarlo.</p><a class="btn" href="/colabora/#evento">Envía un evento</a>''',
src(('Agenda del Ajuntament de Gavà',AJ),('Festa Major de Sant Pere (Fem Turisme)','https://femturisme.cat/es/agenda/fiesta-mayor-de-sant-pere-en-gava')),
kw='agenda eventos fiestas festa major sant pere reyes sant joan navidad conciertos cultura')
# ---------- SALUD
page('/salud/','Salud','Salud y farmacias de guardia en Gavà Mar | Gavà Mar Sí','Salud y <i>farmacias</i>',
'Teléfonos de urgencia, centros de salud, hospital de referencia y cómo encontrar la farmacia de guardia.',
f'''<h2>Urgencias</h2><table class="tbl"><tr><td><b>112</b></td><td>Emergencias (ambulancia, bomberos, policía). Gratuito, 24 horas.</td></tr><tr><td><b>061</b></td><td>Salut Respon: consultas sanitarias no urgentes, 24 horas.</td></tr></table>
<h2>Atención primaria</h2><p>Gavà tiene varios centros de atención primaria (CAP), entre ellos el CAP Gavà 1 (Riera de Sant Llorenç, s/n). Tu centro asignado aparece en tu tarjeta sanitaria y en <a href="https://lamevasalut.gencat.cat/" rel="noopener">La Meva Salut</a>, donde también puedes pedir cita.</p>
<h2>Hospital de referencia</h2><p>El hospital de referencia de la zona es el Hospital de Viladecans. Para casos complejos, el Hospital Universitari de Bellvitge.</p>
<h2 id="guardia">Farmacia de guardia</h2><p>Consulta qué farmacia está abierta hoy en el buscador oficial del Col·legi de Farmacèutics de Barcelona.</p><a class="btn" href="https://www.farmaguia.net/" rel="noopener">Farmacia de guardia hoy ↗</a>
<div class="note">Esta página es informativa. Ante una urgencia, llama al 112.</div>''',
src(('La Meva Salut','https://lamevasalut.gencat.cat/'),('Farmacias de guardia (COF Barcelona)','https://www.farmaguia.net/'),('Canal Salut','https://canalsalut.gencat.cat/')),
kw='salud medico cap urgencias hospital farmacia guardia 112 061 ambulancia')

# ---------- MOVERSE
page('/moverse/','Moverse','Cómo llegar a Gavà Mar: bus, tren, coche y aparcamiento | Gavà Mar Sí','Cómo llegar y <i>moverse</i>',
'Gavà Mar no tiene estación de tren, pero está muy bien conectada en bus con Barcelona y a un paso del aeropuerto.',
f'''<h2>En autobús</h2><table class="tbl"><tr><th>Línea</th><th>Recorrido</th></tr>
<tr><td><b>L95</b></td><td>Barcelona (Ronda Universitat, junto a plaça Catalunya) – Castelldefels, pasando por la avenida Europa de Gavà Mar. Unos 40 minutos.</td></tr>
<tr><td><b>L94</b></td><td>Conecta Barcelona y L’Hospitalet con Gavà Mar (avenida Europa). Refuerzos en fines de semana y festivos de verano.</td></tr>
<tr><td><b>GA2</b></td><td>Bus urbano de Gavà: une Ca n’Espinós y el centro con Gavà Mar.</td></tr></table>
<p>Horarios y recorridos actualizados en <a href="{AMBBUS}" rel="noopener">AMB ↗</a>.</p>
<h2>En tren</h2><p>La estación de Rodalies de Gavà (línea R2 Sud) está en el centro del municipio. Desde allí, el bus GA2 te acerca a la playa.</p>
<h2>En coche</h2><p>Por la C-31 (autovía de Castelldefels), salida Gavà Mar, o por la C-32. El aeropuerto de Barcelona-El Prat queda a unos 10 minutos.</p>
<h2>Aparcar</h2><p>En días de playa el aparcamiento se llena pronto. Llega temprano, respeta las zonas reguladas y no aparques en los accesos ni en las dunas. <a href="{MAPS('aparcamiento')}" rel="noopener">Ver aparcamientos en el mapa ↗</a></p>
<h2>En bici y a pie</h2><p>El carril bici del litoral recorre el paseo marítimo y enlaza con Castelldefels. Todo el barrio es llano.</p>''',
src(('Autobús metropolitano (AMB)',AMBBUS),('Rodalies de Catalunya','https://rodalies.gencat.cat/'),('Ajuntament de Gavà',AJ)),
kw='moverse llegar bus autobus l94 l95 ga2 tren rodalies r2 coche aparcar parking aeropuerto bici taxi')

# ---------- VIVIR
page('/vivir-en-gava-mar/','Vivir aquí','Vivir en Gavà Mar: trámites, escuelas, vivienda y servicios | Gavà Mar Sí','Vivir en <i>Gavà Mar</i>',
'Lo práctico para quien vive en el barrio: trámites municipales, escuelas, vivienda, residuos y deporte.',
f'''<p class="note">¿Quieres saber cómo es el día a día en el barrio? Lee <a href="/experiencias/vivir-en-gava-mar/">Cómo es vivir en Gavà Mar</a>.</p>
<h2>Trámites</h2><p>El padrón, los certificados y la mayoría de gestiones se hacen en la Oficina d’Atenció Ciutadana o en la sede electrónica del Ajuntament.</p><div class="tagrow"><a href="{AJ}" rel="noopener">Ajuntament de Gavà ↗</a><a href="https://eseu.gava.cat/" rel="noopener">Sede electrónica ↗</a></div>
<h2>Educación</h2><p>En el barrio está el Institut Escola Gavà Mar, centro público de infantil, primaria y secundaria (calles Tellinaires y Palafrugell). La preinscripción escolar se hace cada primavera a través del Departament d’Educació.</p>
<h2>Vivienda</h2><p>Para ayudas, bolsa de alquiler y vivienda protegida, consulta los servicios municipales de vivienda.</p><a href="https://www.gavahabitatge.cat/" rel="noopener">Gavà Habitatge ↗</a>
<h2>Residuos y limpieza</h2><p>Horarios de recogida, recogida de muebles y deixalleria: en la web municipal.</p>
<h2>Deporte</h2><p>La playa y el paseo son el gran gimnasio del barrio: correr, bici, vóley playa, pádel surf y vela. Las instalaciones deportivas municipales están en el núcleo urbano de Gavà.</p>''',
src(('Ajuntament de Gavà',AJ),('Preinscripción escolar','https://educacio.gencat.cat/ca/tramits/preinscripcio-matricula/')),
kw='vivir tramites padron escuela colegio instituto vivienda alquiler residuos basura deporte vecinos')

# ---------- HISTORIA
page('/historia/','Historia','Historia de Gavà Mar: de las minas neolíticas a los campings | Gavà Mar Sí','Historia de <i>Gavà Mar</i>',
'De las minas de variscita del Neolítico a la ciudad de vacaciones soñada en los años treinta y los campings de los sesenta: así se hizo el barrio.',
'''<h2>Hace 6.000 años: las minas de variscita</h2><p>En el actual barrio de Can Tintorer, en el centro de Gavà, las obras urbanas de los años setenta destaparon unas galerías neolíticas. Las excavaciones empezaron en 1978 y confirmaron que son las minas de galería más antiguas de Europa. Hoy se visitan en el Parc Arqueològic Mines de Gavà.</p>
<h2>Años treinta: la «Ciutat de Repòs i de Vacances»</h2><p>Los arquitectos del GATCPAC proyectaron una gran ciudad de ocio y descanso para los barceloneses en las playas entre Castelldefels, Gavà y Viladecans. La Guerra Civil la dejó en papel, pero la idea de esta costa como lugar de vacaciones se quedó.</p>
<h2>1958–1963: la época de los campings</h2><p>El primero fue La Pineda (1958), junto a la playa de la Murtra. Le siguieron Albatros (1959), La Tortuga Ligera y Camping Gavà (1963). Durante décadas, miles de familias pasaron aquí sus veranos.</p>
<h2>De los campings al barrio</h2><p>A finales de los noventa y principios de los 2000 muchos campings desaparecieron, por la ampliación del aeropuerto o por la venta de terrenos para viviendas. Gavà Mar se consolidó como barrio residencial entre el pinar y la playa, y la recuperación de las dunas le ha devuelto parte de su paisaje original.</p>''',
src(('Gavà (Gran Enciclopèdia Catalana)','https://www.enciclopedia.cat/gran-enciclopedia-catalana/gava'),('Campings desaparecidos (betevé)','https://beteve.cat/basics/ballena-alegre-tortuga-ligera-campings-desapareguts/'),('Parc Arqueològic Mines de Gavà (Time Out)','https://www.timeout.es/barcelona/es/lugares-de-interes/parc-arqueologic-mines-de-gava')),
kw='historia minas variscita neolitico gatcpac campings la pineda tortuga ligera albatros origen')

# ---------- INFO PRÁCTICA
page('/informacion-practica/','Info práctica','Información práctica de Gavà Mar: teléfonos y consejos | Gavà Mar Sí','Información <i>práctica</i>',
'Teléfonos útiles, el clima y algunos consejos para disfrutar de Gavà Mar como un vecino más.',
f'''<h2>Teléfonos útiles</h2><table class="tbl"><tr><td><b>112</b></td><td>Emergencias</td></tr><tr><td><b>061</b></td><td>Salut Respon</td></tr><tr><td><b>012</b></td><td>Atención ciudadana de la Generalitat</td></tr><tr><td><b>010</b></td><td>Información municipal (desde Gavà; consulta horario)</td></tr></table>
<h2>Clima</h2><p>Mediterráneo suave: inviernos templados y veranos calurosos y húmedos. La temporada de baño va de junio a septiembre, pero el paseo se disfruta todo el año.</p><div id="wx" class="wx" data-l="es"></div>
<h2>Consejos</h2><ul><li>En verano, llega pronto: playa y aparcamiento se llenan los fines de semana.</li><li>Los aviones despegan cerca: es parte del paisaje sonoro del barrio.</li><li>Lleva agua y protección solar; en el pinar hay sombra, en la arena no.</li><li>Reserva mesa en los restaurantes del paseo los domingos.</li></ul>
<h2>Datos del municipio</h2><p>Gavà Mar es el barrio marítimo de Gavà (Baix Llobregat, Barcelona), entre Castelldefels y Viladecans.</p>''',
src(('Meteocat: previsión de Gavà','https://www.meteo.cat/prediccio/municipal/080898'),('Ajuntament de Gavà',AJ)),
kw='informacion practica telefonos clima tiempo consejos 012 010')

# ---------- PARTICIPA / LEGAL
FORM_JS="""<script>(function(){var t=document.getElementById('form-t');if(t)t.value=Math.floor(Date.now()/1000);
var m={ok:['ok','¡Gracias! Hemos recibido tu negocio. Lo revisaremos y te escribiremos pronto.'],faltan:['err','Faltan datos obligatorios. Revisa el formulario.'],correo:['err','El correo no parece válido.'],archivos:['err','Revisa los archivos: como máximo 5 y 8 MB en total.'],tipo:['err','Algún archivo no tiene un formato permitido (JPG, PNG, WEBP, GIF, PDF o Word).'],error:['err','No se ha podido enviar. Inténtalo de nuevo o escríbenos a info@guias.ai.']};
var e=new URLSearchParams(location.search).get('envio'),b=document.getElementById('envio-msg');if(e&&m[e]&&b){b.textContent=m[e][1];b.className='note '+(m[e][0]=='ok'?'ok':'warn');b.hidden=false}
var f=document.getElementById('adjuntos'),i=document.getElementById('adj-info');if(f)f.addEventListener('change',function(){var s=0;for(var k=0;k<f.files.length;k++)s+=f.files[k].size;var bad=f.files.length>5||s>8*1024*1024;i.textContent=f.files.length+' archivo(s), '+(s/1048576).toFixed(1)+' MB'+(bad?' · Demasiado: máximo 5 archivos y 8 MB.':'');i.style.color=bad?'#b3261e':'';f.setCustomValidity(bad?'Máximo 5 archivos y 8 MB en total.':'')});})();</script>"""
FORM=lambda subj,fields,btn:f'<form class="f" action="mailto:{MAIL}?subject={subj}" method="post" enctype="text/plain">{fields}<button class="btn" type="submit">{btn}</button><p style="font-size:13px">Se abrirá tu programa de correo con el mensaje preparado. Revisamos cada aportación antes de publicarla.</p></form>'
F=lambda n,l,t='text',req=True:f'<label for="{n}">{l}</label><input id="{n}" name="{n}" type="{t}"{" required" if req else ""}>'
TA=lambda n,l:f'<label for="{n}">{l}</label><textarea id="{n}" name="{n}" required></textarea>'
page('/anade-tu-negocio/','Participa','Añade tu negocio gratis a Gavà Mar Sí','Añade tu <i>negocio</i>',
'Si tienes un negocio en Gavà Mar, la ficha básica en la guía es gratuita. Rellena el formulario y la publicamos tras revisarla.',
'<h2>Ficha gratuita</h2><ul><li>Nombre, categoría y descripción.</li><li>Dirección, teléfono, web y horario.</li><li>Enlace en el mapa.</li></ul>'+'<div id="formulario"></div><div class="note" id="envio-msg" hidden></div><form class="f" action="/enviar-negocio.php" method="post" enctype="multipart/form-data">'+F('nombre','Nombre del negocio')+F('categoria','Categoría (restaurante, hotel, tienda…)')+F('direccion','Dirección')+F('telefono','Teléfono','tel')+F('web','Web o redes','url',False)+F('email','Tu correo','email')+TA('descripcion','Descripción breve y horario')+'<label for="adjuntos">Fotos, logo o documentos (opcional)</label><input id="adjuntos" name="adjuntos[]" type="file" multiple accept=".jpg,.jpeg,.png,.webp,.gif,.pdf,.doc,.docx"><p class="hint" id="adj-info">Hasta 5 archivos y 8 MB en total. Formatos: JPG, PNG, WEBP, GIF, PDF o Word.</p><div style="position:absolute;left:-9999px" aria-hidden="true"><label for="web_empresa">No rellenar</label><input id="web_empresa" name="web_empresa" type="text" tabindex="-1" autocomplete="off"></div><input type="hidden" name="t" id="form-t" value=""><label class="chk" style="display:flex;gap:8px;align-items:flex-start;font-size:13px;margin:6px 0 12px"><input type="checkbox" name="privacidad" required style="width:auto;margin-top:3px"> <span>He leído la <a href="/politica-de-privacidad/">política de privacidad</a> y acepto que tratéis estos datos para revisar y publicar la ficha.</span></label><button class="btn" type="submit">Enviar mi negocio</button><p style="font-size:13px"><b>Qué pasa con tus datos:</b> el formulario y los archivos llegan por correo a info@guias.ai; los adjuntos no se guardan en el servidor web. Revisamos cada solicitud, te respondemos al correo que indiques y, si no se publica, borramos la solicitud y sus archivos en un máximo de 3 meses. Más detalles en la <a href="/politica-de-privacidad/">política de privacidad</a>.</p></form>'+FORM_JS+'<h2>¿Quieres más visibilidad?</h2><p>Ficha destacada, web propia o campañas locales: consulta los <a href="https://guias.ai/es/servicios/?origen=gavamar.si" rel="noopener">servicios para empresas de Guias.ai</a>.</p>',
kw='añadir negocio alta empresa ficha gratis anunciar publicidad')
page('/colabora/','Participa','Colabora con Gavà Mar Sí','Colabora con <i>la guía</i>',
'Envía un evento, propón una idea o únete al proyecto. Esta guía la hacemos entre todos.',
'<h2 id="evento">Envía un evento</h2>'+FORM('Evento%20para%20Gav%C3%A0%20Mar%20S%C3%AD',F('ev','Nombre del evento')+F('fecha','Fecha y hora')+F('lugar','Lugar')+F('email','Tu correo','email')+TA('detalle','Descripción, precio y enlace'),'Enviar evento')+'<h2>Únete al proyecto</h2><p>Buscamos vecinos y vecinas que quieran escribir, hacer fotos o revisar datos del barrio. Escríbenos a <a href="mailto:'+MAIL+'">'+MAIL+'</a>.</p>',
kw='colaborar evento enviar voluntario fotos escribir')
BAJA_JS="""<p id="baja-info">Si tu negocio aparece en la guía y prefieres no estar, tienes derecho a pedir la baja de la ficha: elige «Pedir la baja de una ficha», indica cuál es y cuéntanos que eres el titular. La borramos en un plazo máximo de 30 días.</p>
<script>(function(){var q=new URLSearchParams(location.search),s=document.getElementById('tipo');if(!s)return;var f=s.form,e=f.querySelector('[name=email]'),m=f.querySelector('[name=mensaje]'),l=document.querySelector('label[for=email]');
function u(){var b=s.value==='Pedir la baja de una ficha';e.required=b;if(l)l.textContent=b?'Tu correo':'Tu correo (opcional)';m.placeholder=b?'Si pides la baja, cuéntanos que eres el titular. Borramos la ficha en un plazo máximo de 30 días.':''}
s.addEventListener('change',u);if(q.get('baja')){s.value='Pedir la baja de una ficha';var p=f.querySelector('[name=pagina]');if(p&&q.get('pagina'))p.value=q.get('pagina');document.getElementById('baja-info').scrollIntoView()}u()})();</script>"""
page('/tu-opinion/','Participa','Tu opinión: corrige un dato o propón una mejora | Gavà Mar Sí','Tu <i>opinión</i>',
'¿Un horario que ha cambiado, un local que ha cerrado, una idea para la guía? Cuéntanoslo.',
FORM('Opini%C3%B3n%20sobre%20Gav%C3%A0%20Mar%20S%C3%AD','<label for="tipo">Tipo</label><select id="tipo" name="tipo"><option>Corregir un dato</option><option id="idea">Proponer una idea</option><option>Opinión sobre un sitio</option><option id="baja">Pedir la baja de una ficha</option></select>'+F('pagina','¿Qué página o sitio?',req=False)+F('email','Tu correo (opcional)','email',False)+TA('mensaje','Tu mensaje'),'Enviar')+BAJA_JS,
kw='opinion corregir error sugerencia idea contacto')
page('/normas/','Participa','Normas de la comunidad | Gavà Mar Sí','Normas de la <i>comunidad</i>','Para que la guía sea útil y fiable para todos.',
'<ul><li>Aporta información verdadera y comprobable.</li><li>Respeto: sin insultos, discriminación ni datos personales de terceros.</li><li>Sin publicidad encubierta en opiniones.</li><li>Las aportaciones se revisan antes de publicarse y podemos editarlas o no publicarlas.</li></ul>',kw='normas reglas comunidad')
page('/quienes-somos/','La guía','Quiénes somos | Gavà Mar Sí','Quiénes <i>somos</i>',
'Gavà Mar Sí es una web ciudadana e independiente sobre el barrio marítimo de Gavà, parte de la red de guías locales .si de Guias.ai.',
f'<p>No somos la web del Ajuntament ni representamos a ninguna administración. Recogemos información práctica, la comprobamos en fuentes oficiales y la explicamos de forma clara para vecinos y visitantes.</p><p>La guía la crea y administra Alejandro Rosás Navarro. Contacto: <a href="mailto:{MAIL}">{MAIL}</a>.</p><h2>Otras guías de la red</h2><div class="tagrow">'+''.join(f'<a href="https://{d}.si/">{n}</a>' for n,d in SIS)+'</div>',kw='quienes somos contacto sobre nosotros')
LEG='<p>Titular del sitio: Alejandro Rosás Navarro. Contacto: <a href="mailto:'+MAIL+'">'+MAIL+'</a>.</p>'
page('/aviso-legal/','Legal','Aviso legal | Gavà Mar Sí','Aviso <i>legal</i>','Condiciones de uso de gavamar.si.',
LEG+'<p>La información de esta web es orientativa y puede contener errores o estar desactualizada. Confirma siempre horarios, precios y normas en las fuentes oficiales. Los enlaces externos son responsabilidad de sus titulares.</p><p>Los textos se publican bajo licencia CC BY-NC 4.0 salvo indicación. Las fotografías tienen la licencia indicada en <a href="/creditos-de-las-fotos/">Créditos de las fotos</a>.</p>',kw='aviso legal')
page('/politica-de-privacidad/','Legal','Política de privacidad | Gavà Mar Sí','Política de <i>privacidad</i>','Cómo tratamos tus datos.',
LEG+'<p>Última actualización: 17 de diciembre de 2026.</p><h2>Qué datos tratamos y cómo llegan</h2><ul><li><b>Formulario «Añade tu negocio».</b> Se envía desde la web: el servidor recibe los datos (nombre del negocio, persona de contacto, correo, teléfono, dirección, descripción y lo que escribas) y los archivos que adjuntes (hasta 5, máximo 8 MB en total, en formato JPG, PNG, WEBP, GIF, PDF, DOC o DOCX), y los reenvía por correo electrónico a info@guias.ai. <b>Los archivos no se guardan en el servidor web</b>: solo existen de forma temporal mientras se procesa el envío y después quedan únicamente en el buzón de correo de la guía.</li><li><b>Formularios de colaboración y opinión.</b> Abren tu programa de correo con un mensaje ya preparado. Solo recibimos lo que decidas enviar.</li><li><b>Correos que nos escribas</b> directamente a info@guias.ai.</li></ul><p>No hay registro de usuarios, ni analítica, ni publicidad personalizada.</p><h2>Para qué los usamos</h2><p>Para revisar tu solicitud o aportación, responderte y, si se aprueba, publicar la ficha del negocio. En la ficha publicamos solo datos profesionales del negocio (nombre, dirección, teléfono, web, horario, descripción y las fotos que nos autorices). Nunca publicamos tu correo personal ni los documentos que no sean para la ficha.</p><h2>Base legal</h2><p>Tu consentimiento al enviar el formulario o escribirnos (art. 6.1.a RGPD) y, para las fichas publicadas, el interés legítimo de ofrecer una guía local útil (art. 6.1.f RGPD).</p><h2>Cuánto tiempo los guardamos</h2><ul><li>Solicitudes no aprobadas y sus adjuntos: se borran en un máximo de <b>3 meses</b> desde que respondemos.</li><li>Solicitudes aprobadas: mientras la ficha esté publicada, y se borran en un máximo de 3 meses después de darla de baja.</li><li>Correos de opinión y colaboración: hasta resolver la consulta y, como máximo, 12 meses.</li></ul><h2>Quién más interviene</h2><p>Los datos no se ceden a terceros. Intervienen solo los proveedores técnicos necesarios: el alojamiento web y el servicio de correo de la guía, dentro de la Unión Europea o con garantías equivalentes. La previsión del tiempo se pide desde tu navegador a Open-Meteo, que recibe tu dirección IP como en cualquier visita a una web.</p><h2>Tus derechos</h2><p>Puedes pedir el acceso, la rectificación, la supresión, la limitación u oposición y la portabilidad de tus datos, o retirar tu consentimiento, escribiendo a <a href="mailto:info@guias.ai">info@guias.ai</a>. Si tu negocio tiene ficha, también puedes pedir la baja desde la propia ficha. Si crees que no hemos atendido bien tu petición, puedes reclamar ante la <a href="https://www.aepd.es/" rel="noopener">Agencia Española de Protección de Datos ↗</a>.</p>',kw='privacidad datos rgpd')
page('/politica-de-cookies/','Legal','Política de cookies | Gavà Mar Sí','Política de <i>cookies</i>','Qué cookies usa esta web.',
'<p>Esta web no instala cookies propias ni de analítica o publicidad. La previsión del tiempo se carga desde Open-Meteo sin cookies. Si en el futuro añadimos analítica, te pediremos el consentimiento antes de activarla.</p>',kw='cookies')
page('/creditos-de-las-fotos/','Legal','Créditos de las fotos | Gavà Mar Sí','Créditos de las <i>fotos</i>','Autoría y licencia de las imágenes de la guía.',
'<table class="tbl"><tr><th>Imagen</th><th>Autoría y licencia</th></tr><tr><td>Edificios de viviendas en Gavà</td><td>Zarateman (2023), CC0, vía Wikimedia Commons. Redimensionada.</td></tr><tr><td>Paseo en el centro de Gavà</td><td>Zarateman (2023), CC0, vía Wikimedia Commons. Redimensionada.</td></tr><tr><td>Hotel Playafels, Castelldefels</td><td>Grey Geezer (2017), CC BY-SA 4.0, vía Wikimedia Commons. Redimensionada.</td></tr><tr><td>Autobús metropolitano en Gavà</td><td>The STB, CC BY-SA 4.0, vía Wikimedia Commons. Redimensionada.</td></tr><tr><td>Mina neolítica, Parc Arqueològic Mines de Gavà</td><td>Enric, CC BY-SA 3.0, vía Wikimedia Commons. Redimensionada.</td></tr><tr><td>Gigantes en una fiesta mayor de Gavà (hacia 1919)</td><td>Arxiu Fotogràfic del Centre Excursionista de Catalunya, dominio público, vía Wikimedia Commons. Recortada.</td></tr><tr><td>Primera línea de Gavà Mar</td><td>Pere López Brosa, CC BY-SA 4.0, vía Wikimedia Commons. Recortada y con contraste ajustado.</td></tr><tr><td>Playa de Castelldefels (la Pineda)</td><td>kallerna, CC BY-SA 4.0, vía Wikimedia Commons. Redimensionada.</td></tr><tr><td>Entrada del nuevo Hospital de Viladecans</td><td>Generalitat de Catalunya (2024), atribución, vía Wikimedia Commons. Redimensionada.</td></tr><tr><td>Mercat Municipal de Gavà, plaça Major</td><td>Enric (2015, Wiki Loves Monuments), CC BY-SA 3.0, vía Wikimedia Commons. Redimensionada.</td></tr><tr><td>Playa de Gavà</td><td>Cilindr0 (2012), CC BY-SA 3.0, vía Wikimedia Commons. Imagen redimensionada.</td></tr><tr><td>La Vela, avenida del Mar</td><td>Grey Geezer (2017), CC BY-SA 4.0, vía Wikimedia Commons. Recortada.</td></tr><tr><td>Pasarela en la Murtra</td><td>Pere López Brosa (pere prlpz), CC BY-SA 3.0, vía Wikimedia Commons. Recortada.</td></tr><tr><td>Espai natural del Remolar-Filipines</td><td>Jorge Franganillo, CC BY 3.0, vía Wikimedia Commons (Panoramio). Recortada.</td></tr><tr><td>Castell d’Eramprunyà</td><td>Pere López Brosa, CC BY-SA 4.0, vía Wikimedia Commons. Recortada.</td></tr><tr><td>Can Lluch, Museu de Gavà</td><td>Enric, CC BY-SA 3.0, vía Wikimedia Commons. Recortada.</td></tr><tr><td>Venus de Gavà</td><td>Enfo, CC BY-SA 4.0, vía Wikimedia Commons. Recortada.</td></tr><tr><td>Paseo en el límite con Castelldefels</td><td>Grey Geezer (2017), CC BY-SA 4.0, vía Wikimedia Commons. Recortada.</td></tr><tr><td>Estany de la Murtra</td><td>Pere López Brosa (pere prlpz), CC BY-SA 3.0, vía Wikimedia Commons. Recortada.</td></tr><tr><td>Objectiu: Neolític, Mines de Gavà</td><td>Leeris-AaG, CC BY-SA 4.0, vía Wikimedia Commons. Recortada.</td></tr><tr><td>Paseo marítimo, final en Gavà</td><td>Grey Geezer (2017), CC BY-SA 4.0, vía Wikimedia Commons. Recortada.</td></tr><tr><td>Vista aérea de Gavà Mar</td><td>Pere López Brosa, CC BY-SA 4.0, vía Wikimedia Commons. Recortada y con contraste ajustado.</td></tr><tr><td>Platja de Gavà Mar</td><td>Mcuesta, dominio público, vía Wikimedia Commons.</td></tr><tr><td>Fira de l’Espàrrec de Gavà</td><td>Alex Castella (2005), CC BY 2.0, vía Wikimedia Commons. Recortada.</td></tr><tr><td>Frutería en Gavà</td><td>Zarateman, CC0, vía Wikimedia Commons. Recortada.</td></tr><tr><td>Estació de Gavà</td><td>Pere López Brosa (pere prlpz), CC BY-SA 3.0, vía Wikimedia Commons. Recortada.</td></tr><tr><td>Plátanos de la avinguda del Mar</td><td>Pere López Brosa (pere prlpz), CC BY-SA 3.0, vía Wikimedia Commons. Recortada.</td></tr><tr><td>Camí de l’Arbre, rerapineda de Gavà</td><td>Pere López Brosa (pere prlpz), CC BY-SA 3.0, vía Wikimedia Commons. Recortada.</td></tr></table><p>¿Tienes fotos de Gavà Mar y quieres cederlas? <a href="/colabora/">Escríbenos</a>.</p>',kw='fotos creditos imagenes')
exec(open(BASE+'/negocios.py').read())
exec(open(BASE+'/paginas2.py').read())
exec(open(BASE+'/paginas3.py').read())
exec(open(BASE+'/historia.py').read())
exec(open(BASE+'/paginas4.py').read())
exec(open(BASE+'/agenda.py').read())
exec(open(BASE+'/experiencias.py').read())
exec(open(BASE+'/i18n.py').read())
exec(open(BASE+'/i18n_fichas.py').read())
exec(open(BASE+'/i18n_rest.py').read())
render_pages()
for _b in BIZ: ficha(_b)
HOME={
'es':dict(title='Gavà Mar Sí – La guía ciudadana de Gavà Mar',desc='Playa, pinar y dunas de Gavà Mar: qué ver, dónde comer y dormir, agenda, cómo llegar, salud y farmacias. Guía independiente y comprobada.',
 h1='Gavà Mar, entre <i>pinos y dunas.</i>',lead='La playa de Gavà para quien vive aquí todo el año y para quien viene a disfrutarla: qué ver, dónde comer y dormir, agenda, farmacias y cómo llegar.',
 ph='Restaurantes, farmacias, bus, playa…',ask='¿Qué buscas?',go='Buscar',top='Lo más consultado',
 chips=[('Playa','/playas/',1),('Farmacia de guardia','/salud/#guardia-hoy',0),('Cómo llegar','/moverse/',0),('Aparcar','/moverse/',0),('Dónde comer','/comer-y-beber/',0),('Agenda','/agenda/',0),('Directorio','/directorio/',0)],
 planT='Planifica tu visita',plan=[('Gavà Mar en un día','Playa, pinar y prehistoria en una jornada.','/gava-mar-en-un-dia/'),('Playa para perros','Dónde y cuándo pueden ir.','/blog/playa-para-perros-gava/'),('Cómo llegar en bus','L94, L95, GA2 y la L77 desde el aeropuerto.','/moverse/'),('Farmacia de guardia','Qué farmacia está abierta hoy.','/salud/#guardia-hoy')],
 expT='Explora Gavà Mar',expP='Todo Gavà Mar, para visitantes y para vecinos.',
 exp=[('playa','La playa','Unos 4 km de arena, dunas y pinar, con servicios en temporada.','/playas/'),('ver','Qué ver','El paseo, l’Estany de la Murtra y las minas neolíticas.','/visitar/'),('pino','Naturaleza','Dunas protegidas, pinar y humedales del delta.','/naturaleza/'),('comer','Comer y beber','Arroces frente al mar, chiringuitos y terrazas.','/comer-y-beber/'),('dormir','Dónde dormir','Hoteles y apartamentos a un paso de la arena.','/dormir/'),('tienda','Tiendas y servicios','Comercio de barrio y servicios del día a día.','/tiendas-y-servicios/'),('bus','Cómo llegar','Bus desde Barcelona, tren, coche y aparcar.','/moverse/'),('salud','Salud y farmacias','Urgencias, CAP, hospital y farmacia de guardia.','/salud/'),('historia','Historia','De la variscita a los campings de los sesenta.','/historia/'),('pino','Deportes','Tenis, pádel, hípica, yoga, bici y deportes de playa.','/deportes/'),('casa','Inmobiliarias','Agencias para comprar o alquilar en el barrio.','/inmobiliarias/'),('dir','Blog','Historias del barrio y planes para cada temporada.','/blog/')],
 agT='Próximamente en Gavà',agA='Toda la agenda →',ag=[('DIC','31','Fin de Año en Torre Lluc','Campanadas infantiles a las 12 h y fiesta a las 23.45 h',0),('ENE','2','Campamento de los Carteros Reales','Del 2 al 4 de enero · jardines del Museu',0),('ENE','5','Los Reyes llegan a Gavà Mar','17.15 h · playa, junto a la Vela',1)],
 wxT='El tiempo en Gavà Mar',wxS='Previsión de Open-Meteo.',
 dirT='En el directorio',dirA='Ver directorio →',dirP='Estamos dando de alta los negocios de Gavà Mar uno a uno, con datos comprobados. ¿Tienes uno? Sé de los primeros.',
 jT='Esta guía la hacemos entre todos.',jP='Opina, corrige y propón. Cada aportación se revisa antes de publicarse para que la guía sea fiable.',
 j=[('Añade tu negocio','Ficha gratuita en la guía.','/anade-tu-negocio/',0),('Envía un evento','Fiestas, mercados, actividades.','/colabora/#evento',0),('Corrige una ficha','¿Ha cambiado un horario? Avísanos.','/tu-opinion/',0),('Colabora con el proyecto','Fotos, textos y revisión de datos.','/colabora/',1)],
 ofT='Información oficial',ofP='Gavà Mar Sí es una web ciudadana e independiente. Horarios, precios y avisos pueden cambiar: consulta siempre las fuentes oficiales.',
 of=[('Ajuntament de Gavà',AJ),('Playas de Gavà (AMB)',AMB),('Bus metropolitano (AMB)',AMBBUS),('Meteocat','https://www.meteo.cat/prediccio/municipal/080898')],cap='Platja de Gavà'),
}
HOME['ca']=dict(HOME['es'],title='Gavà Mar Sí – La guia ciutadana de Gavà Mar',desc='Platja, pineda i dunes de Gavà Mar: què veure, on menjar i dormir, agenda, com arribar i farmàcies.',
 h1='Gavà Mar, entre <i>pins i dunes.</i>',lead='La platja de Gavà per a qui hi viu tot l’any i per a qui ve a gaudir-la: què veure, on menjar i dormir, agenda, farmàcies i com arribar.',
 ph='Restaurants, farmàcies, bus, platja…',ask='Què busques?',go='Cerca',top='El més consultat',
 chips=[('Platja','/playas/',1),('Farmàcia de guàrdia','/salud/#guardia-hoy',0),('Com arribar','/moverse/',0),('On menjar','/comer-y-beber/',0),('Agenda','/agenda/',0)],
 planT='Planifica la visita',plan=[('Gavà Mar en un dia','Platja, pineda i prehistòria.','/gava-mar-en-un-dia/'),('Platja per a gossos','On i quan hi poden anar.','/playas/'),('Com arribar en bus','L94, L95 i l’urbà GA2.','/moverse/'),('Farmàcia de guàrdia','Quina és oberta avui.','/salud/#guardia-hoy')],
 expT='Explora Gavà Mar',expP='Portes d’entrada per a visitants i veïns.',
 exp=[('playa','La platja','Uns 4 km de sorra, dunes i pineda.','/playas/'),('ver','Què veure','El passeig, l’Estany de la Murtra i les mines.','/visitar/'),('pino','Natura','Dunes, pineda i aiguamolls.','/naturaleza/'),('comer','Menjar i beure','Arrossos, xiringuitos i terrasses.','/comer-y-beber/'),('dormir','On dormir','Hotels i apartaments vora el mar.','/dormir/'),('tienda','Botigues i serveis','Comerç de barri.','/tiendas-y-servicios/'),('bus','Com arribar','Bus, tren, cotxe i aparcament.','/moverse/'),('salud','Salut i farmàcies','Urgències, CAP i guàrdies.','/salud/'),('historia','Història','De la variscita als càmpings.','/historia/')],
 agT='Properament a Gavà',agA='Tota l’agenda →',ag=[('DES','31','Cap d’Any a Torre Lluc','Campanades infantils a les 12 h i festa a les 23.45 h',0),('GEN','2','Campament dels Carters Reials','Del 2 al 4 de gener · jardins del Museu',0),('GEN','5','Els Reis arriben a Gavà Mar','17.15 h · platja, al costat de la Vela',1)],
 wxT='El temps a Gavà Mar',wxS='Previsió d’Open-Meteo.',dirT='Al directori',dirA='Directori →',dirP='Estem donant d’alta els negocis de Gavà Mar un a un. En tens un? Sigues dels primers.',
 jT='Aquesta guia la fem entre tots.',jP='Opina, corregeix i proposa. Revisem cada aportació abans de publicar-la.',
 j=[('Afegeix el teu negoci','Fitxa gratuïta.','/anade-tu-negocio/',0),('Envia un esdeveniment','Festes i activitats.','/colabora/#evento',0),('Corregeix una fitxa','Avisa’ns.','/tu-opinion/',0),('Col·labora','Fotos i textos.','/colabora/',1)],
 ofT='Informació oficial',ofP='Gavà Mar Sí és una web ciutadana i independent. Consulta sempre les fonts oficials.')
HOME['en']=dict(HOME['es'],title='Gavà Mar Sí – The local guide to Gavà Mar',desc='Beach, pine woods and dunes in Gavà Mar near Barcelona: what to see, where to eat and stay, events, getting there and pharmacies.',
 h1='Gavà Mar, between <i>pines and dunes.</i>',lead='Gavà’s beach neighbourhood, 20 minutes from Barcelona: what to see, where to eat and stay, what’s on, pharmacies and how to get here.',
 ph='Restaurants, pharmacies, bus, beach…',ask='What are you looking for?',go='Search',top='Most viewed',
 chips=[('Beach','/playas/',1),('Pharmacy on duty','/salud/#guardia-hoy',0),('Getting here','/moverse/',0),('Where to eat','/comer-y-beber/',0),('What’s on','/agenda/',0)],
 planT='Plan your visit',plan=[('Gavà Mar in a day','Beach, pines and prehistory.','/gava-mar-en-un-dia/'),('Dog beach','Where and when.','/playas/'),('Bus from Barcelona','Lines L94, L95 and GA2.','/moverse/'),('Pharmacy on duty','Which one is open today.','/salud/#guardia-hoy')],
 expT='Explore Gavà Mar',expP='Pages are in Spanish; your browser can translate them.',
 exp=[('playa','The beach','About 4 km of sand, dunes and pines.','/playas/'),('ver','What to see','The promenade, the Murtra lagoon and Neolithic mines.','/visitar/'),('pino','Nature','Protected dunes, pine woods and wetlands.','/naturaleza/'),('comer','Food & drink','Seafood rice, beach bars and terraces.','/comer-y-beber/'),('dormir','Where to stay','Hotels and apartments by the sea.','/dormir/'),('tienda','Shops & services','Everyday local shops.','/tiendas-y-servicios/'),('bus','Getting here','Bus, train, car and parking.','/moverse/'),('salud','Health','Emergencies, clinics and pharmacies.','/salud/'),('historia','History','From variscite mines to 1960s campsites.','/historia/')],
 agT='Coming up in Gavà',agA='Full calendar →',ag=[('DEC','31','New Year’s Eve at Torre Lluc','Kids’ chimes at noon and party at 23:45',0),('JAN','2','Royal Postmen’s Camp','2–4 January · Museum gardens',0),('JAN','5','The Three Kings land at Gavà Mar','17:15 · beach, by La Vela',1)],
 wxT='Weather in Gavà Mar',wxS='Forecast by Open-Meteo.',dirT='In the directory',dirA='Directory →',dirP='We are adding Gavà Mar businesses one by one. Own one? Be among the first.',
 jT='This guide is built together.',jP='Comment, correct and suggest. Every contribution is checked before publishing.',
 j=[('List your business','Free listing.','/anade-tu-negocio/',0),('Send an event','Festivals and activities.','/colabora/#evento',0),('Fix a listing','Tell us what changed.','/tu-opinion/',0),('Contribute','Photos and texts.','/colabora/',1)],
 ofT='Official information',ofP='Gavà Mar Sí is an independent community website. Always check official sources.',cap='Gavà beach')
XPH={'es':('Experiencias destacadas','Ocho maneras de vivir Gavà Mar.','Todas las experiencias →'),'ca':('Experiències destacades','Vuit maneres de viure Gavà Mar.','Totes les experiències →'),'en':('Featured experiences','Eight ways to enjoy Gavà Mar.','All experiences →')}
XPT={'ca':['Un dia perfecte a Gavà Mar','Restaurants davant del mar','Les millors terrasses','Com és viure a Gavà Mar','Passejades entre dunes','Gavà Mar amb nens','Escapades romàntiques','Esports a l’aire lliure'],
'en':['A day in Gavà Mar','Seafront restaurants','The best terraces','Living in Gavà Mar','Walks among the dunes','Gavà Mar with kids','Romantic getaways','Outdoor sports']}
def xpc(lang):
    out=''
    for i,(sl,t,img,cap,lead,_,_) in enumerate(XP):
        tt=t if lang=='es' else XPT[lang][i]
        sm=f'<small>{lead[:80].rsplit(" ",1)[0]}…</small>' if lang=='es' else ''
        out+=f'<a class="xp" href="/experiencias/{sl}/"><img src="/img/{img}" alt="{html.escape(cap)}" loading="lazy"><span><b>{tt}</b>{sm}</span></a>'
    return out
INDEX_HOME=INDEX[:]
for lang,c in HOME.items():
    chips=''.join(f'<a href="{u}"{" class=hot" if h else ""}>{n}</a>' for n,u,h in c['chips'])
    plan=''.join(f'<a class="plan" href="{u}"><b>{n} →</b><span>{d}</span></a>' for n,d,u in c['plan'])
    PH={'/playas/':'pasarela-atardecer.webp','/naturaleza/':'dunas-gava-mar.webp','/visitar/':'como-llegar-paseo.webp','/comer-y-beber/':'comer-el-torreon.webp','/dormir/':'dormir-hotel-playafels.webp','/tiendas-y-servicios/':'tiendas-fruteria-gava.webp','/moverse/':'transporte-bus-gava.webp','/salud/':'hospital-viladecans.webp','/historia/':'historia-mina-neolitica.webp','/deportes/':'paseo-limite-castelldefels.webp','/inmobiliarias/':'inmobiliarias-viviendas-gava.webp','/blog/':'blog-platja-gava-mar.webp'}
    exp=''.join(f'<a class="card" href="{u}"><div class="ph">{('<img src="/img/'+PH[u]+'" alt="" loading="lazy">') if u in PH else svg(k)}</div><div class="bd"><h3>{n}</h3><p>{d}</p></div></a>' for k,n,d,u in c['exp'])
    ag=''.join(f'<div class="ev{" sun" if s else ""}"><div class="d">{m}<b>{dd}</b></div><div><span class="label" style="margin:0">Gavà</span><h3>{n}</h3><p>{d}</p></div></div>' for m,dd,n,d,s in c['ag'])
    jj=''.join(f'<a href="{u}"{" class=hot" if h else ""}><b>{n}</b><span>{d}</span></a>' for n,d,u,h in c['j'])
    of=''.join(f'<a href="{u}" rel="noopener">{n}</a>' for n,u in c['of'])
    body=f'''<section class="hero"><div class="w"><div><span class="label">Gavà · Baix Llobregat · Barcelona</span><h1>{c['h1']}</h1><p class="lead">{c['lead']}</p>
<form class="search" role="search" action="{'/buscar/' if lang=='es' else HOMES[lang]+'buscar/'}"><input type="search" name="q" placeholder="{c['ph']}" aria-label="{c['ask']}" autocomplete="off"><button class="btn" type="submit">{c['go']}</button></form><div class="results" aria-live="polite"></div>
<span class="label" style="margin-top:18px">{c['top']}</span><div class="chips">{chips}</div></div>
<figure><img src="/img/pasarela-dunas.webp" alt="{c['cap']}" width="760" height="570" fetchpriority="high"><figcaption>✦ {c['cap']}</figcaption></figure></div></section>
<section class="band"><div class="w"><h2>{c['planT']}</h2><div class="grid g4">{plan}</div></div></section>
<section class="band soft"><div class="w"><div class="head"><div><h2>{XPH[lang][0]}</h2><p style="margin:8px 0 0">{XPH[lang][1]}</p></div><a href="/experiencias/">{XPH[lang][2]}</a></div><div class="xpgrid">{xpc(lang)}</div></div></section>
<section class="band" style="padding-top:10px"><div class="w"><div class="head"><div><h2>{c['expT']}</h2><p style="margin:8px 0 0">{c['expP']}</p></div></div><div class="grid">{exp}</div></div></section>
<section class="band soft"><div class="w"><div class="head"><h2>{c['agT']}</h2><a href="/agenda/">{c['agA']}</a></div><div class="grid">{ag}</div></div></section>
<section class="band"><div class="w"><div class="head"><h2>{ {'es':'Del blog','ca':'Del blog','en':'From the blog'}[lang] }</h2><a href="/blog/">{ {'es':'Todas las entradas →','ca':'Totes les entrades →','en':'All posts →'}[lang] }</a></div><div class="grid posts">{''.join(post_card(p) for p in POSTS[:3])}</div></div></section>
<section class="band"><div class="w"><h2>{c['wxT']}</h2><div id="wx" class="wx" data-l="{lang}"><div class="now" style="grid-column:1/-1">…</div></div><p style="font-size:12px;margin-top:8px">{c['wxS']} <a href="/el-tiempo/">Previsión completa y estado del mar →</a></p></div></section>
<section class="band soft"><div class="w"><div class="head"><h2>{c['dirT']}</h2><a href="/directorio/">{c['dirA']}</a></div>{fichas_cards([b for b in BIZ if b['sec'] in ('comer','dormir','deporte')][:0] or sorted(BIZ,key=lambda b:-(b.get('votes_count') or 0))[:6])}</div></section>
<section class="band join"><div class="w"><span class="label" style="color:#f6c453">{T[lang]['c2']}</span><h2>{c['jT']}</h2><p>{c['jP']}</p><div class="grid g4">{jj}</div></div></section>
<section class="band"><div class="w"><h2>{c['ofT']}</h2><p>{c['ofP']}</p><div class="tagrow">{of}</div></div></section>'''
    if lang!='es': body=_lk(body,lang)
    INDEX.clear(); INDEX.extend(INDEX_HOME)
    doc(HOMES[lang],c['title'],c['desc'],body,lang=lang,search=True,
        extra_head='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"WebSite","name":"Gavà Mar Sí","url":SITE+HOMES[lang],"inLanguage":lang,"publisher":{"@type":"Organization","name":"Gavà Mar Sí","url":SITE,"logo":SITE+"/img/favicon.svg","email":MAIL,"parentOrganization":{"@type":"Organization","name":"Guias.ai","url":"https://guias.ai/"}},"about":{"@type":"Place","name":"Gavà Mar","address":{"@type":"PostalAddress","addressLocality":"Gavà","addressRegion":"Barcelona","addressCountry":"ES"},"geo":{"@type":"GeoCoordinates","latitude":41.268,"longitude":2.024}}},ensure_ascii=False)+'</script>')
# 404
os.makedirs(OUT+'/404tmp',exist_ok=True)
doc('/404tmp/','Página no encontrada | Gavà Mar Sí','No encontramos esta página.','<section class="phead"><div class="w"><span class="label">Error 404</span><h1>Esta página se ha ido <i>a la playa.</i></h1><p class="lead">No la encontramos. Prueba desde la portada o el buscador.</p><a class="btn" href="/">Ir a la portada</a></div></section>')
shutil.move(OUT+'/404tmp/index.html',OUT+'/404.html'); os.rmdir(OUT+'/404tmp')
open(OUT+'/img/favicon.svg','w').write(LOGO.replace('width="44" height="44" ','').replace(' aria-hidden="true"',' xmlns="http://www.w3.org/2000/svg"'))
# ---- Índices de búsqueda: uno por idioma, con accesos directos por intención
INTENTS=[
 ('parking aparcamiento aparcamientos aparcar aparcament aparcaments car park carpark zona azul','/moverse/#coche',{'es':('Aparcar en Gavà Mar','Aparcamientos gratuitos y de pago, zona azul y consejos para el verano.'),'ca':('Aparcar a Gavà Mar','Aparcaments gratuïts i de pagament, zona blava i consells per a l’estiu.'),'en':('Parking in Gavà Mar','Free and paid car parks, blue zones and summer tips.')}),
 ('playa playas platja platges beach beaches','/playas/',{'es':('Las playas de Gavà Mar','Las cinco playas, con servicios, accesos y aparcamiento.'),'ca':('Les platges de Gavà Mar','Les cinc platges, amb serveis, accessos i aparcament.'),'en':('The beaches of Gavà Mar','All five beaches, with facilities, access and parking.')}),
 ('farmacia farmacias guardia farmacies farmacia pharmacy pharmacies chemist','/salud/#guardia-hoy',{'es':('Farmacia de guardia','La farmacia de guardia de hoy y las farmacias abiertas.'),'ca':('Farmàcia de guàrdia','La farmàcia de guàrdia d’avui i les farmàcies obertes.'),'en':('Pharmacy on duty','Today’s pharmacy on duty and open pharmacies.')}),
 ('hospital urgencias urgencies emergencia emergency emergencies cap medico doctor salud salut health','/salud/',{'es':('Salud y farmacias','Urgencias, hospital, CAP y farmacias.'),'ca':('Salut i farmàcies','Urgències, hospital, CAP i farmàcies.'),'en':('Health and pharmacies','Emergencies, hospital, health centre and pharmacies.')}),
 ('bus autobus autobuses autobusos transporte transport movilidad mobilitat tren train taxi aeropuerto aeroport airport l77 l94 l95 l99 ga2','/moverse/',{'es':('Transporte y movilidad','Autobuses, paradas, tren, aeropuerto, taxi y aparcamientos.'),'ca':('Transport i mobilitat','Autobusos, parades, tren, aeroport, taxi i aparcaments.'),'en':('Getting around','Buses, stops, train, airport, taxi and parking.')}),
 ('restaurante restaurantes restaurant restaurants comer menjar eat food paella arroz arros','/comer-y-beber/',{'es':('Comer y beber','Restaurantes, chiringuitos y cafés de Gavà Mar.'),'ca':('Menjar i beure','Restaurants, xiringuitos i cafès de Gavà Mar.'),'en':('Food & drink','Restaurants, beach bars and cafés in Gavà Mar.')}),
 ('hotel hoteles hotels dormir alojamiento allotjament accommodation stay','/dormir/',{'es':('Dónde dormir','Hoteles y apartamentos junto al mar.'),'ca':('On dormir','Hotels i apartaments vora el mar.'),'en':('Where to stay','Hotels and apartments by the sea.')}),
 ('apartamento apartamentos apartament apartaments apartment apartments hut','/dormir/#apartamentos',{'es':('Apartamentos turísticos','Qué comprobar antes de alquilar y alojamientos del directorio.'),'ca':('Apartaments turístics','Què cal comprovar abans de llogar i allotjaments del directori.'),'en':('Holiday apartments','What to check before renting, and listings.')}),
 ('inmobiliaria inmobiliarias immobiliaria immobiliaries estate agent agents vivienda habitatge housing piso pisos','/inmobiliarias/',{'es':('Inmobiliarias','Agencias para comprar, vender o alquilar en Gavà Mar.'),'ca':('Immobiliàries','Agències per comprar, vendre o llogar a Gavà Mar.'),'en':('Estate agents','Agencies to buy, sell or rent in Gavà Mar.')}),
 ('perro perros gos gossos dog dogs','/blog/playa-para-perros-gava/',{'es':('Playa para perros','Dónde está, horario y normas.'),'ca':('Platja per a gossos','On és, horari i normes.'),'en':('Dog beach','Where it is, hours and rules.')}),
 ('tiempo temps weather meteo forecast','/el-tiempo/',{'es':('El tiempo','Previsión, estado del mar y temperatura del agua.'),'ca':('El temps','Previsió, estat del mar i temperatura de l’aigua.'),'en':('Weather','Forecast, sea conditions and water temperature.')}),
 ('agenda eventos events actes fiestas festes navidad nadal christmas reyes reis kings','/agenda/',{'es':('Agenda','Navidad, Reyes y fiestas del año.'),'ca':('Agenda','Nadal, Reis i festes de l’any.'),'en':('What’s on','Christmas, Three Kings and annual festivals.')}),
 ('historia historia history','/historia/',{'es':('Historia de Gavà Mar','Once capítulos y una cronología.'),'ca':('Història de Gavà Mar','Onze capítols i una cronologia.'),'en':('History of Gavà Mar','Eleven chapters and a timeline.')}),
 ('ninos nino nens nen kids children family familia','/experiencias/gava-mar-con-ninos/',{'es':('Gavà Mar con niños','Planes para ir con niños.'),'ca':('Gavà Mar amb nens','Plans per anar-hi amb nens.'),'en':('Gavà Mar with children','Ideas for going with children.')}),
]
_IDXL={'es':[dict(e,l='es') for e in INDEX_HOME],'ca':[],'en':[]}
_KW={e['u']:e.get('k','') for e in INDEX_HOME}
for e in (TINDEX if 'TINDEX' in globals() else []):
    es_u=e['u'][3:]
    _IDXL[e['l']].append(dict(e,k=(e.get('k','')+' '+_KW.get(es_u,'')).strip()))
for keys,u,tx in INTENTS:
    for lg in ('es','ca','en'):
        t,d=tx[lg]; _IDXL[lg].insert(0,{'u':(u if lg=='es' else '/'+lg+u),'t':t,'d':d,'k':'','q':keys,'l':lg})
for lg,v in _IDXL.items():
    seen=set(); out=[]
    for e in v:
        if e['u'] in seen: continue
        seen.add(e['u']); out.append(e)
    open(OUT+f'/assets/indice-{lg}.json','w').write(json.dumps(out,ensure_ascii=False,separators=(',',':')))
for _l,_hp in HOMES.items():
    _bp='/buscar/' if _l=='es' else _hp+'buscar/'
    _t={'es':('Buscar en Gavà Mar Sí','Buscar','Busca negocios, playas, transporte, salud y todo lo que hay en la guía.'),'ca':('Cerca a Gavà Mar Sí','Cercar','Cerca negocis, platges, transport, salut i tot el que hi ha a la guia.'),'en':('Search Gavà Mar Sí','Search','Find businesses, beaches, transport, health and everything in the guide.')}[_l]
    doc(_bp,_t[0],_t[2],f'''<section class="phead"><div class="w"><h1>{_t[0].replace('Gavà Mar Sí','<i>Gavà Mar Sí</i>')}</h1><p class="lead">{_t[2]}</p></div></section><div class="w page"><article class="prose" id="buscar" aria-live="polite"></article></div>''',lang=_l,extra_head='<meta name="robots" content="noindex,follow">')
urls=list(dict.fromkeys(list(HOMES.values())+[p[0] for p in PAGES]+['/directorio/'+x['slug']+'/' for x in BIZ]+[f'/{l}/directorio/'+x['slug']+'/' for l in ('ca','en') for x in BIZ]))
# lastmod real: se mantiene la fecha anterior si la página no ha cambiado; si cambia, la fecha de hoy (Madrid); los artículos, nunca antes de su fecha
import datetime as _dt, re as _r2
try:
    from zoneinfo import ZoneInfo as _Z; _hoy=_dt.datetime.now(_Z('Europe/Madrid')).date().isoformat()
except Exception: _hoy=_dt.date.today().isoformat()
_prev={}
try: _prev=dict(_r2.findall(r'<loc>'+_r2.escape(SITE)+r'([^<]+)</loc><lastmod>([^<]+)</lastmod>',open(ROOT+'/sitemap.xml').read()))
except Exception: pass
_pd={'/blog/'+p['slug']+'/':p['date'] for p in POSTS}
def _clean(h): return _r2.sub(r'\?v=[0-9a-f]{8}','',h)
def _lastmod(u):
    f=u.strip('/')+'/index.html' if u!='/' else 'index.html'
    try: same=_clean(open(OUT+'/'+f).read())==_clean(open(ROOT+'/'+f).read())
    except Exception: same=False
    d=_prev.get(u) if same and _prev.get(u) else _hoy
    return max(d,_pd.get(u,'0'))
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{SITE}{u}</loc><lastmod>{_lastmod(u)}</lastmod></url>' for u in urls)+'</urlset>\n')
open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
open(OUT+'/llms.txt','w').write('# Gavà Mar Sí\n> Guía ciudadana e independiente de Gavà Mar, el barrio marítimo de Gavà (Barcelona).\n\n'+''.join(f'- [{p[3].replace("<i>","").replace("</i>","")}]({SITE}{p[0]}): {p[4]}\n' for p in PAGES))
open(OUT+'/.htaccess','w').write(''.join(f'Redirect 301 /directorio/{a}/ /directorio/{z}/\n' for a,z in REDIR.items() if z in {b['slug'] for b in BIZ})+'ErrorDocument 404 /404.html\nDirectoryIndex index.html\nOptions -Indexes\n<IfModule mod_rewrite.c>\nRewriteEngine On\nRewriteRule ^_gen(/|$) - [R=404,L]\nRewriteCond %{HTTPS} off\nRewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]\nRewriteCond %{HTTP_HOST} ^www\\.(.+)$ [NC]\nRewriteRule ^ https://%1%{REQUEST_URI} [L,R=301]\n</IfModule>\n<IfModule mod_expires.c>\nExpiresActive On\nExpiresByType image/webp "access plus 1 year"\nExpiresByType text/css "access plus 1 month"\nExpiresByType application/javascript "access plus 1 month"\nExpiresByType application/json "access plus 1 week"\n</IfModule>\n')
print(len(urls),'páginas')

# ---- Copiar el resultado a la raíz del repo, sin tocar .git, _gen ni README.md
KEEP={'.git','_gen','README.md'}
for n in _os.listdir(ROOT):
    if n in KEEP: continue
    p=_os.path.join(ROOT,n)
    shutil.rmtree(p) if _os.path.isdir(p) and not _os.path.islink(p) else _os.remove(p)
for n in _os.listdir(OUT):
    p=_os.path.join(OUT,n)
    (shutil.copytree if _os.path.isdir(p) else shutil.copy2)(p,_os.path.join(ROOT,n))
shutil.rmtree(_os.path.dirname(OUT))
print('Web generada en',ROOT)

if __name__ == '__main__':
    # Bloque de enlaces a prevenir.si (seguros y prevención) en las páginas que encajan
    import sys as _s_pv; _s_pv.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import red_prevenir; red_prevenir.apply('gavamar.si', ROOT)
