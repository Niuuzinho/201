#!/usr/bin/env python3
"""Gera www/index.html a partir de conteudo/partes/*.md, conteudo/questoes/*.json e ferramentas/template.html.

Uso:
  python3 ferramentas/build.py                 gera www/index.html
  python3 ferramentas/build.py --out ARQUIVO   gera a página em outro lugar (não mexe em www/)
  python3 ferramentas/build.py --check         só confere o conteúdo e as questões, sem gravar nada
(precisa do pacote markdown: pip install markdown)
"""
import glob, json, re, sys, html as htmlmod
import markdown

import os
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTES = sorted(glob.glob(os.path.join(RAIZ, 'conteudo', 'partes', '*.md')))
QUESTOES = os.path.join(RAIZ, 'conteudo', 'questoes')
TEMPLATE = os.path.join(RAIZ, 'ferramentas', 'template.html')
OUT = os.path.join(RAIZ, 'www', 'index.html')
CHECK = '--check' in sys.argv
if '--out' in sys.argv:
    OUT = os.path.abspath(sys.argv[sys.argv.index('--out') + 1])

# o material é escrito em partes (uma por matéria) e juntado aqui, na ordem do nome do arquivo
text = '\n\n'.join(open(f, encoding='utf-8').read().rstrip('\n') for f in PARTES) + '\n'
lines = text.split('\n')

MATERIAS = [
    # id, nome, bloco, como achar no markdown (h2 ou h3), lead
    ('portugues', 'Língua Portuguesa', 'Comum', ('h2', 'Língua Portuguesa'), None),
    ('informatica', 'Noções de Informática', 'Comum', ('h2', 'Noções de Informática'), None),
    ('adm-publica', 'Administração Pública', 'Comum', ('h2', 'Administração Pública'), None),
    ('direito-adm', 'Direito Administrativo e Licitações', 'Específico', ('h2', 'Específicos: Direito Administrativo e Licitações'), None),
    ('administracao', 'Noções de Administração', 'Específico', ('h3', 'Noções de Administração'),
     'Estruturas, PODC, processos, qualidade e projetos. Decore as classificações: são as mais cobradas.'),
    ('gestao-pessoas', 'Gestão de Pessoas', 'Específico', ('h3', 'Noções de Gestão de Pessoas'),
     'Processos de gestão de pessoas e teorias de motivação e liderança. Teorias com nome de autor caem muito.'),
    ('materiais', 'Recursos Materiais', 'Específico', ('h3', 'Noções de Recursos Materiais'),
     'Classificação, estoques, compras e armazenagem. Curva ABC e ponto de pedido são clássicos de prova.'),
    ('arquivologia', 'Arquivologia', 'Específico', ('h3', 'Noções de Arquivologia'),
     'A teoria das três idades e a tabela de temporalidade são o coração da matéria.'),
    ('atendimento', 'Atendimento ao Público', 'Específico', ('h3', 'Noções de Atendimento ao Público'),
     'Mais intuitivo, mas a banca cobra o significado exato de cada atributo.'),
]


def md(s):
    out = markdown.markdown(s, extensions=['tables', 'sane_lists'])
    out = re.sub(r'<table>', '<div class="tbl"><table>', out)
    out = re.sub(r'</table>', '</table></div>', out)
    out = re.sub(r'<a href="(http[^"]+)"', r'<a target="_blank" rel="noopener" href="\1"', out)
    # caixas de destaque: > **Macete:** ... vira <blockquote class="tip">
    for rotulo, cls in (('Macete', 'tip'), ('Cai em prova', 'exam'), ('Atenção', 'warn'), ('Pegadinha', 'warn'), ('Exemplo', ''), ('Em 30 segundos', 'sum'), ('Revisão rápida', 'sum')):
        out = re.sub(r'<blockquote>(\s*<p><strong>' + re.escape(rotulo) + r')', r'<blockquote class="' + cls + r'">\1', out)
    return out


def plain(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', htmlmod.unescape(s)).strip()


def block_between(start, stop_pred):
    out = []
    i = start
    while i < len(lines) and not stop_pred(lines[i]):
        out.append(lines[i]); i += 1
    return out


def find(prefix):
    for i, l in enumerate(lines):
        if l.strip() == prefix:
            return i
    raise SystemExit('não achei ' + prefix)


def topic(num, title, body_md):
    h = md(body_md.strip())
    # o resumo "Em 30 segundos" do tópico, usado no Resumão e na revisão de véspera
    achou = re.search(r'<blockquote class="sum">\s*(<p><strong>Em 30 segundos.*?)</blockquote>', h, re.S)
    resumo = achou.group(1).strip() if achou else ''
    return {'num': num, 'title': title.strip().rstrip('.'), 'html': h, 'text': plain(h), 'sum': resumo}


data = []
for mid, nome, bloco, (kind, head), lead in MATERIAS:
    topics = []
    if kind == 'h2':
        i = find('## ' + head)
        body = block_between(i + 1, lambda l: l.startswith('## '))
        # lead = texto antes do primeiro ###
        lead_lines, cur, cur_lines = [], None, []
        for l in body:
            m = re.match(r'^### (\d+)\. (.*)$', l)
            if m:
                if cur: topics.append(topic(cur[0], cur[1], '\n'.join(cur_lines)))
                cur, cur_lines = (m.group(1), m.group(2)), []
            elif cur is None:
                lead_lines.append(l)
            else:
                cur_lines.append(l)
        if cur: topics.append(topic(cur[0], cur[1], '\n'.join(cur_lines)))
        lead = ' '.join(x.strip() for x in lead_lines if x.strip())
    else:
        i = find('### ' + head)
        body = block_between(i + 1, lambda l: l.startswith('## ') or l.startswith('### '))
        cur, cur_lines = None, []
        for l in body:
            m = re.match(r'^\*\*([\d][\d\- e]*)\. ([^*]+)\*\*(.*)$', l)
            if m:
                if cur: topics.append(topic(cur[0], cur[1], '\n'.join(cur_lines)))
                cur = (m.group(1), m.group(2))
                rest = m.group(3).strip()
                cur_lines = [rest] if rest else []
            elif cur is not None:
                cur_lines.append(l)
        if cur: topics.append(topic(cur[0], cur[1], '\n'.join(cur_lines)))
    data.append({'id': mid, 'nome': nome, 'bloco': bloco, 'lead': lead, 'topics': topics})

ERROS = []
AVISOS = []


def carregar_questoes(mid):
    caminho = os.path.join(QUESTOES, mid + '.json')
    if not os.path.exists(caminho):
        ERROS.append('faltam as questões de ' + mid)
        return []
    qs = json.load(open(caminho, encoding='utf-8'))
    for i, q in enumerate(qs, 1):
        onde = f'{mid} questão {i}'
        if not all(k in q for k in ('q', 'opts', 'a', 'exp')):
            ERROS.append(onde + ': faltam campos (q, opts, a, exp)'); continue
        if not 3 <= len(q['opts']) <= 5:
            ERROS.append(onde + ': precisa de 3 a 5 alternativas')
        if not isinstance(q['a'], int) or not 0 <= q['a'] < len(q['opts']):
            ERROS.append(onde + ': índice da resposta certa fora das alternativas')
        if len(set(q['opts'])) != len(q['opts']):
            ERROS.append(onde + ': alternativas repetidas')
        if not q['q'].strip() or not q['exp'].strip() or any(not str(o).strip() for o in q['opts']):
            ERROS.append(onde + ': texto vazio')
    return qs


def carregar_cartoes(mid):
    caminho = os.path.join(RAIZ, 'conteudo', 'cartoes', mid + '.json')
    if not os.path.exists(caminho):
        return []
    cs = json.load(open(caminho, encoding='utf-8'))
    for i, c in enumerate(cs, 1):
        if not (isinstance(c, dict) and str(c.get('f', '')).strip() and str(c.get('v', '')).strip()):
            ERROS.append(f'{mid} cartão {i}: precisa de "f" (frente) e "v" (verso) preenchidos')
        elif 'opts' in c and not (isinstance(c['opts'], list) and len(c['opts']) == 4 and c.get('a') in (0, 1, 2, 3) and all(str(o).strip() for o in c['opts'])):
            ERROS.append(f'{mid} cartão {i}: "opts" precisa de 4 alternativas e "a" entre 0 e 3')
    return cs


for m in data:
    m['quiz'] = carregar_questoes(m['id'])
    m['cards'] = carregar_cartoes(m['id'])
    if not m['topics']:
        ERROS.append('nenhum tópico encontrado em ' + m['id'])
    nums = {t['num'] for t in m['topics']}
    for i, q in enumerate(m['quiz'], 1):
        if 't' in q and str(q['t']) not in nums:
            ERROS.append(f"{m['id']} questão {i}: tópico '{q['t']}' não existe (use um destes: {', '.join(sorted(nums))})")
    for i, c in enumerate(m['cards'], 1):
        if isinstance(c, dict) and 't' in c and str(c['t']) not in nums:
            ERROS.append(f"{m['id']} cartão {i}: tópico '{c['t']}' não existe")
    sem = [t['num'] for t in m['topics'] if not t['sum']]
    if sem:
        AVISOS.append(f"{m['id']}: tópicos sem 'Em 30 segundos': {', '.join(sem)}")

total = sum(len(m['topics']) for m in data)
nq = sum(len(m['quiz']) for m in data)
ncards = sum(len(m['cards']) for m in data)
print('tópicos', total, '· questões', nq, '· cartões', ncards)
for m in data:
    print(f"  {m['id']:15} {len(m['topics']):3} tópicos {sum(len(t['text'].split()) for t in m['topics']):6} palavras {len(m['quiz']):3} questões {len(m['cards']):3} cartões")
if AVISOS and ('--avisos' in sys.argv):
    print('AVISOS:'); [print(' -', a) for a in AVISOS]
if ERROS:
    print('PROBLEMAS:'); [print(' -', e) for e in ERROS]; sys.exit(1)
if CHECK:
    print('conteúdo ok'); sys.exit(0)

# guias extras (fora do edital), como o de redação: conteudo/extras/<id>.md
EXTRAS_TITULOS = {'redacao': 'Guia de redação'}
extras = []
for f in sorted(glob.glob(os.path.join(RAIZ, 'conteudo', 'extras', '*.md'))):
    eid = os.path.splitext(os.path.basename(f))[0]
    corpo = md(open(f, encoding='utf-8').read())
    achou = re.search(r'<blockquote class="sum">\s*(<p><strong>Em 30 segundos.*?)</blockquote>', corpo, re.S)
    extras.append({'id': eid, 'title': EXTRAS_TITULOS.get(eid, eid.capitalize()), 'html': corpo, 'sum': achou.group(1).strip() if achou else '', 'text': plain(corpo)})

page = open(TEMPLATE, encoding='utf-8').read()
payload = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
page = page.replace('/*__DATA__*/null', payload)
page = page.replace('/*__EXTRAS__*/[]', json.dumps(extras, ensure_ascii=False).replace('</', '<\\/'))
cabeca, corpo = page.split('<div class="app">', 1)
page = ('<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        '<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
        'body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n'
        '<script src="config.js"></script>\n<script src="version.js"></script>\n'
        + cabeca + '</head>\n<body>\n<div class="app">' + corpo + '\n</body>\n</html>\n')
open(OUT, 'w', encoding='utf-8').write(page)
print('ok', len(page))
