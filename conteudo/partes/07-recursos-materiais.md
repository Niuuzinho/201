### Noções de Recursos Materiais

**1-2. Classificação de materiais.**

> **Em 30 segundos:** classificar é agrupar os materiais por características parecidas, para controlar melhor. Cada item entra em **um só grupo** e recebe **um só código**. Os critérios mais cobrados são **valor (curva ABC)**, **criticidade (XYZ)**, **demanda**, **perecibilidade** e **periculosidade**. Depois de classificar, vêm a **catalogação**, a **padronização**, a **especificação** e a **codificação**.

#### Por que classificar

Sem classificação, o mesmo item aparece com três nomes e três códigos, e o estoque vira bagunça. Uma boa classificação é **abrangente** (cobre todos os materiais), **flexível** (aceita itens novos) e **prática**. Principalmente, **evita duplicidade**: um item não pode estar em dois grupos.

#### Critérios de classificação

| Critério | Grupos | Exemplo |
|---|---|---|
| Aplicação/uso | consumo, permanente, matéria-prima, produto em processo, produto acabado, reposição | papel (consumo); mesa (permanente) |
| Demanda | de estoque (uso regular), de não estoque (compra sob demanda, uso eventual) | caneta (estoque); peça rara de um equipamento (sob demanda) |
| Perecibilidade | perecíveis × não perecíveis | alimentos, reagentes, medicamentos |
| Periculosidade | perigosos (inflamáveis, tóxicos, corrosivos, explosivos) × comuns | álcool, ácidos, solventes |
| Valor | curva ABC | veja abaixo |
| Criticidade | XYZ | veja abaixo |
| Dificuldade de aquisição | fácil, difícil, importado | peça de fornecedor único |

Material de **consumo** perde a identidade física ou se esgota em pouco tempo (papel, toner). Material **permanente** dura mais (critério usual: **mais de 2 anos**) e mantém a identidade (computador, mesa); em regra é incorporado ao patrimônio e controlado por **tombamento** (número de patrimônio). Os critérios usuais de distinção são durabilidade, fragilidade, perecibilidade, incorporabilidade e transformabilidade.

#### Curva ABC (por valor de consumo)

Ordena os itens do **maior para o menor** valor de consumo (consumo × preço unitário) e acumula percentuais. Faixas típicas (variam um pouco conforme o autor):

| Classe | % dos itens | % do valor | Controle |
|---|---|---|---|
| **A** | cerca de 20% | cerca de 80% (até ~80% do acumulado) | rigoroso: inventário frequente, estoque enxuto |
| **B** | cerca de 30% | cerca de 15% (de ~80% a ~95%) | intermediário |
| **C** | cerca de 50% | cerca de 5% (os últimos ~5%) | simples; pode ter estoque maior |

> **Exemplo (passo a passo):** cinco itens com valor anual de consumo: R$ 50.000, R$ 25.000, R$ 12.000, R$ 8.000 e R$ 5.000. O total é R$ 100.000.
>
> 1) Ordene do maior para o menor. 2) Divida cada valor pelo total: 50%, 25%, 12%, 8%, 5%. 3) Acumule: 50%, 75%, 87%, 95%, 100%. 4) Corte pelo acumulado (A até ~80%, B até ~95%, C o resto): os dois primeiros (75%) ficam em **A**; o terceiro e o quarto (chegam a 95%) em **B**; o último em **C**. Com poucos itens, os percentuais de itens não batem com 20/30/50; o que vale é o corte pelo valor acumulado.

A curva ABC mede **valor**, não importância operacional. Um item barato pode parar a produção: isso é **criticidade**.

#### Classificação XYZ (por criticidade)

- **Z:** criticidade **alta**; sem ele a operação para e não há substituto.
- **Y:** criticidade **média**; importante, mas substituível.
- **X:** criticidade **baixa**; falta sem grande prejuízo.

Atenção: alguns autores usam XYZ com outro critério (valor do estoque). Em prova, a leitura mais comum é **criticidade**; se o enunciado definir de outro modo, siga o enunciado.

> **Macete:** "A de Alto valor", "C de Comum e barato". Em XYZ, a letra mais **distante** do alfabeto (**Z**) é a **mais crítica**.

#### Catalogação, padronização, especificação e codificação

- **Padronização:** reduz a variedade, escolhendo modelos e marcas-padrão. Gera economia de escala e menos itens para controlar.
- **Especificação:** descreve o material com precisão (medidas, composição, normas técnicas, desempenho), sem ambiguidade. Na compra pública, a descrição **não deve direcionar** para uma marca, salvo exceções justificadas.
- **Catalogação:** reúne descrição padronizada e código de cada item em um catálogo. No governo federal, o **CATMAT** (materiais) e o **CATSER** (serviços).
- **Codificação:** atribui um **código único** ao item (numérico, alfabético ou alfanumérico; pode vir em **código de barras**). Identificar pelo código, e não pelo nome, evita erros.

> **Cai em prova:** "A classificação deve evitar a duplicidade de itens" (correto). Também cai: "a curva ABC classifica por criticidade" (errado; é por **valor**) e "XYZ é por valor" (errado; é por **criticidade**).

> **Pegadinha:** inverter A/C (dizer que C concentra o maior valor) ou Z/X (dizer que Z é o menos crítico).

> **Revisão rápida:**
>
> - Classificar evita duplicidade e facilita o controle.
> - ABC = valor; XYZ = criticidade.
> - A: ~20% dos itens, ~80% do valor.
> - Catalogar = descrever e codificar de forma padronizada.
> - Consumo × permanente: durabilidade e identidade física.

**3. Gestão de estoques.**

> **Em 30 segundos:** o objetivo é **ter o material certo na hora certa, com o menor custo**. Estoque demais imobiliza dinheiro; de menos, causa falta. As ferramentas cobradas são **estoque mínimo**, **ponto de pedido**, **estoque máximo**, **lote econômico**, **giro**, **cobertura**, **curva ABC**, **inventário** e os métodos **PEPS**, **UEPS** e **custo médio**.

#### Níveis de estoque e fórmulas

| Conceito | O que é | Fórmula usual |
|---|---|---|
| Consumo médio (C) | quanto sai por período | histórico ÷ nº de períodos |
| Tempo de reposição (TR) | do pedido à chegada | em dias, mesma unidade de C |
| Estoque mínimo / de segurança (Es) | reserva contra atraso e pico de consumo | C × tempo de atraso tolerado |
| **Ponto de pedido** (ressuprimento) | nível que dispara a compra | **PP = C × TR + Es** |
| Lote de compra (LC) | quantidade pedida | definido pela política ou pelo LEC |
| **Estoque máximo** | teto do estoque | **Emáx = Es + LC** |
| Estoque médio | nível médio ao longo do tempo | (Emín + Emáx) ÷ 2, ou Es + LC ÷ 2 |

> **Exemplo (ponto de pedido e máximo):** consumo de **20 unidades/dia**, reposição em **15 dias**, estoque de segurança de **100** e lote de **600**.
>
> PP = 20 × 15 + 100 = 300 + 100 = **400**. Quando o saldo chegar a 400, faz-se o pedido.
> Emáx = 100 + 600 = **700**.
> Estoque médio = 100 + (600 ÷ 2) = **400**; confere com (100 + 700) ÷ 2 = 400.

#### Lote econômico de compra (LEC)

É a quantidade por pedido que **minimiza o custo total** (custo de pedir + custo de manter). Fórmula clássica: **LEC = raiz de (2 × D × S ÷ H)**, em que D é a demanda do período, S o custo de cada pedido e H o custo de manter uma unidade no período.

> **Exemplo:** D = 1.200 un/ano; S = R$ 50 por pedido; H = R$ 3 por unidade/ano. LEC = raiz de (2 × 1.200 × 50 ÷ 3) = raiz de 40.000 = **200 unidades**. Número de pedidos no ano: 1.200 ÷ 200 = **6**.

Lotes pequenos (muitos pedidos): custo de pedir alto. Lotes grandes (pouca compra): custo de manter alto. O LEC equilibra os dois.

#### Giro e cobertura

- **Giro** = consumo do período ÷ estoque médio. Mostra quantas vezes o estoque "renovou". **Maior giro** costuma ser melhor (menos dinheiro parado).
- **Cobertura** = tempo que o estoque dura = período ÷ giro (ou estoque ÷ consumo médio).

> **Exemplo:** consumo anual de 1.200 un e estoque médio de 300 un. Giro = 1.200 ÷ 300 = **4 vezes ao ano**. Cobertura = 12 meses ÷ 4 = **3 meses** (cerca de 90 dias).

> **Exemplo:** estoque de 600 un e consumo médio de 20 un por dia. Cobertura = 600 ÷ 20 = **30 dias**.

#### Avaliação (valoração) do estoque

| Método | Regra | Observação |
|---|---|---|
| **PEPS** (FIFO) | sai primeiro o que entrou primeiro; o estoque final fica avaliado pelos **preços mais recentes** | aceito |
| **UEPS** (LIFO) | sai primeiro o que entrou por último | **não aceito** pela legislação fiscal brasileira |
| **Custo médio ponderado** | média do custo de tudo que há em estoque | aceito |

> **Exemplo:** entradas de 100 un a R$ 10 e 100 un a R$ 12 (total R$ 2.200). Saem 150 un.
>
> PEPS: 100 × 10 + 50 × 12 = **R$ 1.600** de custo da saída; sobra 50 × 12 = R$ 600.
> UEPS: 100 × 12 + 50 × 10 = **R$ 1.700**; sobra 50 × 10 = R$ 500.
> Custo médio: 2.200 ÷ 200 = R$ 11; saída = 150 × 11 = **R$ 1.650**; sobra R$ 550.
>
> Com preços **subindo**, o PEPS dá o menor custo de saída e o maior estoque final.

Na Administração Pública, a Lei 4.320/1964 (art. 106) prevê a avaliação de materiais de almoxarifado pelo **preço médio ponderado** das compras (confira no texto da lei).

#### Inventário

- **Geral (periódico):** conta **todos** os itens, em data definida (em geral, anual), muitas vezes com o almoxarifado parado.
- **Rotativo (cíclico):** conta **partes** do estoque ao longo do ano, sem parar a operação; itens **A** são contados com mais frequência.

#### Sistemas de reposição

- **Just in time (JIT):** recebe o material só quando vai usar; estoque próximo de zero; exige fornecedor confiável.
- **Kanban:** cartões sinalizam a reposição; sistema **puxado** (a produção ou o consumo "puxa" o material).
- **MRP:** planejamento das necessidades de materiais a partir da **demanda** e da lista de componentes.
- **Duas gavetas (bin):** a segunda gaveta é a reserva; ao esvaziar a primeira, pede-se reposição.
- **Revisão contínua × periódica:** na contínua, pede-se ao atingir o ponto de pedido; na periódica, em datas fixas.

> **Cai em prova:** "O ponto de pedido é consumo × tempo de reposição **mais** o estoque mínimo". "O UEPS não é aceito pela legislação fiscal brasileira". "Estoque máximo = estoque mínimo + lote".

> **Pegadinha:** esquecer de **somar o estoque mínimo** no ponto de pedido; confundir estoque máximo (teto) com ponto de pedido (gatilho). Também: giro alto é bom, **mas** giro extremo com faltas indica estoque insuficiente.

> **Revisão rápida:**
>
> - PP = C × TR + Es.
> - Emáx = Es + LC.
> - Giro = consumo ÷ estoque médio.
> - PEPS e custo médio são aceitos; UEPS, não.
> - Inventário rotativo não para o almoxarifado.

**4-6. Compras, modalidades de compra e cadastro de fornecedores.**

> **Em 30 segundos:** compra pública segue a **Lei 14.133/2021** (que revogou a Lei 8.666/1993): em regra, **licitação**; a exceção é a **contratação direta** (dispensa e inexigibilidade). Modalidades: **pregão, concorrência, concurso, leilão e diálogo competitivo**. Fornecedores ficam em cadastro (no governo federal, o **SICAF**). A **pesquisa de preços** é etapa obrigatória do planejamento.

#### Ciclo de compras

1. **Requisição:** o setor demonstra a necessidade.
2. **Planejamento:** estudo técnico, pesquisa de preços, especificação.
3. **Seleção do fornecedor:** licitação ou contratação direta.
4. **Pedido/contrato:** nota de empenho e instrumento contratual, quando exigido.
5. **Acompanhamento (follow-up):** cobrança do prazo de entrega.
6. **Recebimento:** conferência e aceite (veja o item 7-10).

#### Tipos de compra

| Tipo | Ideia | Vantagem |
|---|---|---|
| Centralizada | um setor compra para toda a organização | escala, padronização, menor preço |
| Descentralizada | cada unidade compra o que precisa | agilidade, atende necessidade local |
| Compartilhada | órgãos se juntam para comprar o mesmo item | escala entre órgãos |
| Por **registro de preços** | preços ficam registrados em **ata**, e a Administração contrata conforme a necessidade | sem obrigação de comprar tudo; boa para demanda incerta |
| Emergencial | urgência que não permite licitar | rapidez (exige justificativa) |

No **registro de preços**, o fornecedor registrado se compromete a manter o preço durante a vigência da ata, mas a Administração **não é obrigada** a comprar. A Lei 14.133 trata do tema nos arts. 82 a 86.

#### Modalidades de licitação (Lei 14.133/2021, art. 28)

| Modalidade | Para quê |
|---|---|
| **Pregão** | bens e serviços **comuns** (padrão de desempenho definido no edital por especificações usuais de mercado); critério de menor preço ou maior desconto |
| **Concorrência** | bens e serviços **especiais**; **obras** e serviços de engenharia (art. 6º, XXXVIII; os **serviços comuns de engenharia** também podem ir a pregão) |
| **Concurso** | trabalho técnico, científico ou artístico (prêmio ou remuneração ao vencedor) |
| **Leilão** | **venda** (alienação) de bens |
| **Diálogo competitivo** | contratações complexas, com inovação, em que a Administração dialoga com licitantes |

Não existem mais **convite** e **tomada de preços** (eram da Lei 8.666/1993). Detalhes no item 7 de Direito Administrativo.

#### Contratação direta

- **Dispensa** (art. 75): a licitação seria possível, mas a lei a dispensa. Exemplos: valor baixo (os limites são **atualizados por decreto**, confira o vigente) e emergência.
- **Inexigibilidade** (art. 74): a competição é **inviável**, por exemplo fornecedor exclusivo.

#### Pesquisa de preços

Etapa do planejamento (art. 23 da Lei 14.133). Deve usar **várias fontes** (painéis de preços, contratações similares, mídia especializada, fornecedores, entre outras) e não depender de uma só cotação. Serve para estimar o valor da contratação e verificar a compatibilidade dos preços.

#### Cadastro de fornecedores

- Registra empresas e dados de **habilitação** (regularidade fiscal, jurídica, técnica).
- No governo federal: **SICAF** (Sistema de Cadastramento Unificado de Fornecedores). A Lei 14.133 (art. 87) prevê cadastro unificado no **PNCP** (Portal Nacional de Contratações Públicas); em prova, o cadastro federal de fornecedores citado é o SICAF (confira o enunciado).
- Objetivos: agilizar a habilitação, manter histórico e **evitar contratar empresa impedida**.
- **Avaliação do fornecedor:** pontualidade, qualidade, preço, atendimento e cumprimento do contrato.

> **Cai em prova:** pregão é para bens e serviços **comuns**; leilão serve para **vender** bens; registro de preços **não obriga** a comprar; convite e tomada de preços **não existem** na Lei 14.133.

> **Pegadinha:** dizer que "inexigibilidade é quando a lei dispensa a licitação" (isso é dispensa; na inexigibilidade a competição é inviável). Outra: achar que compra centralizada é sempre mais ágil (ela ganha em escala, não em agilidade).

> **Revisão rápida:**
>
> - Regra: licitar; exceção: contratação direta.
> - Modalidades: pregão, concorrência, concurso, leilão, diálogo competitivo.
> - SICAF = cadastro federal de fornecedores.
> - Pesquisa de preços com várias fontes.

**7-10. Recebimento, entrada, conferência e armazenagem.**

> **Em 30 segundos:** receber é **conferir** se o que chegou é o que foi comprado. Há conferência **quantitativa** (quanto) e **qualitativa** (como). Na Lei 14.133, o recebimento é **provisório** (verificação inicial) e **definitivo** (aceite após conferência de qualidade e quantidade). Depois vêm a **entrada** (registro), a **armazenagem** e a **distribuição**.

#### Recebimento

Etapas típicas no almoxarifado:

1. **Chegada:** o transportador apresenta a **nota fiscal**.
2. **Cotejo documental:** nota fiscal × **nota de empenho** (ou pedido): fornecedor, item, quantidade e preço devem bater.
3. **Conferência quantitativa:** contagem, pesagem ou medição.
4. **Conferência qualitativa:** especificação, validade, marca, avarias, laudos.
5. **Aceite ou recusa.**
6. **Entrada** no sistema e no estoque.

| Recebimento (Lei 14.133, art. 140) | Quando e o que faz |
|---|---|
| **Provisório** | logo após a entrega, pelo fiscal; verificação posterior da conformidade com o contrato |
| **Definitivo** | após verificar **qualidade e quantidade** e dar o **aceite**; feito por servidor ou comissão |

Para obras e serviços, a lei fixa prazos máximos para cada recebimento (confira no texto da lei, art. 140). Nas compras, o provisório é sumário, com verificação posterior da conformidade, e o definitivo exige termo detalhado. O recebimento **não elimina** a responsabilidade do contratado por vícios e perdas posteriores.

#### Nota fiscal e nota de empenho

- **Nota fiscal (NF-e):** documento do **fornecedor** que comprova a venda e a entrega; a NF-e tem **chave de acesso de 44 dígitos**.
- **Nota de empenho:** documento da **Administração** que reserva a dotação e cria a obrigação de pagamento (Lei 4.320/1964).
- Estágios da despesa: **empenho**, **liquidação** (verifica se o credor cumpriu: aí entram a nota fiscal e o recebimento) e **pagamento**.

#### Divergências

- Quantidade a **menos**: recebe o que veio e registra a falta (reclamação ao fornecedor).
- Quantidade a **mais**: recusa o excedente ou devolve.
- Qualidade fora da especificação: **recusa** ou devolução, com registro e comunicação por escrito.

#### Armazenagem

É localizar, guardar e proteger o material, mantendo-o acessível e em boas condições.

- **Princípios:** aproveitar bem o espaço; reduzir deslocamentos; garantir acesso fácil; preservar e proteger.
- **Regras práticas:** itens pesados embaixo; **perigosos e inflamáveis separados** e em local adequado; frágeis protegidos; itens de maior saída perto da porta; **corredores livres** e sinalizados.
- **Endereçamento:** cada posição recebe um **endereço** (rua, prateleira, nível, vão). Pode ser **fixo** (item sempre no mesmo lugar) ou **livre/aleatório** (item vai a qualquer vaga livre, com apoio de sistema).
- **Equipamentos:** **paletes** (carga unitária), estantes e porta-paletes, empilhadeiras, paleteiras, carrinhos, esteiras.
- **Segurança e conservação:** controle de umidade e temperatura, pragas e incêndio (extintores, saídas sinalizadas), uso de EPI.

| Regra de saída | Significa | Quando usar |
|---|---|---|
| **PEPS / FIFO** | primeiro que entra, primeiro que sai | a maioria dos itens |
| **FEFO** | primeiro que **vence**, primeiro que sai | perecíveis (alimentos, medicamentos) |

#### Movimentação e distribuição

A saída ocorre por **requisição** do setor, com registro e **baixa** no estoque; o material é separado, conferido e entregue, e o consumo alimenta o cálculo do consumo médio.

> **Cai em prova:** conferência quantitativa × qualitativa; PEPS e FEFO; paletes e empilhadeiras; "perigosos separados"; nota fiscal na entrada.

> **Pegadinha:** confundir **PEPS** (ordem de entrada) com **FEFO** (ordem de validade); e confundir nota fiscal (do fornecedor) com nota de empenho (da Administração).

> **Revisão rápida:**
>
> - Recebimento provisório e definitivo (art. 140).
> - Conferir nota fiscal × nota de empenho × material.
> - Quantidade e qualidade são conferências diferentes.
> - FEFO para perecíveis.
> - Saída por requisição, com baixa no estoque.
