"""Lista as vagas publicadas no site nos últimos N dias, por empresa.
Uso: python3 scripts/carrossel/candidatos.py [dias]"""
import json,sys,re,collections,datetime as dt
from pathlib import Path
R=Path(__file__).resolve().parents[2]
dias=int(sys.argv[1]) if len(sys.argv)>1 else 7
hoje=dt.date.today().isoformat(); de=(dt.date.today()-dt.timedelta(days=dias)).isoformat()
V=json.loads((R/'vagas/automaticas.json').read_text())['vagas']+json.loads((R/'vagas/manuais.json').read_text())
V=[v for v in V if not v.get('inscricoesAte') or v['inscricoesAte']>=hoje]
k=lambda v:v.get('publicada') or v.get('vistaEm') or ''
ADM=re.compile(r'advog|cont[aá]b|financ|payroll|tax|recursos humanos|\brh\b|comunica|\bti\b|software|backend|desenvolvedor|faturamento|viagens|redes|recep|account|controladoria|fiscal|tesouraria|marketing|jur[ií]dic',re.I)
ENT=re.compile(r'est[aá]gi|aprendiz|trainee|intern\b|auxiliar|ajudante|sem experi|\bjr\b|j[uú]nior|\bn[ií]vel i\b|\bi$|\bi \(',re.I)
by=collections.defaultdict(list)
for v in sorted(V,key=k,reverse=True):
    if k(v)>=de: by[v['empresa']].append(v)
print(f'{len(V)} vagas abertas no site. {sum(len(l) for l in by.values())} novas desde {de}.\n')
for e,l in sorted(by.items(),key=lambda x:-len(x[1])):
    print(f'## {e} ({len(l)})')
    for x in l:
        tags=('ADM ' if ADM.search(x['titulo']) else '')+('ENTRADA' if ENT.search(x['titulo']) else '')
        print(f"   {k(x)} {x.get('regime','')[:3]} | {x['titulo'][:80]} | {x.get('local','')[:35]} {tags}")
