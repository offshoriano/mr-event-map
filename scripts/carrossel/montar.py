"""Monta um carrossel a partir de um JSON e gera as imagens 1080x1350, a legenda e um zip.
Uso: python3 scripts/carrossel/montar.py roteiro.json PASTA_DE_SAIDA
Veja exemplo-vagas.json. Tipos de slide: capa, empresa, texto, cta.
Cenas para 'empresa': fpso, fpso2, navio, navio2, sonda, rov, estaleiro, refinaria, sala, porto, campo."""
import json,sys,os,subprocess,glob,shutil
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI)
import gen
from PIL import Image
cfg=json.load(open(sys.argv[1])); saida=os.path.abspath(sys.argv[2])
S=[]
for s in cfg['slides']:
    t=s.pop('tipo')
    if t=='empresa':
        s['vagas']=[tuple(v) if isinstance(v,list) else v for v in s['vagas']]
    S.append(getattr(gen,t)(**s))
nome=cfg['nome']
gen.build(nome,cfg['link'],S,saida)
d=os.path.join(saida,nome)
subprocess.run(['node',os.path.join(AQUI,'r.js'),d],check=True,cwd=saida)
final=os.path.join(saida,'final',nome); shutil.rmtree(final,ignore_errors=True); os.makedirs(final)
for f in sorted(glob.glob(d+'/*.png')):
    Image.open(f).convert('RGB').resize((1080,1350),Image.LANCZOS).save(os.path.join(final,os.path.basename(f)[:-4]+'.jpg'),quality=92)
open(os.path.join(final,'legenda.txt'),'w').write(cfg.get('legenda','').strip()+'\n')
fs=sorted(glob.glob(final+'/*.jpg')); W=Image.new('RGB',(4*270,((len(fs)+3)//4)*338),'#0D1117')
for i,f in enumerate(fs): W.paste(Image.open(f).resize((270,338)),((i%4)*270,(i//4)*338))
W.save(os.path.join(saida,nome+'-previa.jpg'),quality=88)
shutil.make_archive(os.path.join(saida,nome),'zip',os.path.join(saida,'final'),nome)
print('ok',len(fs),'slides em',final)
