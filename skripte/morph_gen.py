import os,math,re,json,html,collections,markdown,glob
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
os.environ['ROT']=str(math.radians(-30))
os.environ['KG_SKRIPTE']=HERE; ns={}; exec(open(os.path.join(HERE,'v21.py')).read(),ns)
N,GR,COL,ang,GA,inc=[ns[k] for k in "N GR COL ang GA inc".split()]
RG,RL=ns['RG'],ns['RL']
ids={n[0]:n for n in N}
W8=lambda n: inc[n[0]]+len(n[3])+len(n[4])
logo=re.search(r'data:image/svg\+xml;base64,([A-Za-z0-9+/=]+)',open(os.path.join(HERE,'v21.py')).read()).group(1)
SH={'ki':'Modelle'}
groups=[]
for g,gn,_ in GR:
  mem=[n for n in N if g in n[2]]; rr=4.2*math.sqrt(sum(W8(n) for n in mem)); ri=max(0.68*rr,15)
  cnt=collections.Counter(); tp=collections.defaultdict(set)
  for n in N:
    for l in n[3]:
      ha,hb=n[2][0],ids[l][2][0]
      if ha==g and hb!=g: cnt[hb]+=1; tp[hb]|={n[0],l}
      if hb==g and ha!=g: cnt[ha]+=1; tp[ha]|={n[0],l}
  tot=sum(cnt.values()); a0=-math.pi/2; wedges=[]
  for h,_,_ in GR:
    if cnt[h]: sw=2*math.pi*cnt[h]/tot; wedges.append([COL[h],a0,sw,ri+3+1.7*len(tp[h])]); a0+=sw
  groups.append(dict(id=g,label=SH.get(g,gn),color=COL[g],a=GA[g],rr=rr,ri=ri,count=sum(1 for n in N if n[2][0]==g),wedges=wedges))
import base64,io
from PIL import Image as _Im
import colorsys as _cs
_NODE={n[0]:n[2][0] for n in N}
def _grp_of(f):
  d=os.path.dirname(f)
  k=os.path.basename(d) if os.path.basename(os.path.dirname(d))=='details' else os.path.basename(f)[:-3]
  return _NODE.get(k,'werkzeuge')
def _hx(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
_PAL={k:_cs.rgb_to_hls(*_hx(COL[k])) for k in ['werkzeuge','kennwerte','regeln','ki','daten']}  # orange gelb gruen blau lila
def _near(h):
  return min(_PAL.values(),key=lambda p:min(abs(p[0]-h),1-abs(p[0]-h)))
def _srgb(m):
  v=[float(x) for x in m.group(1).split()]; a=m.group(2)
  r,g,b=[round(x*255) for x in v[:3]]
  return f'rgba({r}, {g}, {b}, {a.strip()})' if a else f'rgb({r}, {g}, {b})'
import numpy as _np
def _png_recolor(b64,ghue,multi):
  im=_Im.open(io.BytesIO(base64.b64decode(b64))).convert('RGBA'); A=_np.array(im)
  rgb=A[...,:3].astype(float)/255; mx=rgb.max(-1); mn=rgb.min(-1); ch=mx-mn
  hsv=_np.array(_Im.fromarray(A[...,:3]).convert('HSV')).astype(float)
  m=ch>=0.10
  if multi:
    pal=_np.array([p[0] for p in _PAL.values()])*255
    d=_np.abs(hsv[...,0][...,None]-pal); d=_np.minimum(d,255-d); hsv[...,0]=_np.where(m,pal[d.argmin(-1)],hsv[...,0])
  else: hsv[...,0]=_np.where(m,ghue*255,hsv[...,0])
  out=_np.array(_Im.fromarray(hsv.astype(_np.uint8),'HSV').convert('RGB')); A[...,:3]=_np.where(m[...,None],out,A[...,:3])
  bb=io.BytesIO(); _Im.fromarray(A,'RGBA').save(bb,'PNG'); return base64.b64encode(bb.getvalue()).decode()
def _recolor(t,g):
  t=re.sub(r'color\(srgb ([0-9.]+ [0-9.]+ [0-9.]+) ?(?:/ ?([0-9.]+))?\s*\)',_srgb,t)
  t=t.replace('var(--st-clay)','var(--c)')
  cols=set(re.findall(r'rgba?\((\d+), (\d+), (\d+)',t))|{tuple(str(int(h[i:i+2],16)) for i in (0,2,4)) for h in re.findall(r'(?<=["\': ])#([0-9a-fA-F]{6})\b',t)}
  chrom={}
  for c in cols:
    r,gg,b=[int(x)/255 for x in c]
    if max(r,gg,b)-min(r,gg,b)<0.10: continue
    chrom[c]=_cs.rgb_to_hls(r,gg,b)
  clay=lambda h:(h<40/360 or h>345/360)
  multi=any(not clay(v[0]) for v in chrom.values())
  gh,gl,gs=_cs.rgb_to_hls(*_hx(COL[g]))
  def conv(c):
    h,l,s=chrom[c]
    if multi: ph,pl,ps=_near(h); r,gg,b=_cs.hls_to_rgb(ph,l,ps)
    else: r,gg,b=_cs.hls_to_rgb(gh,l,s)
    return '%d, %d, %d'%(round(r*255),round(gg*255),round(b*255))
  M={c:conv(c) for c in chrom}
  def hx(m):
    k=tuple(str(int(m.group(1)[i:i+2],16)) for i in (0,2,4))
    return '#%02x%02x%02x'%tuple(int(x) for x in M[k].split(', ')) if k in M else m.group(0)
  t=re.sub(r'(?<=["\': ])#([0-9a-fA-F]{6})\b',hx,t)
  t=re.sub(r'data:image/png;base64,([A-Za-z0-9+/=]+)',lambda m:'data:image/png;base64,'+_png_recolor(m.group(1),gh,multi),t)
  return re.sub(r'(rgba?\()(\d+), (\d+), (\d+)',lambda m:m.group(1)+M.get((m.group(2),m.group(3),m.group(4)),', '.join(m.group(2,3,4))),t)
_IC={}
def _img(m,f):
  alt,rel=m.group(1),m.group(2); path=os.path.normpath(os.path.join(os.path.dirname(f),rel)).replace(os.sep,'/')
  sv=path[:-4]+'.svg'
  if '/abbildungen/how/' in path and os.path.exists(sv):
    t=open(sv).read(); w=float(re.search(r'data-w="([\d.]+)"',t).group(1)); h=float(re.search(r'data-h="([\d.]+)"',t).group(1))
    tw=min(936,max(w,702))
    t=t.replace('rgb(224, 137, 107)','var(--c)').replace('rgb(240, 168, 142)','var(--c)')
    t=_recolor(t,_grp_of(f))
    t=re.sub(r'(?<=[;"])(?:font-style:normal|letter-spacing:normal|display:inline|visibility:visible|paint-order:normal|mix-blend-mode:normal|opacity:1|fill-opacity:1|stroke-opacity:1|stroke-dasharray:none|stroke-linecap:butt|stroke-linejoin:miter|dominant-baseline:auto|text-anchor:start|font-weight:400|font-family:[^;"]*);','',t)
    t=t.replace('<svg',f'<svg class="abbsvg" data-tw="{tw:.0f}" width="{tw:.0f}" height="{tw*h/w:.0f}"',1)
    return f'<figure class="abb">{t}</figure>'
  if path not in _IC:
    im=_Im.open(path).convert('RGB'); W0=im.width; im.thumbnail((1872,1200)); b=io.BytesIO(); im.save(b,'WEBP',quality=80)
    cw=round(W0/2) if '/abbildungen/how/' in path else min(W0,936)
    _IC[path]=('data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode(),cw)
  u,cw=_IC[path]
  return f'<figure class="abb"><img src="{u}" alt="" style="max-width:min(100%,{cw}px)"></figure>'
def _imgs(md,f): return re.sub(r'^!\[([^\]]*)\]\(([^)]+)\)\s*$',lambda m:_img(m,f),md,flags=re.M)
pages={}
for f in glob.glob(os.path.join(ROOT,'seiten','*.md')):
  k=os.path.basename(f)[:-3]; md=open(f).read().split('---',2)[2]
  md=re.sub(r'\[\[([a-z0-9-]+)\|([^\]]+)\]\]',r'<a data-go="\1">\2</a>',md)
  md=_imgs(md,f); pages[k]=markdown.markdown(md,extensions=['tables'])
dpages={}
for f in glob.glob(os.path.join(ROOT,'seiten','details','*','*.md')):
  tid=os.path.basename(os.path.dirname(f)); i=int(os.path.basename(f)[:2])-1; md=open(f).read().split('---',2)[2]
  md=re.sub(r'\[\[([a-z0-9-]+)\|([^\]]+)\]\]',r'<a data-go="\1">\2</a>',md)
  md=_imgs(md,f); dpages.setdefault(tid,{})[i]=markdown.markdown(md,extensions=['tables'])
nodes=[dict(id=n[0],t=n[1],g=n[2],l=n[3],a=ang[n[0]],w=W8(n),k=n[5],d=n[4]) for n in N]
GT={'pipeline':'Der Ablauf im Design Studio in sechs Schritten, vom Berliner Dach bis zur Tragwerksprüfung. Jeder Schritt verweist auf die Werkzeuge und Modelle, die in ihm arbeiten.',
'werkzeuge':'Die Anwendungen des Demonstrators. Jede läuft lokal als eigene App und hat eine eigene Seite "How it works".',
'ki':'Die gelernten Modelle: das Structure Surrogate für das Tragverhalten und das Layout-Modell für Grundrisse, dazu die Verfahren, die sie nutzen.',
'regeln':'Feste Vorgaben, die bestanden oder verfehlt werden: Raster, Kerne und Stützen, Entwurfskriterien, Fassade, Wohnungsaufteilung.',
'kennwerte':'Gemessene Zahlen, mit denen das Tool Optionen vergleicht: Möblierung, Tragwerk, Tageslicht, Schächte, Flächeneffizienz, Material.',
'daten':'Woher das Wissen stammt: Gebäudedaten, Trainingsdaten der Modelle, Kataloge und Vergleichsdatensätze.',
'grenzen':'Was das Tool nicht kann oder nicht abdeckt. Für ehrliche Antworten im Gespräch.',
'projekt':'Wer das Projekt gemacht hat, wie es gefördert wurde, was veröffentlicht ist und unter welchen Lizenzen.'}

def _fm(f):
  h=open(f).read().split('---',2)[1]; r={}
  for k in ('zustaendig','bestaetigt','titel'):
    m=re.search(r'^'+k+r':\s*(.*)$',h,re.M); r[k]=m.group(1).strip().strip('"').strip("'") if m else ''
  return r
rev=[]
for f in sorted(glob.glob(os.path.join(ROOT,'seiten','*.md'))):
  k=os.path.basename(f)[:-3]; m=_fm(f); rev.append(dict(id=k,i=-1,t=m['titel'],o=m['zustaendig'],ok=m['bestaetigt'],p='seiten/'+k+'.md'))
for f in sorted(glob.glob(os.path.join(ROOT,'seiten','details','*','*.md'))):
  tid=os.path.basename(os.path.dirname(f)); b=os.path.basename(f); m=_fm(f)
  rev.append(dict(id=tid,i=int(b[:2])-1,t=m['titel'],o=m['zustaendig'],ok=m['bestaetigt'],p='seiten/details/'+tid+'/'+b))
data=dict(nodes=nodes,groups=groups,RG=RG,RL=RL,pages=pages,gtext=GT,dpages=dpages,rev=rev)
tpl=open(os.path.join(HERE,'morph_tpl.html')).read()
out=tpl.replace('__DATA__',json.dumps(data,ensure_ascii=False)).replace('__LOGO__',logo)
_FD=os.path.join(HERE,'fonts')+'/'
_fc=open(_FD+'fonts.css').read()
_fc=re.sub(r'@font-face\s*{[^}]*source-serif[^}]*}','',_fc)
_fc=re.sub(r'url\("fonts/([^"]+)"\)',lambda m:'url(data:font/woff2;base64,'+base64.b64encode(open(_FD+m.group(1),'rb').read()).decode()+')',_fc)
out=out.replace('</head>','<style>'+_fc+'</style></head>',1)
open(os.path.join(ROOT,'kg_morph_prototyp.html'),'w').write(out)
print(len(out))
