# Carrossel semanal de vagas (Instagram)

Toda segunda, uma sessão agendada do Claude monta dois carrosséis com as vagas novas do site
(vagas da semana e vagas para quem está começando) e entrega o zip para o Matheus subir no Muse.

1. `python3 scripts/carrossel/candidatos.py 7` lista as vagas novas por empresa.
2. Escreva um roteiro JSON como `exemplo-vagas.json` (8 a 9 empresas, cargos, uma linha de leitura por empresa, legenda).
3. `python3 scripts/carrossel/montar.py roteiro.json /caminho/saida` gera as imagens, a prévia e o zip.

Fotos: o banco do Matheus fica em `assets/banco/` (catálogo em `banco.json`, com descrição, local, formato e crédito). Use só as fotos com `liberada: true`. Varie a capa e o fechamento a cada semana e não repita a foto da semana anterior. Para capa use formato retrato.

Regras: só vagas abertas no site; nada de inventar requisito; fotos só do banco do Matheus (guia/img, assets/artigos com crédito de arquivo pessoal ou MR Group); ilustrações das cenas com crédito "Arte: MR Group". Texto sem travessão, sem emoji, T-HUET sempre assim.
