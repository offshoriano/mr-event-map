#!/usr/bin/env python3
"""Gera a área de artigos (/artigos/) a partir dos textos em scripts/artigos/*.md.

Cada texto começa com um cabeçalho entre linhas "---":
    titulo, descricao, slug, data (AAAA-MM-DD), atualizado (opcional), rascunho (sim/não), tema, palavras
O corpo usa uma marcação simples:
    ## Título de seção / ### Subtítulo
    - item de lista / 1. item numerado
    **negrito**, [texto](link), > citação
    Cabeçalho opcional capa_pronta: /caminho.jpg, capa de compartilhamento feita à mão (1200x630), no lugar da gerada
    Cabeçalho opcional capa_topo: sim, mostra a capa_pronta no topo do artigo
    Cabeçalho opcional foto: /caminho/no/site.jpg ou link, para a imagem de compartilhamento (sem ela usa a capa do 1º vídeo)
    {{video:ID_DO_YOUTUBE|Título do vídeo}}  vídeo do canal que abre no clique
    {{imagem:/caminho.jpg|Legenda|Crédito}}  foto com legenda e crédito da fonte (sempre dê o crédito)
    {{vagas:regex::Texto}}                   lista as vagas abertas cujo título bate com a regex
    {{vagas:regex!!excluir::Texto}}          o mesmo, tirando os títulos que batem com a segunda regex
    [[pergunta para o Matheus]]              lacuna do rascunho, aparece destacada e nunca vai ao ar

Rascunho vai para /artigos/rascunho-<slug>/ com noindex e fica fora da lista e do sitemap.
Artigo pronto com data futura fica agendado: prévia no mesmo endereço até o dia, e publica sozinho na data.
Também regenera o sitemap.xml do site. Uso: python3 scripts/artigos/build.py"""
import html, json, re
from urllib.parse import quote
from datetime import date
from pathlib import Path
import capa

RAIZ = Path(__file__).resolve().parents[2]
FONTE = Path(__file__).parent
SITE = 'https://mrgroup.com.br'
MESES = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro']

PAGINAS_FIXAS = [('', 'weekly', '1.0'), ('vagas/', 'daily', '0.9'), ('vagas/embarcado/', 'daily', '0.8'),
                 ('vagas/sem-experiencia/', 'daily', '0.8'), ('vagas/macae/', 'daily', '0.8'), ('vagas/rio-de-janeiro/', 'daily', '0.8'),
                 ('artigos/', 'weekly', '0.8'), ('artigos/noticias/', 'daily', '0.8'), ('artigos/carreira/', 'weekly', '0.8'), ('radar/', 'weekly', '0.8'), ('guia/', 'monthly', '0.8'), ('sobre/', 'monthly', '0.6'),
                 ('vagas/divulgar/', 'monthly', '0.5'), ('diagnostico/', 'monthly', '0.7'), ('curriculo/', 'monthly', '0.7'), ('linkedin/', 'monthly', '0.7'), ('privacidade/', 'yearly', '0.2'), ('termos/', 'yearly', '0.2'), ('contato/', 'yearly', '0.4')]

# Duas abas do blog. O artigo cai na aba pelo tema; 'secao: carreira' ou 'secao: noticias' no front matter força a aba.
SECOES = {
    'noticias': {'nome': 'Notícias do setor', 'h1': 'O que está mudando<br><span>no óleo e gás</span>',
                 'lead': 'Contratos, fusões, descobertas e decisões que mexem com o mercado offshore, explicados por quem passou 14 anos embarcado. Com o que cada notícia muda para empresas e profissionais.',
                 'titulo': 'Notícias do setor de óleo e gás offshore',
                 'desc': 'Contratos da Petrobras, fusões, descobertas, conteúdo local e o mercado offshore explicados por quem passou 14 anos embarcado.'},
    'carreira': {'nome': 'Carreira offshore', 'h1': 'Carreira offshore<br><span>sem enrolação</span>',
                 'lead': 'O que eu aprendi em 14 anos embarcado e nas lives do canal, escrito para você consultar quando precisar: cursos, currículo, concursos, funções e o primeiro embarque.',
                 'titulo': 'Carreira offshore, como trabalhar embarcado',
                 'desc': 'Como trabalhar embarcado: cursos, CBSP e T-HUET, currículo, concursos, funções e o primeiro embarque, escrito por quem passou 14 anos offshore.'},
}
TEMAS_NOTICIA = ('mercado',)

def secao(a):
    s = (a.get('secao') or '').lower()
    if s in SECOES:
        return s
    return 'noticias' if (a.get('tema') or '').lower() in TEMAS_NOTICIA else 'carreira'

def abas(atual):
    return '<div class="abas" role="tablist">' + ''.join(
        f'<a role="tab" href="/artigos/{k}/"' + (' class="on" aria-selected="true"' if k == atual else '') + f'>{v["nome"]}</a>'
        for k, v in SECOES.items()) + '</div>'

def e(x):
    return html.escape(str(x or ''), quote=True)

def data_br(d):
    a, m, dia = d.split('-')
    return f'{int(dia)} de {MESES[int(m) - 1]} de {a}'

def ler(arq):
    txt = arq.read_text()
    m = re.match(r'---\n(.*?)\n---\n(.*)', txt, re.S)
    meta = {}
    for linha in m.group(1).splitlines():
        if ':' in linha:
            k, v = linha.split(':', 1)
            meta[k.strip()] = v.strip()
    meta['revisao'] = meta.get('rascunho', 'não').lower() in ('sim', 'true', '1')
    # Pronto, mas com data futura: fica como prévia e vai ao ar sozinho no dia (o robô diário roda este script)
    meta['agendado'] = not meta['revisao'] and meta.get('data', '') > date.today().isoformat()
    meta['rascunho'] = meta['revisao'] or meta['agendado']
    meta['corpo'] = m.group(2).strip()
    return meta

VAGAS = None
def vagas_abertas():
    global VAGAS
    if VAGAS is None:
        try:
            VAGAS = json.loads((RAIZ / 'vagas' / 'automaticas.json').read_text())['vagas']
        except Exception:
            VAGAS = []
    return VAGAS

def inline(t):
    t = e(t)
    t = re.sub(r'\[\[(.+?)\]\]', r'<mark class="lacuna">\1</mark>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'\*(.+?)\*', r'<em>\1</em>', t)
    t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: f'<a href="{m.group(2)}"' + (' target="_blank" rel="noopener"' if m.group(2).startswith('http') else '') + f'>{m.group(1)}</a>', t)
    return t

def bloco_video(vid, titulo):
    return (f'<button class="video" data-id="{e(vid)}" aria-label="Assistir: {e(titulo)}"><span class="thumb">'
            f'<img src="https://i.ytimg.com/vi/{e(vid)}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360"><i></i></span>'
            f'<span class="vt">{e(titulo)}</span><span class="vs">Vídeo do canal Carreira Offshore</span></button>')

def bloco_imagem(src, legenda, credito):
    return (f'<figure><img src="{e(src)}" alt="{e(legenda)}" loading="lazy"><figcaption>{inline(legenda)}'
            + (f' <span class="credito">{inline(credito)}</span>' if credito else '') + '</figcaption></figure>')

def bloco_vagas(rx, texto):
    # "incluir!!excluir": a segunda regex tira do bloco os títulos que não servem (ex.: supervisor, sênior)
    rx, _, ex = rx.partition('!!')
    try:
        lista = [v for v in vagas_abertas() if re.search(rx, v['titulo'], re.I) and not (ex and re.search(ex, v['titulo'], re.I))]
    except re.error:
        lista = []
    # Embarcadas primeiro, que é o que o leitor dos artigos procura
    lista = sorted(lista, key=lambda v: v.get('regime') != 'Offshore')[:8]
    if not lista:
        return f'<p class="vagas-vazio">Nenhuma vaga aberta agora para esse perfil. <a href="/vagas/">Veja todas as vagas</a>.</p>'
    itens = ''.join(f'<li><a href="/vagas/#{e(v["id"])}"><b>{e(v["titulo"])}</b><span>{e(v["empresa"])} · {e(v["local"])}</span></a></li>' for v in lista)
    return f'<div class="vagas-box"><h3>{e(texto)}</h3><ul>{itens}</ul><a class="mais" href="/vagas/">Ver todas as vagas</a></div>'

def converter(corpo):
    out, lista, tipo_lista, par = [], [], None, []
    def fecha_par():
        if par:
            out.append(f'<p>{inline(" ".join(par))}</p>'); par.clear()
    def fecha_lista():
        nonlocal tipo_lista
        if lista:
            out.append(f'<{tipo_lista}>' + ''.join(f'<li>{inline(i)}</li>' for i in lista) + f'</{tipo_lista}>'); lista.clear()
        tipo_lista = None
    indice = []
    for linha in corpo.splitlines() + ['']:
        s = linha.strip()
        v = re.fullmatch(r'\{\{video:([\w-]+)\|(.+?)\}\}', s)
        g = re.fullmatch(r'\{\{vagas:(.+?)::(.+?)\}\}', s)
        f = re.fullmatch(r'\{\{imagem:([^|}]+)\|([^|}]+)(?:\|([^}]+))?\}\}', s)
        if f:
            fecha_par(); fecha_lista(); out.append(bloco_imagem(f.group(1).strip(), f.group(2).strip(), (f.group(3) or '').strip())); continue
        if not s:
            fecha_par(); fecha_lista(); continue
        if v or g:
            fecha_par(); fecha_lista()
            out.append(bloco_video(v.group(1), v.group(2)) if v else bloco_vagas(g.group(1), g.group(2))); continue
        h = re.match(r'(#{2,3})\s+(.*)', s)
        if h:
            fecha_par(); fecha_lista()
            nivel = len(h.group(1)); ancora = re.sub(r'[^a-z0-9]+', '-', h.group(2).lower().encode('ascii', 'ignore').decode()).strip('-')
            if nivel == 2:
                indice.append((ancora, h.group(2)))
            out.append(f'<h{nivel} id="{ancora}">{inline(h.group(2))}</h{nivel}>'); continue
        if s.startswith('> '):
            fecha_par(); fecha_lista(); out.append(f'<blockquote>{inline(s[2:])}</blockquote>'); continue
        m = re.match(r'(-|\d+\.)\s+(.*)', s)
        if m:
            fecha_par()
            t = 'ol' if m.group(1)[0].isdigit() else 'ul'
            if tipo_lista and tipo_lista != t:
                fecha_lista()
            tipo_lista = t; lista.append(m.group(2)); continue
        fecha_lista(); par.append(s)
    return '\n'.join(out), indice

CSS = (FONTE / 'artigo.css').read_text() if (FONTE / 'artigo.css').exists() else ''

def cabeca(titulo, desc, url, imagem, extra='', noindex=False):
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(titulo)}</title>
<link rel="canonical" href="{url}">
<meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex, nofollow">' if noindex else ''}
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><meta name="theme-color" content="#0D1117">
<meta property="og:type" content="article"><meta property="og:site_name" content="MR Group"><meta property="og:url" content="{url}">
<meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{imagem}">{'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">' if '/og/artigos/' in imagem else ''}
<meta property="og:locale" content="pt_BR"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Sans:opsz,wght@9..40,400..800&display=swap" rel="stylesheet">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-BBGCSZ37C4"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}try{{window.mrCk=localStorage.getItem('mr-cookies')}}catch(e){{}}gtag('consent','default',{{analytics_storage:window.mrCk==='sim'?'granted':'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'}});gtag('js',new Date());</script><script src="/assets/consentimento.js" defer></script><script>gtag('config','G-BBGCSZ37C4');gtag('config','G-0NWBT6GP5Q');</script>
{extra}
<style>{CSS}</style>
</head>
<body>
<nav><a class="logo" href="/"><img src="/assets/mr-solutions-branco.png" alt="MR Group" width="34" height="28"><span>Blog</span></a>
<div class="links"><a href="/artigos/">Blog</a><a href="/vagas/">Vagas</a><a href="/curriculo/">Currículo</a><a href="/linkedin/">LinkedIn</a><a href="/#calendar-main">Agenda</a><a href="/guia/">Guia</a></div></nav>
"""

RODAPE = """<footer>MR Group · Conhecimento que conecta. <a href="/sobre/">Sobre</a> · <a href="/vagas/">Vagas</a> · <a href="/artigos/">Blog</a><p style="margin-top:10px;font-size:12px;line-height:2"><a href="https://www.instagram.com/matheus_rangel/" target="_blank" rel="noopener" style="color:inherit">Instagram</a> · <a href="https://www.linkedin.com/in/omatheusrangel/" target="_blank" rel="noopener" style="color:inherit">LinkedIn</a> · <a href="https://www.youtube.com/@carreiraoffshore" target="_blank" rel="noopener" style="color:inherit">YouTube</a> · <a href="/contato/" style="color:inherit">Fale com a gente</a> · <a href="/privacidade/" style="color:inherit">Privacidade</a> · <a href="/termos/" style="color:inherit">Termos de uso</a></p></footer>
<script>
// Curtir, compartilhar e comentar (só nas páginas de artigo)
(() => {
  const box = document.querySelector('.interagir'); if (!box) return;
  const slug = box.dataset.slug, api = (d) => fetch('/api/artigos.php', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(Object.assign({slug}, d))}).then(r => r.json());
  const esc = t => String(t).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const btn = box.querySelector('.curtir'), n = box.querySelector('.n'), chave = 'mr-curtiu-' + slug;
  let curtiu = false; try { curtiu = localStorage.getItem(chave) === '1'; } catch (e) {}
  const marca = () => { btn.classList.toggle('on', curtiu); btn.setAttribute('aria-pressed', curtiu); btn.querySelector('span').textContent = curtiu ? 'Curtido' : 'Curtir'; };
  const mostra = (c) => { n.textContent = c > 0 ? c : ''; };
  marca();
  api({action:'info'}).then(d => {
    mostra(d.curtidas || 0);
    const L = d.comentarios || [];
    document.querySelector('.nc').textContent = L.length ? '(' + L.length + ')' : '';
    document.querySelector('.lista-com').innerHTML = L.map(c => `<div class="com"><b>${esc(c.nome)}</b><time>${new Date(c.data).toLocaleDateString('pt-BR')}</time><p>${esc(c.texto).replace(/\\n/g, '<br>')}</p></div>`).join('') || '<p class="vazio-com">Seja o primeiro a comentar.</p>';
  }).catch(() => {});
  btn.onclick = () => {
    if (curtiu) return;
    curtiu = true; marca(); try { localStorage.setItem(chave, '1'); } catch (e) {}
    api({action:'curtir'}).then(d => { if (d.curtidas) mostra(d.curtidas); }).catch(() => {});
    if (window.gtag) gtag('event', 'artigo_curtir', {artigo: slug});
  };
  const url = location.origin + location.pathname;
  box.querySelectorAll('.partilhar a').forEach(a => a.addEventListener('click', () => { if (window.gtag) gtag('event', 'artigo_compartilhar', {artigo: slug, rede: a.className}); }));
  box.querySelector('.copiar').onclick = ev => navigator.clipboard.writeText(url).then(() => { ev.target.textContent = 'Link copiado'; setTimeout(() => ev.target.textContent = 'Copiar link', 1800); if (window.gtag) gtag('event', 'artigo_compartilhar', {artigo: slug, rede: 'copiar'}); });
  const nat = box.querySelector('.nativo');
  if (navigator.share) { nat.hidden = false; nat.onclick = () => navigator.share({title: box.dataset.titulo, url}).catch(() => {}); }
  const f = document.querySelector('.form-com'), msg = f.querySelector('.msg-com');
  f.onsubmit = ev => {
    ev.preventDefault();
    const d = {action:'comentar', nome:f.nome.value.trim(), texto:f.texto.value.trim(), site:f.site.value};
    if (!d.nome || d.texto.length < 3) { msg.textContent = 'Escreva seu nome e o comentário.'; return; }
    f.querySelector('button').disabled = true; msg.textContent = 'Enviando...';
    api(d).then(r => {
      f.querySelector('button').disabled = false;
      if (r.error) { msg.textContent = r.error; return; }
      f.reset(); msg.textContent = 'Recebido. Seu comentário aparece aqui assim que for aprovado.';
      if (window.gtag) gtag('event', 'artigo_comentar', {artigo: slug});
    }).catch(() => { f.querySelector('button').disabled = false; msg.textContent = 'Não foi possível enviar agora. Tente de novo.'; });
  };
})();
document.addEventListener('click', ev => {
  const b = ev.target.closest('.video'); if (!b || b.classList.contains('on')) return;
  b.classList.add('on');
  b.querySelector('.thumb').innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${b.dataset.id}?autoplay=1&rel=0" title="Vídeo" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>`;
  if (window.gtag) gtag('event', 'artigo_video_play', {video: b.dataset.id});
});
</script>
</body>
</html>
"""

def pagina_artigo(a, publicados=()):
    corpo, indice = converter(a['corpo'])
    pasta = ('rascunho-' if a['rascunho'] else '') + a['slug']
    url = f"{SITE}/artigos/{pasta}/"
    imagem = SITE + a['capa'] if a.get('capa') else f'{SITE}/assets/og/home.jpg'
    ld = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': a['titulo'], 'description': a['descricao'],
          'datePublished': a['data'], 'dateModified': a.get('atualizado') or a['data'], 'inLanguage': 'pt-BR',
          'mainEntityOfPage': url, 'image': imagem, 'keywords': a.get('palavras', ''),
          'author': {'@type': 'Person', 'name': 'Matheus Rangel', 'url': f'{SITE}/sobre/',
                     'jobTitle': 'Fundador da MR Group, 14 anos de experiência offshore', 'sameAs': ['https://www.youtube.com/@carreiraoffshore', 'https://www.instagram.com/matheus_rangel/', 'https://www.linkedin.com/in/omatheusrangel/']},
          'publisher': {'@type': 'Organization', 'name': 'MR Group', 'logo': {'@type': 'ImageObject', 'url': f'{SITE}/assets/icon-512.png'}}}
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    aviso = (f'<div class="rascunho">Agendado para {data_br(a["data"])}. Esta é a prévia: o artigo vai ao ar sozinho nesse dia.</div>' if a['agendado'] else
             '<div class="rascunho">Rascunho para revisão do Matheus. Não aparece no Google nem na lista de artigos. '
             'Os trechos destacados em amarelo são perguntas para você responder.</div>') if a['rascunho'] else ''
    sumario = ('<div class="sumario" role="navigation" aria-label="Neste artigo"><b>Neste artigo</b>' + ''.join(f'<a href="#{ancora}">{e(t)}</a>' for ancora, t in indice) + '</div>') if len(indice) > 2 else ''
    minutos = max(2, round(len(re.sub(r'\{\{.*?\}\}', '', a['corpo']).split()) / 200))
    # Continue lendo: até 3 artigos publicados, primeiro os do mesmo tema
    outros = sorted([x for x in publicados if x['slug'] != a['slug']], key=lambda x: (secao(x) != secao(a), x.get('tema') != a.get('tema')))[:3]
    continuar = ('<section class="continuar"><h2>Continue lendo</h2><div class="cards">' + ''.join(
        f'<a class="card" href="/artigos/{e(x["slug"])}/">' + (f'<img src="{e(x["capa"])}" alt="" width="1200" height="630" loading="lazy">' if x.get('capa') else '')
        + f'<span class="tema">{e(x.get("tema", "Carreira offshore"))}</span><b>{e(x["titulo"])}</b></a>' for x in outros) + '</div></section>') if outros else ''
    atualizado = f" · atualizado em {data_br(a['atualizado'])}" if a.get('atualizado') and a['atualizado'] != a['data'] else ''
    # capa_topo: sim mostra a capa feita à mão (capa_pronta) logo abaixo do autor, como primeira página
    topo = f'<figure class="capa-topo"><img src="{e(a["capa_pronta"])}" alt="{e(a["titulo"])}" width="1200" height="630"></figure>' if a.get('capa_topo', '').lower() == 'sim' and a.get('capa_pronta') else ''
    return cabeca(f"{a['titulo']} · MR Group", a['descricao'], url, imagem, extra, noindex=a['rascunho']) + f"""
<main class="artigo">
{aviso}
<a class="voltar" href="/artigos/{secao(a)}/">{SECOES[secao(a)]['nome']}</a>
<h1>{e(a['titulo'])}</h1>
<p class="lead">{e(a['descricao'])}</p>
<div class="autor"><img src="/guia/img/matheus-embarcado.jpg" alt="Matheus Rangel" width="48" height="48"><div><b>Matheus Rangel</b><span>14 anos offshore · {data_br(a['data'])}{atualizado} · {minutos} min de leitura</span></div></div>
{topo}
{sumario}
<article>{corpo}</article>
<div class="interagir" data-slug="{e(a['slug'])}" data-titulo="{e(a['titulo'])}">
<button type="button" class="curtir" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.7 4.5c2 0 3.6 1.1 4.3 2.6.7-1.5 2.3-2.6 4.3-2.6 3.7 0 5.8 3.9 4.3 7.3C19.5 16.4 12 21 12 21z"/></svg><span>Curtir</span><b class="n"></b></button>
<div class="partilhar"><span>Compartilhar</span>
<a class="li" target="_blank" rel="noopener" href="https://www.linkedin.com/sharing/share-offsite/?url={e(url)}">LinkedIn</a>
<a class="wa" target="_blank" rel="noopener" href="https://wa.me/?text={e(quote(a['titulo'] + ' ' + url))}">WhatsApp</a>
<button type="button" class="copiar">Copiar link</button><button type="button" class="nativo" hidden>Mais opções</button></div>
</div>
<aside class="cta"><b>Quer o caminho completo, na ordem certa?</b><p>O Guia 7 Passos junta cursos, currículo, LinkedIn, inglês e entrevista num plano só, do zero ao primeiro embarque.</p>
<a class="btn" href="/guia/?origem=artigo-{e(a['slug'])}">Conhecer o guia</a> <a class="btn ghost" href="/vagas/">Ver vagas abertas</a>
<p class="canal">Vagas novas, artigos e eventos todo dia no seu celular. Siga o canal da MR Group no <a href="https://whatsapp.com/channel/0029VbEcI5T6hENgxY9hl10L" target="_blank" rel="noopener">WhatsApp</a> ou no <a class="tg" href="https://t.me/mrgroupvagas" target="_blank" rel="noopener">Telegram</a></p></aside>
<section class="comentarios" id="comentarios"><h2>Comentários <span class="nc"></span></h2>
<div class="lista-com"></div>
<form class="form-com" novalidate><input name="nome" placeholder="Seu nome" maxlength="80" autocomplete="name" aria-label="Seu nome">
<textarea name="texto" placeholder="Escreva o que achou, uma dúvida ou a sua experiência" maxlength="1500" aria-label="Comentário"></textarea>
<input name="site" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
<button class="btn" type="submit">Enviar comentário</button><p class="msg-com" role="status">Os comentários aparecem depois de aprovados.</p></form></section>
{continuar}
<div class="atalhos-fim" role="navigation" aria-label="Mais no site"><a href="/vagas/sem-experiencia/">Vagas sem experiência</a><a href="/vagas/embarcado/">Vagas embarcado</a><a href="/vagas/macae/">Vagas em Macaé</a><a href="/radar/">Radar Offshore</a><a href="/#calendar-main">Agenda de eventos</a></div>
</main>
""" + RODAPE

def card(a):
    return f"""<a class="card" href="/artigos/{e(a['slug'])}/">{f'<img src="{e(a["capa"])}" alt="" width="1200" height="630" loading="lazy">' if a.get('capa') else ''}<span class="tema">{e(a.get('tema', 'Carreira offshore'))}</span>
<b>{e(a['titulo'])}</b><p>{e(a['descricao'])}</p><span class="data">{data_br(a.get('atualizado') or a['data'])}</span></a>"""

def ld_blog(nome, url):
    return f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "Blog", "name": nome, "url": url, "author": {"@type": "Person", "name": "Matheus Rangel"}, "inLanguage": "pt-BR"}, ensure_ascii=False)}</script>'

def pagina_lista(publicados):
    # Página inicial do blog: as duas abas e os artigos mais recentes de cada uma
    blocos = ''
    for k, v in SECOES.items():
        da = [a for a in publicados if secao(a) == k]
        if not da:
            continue
        blocos += (f'<section class="secao"><div class="secao-topo"><h2>{v["nome"]}</h2><a href="/artigos/{k}/">Ver todos ({len(da)})</a></div>'
                   f'<div class="cards">{"".join(card(a) for a in da[:4])}</div></section>')
    return cabeca('Blog MR Group, carreira offshore e notícias do setor de óleo e gás',
                  'Carreira offshore sem enrolação e as notícias que mexem com o mercado de óleo e gás, escritas por quem passou 14 anos embarcado.',
                  f'{SITE}/artigos/', f'{SITE}/assets/og/home.jpg', ld_blog('Blog MR Group', f'{SITE}/artigos/')) + f"""
<main class="lista">
<div class="eyebrow">Blog MR Group</div>
<h1>Carreira e mercado<br><span>offshore</span></h1>
<p class="lead">Dois jeitos de ler o setor. Um para quem quer embarcar e crescer na carreira, outro para quem quer entender o que está mudando no mercado.</p>
{abas(None)}
{blocos or '<p class="lead">Os primeiros artigos estão chegando.</p>'}
</main>
""" + RODAPE

def pagina_secao(k, publicados):
    v = SECOES[k]
    da = [a for a in publicados if secao(a) == k]
    url = f'{SITE}/artigos/{k}/'
    return cabeca(f'{v["titulo"]} · MR Group', v['desc'], url, f'{SITE}/assets/og/home.jpg', ld_blog(f'{v["nome"]} · Blog MR Group', url)) + f"""
<main class="lista">
<a class="eyebrow" href="/artigos/">Blog MR Group</a>
<h1>{v['h1']}</h1>
<p class="lead">{v['lead']}</p>
{abas(k)}
<div class="cards">{''.join(card(a) for a in da) or '<p class="lead">Os primeiros artigos estão chegando.</p>'}</div>
</main>
""" + RODAPE

def sitemap(publicados):
    # A lista de artigos só entra no sitemap quando tiver pelo menos um publicado
    urls = [(f'{SITE}/{p}', f, pr, None) for p, f, pr in PAGINAS_FIXAS if p != 'artigos/' or publicados]
    urls += [(f"{SITE}/artigos/{a['slug']}/", 'monthly', '0.7', a.get('atualizado') or a['data']) for a in publicados]
    linhas = ''.join(f'  <url><loc>{u}</loc>' + (f'<lastmod>{m}</lastmod>' if m else '') + f'<changefreq>{f}</changefreq><priority>{p}</priority></url>\n' for u, f, p, m in urls)
    (RAIZ / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{linhas}</urlset>\n')

def main():
    artigos = [ler(p) for p in sorted(FONTE.glob('*.md'))]
    for a in artigos:
        if not a['revisao'] and '[[' in a['corpo']:
            raise SystemExit(f"{a['slug']}: ainda tem pergunta para o Matheus ([[...]]); continua como rascunho até ser respondida")
    publicados = sorted([a for a in artigos if not a['rascunho']], key=lambda a: a.get('atualizado') or a['data'], reverse=True)
    for a in artigos:
        # capa_pronta: imagem de compartilhamento feita à mão (1200x630); sem ela, o capa.py monta a padrão
        a['capa'] = a.get('capa_pronta') or capa.gerar(a)
    for a in artigos:
        destino = RAIZ / 'artigos' / (('rascunho-' if a['rascunho'] else '') + a['slug']) / 'index.html'
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(pagina_artigo(a, publicados))
        # Artigo que saiu de rascunho: apaga a cópia de revisão
        if not a['rascunho']:
            velho = RAIZ / 'artigos' / f"rascunho-{a['slug']}" / 'index.html'
            if velho.exists():
                velho.unlink(); velho.parent.rmdir()
    (RAIZ / 'artigos' / 'index.html').write_text(pagina_lista(publicados))
    for k in SECOES:
        (RAIZ / 'artigos' / k).mkdir(exist_ok=True)
        (RAIZ / 'artigos' / k / 'index.html').write_text(pagina_secao(k, publicados))
    sitemap(publicados)
    agendados = sorted(a['data'] for a in artigos if a['agendado'])
    print(f"{len(publicados)} publicados, {len(agendados)} agendados {agendados}, {len(artigos) - len(publicados) - len(agendados)} rascunhos")

if __name__ == '__main__':
    main()
