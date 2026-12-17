(function(){
var t=document.querySelector('.menu-t'),n=document.querySelector('.nav');
if(t)t.onclick=function(){var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o)};
var y=document.querySelectorAll('.yr');for(var i=0;i<y.length;i++)y[i].textContent=new Date().getFullYear();
// buscador (portada, barra superior y página /buscar/)
var L0=document.documentElement.lang||'es';
var MSG={es:['Buscar en la guía…','Nada en la guía. Buscar «','» en el mapa ↗','Ver todos los resultados →','resultados para'],ca:['Cerca a la guia…','Res a la guia. Cerca «','» al mapa ↗','Veure tots els resultats →','resultats per a'],en:['Search the guide…','Nothing in the guide. Search «','» on the map ↗','See all results →','results for']}[L0]||0;
var norm=function(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')};
var stem=function(x){return x.replace(/(es|s)$/,'')};
 var STOP=['de','la','el','en','los','las','del','y','a','un','una','i','les','els','the','in','of','and','to','for','near','cerca','prop','donde','on'];
 var SYN=[['restaurante','restaurantes','restauracion','comer','comida','gastronomia','arroz','paella','marisco','restaurant','restaurants','food','eat','menjar','dinar','sopar'],
 ['terraza','terrazas','chiringuito','guingueta','cafe','cafeteria','terrassa','terrace'],
 ['hotel','hoteles','alojamiento','dormir','hostal','hotels','accommodation','allotjament','stay','sleep'],
 ['apartamento','apartamentos','turistico','apartment','apartments','apartament','apartaments','holiday'],
 ['farmacia','farmacias','guardia','pharmacy','pharmacies','farmacies','guardia'],
 ['inmobiliaria','inmobiliarias','agencia','vivienda','piso','pisos','alquiler','immobiliaria','habitatge','real estate','estate','housing','rent'],
 ['parking','aparcamiento','aparcar','aparcament'],
 ['playa','playas','platja','platges','beach','beaches','arena','dunas'],
 ['autobus','bus','transporte','movilidad','transport','mobilitat','aeropuerto','airport','aeroport','tren','train','l77','l94','l95'],
 ['salud','medico','hospital','urgencias','salut','health','doctor','emergency','dentista','dentist'],
 ['tienda','tiendas','comercio','supermercado','botiga','shop','shops','supermarket','store'],
 ['deporte','deportes','tenis','padel','gimnasio','esport','sport','sports','gym','kitesurf','bici'],
 ['ninos','nino','familia','infantil','nens','kids','children','family'],
 ['tiempo','meteo','temps','weather','forecast'],
 ['historia','historia','history','museo','museu','minas']];

function gmSearch(IDX,q,lim){var k=norm(q.trim());if(!k)return [];
  var w=k.split(/\s+/).filter(function(x){return x.length>1&&STOP.indexOf(x)<0});if(!w.length)w=[k];
  var alts=w.map(function(x){var st=stem(x),a=[x,st];SYN.forEach(function(g){if(g.some(function(y){return y==x||stem(y)==st}))a=a.concat(g)});return a});
  var raw=k.split(/\s+/);return IDX.map(function(p){if(p.q){var qq=' '+p.q+' ',hitq=raw.some(function(x){return qq.indexOf(' '+x+' ')>-1||qq.indexOf(' '+stem(x)+' ')>-1});return hitq?{p:p,s:100}:null}var h=norm(p.t+' '+p.d+' '+p.k),t=norm(p.t),sc=0;
    for(var i=0;i<alts.length;i++){var hit=0;for(var j=0;j<alts[i].length;j++){var y=alts[i][j];if(t.indexOf(y)>-1){hit=Math.max(hit,4)}else if(h.indexOf(y)>-1){hit=Math.max(hit,1)}}if(!hit)return null;sc+=hit}
    if(p.u.indexOf('/directorio/')<0)sc+=2;return {p:p,s:sc}}).filter(Boolean).sort(function(a,b){return b.s-a.s}).slice(0,lim||12).map(function(x){return x.p})}
var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
function item(p){return '<a href="'+p.u+'"><b>'+esc(p.t)+'</b><small>'+esc(p.d)+'</small></a>'}
function none(q){return '<a href="https://www.google.com/maps/search/'+encodeURIComponent(q+' Gavà Mar')+'" rel="noopener">'+MSG[1]+esc(q)+MSG[2]+'</a>'}
var SP=L0==='es'?'/buscar/':'/'+L0+'/buscar/';var IDXP=null;function idx(cb){if(!IDXP)IDXP=fetch('/assets/indice-'+L0+'.json?v='+(document.querySelector('link[href*="estilo.css"]').href.split('v=')[1]||'')).then(function(r){return r.json()});IDXP.then(cb)}
function bind(f,r,lim){if(!f||!r)return;var q=f.querySelector('input');
  var go=function(){var v=q.value.trim();if(!v){r.classList.remove('show');return}idx(function(I){var out=gmSearch(I,v,lim);r.innerHTML=(out.length?out.map(item).join('')+(out.length>=lim?'<a class="all" href="'+SP+'?q='+encodeURIComponent(v)+'"><b>'+MSG[3]+'</b></a>':''):none(v));r.classList.add('show')})};
  q.addEventListener('input',go);q.addEventListener('focus',function(){idx(function(){})});
  f.addEventListener('submit',function(e){e.preventDefault();location.href=SP+'?q='+encodeURIComponent(q.value.trim())});
  document.addEventListener('click',function(e){if(!f.contains(e.target)&&!r.contains(e.target))r.classList.remove('show')});
  q.addEventListener('keydown',function(e){if(e.key==='Escape'){r.classList.remove('show');q.blur()}})}
bind(document.querySelector('.search'),document.querySelector('.search~.results'),8);
bind(document.querySelector('.hs'),document.querySelector('.hs .hres'),8);
var B=document.getElementById('buscar');
if(B){var qs=new URLSearchParams(location.search).get('q')||'',bi=document.querySelector('.hs input'),bq=bi;if(bi){bi.value=qs;bi.focus()}
  var run=function(v){if(!v){B.innerHTML='';return}idx(function(I){var out=gmSearch(I,v,200);var pages=out.filter(function(p){return p.u.indexOf('/directorio/')!==0}),biz=out.filter(function(p){return p.u.indexOf('/directorio/')===0});
    B.innerHTML='<p class="small">'+out.length+' '+MSG[4]+' «'+esc(v)+'»</p>'+(pages.length?'<h2>'+({es:'Secciones y artículos',ca:'Seccions i articles',en:'Sections and articles'}[L0])+'</h2><div class="results show sr">'+pages.map(item).join('')+'</div>':'')+(biz.length?'<h2>'+({es:'Negocios',ca:'Negocis',en:'Businesses'}[L0])+' ('+biz.length+')</h2><div class="results show sr">'+biz.map(item).join('')+'</div>':'')+(out.length?'':'<div class="results show sr">'+none(v)+'</div>')})};
  run(qs);var bf=document.querySelector('.hs');if(bf)bf.addEventListener('submit',function(e){e.preventDefault();e.stopImmediatePropagation();var v=bq.value.trim();history.replaceState(null,'',SP+'?q='+encodeURIComponent(v));document.querySelector('.hres').classList.remove('show');run(v)},true)}
// tiempo (Open-Meteo, sin clave)
var wx=document.getElementById('wx');
if(wx){var L=wx.getAttribute('data-l')||'es',D={es:['dom','lun','mar','mié','jue','vie','sáb'],ca:['dg','dl','dt','dc','dj','dv','ds'],en:['Sun','Mon','Tue','Wed','Thu','Fri','Sat']}[L],NOW={es:'Ahora',ca:'Ara',en:'Now'}[L];
 var ic=function(c){return c<1?'☀️':c<3?'⛅':c<4?'☁️':c<50?'🌫️':c<70?'🌧️':c<80?'🌨️':c<95?'🌦️':'⛈️'};
 fetch('https://api.open-meteo.com/v1/forecast?latitude=41.268&longitude=2.024&current=temperature_2m,weather_code,wind_speed_10m&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max&timezone=Europe%2FMadrid&forecast_days='+((+wx.getAttribute('data-days')||5)+1))
 .then(function(x){return x.json()}).then(function(d){var h='<div class="now">'+NOW+'<b>'+Math.round(d.current.temperature_2m)+'°</b>'+ic(d.current.weather_code)+' '+Math.round(d.current.wind_speed_10m)+' km/h</div>';
  for(var i=1;i<d.daily.time.length;i++){var dt=new Date(d.daily.time[i]+'T12:00');h+='<div>'+D[dt.getDay()]+' '+dt.getDate()+'<b>'+Math.round(d.daily.temperature_2m_max[i])+'°</b>'+ic(d.daily.weather_code[i])+' '+Math.round(d.daily.temperature_2m_min[i])+'° · '+d.daily.precipitation_probability_max[i]+'%</div>'}
  wx.innerHTML=h}).catch(function(){wx.innerHTML='<div class="now" style="grid-column:1/-1"><a href="https://www.meteo.cat/prediccio/municipal/080898" rel="noopener">Consulta la previsión en Meteocat ↗</a></div>'});
}
})();
// página del tiempo: hora a hora, mar, sol
(function(){var h=document.getElementById('wxh');if(!h)return;
var ic=function(c){return c<1?'☀️':c<3?'⛅':c<4?'☁️':c<50?'🌫️':c<70?'🌧️':c<80?'🌨️':c<95?'🌦️':'⛈️'};
fetch('https://api.open-meteo.com/v1/forecast?latitude=41.268&longitude=2.024&hourly=temperature_2m,weather_code,precipitation_probability,wind_speed_10m&daily=sunrise,sunset,uv_index_max&timezone=Europe%2FMadrid&forecast_days=2').then(function(r){return r.json()}).then(function(d){
 var now=new Date(),i0=d.hourly.time.findIndex(function(t){return new Date(t)>=now}),o='';
 for(var i=Math.max(i0,0);i<Math.max(i0,0)+24;i++){o+='<div><small>'+d.hourly.time[i].slice(11,16)+'</small><b>'+Math.round(d.hourly.temperature_2m[i])+'°</b>'+ic(d.hourly.weather_code[i])+'<small>'+d.hourly.precipitation_probability[i]+'% · '+Math.round(d.hourly.wind_speed_10m[i])+' km/h</small></div>'}
 h.innerHTML=o;
 document.getElementById('sol').innerHTML='<div>Amanecer<b>'+d.daily.sunrise[0].slice(11)+'</b></div><div>Atardecer<b>'+d.daily.sunset[0].slice(11)+'</b></div><div>Índice UV máx.<b>'+Math.round(d.daily.uv_index_max[0])+'</b></div>';
}).catch(function(){h.innerHTML='<p>No se ha podido cargar la previsión.</p>'});
fetch('https://marine-api.open-meteo.com/v1/marine?latitude=41.262&longitude=2.03&current=wave_height,wave_direction,wave_period,sea_surface_temperature&daily=wave_height_max&timezone=Europe%2FMadrid&forecast_days=3').then(function(r){return r.json()}).then(function(m){var c=m.current;
 document.getElementById('mar').innerHTML='<div class="now">Agua<b>'+Math.round(c.sea_surface_temperature)+'°</b>temperatura del mar</div><div>Olas<b>'+c.wave_height.toFixed(1)+' m</b>ahora</div><div>Periodo<b>'+Math.round(c.wave_period)+' s</b></div><div>Mañana<b>'+m.daily.wave_height_max[1].toFixed(1)+' m</b>olas máx.</div><div>Pasado<b>'+m.daily.wave_height_max[2].toFixed(1)+' m</b>olas máx.</div>';
}).catch(function(){document.getElementById('mar').innerHTML='<p>No se ha podido cargar el estado del mar.</p>'});
})();

/* Ampliar fotos al pulsarlas (fuera de las tarjetas, que ya enlazan a su sección) */
(function(){
  function open(img){
    var cap=img.closest('figure')&&img.closest('figure').querySelector('figcaption');
    var d=document.createElement('div');d.className='lb';d.setAttribute('role','dialog');d.setAttribute('aria-label','Foto ampliada');
    d.innerHTML='<button aria-label="Cerrar">×</button>';
    var big=document.createElement('img');big.src=img.currentSrc||img.src;big.alt=img.alt;d.appendChild(big);
    if(cap||img.alt){var p=document.createElement('p');p.textContent=(cap?cap.textContent:img.alt).replace(/^✦\s*/,'');d.appendChild(p)}
    function close(){d.remove();document.removeEventListener('keydown',esc)}
    function esc(e){if(e.key==='Escape')close()}
    d.addEventListener('click',close);document.addEventListener('keydown',esc);document.body.appendChild(d);
  }
  document.querySelectorAll('main img, .prose img, .hero figure img, .ph-img, .phfig img').forEach(function(img){
    if(img.closest('a')||img.closest('header')||img.closest('.lb'))return;
    img.classList.add('zoomable');img.tabIndex=0;
    img.addEventListener('click',function(){open(img)});
    img.addEventListener('keydown',function(e){if(e.key==='Enter')open(img)});
  });
})();
