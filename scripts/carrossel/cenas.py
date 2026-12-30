# Cenas em SVG (1080x640), na identidade do site. Arte: MR Group
G='''<defs>
<linearGradient id=sky x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color=#0b1018 /><stop offset=1 stop-color=#1f3a56 /></linearGradient>
<linearGradient id=warm x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color=#0d1117 /><stop offset=.65 stop-color=#3a2c26 /><stop offset=1 stop-color=#b07432 /></linearGradient>
<linearGradient id=sea x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color=#16405f /><stop offset=1 stop-color=#050d15 /></linearGradient>
<linearGradient id=deep x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color=#0f4766 /><stop offset=1 stop-color=#020a11 /></linearGradient>
<linearGradient id=ray x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color=#9fd3ef stop-opacity=.25 /><stop offset=1 stop-color=#9fd3ef stop-opacity=0 /></linearGradient>
<linearGradient id=beam x1=0 y1=0 x2=1 y2=0><stop offset=0 stop-color=#F3D29A stop-opacity=.55 /><stop offset=1 stop-color=#F3D29A stop-opacity=0 /></linearGradient>
<radialGradient id=sun><stop offset=0 stop-color=#F3D29A stop-opacity=.9 /><stop offset=1 stop-color=#C9933A stop-opacity=0 /></radialGradient>
<filter id=gl><feGaussianBlur stdDeviation=5 /></filter></defs>'''
def wrap(body): return f'<svg viewBox="0 0 1080 640" width=1080 height=640 preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">{G}{body}</svg>'
def mar(hz=430,warm=False):
    s=f'<rect width=1080 height={hz} fill=url(#{"warm" if warm else "sky"}) />'
    if warm: s+=f'<circle cx=820 cy={hz} r=170 fill=url(#sun) />'
    else: s+=''.join(f'<circle cx={x} cy={y} r=1.6 fill=#EEE9E2 opacity=.5 />' for x,y in [(90,60),(240,120),(400,40),(610,90),(760,30),(930,110),(1010,50),(150,200),(520,170)])
    s+=f'<rect y={hz} width=1080 height={640-hz} fill=url(#sea) />'
    s+=''.join(f'<path d="M{x} {y} h{w}" stroke=#6fa3c6 stroke-opacity=.25 stroke-width=2 />' for x,y,w in [(60,hz+40,140),(380,hz+70,90),(700,hz+30,160),(900,hz+110,120),(200,hz+150,200),(560,hz+180,110)])
    return s
def casco(x,y,w,cor='#2a333f'):
    return f'<path d="M{x} {y} L{x+w} {y} L{x+w-30} {y+62} L{x+20} {y+62} Z" fill={cor} /><rect x={x+18} y={y+44} width={w-46} height=10 fill=#8a2f24 />'
def fpso(x=150,y=400):
    s=casco(x,y,780)
    mods=''.join(f'<rect x={x+140+i*92} y={y-70+(i%2)*14} width=80 height={70-(i%2)*14} fill={["#5b6676","#3a4656","#4a5563"][i%3]} /><path d="M{x+140+i*92} {y-40} h80" stroke=#C9933A stroke-width=3 />' for i in range(6))
    s+=mods+f'<rect x={x+20} y={y-150} width=100 height=150 fill=#d7d2ca />'
    s+=''.join(f'<rect x={x+30} y={y-135+r*26} width=80 height=8 fill=#13314a />' for r in range(5))
    s+=f'<rect x={x+5} y={y-166} width=130 height=14 fill=#2e7d4f /><circle cx={x+70} cy={y-159} r=5 fill=#EEE9E2 />'
    s+=f'<line x1={x+700} y1={y-20} x2={x+770} y2={y-210} stroke=#A0B2C4 stroke-width=7 /><ellipse cx={x+773} cy={y-226} rx=12 ry=24 fill=#F3D29A filter=url(#gl) /><ellipse cx={x+773} cy={y-224} rx=7 ry=15 fill=#E8B86D />'
    s+=f'<line x1={x+330} y1={y-70} x2={x+330} y2={y-170} stroke=#C9933A stroke-width=8 /><line x1={x+330} y1={y-168} x2={x+440} y2={y-120} stroke=#C9933A stroke-width=6 />'
    return s
def navio(x=180,y=410,torre=True,sonda=False):
    s=f'<path d="M{x} {y} L{x+620} {y} L{x+680} {y-40} L{x+700} {y-40} L{x+660} {y+62} L{x+20} {y+62} Z" fill=#2a333f /><rect x={x+18} y={y+44} width=640 height=10 fill=#8a2f24 />'
    s+=f'<rect x={x+500} y={y-140} width=140 height=140 fill=#d7d2ca />'+''.join(f'<rect x={x+512} y={y-126+r*28} width=116 height=10 fill=#13314a />' for r in range(4))
    s+=f'<rect x={x+540} y={y-170} width=60 height=30 fill=#d7d2ca /><line x1={x+570} y1={y-170} x2={x+570} y2={y-215} stroke=#A0B2C4 stroke-width=4 />'
    if sonda:
        bx=x+260
        s+=f'<path d="M{bx} {y} L{bx+40} {y-330} L{bx+70} {y-330} L{bx+110} {y} Z" fill=none stroke=#C9933A stroke-width=7 />'
        s+=''.join(f'<line x1={bx+4+i*4.5} y1={y-40-i*36} x2={bx+106-i*4.5} y2={y-40-i*36} stroke=#C9933A stroke-width=4 />' for i in range(8))
        s+=''.join(f'<line x1={bx+4+i*4.5} y1={y-40-i*36} x2={bx+101-(i+1)*4.5} y2={y-76-i*36} stroke=#C9933A stroke-width=2.5 />' for i in range(8))
        s+=f'<rect x={bx-30} y={y-50} width=170 height=50 fill=#4a5563 />'
    elif torre:
        s+=f'<rect x={x+290} y={y-250} width=46 height=250 fill=none stroke=#C9933A stroke-width=6 />'+''.join(f'<path d="M{x+290} {y-250+i*50} l46 50" stroke=#C9933A stroke-width=3 />' for i in range(5))
        s+=''.join(f'<circle cx={x+cx} cy={y-36} r=34 fill=#4a5563 stroke=#E8B86D stroke-width=4 /><circle cx={x+cx} cy={y-36} r=8 fill=#E8B86D />' for cx in (120,200))
    s+=f'<rect x={x+40} y={y-40} width=30 height=40 fill=#E8B86D /><line x1={x+55} y1={y-40} x2={x-10} y2={y-230} stroke=#E8B86D stroke-width=8 /><line x1={x-10} y1={y-230} x2={x-10} y2={y-120} stroke=#A0B2C4 stroke-width=2 />'
    return s
def cena_fpso(): return wrap(mar()+fpso())
def cena_fpso2(): return wrap(mar(warm=True)+fpso(120,410))
def cena_navio(): return wrap(mar()+navio())
def cena_navio2(): return wrap(mar(warm=True)+navio(160,410,torre=False))
def cena_sonda(): return wrap(mar(warm=True)+navio(170,410,sonda=True))
def cena_rov():
    s='<rect width=1080 height=640 fill=url(#deep) />'
    s+=''.join(f'<polygon points="{a},0 {a+70},0 {a+220},640 {a+120},640" fill=url(#ray) />' for a in (80,380,700))
    s+='<path d="M0 560 Q270 535 540 560 T1080 550 L1080 640 L0 640Z" fill=#2b2a22 /><path d="M0 585 Q300 570 620 590 T1080 580 L1080 640 L0 640Z" fill=#3a3424 />'
    s+='<g transform="translate(700,500)"><rect width=250 height=60 fill=#5b6676 /><rect x=20 y=-40 width=40 height=40 fill=#C9933A /><rect x=190 y=-40 width=40 height=40 fill=#C9933A /><path d="M-700 40 H0 M250 40 H380" stroke=#A0B2C4 stroke-width=8 /></g>'
    s+='<path d="M420 0 C 430 120 380 160 400 230" stroke=#E8B86D stroke-width=5 fill=none />'
    s+='''<g transform="translate(300,230)">
<polygon points="250,70 700,-10 700,190" fill=url(#beam) />
<rect x=0 y=20 width=260 height=60 fill=#E8B86D /><rect x=0 y=80 width=260 height=90 fill=none stroke=#E8B86D stroke-width=10 />
<line x1=0 y1=125 x2=260 y2=125 stroke=#E8B86D stroke-width=6 /><rect x=30 y=95 width=60 height=60 fill=#2a333f /><rect x=170 y=95 width=60 height=60 fill=#2a333f />
<circle cx=60 cy=125 r=18 fill=#4a5563 /><circle cx=200 cy=125 r=18 fill=#4a5563 />
<rect x=90 y=0 width=80 height=22 fill=#C9933A /><circle cx=252 cy=50 r=12 fill=#F3D29A /><circle cx=252 cy=50 r=24 fill=#F3D29A opacity=.3 />
<path d="M260 150 l50 20 l30 -20 M340 150 l14 -8 M340 150 l14 8" stroke=#A0B2C4 stroke-width=8 fill=none stroke-linecap=round /></g>'''
    s+=''.join(f'<circle cx={x} cy={y} r={r} fill=none stroke=#9fd3ef stroke-opacity=.5 stroke-width=2 />' for x,y,r in [(300,200,6),(320,160,4),(290,120,5),(560,190,3),(575,150,5)])
    return wrap(s)
def cena_estaleiro():
    s='<rect width=1080 height=640 fill=url(#warm) /><circle cx=860 cy=470 r=200 fill=url(#sun) /><rect y=520 width=1080 height=120 fill=#161e29 />'
    s+='<rect x=130 y=150 width=34 height=380 fill=#b84a2e /><rect x=916 y=150 width=34 height=380 fill=#b84a2e /><rect x=110 y=110 width=860 height=50 fill=#b84a2e />'
    s+=''.join(f'<path d="M{110+i*43} 160 l43 -50" stroke=#7d2d1c stroke-width=4 />' for i in range(20))
    s+='<rect x=480 y=160 width=70 height=34 fill=#E8B86D /><line x1=500 y1=194 x2=470 y2=330 stroke=#A0B2C4 stroke-width=3 /><line x1=530 y1=194 x2=560 y2=330 stroke=#A0B2C4 stroke-width=3 />'
    s+='<path d="M330 330 L700 330 L680 470 L350 470 Z" fill=#4a5563 />'+''.join(f'<line x1=350 y1={350+i*30} x2=690 y2={350+i*30} stroke=#5b6676 stroke-width=4 />' for i in range(4))
    s+='<rect x=240 y=470 width=560 height=50 fill=#2a333f />'
    s+='<g transform="translate(720,440)"><circle cx=0 cy=-62 r=14 fill=#E8B86D /><rect x=-14 y=-48 width=28 height=50 rx=6 fill=#C9933A /><line x1=12 y1=-30 x2=-30 y2=-10 stroke=#A0B2C4 stroke-width=6 /></g>'
    s+=''.join(f'<circle cx={x} cy={y} r=3 fill=#F3D29A />' for x,y in [(680,430),(672,420),(688,418),(676,410),(668,434),(690,428)])
    s+='<circle cx=684 cy=428 r=16 fill=#F3D29A opacity=.35 filter=url(#gl) />'
    return wrap(s)
def cena_refinaria():
    s='<rect width=1080 height=640 fill=url(#warm) /><circle cx=200 cy=500 r=220 fill=url(#sun) /><rect y=520 width=1080 height=120 fill=#161e29 />'
    for x,h,w in [(560,360,46),(630,300,40),(700,400,52),(880,260,40)]:
        s+=f'<rect x={x} y={520-h} width={w} height={h} rx={w/2} fill=#1b2633 stroke=#C9933A stroke-width=3 />'+''.join(f'<line x1={x-8} y1={520-h+40+i*60} x2={x+w+8} y2={520-h+40+i*60} stroke=#C9933A stroke-width=3 />' for i in range(int(h/60)))
    s+='<circle cx=330 cy=470 r=50 fill=#1b2633 stroke=#C9933A stroke-width=3 /><circle cx=440 cy=470 r=50 fill=#1b2633 stroke=#C9933A stroke-width=3 />'
    s+='<path d="M380 430 H560 M600 470 H700 M750 420 H880" stroke=#A0B2C4 stroke-width=6 /><path d="M380 450 H560" stroke=#E8B86D stroke-width=4 />'
    s+='<rect x=990 y=150 width=14 height=370 fill=#A0B2C4 /><ellipse cx=997 cy=130 rx=16 ry=30 fill=#F3D29A filter=url(#gl) /><ellipse cx=997 cy=134 rx=9 ry=18 fill=#E8B86D />'
    return wrap(s)
def cena_sala():
    s='<rect width=1080 height=640 fill=#0f1620 /><rect y=470 width=1080 height=170 fill=#141d29 />'
    for i,x in enumerate((70,400,730)):
        s+=f'<rect x={x} y=70 width=290 height=190 rx=8 fill=#0b1a2a stroke=#243040 stroke-width=4 />'
        if i==0: s+=f'<polyline points="{x+20},220 {x+70},170 {x+120},190 {x+170},120 {x+220},140 {x+270},100" fill=none stroke=#E8B86D stroke-width=5 />'
        if i==1: s+=''.join(f'<rect x={x+30+j*80} y={180-j*25} width=50 height={60+j*25} fill=#C9933A opacity={.6+j*.1} />' for j in range(3))
        if i==2: s+=f'<rect x={x+30} y=110 width=80 height=50 fill=none stroke=#A0B2C4 stroke-width=3 /><rect x={x+180} y=110 width=80 height=50 fill=none stroke=#A0B2C4 stroke-width=3 /><path d="M{x+110} 135 H{x+180} M{x+145} 135 V210 H{x+240}" stroke=#E8B86D stroke-width=4 fill=none /><circle cx={x+240} cy=210 r=12 fill=#2e9e5b />'
    s+='<rect x=60 y=440 width=960 height=40 fill=#243040 />'
    for x in (150,430,710):
        s+=f'<rect x={x} y=330 width=200 height=110 rx=6 fill=#0b1a2a stroke=#3a4656 stroke-width=4 /><polyline points="{x+20},410 {x+70},380 {x+120},395 {x+180},360" fill=none stroke=#6fa3c6 stroke-width=4 />'
    s+='<g transform="translate(540,560)"><circle cx=0 cy=-120 r=44 fill=#1b2633 /><path d="M-90 40 Q-90 -70 0 -70 Q90 -70 90 40 Z" fill=#C9933A /></g>'
    return wrap(s)
def cena_porto():
    s=mar(470,warm=True)+'<rect y=470 width=640 height=170 fill=#161e29 />'
    cores=['#C9933A','#5b6676','#8a2f24','#2e7d4f','#3a4656','#E8B86D']
    for c in range(5):
        for r in range(3): s+=f'<rect x={60+c*104} y={430-r*44} width=96 height=40 fill={cores[(c+r)%6]} stroke=#0d1117 stroke-width=3 />'
    s+='<rect x=640 y=120 width=26 height=350 fill=#E8B86D /><rect x=760 y=120 width=26 height=350 fill=#E8B86D /><rect x=560 y=100 width=480 height=34 fill=#E8B86D /><line x1=900 y1=134 x2=900 y2=330 stroke=#A0B2C4 stroke-width=3 /><rect x=870 y=330 width=60 height=40 fill=#C9933A />'
    s+=casco(700,470,360)
    return wrap(s)
def cena_campo():
    s='<rect width=1080 height=640 fill=url(#warm) /><circle cx=760 cy=420 r=200 fill=url(#sun) />'
    s+='<path d="M0 420 Q200 330 420 410 T900 380 T1080 400 V640 H0Z" fill=#2a2f2a /><path d="M0 500 Q300 450 600 500 T1080 480 V640 H0Z" fill=#1a201c />'
    s+='<g transform="translate(560,300)"><path d="M0 0 L-70 230 M0 0 L70 230 M0 0 L0 230" stroke=#A0B2C4 stroke-width=7 /><rect x=-40 y=-60 width=80 height=50 rx=6 fill=#E8B86D /><rect x=40 y=-48 width=40 height=24 fill=#C9933A /></g>'
    s+='<g transform="translate(300,520)"><path d="M-60 0 Q-60 -60 0 -60 Q60 -60 60 0 Z" fill=#E8B86D /><rect x=-75 y=-6 width=150 height=14 rx=7 fill=#C9933A /></g>'
    return wrap(s)
CENAS={k[5:]:v for k,v in globals().items() if k.startswith('cena_')}
