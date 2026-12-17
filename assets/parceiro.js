// Divulgação de parceiro: pop-up depois de 10 segundos (uma vez por dia neste navegador) e um banner fixo no canto.
// Cada aparição e cada clique é contado em /api/parceiros.php para o relatório do parceiro.
(function(){
  var C = {
    id: 'subsea-64', inicio: '2026-12-17', fim: '2027-01-15',
    nome: 'Subsea & Energy Brazil Magazine',
    edicao: 'Edição 64 · Nov/Dez 2026',
    chamada: 'Dos centros de pesquisa à operação: o caminho da inovação na indústria de energia do Brasil. Com entrevista de Marcelo Nunes (Ocyan) e opinião de Marcio Felix (ABPIP).',
    capa: '/assets/parceiros/subsea-magazine-64.jpg',
    link: 'https://digital.maven.com.br/neoflip/pub/subseaworldbrazilmagazine/leitor?ed=4e7e98b5d5b11c92501b9bef3f4c9fe0'
  };
  var hoje = new Date(); var d = hoje.getFullYear() + '-' + ('0' + (hoje.getMonth() + 1)).slice(-2) + '-' + ('0' + hoje.getDate()).slice(-2);
  if (d < C.inicio || d > C.fim) return;
  if (/^\/(leads|curriculo\/entrega|pagamento)/.test(location.pathname)) return;

  function ler(k){ try { return localStorage.getItem(k); } catch (e) { return null; } }
  function gravar(k, v){ try { localStorage.setItem(k, v); } catch (e) {} }
  var vid = ler('mr-vid');
  if (!vid) { vid = Math.random().toString(36).slice(2) + Date.now().toString(36); gravar('mr-vid', vid); }
  function contar(tipo){
    var corpo = JSON.stringify({action: 'evento', c: C.id, tipo: tipo, v: vid});
    try {
      if (navigator.sendBeacon && navigator.sendBeacon('/api/parceiros.php', new Blob([corpo], {type: 'application/json'}))) return;
    } catch (e) {}
    try { fetch('/api/parceiros.php', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: corpo, keepalive: true}); } catch (e) {}
    if (typeof gtag === 'function') gtag('event', 'parceiro_' + tipo, {parceiro: C.id});
  }
  function link(origem){ return C.link + '&utm_source=mrgroup&utm_medium=' + origem + '&utm_campaign=edicao64'; }

  var css = document.createElement('style');
  css.textContent =
    '.mr-pc-fundo{position:fixed;inset:0;z-index:10000;background:rgba(5,8,12,.72);display:flex;align-items:center;justify-content:center;padding:16px;opacity:0;transition:opacity .3s}' +
    '.mr-pc-fundo.on{opacity:1}' +
    '.mr-pc{position:relative;display:flex;gap:24px;max-width:720px;width:100%;max-height:calc(100vh - 32px);overflow:auto;background:#0D1117;border:1px solid #243040;border-radius:6px;padding:24px;box-shadow:0 20px 60px rgba(0,0,0,.6);font-family:"DM Sans",system-ui,sans-serif;color:#EEE9E2}' +
    '.mr-pc img{width:240px;flex:none;border-radius:3px;box-shadow:0 8px 24px rgba(0,0,0,.5);align-self:flex-start}' +
    '.mr-pc .k{font-size:11px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:#E8B86D;margin:4px 0 10px}' +
    '.mr-pc h2{font-family:"Bebas Neue","DM Sans",system-ui,sans-serif;font-weight:400;font-size:38px;line-height:1;letter-spacing:.01em;margin:0 0 6px;color:#EEE9E2}' +
    '.mr-pc .ed{font-size:13px;color:#8B98A5;margin:0 0 14px}.mr-pc p.t{font-size:15px;line-height:1.55;color:#A0B2C4;margin:0 0 20px}' +
    '.mr-pc a.go,.mr-pb a.go{display:inline-block;background:#C9933A;color:#090C10;font-weight:700;font-size:13px;letter-spacing:.12em;text-transform:uppercase;text-decoration:none;padding:13px 18px;border-radius:2px}' +
    '.mr-pc .x,.mr-pb .x{position:absolute;top:8px;right:8px;width:34px;height:34px;border:0;background:none;color:#8B98A5;font-size:24px;line-height:1;cursor:pointer}' +
    '.mr-pc .x:hover,.mr-pb .x:hover{color:#EEE9E2}' +
    '.mr-pb{position:fixed;right:16px;bottom:16px;z-index:9990;display:flex;gap:12px;align-items:center;width:300px;max-width:calc(100vw - 32px);background:#0D1117;border:1px solid #243040;border-left:3px solid #C9933A;border-radius:4px;padding:12px 38px 12px 12px;box-shadow:0 12px 40px rgba(0,0,0,.55);font-family:"DM Sans",system-ui,sans-serif;color:#EEE9E2;text-decoration:none;transform:translateY(140%);transition:transform .4s}' +
    '.mr-pb.on{transform:none}.mr-pb img{width:54px;border-radius:2px;flex:none}' +
    '.mr-pb .k{font-size:10px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#E8B86D}' +
    '.mr-pb b{display:block;font-size:14px;line-height:1.3;margin:3px 0}.mr-pb span.l{font-size:12px;color:#E8B86D;font-weight:700}' +
    '@media(max-width:600px){.mr-pc{flex-direction:column;gap:16px;padding:20px}.mr-pc img{width:150px;align-self:center}.mr-pc h2{font-size:30px}.mr-pc a.go{display:block;text-align:center}' +
    '.mr-pb{left:16px;right:16px;width:auto;bottom:12px}}';
  document.head.appendChild(css);

  var banner = null, popupAberto = false;
  function cookiesNaTela(){ return !!document.querySelector('.mr-ck'); }

  function mostrarBanner(){
    if (banner || ler('mr-pb-' + C.id) === d) return;
    if (popupAberto || cookiesNaTela()) { setTimeout(mostrarBanner, 2000); return; }
    banner = document.createElement('a');
    banner.className = 'mr-pb'; banner.href = link('banner'); banner.target = '_blank'; banner.rel = 'noopener';
    banner.setAttribute('aria-label', 'Ler a ' + C.nome + ', ' + C.edicao);
    banner.innerHTML = '<img src="' + C.capa + '" alt="">' +
      '<div><div class="k">Revista parceira</div><b>' + C.nome + '</b><span class="l">Ler a edição 64 &rsaquo;</span></div>' +
      '<button class="x" type="button" aria-label="Fechar">&times;</button>';
    banner.addEventListener('click', function(e){
      if (e.target.closest('.x')) { e.preventDefault(); gravar('mr-pb-' + C.id, d); banner.remove(); return; }
      contar('clique_banner');
    });
    document.body.appendChild(banner);
    requestAnimationFrame(function(){ requestAnimationFrame(function(){ banner.classList.add('on'); }); });
    contar('banner');
  }

  function mostrarPopup(){
    if (ler('mr-pp-' + C.id) === d) return;
    if (document.hidden) { document.addEventListener('visibilitychange', function f(){ if (!document.hidden) { document.removeEventListener('visibilitychange', f); setTimeout(mostrarPopup, 1500); } }); return; }
    gravar('mr-pp-' + C.id, d);
    popupAberto = true;
    if (banner) banner.classList.remove('on');
    var f = document.createElement('div');
    f.className = 'mr-pc-fundo';
    f.innerHTML = '<div class="mr-pc" role="dialog" aria-modal="true" aria-label="' + C.nome + '">' +
      '<button class="x" type="button" aria-label="Fechar">&times;</button>' +
      '<img src="' + C.capa + '" alt="Capa da ' + C.nome + ', ' + C.edicao + '">' +
      '<div><div class="k">Revista parceira</div><h2>' + C.nome + '</h2><p class="ed">' + C.edicao + '</p>' +
      '<p class="t">' + C.chamada + '</p>' +
      '<a class="go" href="' + link('popup') + '" target="_blank" rel="noopener">Ler a edição grátis</a></div></div>';
    function fechar(){
      f.classList.remove('on'); setTimeout(function(){ f.remove(); }, 300);
      popupAberto = false; document.removeEventListener('keydown', esc);
      if (banner) banner.classList.add('on'); else mostrarBanner();
    }
    function esc(e){ if (e.key === 'Escape') fechar(); }
    f.addEventListener('click', function(e){
      if (e.target.closest('a.go')) { contar('clique_popup'); fechar(); return; }
      if (e.target === f || e.target.closest('.x')) fechar();
    });
    document.addEventListener('keydown', esc);
    document.body.appendChild(f);
    requestAnimationFrame(function(){ requestAnimationFrame(function(){ f.classList.add('on'); }); });
    f.querySelector('a.go').focus({preventScroll: true});
    contar('popup');
  }

  function iniciar(){
    setTimeout(mostrarBanner, 4000);
    setTimeout(mostrarPopup, 10000);
  }
  if (document.body) iniciar(); else document.addEventListener('DOMContentLoaded', iniciar);
})();
