<?php
// Divulgação de parceiros (ex.: Subsea & Energy Brazil Magazine): conta quantas vezes o pop-up e o banner
// apareceram e quantos cliques cada um recebeu, por dia, para mostrar ao parceiro.
// POST {action:"evento", c, tipo, v}       público. tipo: popup, banner, clique_popup, clique_banner. v = id anônimo do navegador
// POST {action:"painel", senha}            números de todas as campanhas e o link do relatório (protegido)
// POST {action:"relatorio", c, t}          números de uma campanha, para o parceiro ver pelo link com o código t
// Não guarda IP nem nada que identifique a pessoa: só um resumo (hash) do id anônimo, para contar pessoas diferentes.
require __DIR__ . '/_base.php';
$arquivo = $dataDir . '/parceiros.json';
const CAMPANHAS = [
    'subsea-64' => ['nome' => 'Subsea & Energy Brazil Magazine, edição 64', 'inicio' => '2026-12-17', 'fim' => '2027-01-15',
        'link' => 'https://digital.maven.com.br/neoflip/pub/subseaworldbrazilmagazine/leitor?ed=4e7e98b5d5b11c92501b9bef3f4c9fe0'],
];
const TIPOS_EV = ['popup', 'banner', 'clique_popup', 'clique_banner'];

// Código do link do relatório: segredo aleatório criado no servidor na primeira vez (fora do GitHub)
function codigoRelatorio($c) {
    global $dataDir;
    $f = $dataDir . '/parceiros-chave.json';
    $k = readJson($f)['chave'] ?? '';
    if ($k === '') { $k = bin2hex(random_bytes(16)); writeJson($f, ['chave' => $k]); }
    return substr(hash_hmac('sha256', 'parceiro-' . $c, $k), 0, 16);
}

function resumoCampanha($c, $dados) {
    $cfg = CAMPANHAS[$c];
    $d = $dados[$c] ?? [];
    $dias = $d['dias'] ?? [];
    ksort($dias);
    $tot = array_fill_keys(TIPOS_EV, 0);
    $linhas = [];
    foreach ($dias as $dia => $n) {
        $l = ['dia' => $dia, 'pessoas' => count($n['pessoas'] ?? [])];
        foreach (TIPOS_EV as $t) { $l[$t] = $n[$t] ?? 0; $tot[$t] += $l[$t]; }
        $linhas[] = $l;
    }
    return ['campanha' => $c, 'nome' => $cfg['nome'], 'inicio' => $cfg['inicio'], 'fim' => $cfg['fim'], 'link' => $cfg['link'],
        'total' => $tot, 'pessoas' => count($d['pessoas'] ?? []), 'pessoas_clicaram' => count($d['clicaram'] ?? []), 'dias' => array_reverse($linhas)];
}

$in = entrada();
$action = $in['action'] ?? '';

if ($action === 'evento') {
    $c = (string)($in['c'] ?? '');
    $tipo = (string)($in['tipo'] ?? '');
    if (!isset(CAMPANHAS[$c]) || !in_array($tipo, TIPOS_EV, true)) out(422, ['error' => 'Evento inválido']);
    $hoje = date('Y-m-d');
    if ($hoje < CAMPANHAS[$c]['inicio'] || $hoje > CAMPANHAS[$c]['fim']) out(200, ['ok' => true, 'fora' => true]);
    limitar('parceiro-ev', 300, 3600); // trava robô disparando eventos em massa
    $v = preg_replace('/[^a-z0-9]/', '', strtolower((string)($in['v'] ?? '')));
    $p = $v !== '' ? substr(hash('sha256', 'p-' . $v), 0, 12) : substr(hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . ($_SERVER['HTTP_USER_AGENT'] ?? '')), 0, 12);
    mexer($arquivo, function (&$d) use ($c, $tipo, $hoje, $p) {
        $x = &$d[$c];
        $x['dias'][$hoje][$tipo] = ($x['dias'][$hoje][$tipo] ?? 0) + 1;
        $x['dias'][$hoje]['pessoas'][$p] = 1;
        $x['pessoas'][$p] = 1;
        if (strpos($tipo, 'clique') === 0) $x['clicaram'][$p] = 1;
    });
    out(200, ['ok' => true]);
}

if ($action === 'painel') {
    auth($in);
    $dados = readJson($arquivo);
    $r = [];
    foreach (CAMPANHAS as $c => $cfg) $r[] = resumoCampanha($c, $dados) + ['codigo' => codigoRelatorio($c)];
    out(200, ['campanhas' => $r]);
}

if ($action === 'relatorio') {
    $c = (string)($in['c'] ?? '');
    if (!isset(CAMPANHAS[$c]) || !hash_equals(codigoRelatorio($c), (string)($in['t'] ?? ''))) { sleep(1); out(404, ['error' => 'Relatório não encontrado']); }
    out(200, resumoCampanha($c, readJson($arquivo)));
}

out(400, ['error' => 'Ação inválida']);
