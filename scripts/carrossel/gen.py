import os,sys,json,html
AQUI=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,AQUI); import cenas
R=os.path.abspath(os.path.join(AQUI,'..','..'))+'/'
def img(p,pos='center'):
    return f'<img src="file://{R}{p}" style="object-position:{pos}">'
def foot(link,n,N): return f'<div class=foot><b>MR GROUP</b><span>{link}</span><span class=n>{n}/{N}</span></div>'
def pagina(corpo,css=''):
    return f'<html><head><meta charset=utf-8><link rel=stylesheet href="../base.css"><style>{css}</style></head><body>{corpo}</body></html>'

def capa(f,pos,cred,k,h,sub,chips,hs=92):
    ch=''.join(f'<div>{c}</div>' for c in chips)
    return lambda n,N,L: pagina(f'''<div class=topo style="height:1350px">{img(f,pos)}</div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(13,17,23,.15) 0%,rgba(13,17,23,.35) 35%,rgba(13,17,23,.92) 62%,#0D1117 80%)"></div>
<div class=cred style="top:24px;bottom:auto">{cred}</div>
<div class=painel style="bottom:150px"><div class=k>{k}</div><h1 style="font-size:{hs}px;margin-top:22px">{h}</h1>
<p class=c style="margin-top:26px;font-size:32px;color:#C9D3DD">{sub}</p><div class=chips style="margin-top:30px">{ch}</div></div>{foot(L,n,N)}''')

def empresa(cena,tag,nome,loc,vagas,leit,pequeno=False):
    vs=''.join(f'<li>{v[0]}{"<small>"+v[1]+"</small>" if len(v)>1 and v[1] else ""}</li>' if isinstance(v,tuple) else f'<li>{v}</li>' for v in vagas)
    a,t=(520,566) if pequeno else (600,650)
    return lambda n,N,L: pagina(f'''<div class=topo style="height:{a}px">{cenas.CENAS[cena]()}<div class=cred>Arte: MR Group</div></div>
<div class=tag>{tag}</div>
<div class=painel style="top:{t}px"><div class=emp>{nome}</div><div class=loc>{loc}</div><ul class="vg{' p' if pequeno else ''}">{vs}</ul>
<div class=leit>{leit}</div></div>{foot(L,n,N)}''')

def texto(k,h,corpo,visual='',hs=64,top=150):
    return lambda n,N,L: pagina(f'''<div class=meio><div class=k>{k}</div><h2 style="margin-top:24px;font-size:{int(hs*1.18)}px">{h}</h2>{corpo}</div>{visual}{foot(L,n,N)}''')

def foto_texto(f,pos,cred,k,h,corpo,alt=620,hs=60):
    return lambda n,N,L: pagina(f'''<div class=topo style="height:{alt}px">{img(f,pos)}<div class=cred>{cred}</div></div>
<div class="meio b" style="top:{alt+20}px"><div class=k>{k}</div><h2 style="margin-top:18px;font-size:{int(hs*1.1)}px">{h}</h2>{corpo}</div>{foot(L,n,N)}''')

def cena_texto(cena,k,h,corpo,alt=560,hs=60):
    return lambda n,N,L: pagina(f'''<div class=topo style="height:{alt}px">{cenas.CENAS[cena]()}<div class=cred>Arte: MR Group</div></div>
<div class="meio b" style="top:{alt+20}px"><div class=k>{k}</div><h2 style="margin-top:18px;font-size:{int(hs*1.1)}px">{h}</h2>{corpo}</div>{foot(L,n,N)}''')

def eventos(f,pos,cred,mes,itens):
    li=''.join(f'''<div style="display:flex;gap:26px;padding:22px 0;border-bottom:1px solid #1c2633"><div style="min-width:170px;height:96px;background:#121A24;border:2px solid #C9933A;border-radius:10px;text-align:center;padding:14px 6px"><div style="font-size:38px;font-weight:800;color:#E8B86D;line-height:1">{d}</div><div style="font-size:20px;font-weight:800;letter-spacing:.12em;color:#A0B2C4;margin-top:8px">{m}</div></div>
<div><div style="font-size:34px;font-weight:800;line-height:1.12">{nm}</div><div style="font-size:24px;color:#E8B86D;margin-top:8px;font-weight:800">{lc}</div><div style="font-size:23px;color:#A0B2C4;margin-top:6px;line-height:1.3">{q}</div></div></div>''' for d,m,nm,lc,q in itens)
    a=min(780,1350-150-30-len(itens)*165)
    return lambda n,N,L: pagina(f'''<div class=topo style="height:{a}px">{img(f,pos)}<div class=cred>{cred}</div></div><div class=tag>{mes}</div>
<div class=painel style="top:{a+24}px">{li}</div>{foot(L,n,N)}''')

def cta(f,pos,cred,k,h,corpo,link,hs=72):
    return lambda n,N,L: pagina(f'''<div class=topo style="height:600px">{img(f,pos)}<div class=cred>{cred}</div></div>
<div style="position:absolute;left:0;top:420px;width:1080px;height:180px;background:linear-gradient(180deg,rgba(13,17,23,0),#0D1117)"></div>
<div class=painel style="top:600px"><div class=k>{k}</div><h2 style="margin-top:18px;font-size:{hs}px">{h}</h2>{corpo}
<div style="margin-top:36px"><span class=link>{link}</span></div></div>{foot(L,n,N)}''')

def numeros(k,h,itens,nota=''):
    cells=''.join(f'<div class=box style="padding:26px 26px"><div style="font-size:64px;font-weight:800;color:#E8B86D;line-height:1">{a}</div><div style="font-size:25px;margin-top:10px;color:#C9D3DD;line-height:1.3">{b}</div></div>' for a,b in itens)
    return lambda n,N,L: pagina(f'''<div class=painel style="top:130px"><div class=k>{k}</div><h2 style="margin-top:20px">{h}</h2>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:44px">{cells}</div><p class="c m" style="font-size:24px">{nota}</p></div>{foot(L,n,N)}''')

def build(nome,link,slides,saida):
    os.makedirs(saida,exist_ok=True)
    open(os.path.join(saida,'base.css'),'w').write(open(os.path.join(AQUI,'base.css')).read().replace('{RAIZ}',R))
    d=os.path.join(saida,nome); os.makedirs(d,exist_ok=True)
    for f in os.listdir(d):
        if f.endswith('.html'): os.remove(os.path.join(d,f))
    N=len(slides)
    for i,s in enumerate(slides,1):
        open(os.path.join(d,f'{i:02d}.html'),'w').write(s(i,N,link))
