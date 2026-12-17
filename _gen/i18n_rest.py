# ===== RESTO DE SECCIONES EN CATALÁN E INGLÉS
# Traducción por segmentos de texto: cada nodo de texto del HTML en castellano se busca en
# i18n/segmentos.json (texto exacto, sin espacios de los extremos). Los nombres propios y el
# código se quedan igual. Las tarjetas de negocios usan las mismas traducciones que las fichas.
import json as _json, re
SEG=_json.load(open(BASE+'/i18n/segmentos.json'))
_RPATHS=[p[0] for p in list(PAGES) if not p[0].startswith(('/ca/','/en/')) and p[0] not in TPATHS]
TPATHS.extend(_RPATHS)
_FICHAS={'/directorio/'+b['slug']+'/' for b in BIZ}
def _segtx(s,lang):
    if not s: return s
    d=SEG[lang]
    def node(m):
        t=m.group(1); k=t.strip()
        if k.startswith('› ') and k[2:] in d:
            return '>'+t.replace(k[2:],d[k[2:]])+'<'
        if k in d:
            a=t[:len(t)-len(t.lstrip())]; z=t[len(t.rstrip()):]
            return '>'+a+d[k]+z+'<'
        return m.group(0)
    def attr(m):
        k=m.group(2)
        return f'{m.group(1)}="{d.get(k,k)}"'
    # texto entre etiquetas, sin tocar <script> ni <style>
    out=[];pos=0
    for sm in re.finditer(r'<(script|style)\b.*?</\1>',s,re.S):
        out.append(re.sub(r'>([^<>]+)<',node,s[pos:sm.start()])); out.append(sm.group(0)); pos=sm.end()
    out.append(re.sub(r'>([^<>]+)<',node,s[pos:]))
    s=''.join(out)
    s=re.sub(r'\b(alt|placeholder|aria-label|title)="([^"]+)"',attr,s)
    return s
def _whole(s,lang):
    # campos sueltos (título, h1, entradilla…): se buscan enteros
    if not s: return s
    d=SEG[lang]; k=s.strip()
    return d.get(k,None) or _segtx('>'+s+'<',lang)[1:-1]
def _lkall(s,lang):
    def rep(m):
        u=m.group(1); path=u.split('#')[0]
        if path in TPATHS or path in _FICHAS: return f'href="/{lang}{u}"'
        return m.group(0)
    s=re.sub(r'href="(/[^"]*)"',rep,s)
    return s.replace('href="/"',f'href="{HOMES[lang]}"')
_lk=_lkall
def _rest_tr(s,lang):
    if not s: return s
    s=_segtx(s,lang)
    s=ficha_tr(s,lang)  # tarjetas de negocios, categorías y enlaces
    return s
for p in list(PAGES):
    if p[0] not in _RPATHS: continue
    ALT.setdefault(p[0],{'es':p[0]})
    for lang in ('ca','en'):
        path,label,title,h1,lead,prose,aside,desc,crumb=p
        np=(f'/{lang}{path}',_whole(label,lang),_whole(title,lang),_whole(h1,lang),_whole(lead,lang),_rest_tr(prose,lang),_rest_tr(aside,lang),_whole(desc,lang) if desc!=lead else _whole(lead,lang),_lkall(_whole(crumb,lang),lang) if crumb else None)
        PAGES.append(np); LANGPAGE[np[0]]=lang; ALT[p[0]][lang]=np[0]
        TINDEX.append({'u':np[0],'t':re.sub('<[^>]+>','',np[3]),'d':re.sub('<[^>]+>','',np[4] or '')[:110],'k':np[1],'l':lang})
        hi=HEADIMG.get(path)
        if hi: HEADIMG[np[0]]=(hi[0],_whole(hi[1],lang))
for k,v in list(ALT.items()):
    for l,u in v.items(): ALT[u]=v
