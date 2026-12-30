# mrgroup.com.br

Site da MR Group (MR AGENCY LTDA, CNPJ 45.091.203/0001-79, Cordeiro/RJ), empresa de Matheus Rangel: mídia, conteúdo e educação para o setor de óleo, gás e energia. Portal com agenda de eventos, vagas, Radar Offshore (dados da ANP), artigos, Guia 7 Passos, Diagnóstico de eventos e Currículo Sob Medida.

Matheus não programa. Explique em português simples, sem jargão, e diga o que ele precisa fazer clicando, nunca rodando comando.

## Como publicar (importante)

- A Hostinger publica o ramo `claude/event-map-platform-db2gk`. Ninguém mexe nele direto: `.github/workflows/deploy.yml` copia o `main` para ele a cada push no `main`, sem force.
- **Todo pull request vai para o `main`.** Nunca abra PR com base no ramo de publicação: o `main` fica para trás, a cópia automática passa a ser recusada e o robô diário para de chegar ao site (aconteceu em outubro de 2026 e foi corrigido no PR #69).
- PR de um ramo `claude/*` entra sozinho (`auto-merge.yml`, autorizado pelo Matheus). Se o workflow não disparar, pode fazer o merge pela API. Não peça para o Matheus clicar em merge.
- Depois do merge, confira no ar (curl na página ou no arquivo com `?v=` aleatório) e diga a ele que "já está no site".
- Antes de começar, traga o `main` atualizado: o robô faz commit nele todo dia.
- Mensagem de commit em inglês, com as linhas de autoria pedidas pelo ambiente. Textos do site em português.

## Robôs (GitHub Actions)

- `vagas-refresh.yml`, todo dia por volta das 10h UTC (costuma atrasar): `mapear.py`, `fetch_jobs.py` (vagas + páginas de busca via `paginas.py`) e `build.py` (artigos e sitemap). Faz commit no `main`.
- `anp-refresh.yml`, toda segunda: dados do Radar Offshore (`scripts/anp/`).
- Post do dia: o `vagas-refresh.yml` roda `scripts/divulgar/post.py` (vagas novas, vaga comentada, curso abrindo ou fechando, artigo do dia e, às segundas, eventos da semana) e grava `vagas/post-do-dia.json`. Depois chama `api/divulgar.php` (`publicar`, uma vez por dia), que posta no canal do Telegram e manda o texto do WhatsApp para o e-mail do Matheus, que copia e cola no canal (link em `CANAL_WHATSAPP`, em `divulgar.php` e `post.py`; o botão "Seguir o canal" fica em `vagas/index.html` e nos artigos via `build.py`). O WhatsApp não aceita postagem automática; não use serviço não oficial. Reserva: o primeiro clique em vaga depois das 9h também chama `publicar`.

## Onde fica cada coisa

- `index.html`: página inicial e agenda. Eventos em `assets/eventos.js` (`window.CONFERENCES`, com `parallel` para os eventos noturnos; campos `day`, `dateIso`, `name`, `desc`, `access` convite/aberto/inscricao/restrito, `link`). Ao mudar a agenda, troque o `?v=` do `<script src="/assets/eventos.js?v=...">` em `index.html` e `diagnostico/index.html`.
- `vagas/`: página de vagas. `automaticas.json` é gerado pelo robô; `manuais.json` (vagas enviadas e aprovadas no painel); `qualificacao.json` (cursos e programas com inscrição aberta). `vagas.json` são as vagas comentadas (resumo e vídeos); com `destaque: true` a vaga sobe para a seção "Em destaque" no topo. A seção "para quem está começando" usa a regex `ENTRADA` no título, repetida em `vagas/index.html`, `scripts/vagas/paginas.py` e `api/alertas.php`: mude nas três.
- `scripts/vagas/empresas.json`: cadastro das empresas acompanhadas. Leitores em `fetch_jobs.py` (`LEITORES`: gupy, rmk, workday, inhire, halliburton, motaengil, totvs (TOTVS Atração de Talentos, ex.: Forship)...). Campos úteis: `local_padrao`, `manter_local` (empresas de vários setores; com `manter_estrito: true` só o local ou título offshore seguram a vaga, ex.: Tecnogera), `somente_og`, `pausada`. Edite o JSON por linha, sem `json.dump` (reformata o arquivo todo).
- `scripts/artigos/*.md` → `build.py` gera `artigos/` (o Blog). Duas abas: `/artigos/noticias/` (Notícias do setor, tema Mercado) e `/artigos/carreira/` (Carreira offshore, os outros temas); `/artigos/` mostra as duas. `secao: noticias` ou `secao: carreira` no front matter força a aba. Front matter: titulo, descricao, slug, data, rascunho, tema, palavras, foto (capa). Fotos de fora ficam em `assets/artigos/<slug>/` e entram com `{{imagem:/caminho.jpg|Legenda|Crédito}}`, sempre com crédito. Data futura = prévia noindex em `/artigos/rascunho-<slug>/`, publicada pelo robô no dia. Atalhos: `{{video:ID|Título}}`, `{{vagas:regex!!excluir::Título}}`, `[[pergunta]]` (lacuna para o Matheus). `capa.py` gera a imagem de compartilhamento; `capa_pronta: /caminho.jpg` usa uma capa feita à mão (1200x630) no lugar. Todo artigo leva vídeo do canal, link do Guia e vagas relacionadas. Imagens de artigo precisam explicar o assunto: para conceito (cadeia, processo, conta) faça infográfico próprio em HTML renderizado com Playwright, na identidade do site, com crédito "Arte: MR Group"; para notícia, use foto ou print da fonte oficial com crédito e link; foto do banco do Matheus só quando for de onde ele esteve. Imagem de IA só como ilustração, nunca para mostrar equipamento ou dado técnico.
- Parceiros (`assets/parceiro.js`, carregado pelo `consentimento.js` em todas as páginas): pop-up depois de 10 s (uma vez por dia por navegador) e banner fixo no canto, com data de início e fim. Hoje: Subsea & Energy Brazil Magazine, edição 64, de 17/12/2026 a 15/01/2027 (datas em `parceiro.js` e em `CAMPANHAS` de `api/parceiros.php`). Aparições e cliques por dia na aba Parceiros do painel, que também dá o link do relatório público `/parceiros/?c=...&t=...` para o parceiro.
- `scripts/carrossel/`: carrossel semanal de vagas para o Instagram (o Matheus sobe no Muse). `candidatos.py` lista as vagas novas, `montar.py roteiro.json saida/` gera as imagens 1080x1350, a legenda e o zip. Uma sessão agendada faz isso toda segunda. Fotos só do banco do Matheus (`assets/banco/`, catálogo em `banco.json`, crédito "Foto: arquivo pessoal"); nos cards de empresa, as cenas desenhadas de `cenas.py` ("Arte: MR Group").
- `diagnostico/`: diagnóstico de eventos para empresas (`perfil.js` tem o perfil pesquisado de cada evento). Gratuito na fase de validação.
- Análise grátis (`api/analise.php`): botão "Seu currículo combina com esta vaga? Veja grátis" em cada vaga de `vagas/index.html`. A pessoa sobe o currículo, o site monta o texto da vaga (vaga comentada, descrição salva ou página da Gupy) e a IA (mesmo modelo do gerador) devolve nota, 3 erros, o que falta e pontos fortes, sem reescrever nada. Arquivo apagado ao fim. Até 3 por e-mail e 10 por IP por dia, e limite do site (100 por dia, muda no painel, aba Análises grátis); o Matheus recebe e-mail quando o dia chega a 80% e a 100% do limite. O resultado leva para `/curriculo/` com nome, e-mail e vaga já preenchidos. A página `/curriculo/` tem a mesma análise com a vaga colada (`vaga_id` vazio): mostra nota, veredito e o primeiro erro; o porquê dos erros 2 e 3 e "o que falta" ficam borrados até a compra.
- `linkedin/`: análise grátis do perfil do LinkedIn (`analisar_linkedin` em `api/analise.php`), a partir do PDF que o LinkedIn gera em Recursos > Salvar como PDF (o LinkedIn não deixa ler o perfil pelo link). Passo a passo ilustrado em `assets/linkedin/passo1-3.jpg`. O botão "Quero o meu LinkedIn Sob Medida" marca interesse na análise e avisa o Matheus por e-mail. LinkedIn Sob Medida (por área de carreira, `lookup_key` `linkedin`, R$ 97) e combo com o Currículo Sob Medida (por vaga, `combo`, R$ 147) são vendidos na seção #comprar de `/linkedin/` quando marcados na aba Pagamentos (os produtos são criados na Stripe ao salvar). Usam o mesmo fluxo de pedidos do currículo (`produto` no pedido; `gerarLinkedin` em `_claude.php` grava `linkedin.json`), revisão na aba Currículo e entrega em `curriculo/entrega/` com botão de copiar em cada parte e banner desenhado no navegador (1584x396). A gente nunca acessa o LinkedIn do cliente: ele copia e cola.
- `curriculo/`: Currículo Sob Medida. Lista de espera; vira formulário de pedido quando o produto é liberado no painel. `curriculo/entrega/` é a página que o cliente recebe.
- `scripts/curriculo/regras.md`: regras do gerador de currículo (método do Matheus + padrão de 315 currículos dele). É o prompt de sistema do gerador.
- `leads/`: painel protegido por senha. Abas: Contatos, Vagas enviadas, Ranking, Empresas, Diagnósticos, Mensagens, Alertas de vagas, Currículo, Análises grátis, Pagamentos, Telegram e WhatsApp, Comentários.
- `api/` (PHP): `_base.php` (dados, limite por IP, `avisar()`, `resendEnviar()`, `EMAIL_SITE`), `_stripe.php` + `pagamento.php` + `stripe-webhook.php`, `_claude.php` + `_docs.php` + `_pedidos.php` + `curriculo.php` (gerador), `alertas.php` (alerta semanal), `divulgar.php` (post do dia), `artigos.php` (curtidas e comentários dos artigos; comentário só aparece depois de aprovado no painel), `contato.php`, `leads.php`, `diagnosticos.php`, `events.php`, `vagas-enviadas.php`, `cliques.php`.
- Dados ficam fora da pasta pública (`../mr-dados`); `data/` é o reserva e é bloqueado. `.htaccess` bloqueia `.md`, `.py`, `.yml` e afins.

## Chaves e e-mails

- Chaves (Stripe, Resend, Anthropic, bot do Telegram) são coladas pelo Matheus no painel e ficam só no servidor. Nunca no código, no GitHub ou neste arquivo. Se ele mandar uma chave no chat, avise e peça para colar no painel.
- Todo e-mail do site sai de **administracao@mrgroup.com.br** (constante `EMAIL_SITE`). É a única caixa criada na Hostinger.
- Os avisos internos vão para **matheus.rangel@mrgroup.com.br** (com "th"). É também o contato público.
- Resend: domínio mrgroup.com.br verificado. Stripe: conta MR AGENCY LTDA em produção desde 28/10/2026, com o Currículo Sob Medida à venda. Produtos com `lookup_key` `curriculo` (R$ 97) e `diagnostico` (R$ 147); o painel cria os produtos sozinho quando recebe uma chave nova. Nada fica à venda até ser marcado na aba Pagamentos.
- Gerador de currículo: modelo `claude-opus-5-5`, saída em JSON estruturado, chamada direta por curl (a hospedagem não instala bibliotecas). Todo currículo passa por revisão humana no painel antes da entrega. Além do currículo, gera a consultoria da página do cliente (o que a função faz, antes de se candidatar, entrevista) e indica de 2 a 4 vídeos do canal escolhidos de `scripts/vagas/canal.json` (ids conferidos no servidor).

## Decisões já tomadas

- Diagnóstico: grátis até validar com empresas; depois R$ 147.
- Currículo Sob Medida: R$ 97 por vaga, entrega em até 24h úteis. Reembolso integral só antes da entrega, sem revisão grátis depois. Nunca inventar experiência, curso ou certificado. Arquivos apagados 30 dias após a entrega.
- Guia 7 Passos: R$ 97 na Hotmart, 7 dias de garantia.
- Offshore 360 (mentoria): página em espera até o Matheus mandar formato, preço e conteúdo.
- Simuladores para alunos (Reação Offshore) ficam fora do site, em conversa própria.

## Voz e texto

- Português do Brasil, natural e direto. Sem travessão (—) e sem emoji.
- Escreva sempre **T-HUET**, nunca só HUET.
- Textos institucionais na voz da empresa: "empresa nova, com 14 anos de experiência offshore". Artigos e e-mails de carreira podem ser na voz do Matheus ("eu").
- Evite: jornada, essência, incrível, fascinante, alavancar, impulsionar, fomentar, além disso, portanto, ou seja, em suma, aprofundar, promover, maximizar, estrategicamente, "é importante notar".
- Evite as estruturas "não é X, é Y", título com dois pontos e pergunta retórica seguida de resposta curta.
- Dados do Matheus para conteúdo: 14 anos embarcado (NOV, SBM Offshore, Subsea7), mais de 15 países, canal Carreira Offshore (YouTube @carreiraoffshore), Instagram @matheus_rangel, LinkedIn /in/omatheusrangel.
