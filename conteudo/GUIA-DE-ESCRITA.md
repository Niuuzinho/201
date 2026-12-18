# Guia de escrita do Caderno 201

Leia este guia inteiro antes de editar qualquer arquivo de `conteudo/`.

## Para quem escrevemos

Uma pessoa estudando sozinha, no celular, para o concurso da UFBA 2026, cargo **Assistente em Administração (Cargo 201, nível médio)**. **A prova é no domingo, 20/12/2026.** Ela tem pouco tempo e precisa **entender e lembrar**, não só ler. O texto precisa ser claro, correto e pensado para cair em prova.

Fatos da prova (Tabela 10.1 do edital, confirmada): 1ª fase objetiva de 60 questões (12 Língua Portuguesa, 12 Administração Pública, 6 Informática, 30 Conhecimentos Específicos valendo 2 pontos cada = 90 pontos) e 2ª fase de redação (60 pontos), ambas eliminatórias e classificatórias; total 150. A banca provável é o Instituto Avalia (não confirmado). **Os Conhecimentos Específicos valem 2/3 da nota.** Estilo provável: enunciados diretos de nível médio, cobrando o conceito, a regra e a "pegadinha" (troca de prazo, de órgão, de nome de teoria, exceção à regra).

## Regras do formato (o gerador quebra se isto for desrespeitado)

- O conteúdo mora em `conteudo/partes/*.md`. **Edite só o(s) arquivo(s) que a sua tarefa indicar.** Não renomeie arquivos e não mexa nos outros.
- **Numeração e títulos dos tópicos:** matérias que usam `### 1. Título` (Português, Informática, Administração Pública, Direito Administrativo) e matérias que usam linhas `**1. Título.**` (Administração, Gestão de Pessoas, Recursos Materiais, Arquivologia, Atendimento) mantêm **exatamente os mesmos números** (eles espelham o edital). Pode melhorar o texto do título, nunca o número nem a ordem. Não crie nem apague tópicos.
- Dentro de um tópico, **não use** linhas começando com `## ` ou `### `. Para subtítulos use `#### Subtítulo`.
- **Listas:** sempre uma linha em branco antes da lista. Sublistas com **4 espaços** de recuo. Tabelas em Markdown com linha de cabeçalho; também com linha em branco antes.
- Negrito (`**termo**`) é grifado em amarelo na tela: use só para o que **realmente** cai em prova (termo-chave, número, prazo, nome), no máximo uns 8 a 12 por tópico. Rótulos de lista como `- **Prazo:** 30 dias` contam.
- **Caixas de destaque** (citação com `>`; o rótulo em negrito tem que ser a primeira coisa):
  - `> **Em 30 segundos:** …` — resumo de 2 a 4 linhas. **Todo tópico começa com uma.**
  - `> **Cai em prova:** …` — o que a banca costuma perguntar.
  - `> **Pegadinha:** …` — a troca típica que derruba o candidato (prazo trocado, exceção, nome parecido).
  - `> **Macete:** …` — regra mnemônica curta e honesta.
  - `> **Atenção:** …` — aviso de erro comum ou de ponto que mudou por reforma.
  - `> **Exemplo:** …` — caso concreto.
  - `> **Revisão rápida:** …` — lista de 3 a 6 itens para fixar, no fim do tópico (opcional).
- Caracteres especiais: nada de HTML. Barras invertidas de caminhos do Windows já aparecem escapadas no arquivo (`C:\\`), mantenha o padrão.

## Qualidade do texto

- **Português do Brasil, simples e direto.** Frases curtas. Explique o termo difícil na primeira vez. Prefira exemplo concreto a definição abstrata. Sem enrolação e sem tom professoral.
- Estrutura boa de um tópico: (1) *Em 30 segundos*; (2) conceito e o "porquê"; (3) regras, prazos, classificações (em listas e tabelas, comparando o que se confunde); (4) exemplo; (5) pegadinhas e "cai em prova".
- **Tabelas comparativas** são ótimas (ex.: A × B, prazos lado a lado). Mnemônicos só se forem corretos e úteis.
- **Profundidade proporcional ao peso na prova.** Conhecimentos Específicos (Direito Administrativo, Administração, Gestão de Pessoas, Recursos Materiais, Arquivologia, Atendimento) valem 2/3 da nota e devem ser **muito bem cobertos**. Alvo: de 350 a 900 palavras por tópico (tópicos curtos do edital podem ter menos; os centrais, como Lei 14.133, Lei 8.112, três idades, podem passar).
- Não repita o mesmo parágrafo em dois tópicos: remeta (“veja o item X”) e dê só o essencial.

## Precisão (o mais importante)

- **Nunca invente** número de lei, artigo, prazo, valor ou nome de autor. Se não tiver certeza **absoluta**, **não afirme**: escreva a regra geral sem o detalhe, ou marque “(confira no texto da lei)”.
- Cite lei e artigo quando souber com certeza (“Lei 8.112/1990, art. 116”). Considere sempre a **redação atual** e as reformas relevantes (EC 103/2019; Lei 14.230/2021 na improbidade; Lei 14.133/2021, que revogou a 8.666/1993; LGPD; Lei 13.460/2017; Manual de Redação da Presidência, 3ª edição, etc.).
- Valores em reais que mudam por decreto (limites de dispensa, por exemplo): diga que são atualizados e dê o critério, não crave um valor atual a menos que tenha certeza.
- Se uma regra tem exceção, **escreva a exceção**.
- Tenha rede limitada: a pesquisa na web tem alcance restrito. Não dependa dela; use o seu conhecimento com cautela e **registre as dúvidas** (ver abaixo).

## Registro de trabalho (obrigatório)

Ao terminar, grave um arquivo `/tmp/claude-0/s/212772563601/scratchpad/log/NOME-DO-ARQUIVO.md` (mesmo nome do arquivo de conteúdo) com: (a) o que você mudou, em tópicos; (b) **todas as afirmações sobre as quais você ficou em dúvida** (lei/artigo/prazo/valor), cada uma com a sua melhor estimativa e o grau de certeza. Isso alimenta a revisão independente.

## Como conferir o seu trabalho

- `python3 ferramentas/build.py --check` confere se o conteúdo está bem formado (não grava nada). Rode antes de terminar; precisa passar.
- `python3 ferramentas/build.py --out /tmp/claude-0/s/212772563601/scratchpad/prev-SEU-NOME.html` gera uma página de teste fora do projeto. **Nunca** gere em `www/` e **nunca** use `git` (o orquestrador faz isso).
