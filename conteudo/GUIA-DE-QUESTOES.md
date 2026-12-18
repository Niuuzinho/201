# Guia de questões e cartões do Caderno 201

Leia também `conteudo/GUIA-DE-ESCRITA.md` (público, precisão e registro de dúvidas valem aqui também).

## Contexto

Prova do concurso UFBA 2026, cargo Assistente em Administração (Cargo 201, nível médio), **domingo 20/12/2026**. Banca provável: Instituto Avalia (não confirmado). 60 questões objetivas; Conhecimentos Específicos valem 2/3 da nota. As questões do app servem para o aluno **treinar o raciocínio da prova**, descobrir o que não sabe e voltar ao tópico certo.

## Formato dos arquivos

- Questões: `conteudo/questoes/<id-da-matéria>.json` (substitua o arquivo inteiro). Lista de objetos:

```json
{
 "q": "Enunciado completo, claro e autossuficiente.",
 "opts": ["alternativa 1", "alternativa 2", "alternativa 3", "alternativa 4"],
 "a": 2,
 "exp": "Por que a certa está certa e qual a pegadinha da errada mais tentadora.",
 "t": "7",
 "dif": 2
}
```

- `opts`: **exatamente 4 alternativas**, em texto puro. `a`: índice da certa (0 a 3). `t`: número do tópico (texto, exatamente como aparece no arquivo de conteúdo; ex.: `"7"`, `"1-2"`, `"4 e 7"`). `dif`: 1 fácil, 2 média, 3 difícil.
- Cartões: `conteudo/cartoes/<id-da-matéria>.json` (crie). Lista de objetos `{"f": "frente (pergunta curta)", "v": "verso (resposta curta)", "t": "7"}`. Pode usar `**negrito**` e `\n`.
- **O app embaralha as alternativas** a cada abertura. Por isso: **nunca** escreva “alternativa A/B”, “todas as anteriores”, “nenhuma das anteriores”, “as duas primeiras” ou qualquer referência à posição. A explicação também não pode citar letras.

## Regras de qualidade das questões

1. **Uma única resposta certa, indiscutível**, que dependa só de fatos **certos** e que estejam no conteúdo do app (`conteudo/partes/`). Nada de pegadinha por ambiguidade de redação, nada de regra controversa entre autores. Se a regra varia por autor, não pergunte.
2. **Alternativas erradas plausíveis**: erros típicos de candidato (trocar prazo, órgão, autor, exceção, conceito parecido). Mesma extensão e mesma estrutura gramatical entre as alternativas; a certa não pode ser a mais longa por sistema.
3. **Variedade de estilos**, imitando provas de concurso de nível médio: conceito direto; “assinale a alternativa **incorreta**” (no máximo 15%); assertivas numeradas com combinação (“Apenas I e III estão corretas” escrito por extenso nas alternativas; no máximo 15%); situação-problema curta (“Um servidor… Nesse caso…”); cálculo (Recursos Materiais, Excel); reconhecimento de erro em frase (Português: concordância, crase, regência, pontuação); relação termo × definição.
4. **Dificuldade**: cerca de 25% fáceis, 50% médias, 25% difíceis. Todas cobrem o que **cai**, não curiosidades.
5. **Cobertura**: distribua as questões por **todos** os tópicos da matéria, mais nos tópicos de maior peso (descritos no seu pedido). Cada tópico com pelo menos 2 questões (3 ou mais nos centrais).
6. **Explicação (`exp`)**: 1 a 3 frases. Diga a regra, por que a certa é a certa e qual armadilha derrubou os candidatos. Sem letras. Cite lei/artigo só se tiver certeza absoluta.
7. **Sem duplicatas** (nem de enunciado, nem de ideia). Não copie questões reais de provas: crie as suas, inspiradas no estilo.
8. **Português correto** nos enunciados e alternativas (revise a gramática do que você escreve).

## Regras dos cartões

Frente: uma pergunta curta e objetiva (ou termo). Verso: resposta curta, o essencial para fixar (até ~3 linhas), com o dado que a banca troca (prazo, nome, exceção). Prefira cartões “regra × exceção”, “termo → definição”, “A × B: diferença”, “prazo/número”, “mnemônico”. Sem repetir a questão.

## Conferência

- `python3 ferramentas/build.py --check` precisa passar (valida formato, índice da resposta, alternativas repetidas, tópicos inexistentes).
- Releia cada questão como se fosse o candidato: a resposta marcada é mesmo a única correta? Alguma errada poderia ser defendida como certa? Corrija.
- Grave o registro em `/tmp/claude-0/s/212772563601/scratchpad/log/Q-<id>.md`: contagem por tópico e dificuldade; questões sobre as quais você tem alguma dúvida (com o motivo); **lacunas do conteúdo**: fatos importantes que as questões exigem e que o texto da matéria NÃO traz (liste tópico, fato e frase sugerida), para que sejam acrescentados ao texto.
