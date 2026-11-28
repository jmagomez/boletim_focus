# boletim_focus — protótipo aposentado

Primeira tentativa de automatizar o resumo do Boletim Focus do Banco Central:
baixar o PDF semanal, extrair o texto e ler as medianas das projeções. Chegou
a funcionar ponta a ponta de forma manual e **parou em junho de 2026**.

> **Este repositório não roda sozinho.** Não há agendamento nem CI. O único
> arquivo em `data/` é o PDF de 19/06/2026. O que ele faz, hoje, só acontece
> quando alguém executa um script à mão.

## O que usar no lugar

| repositório | o que faz |
|---|---|
| [resumo-focus-public](https://github.com/jmagomez/resumo-focus-public) | a rotina em produção: baixa, resume, publica e envia, com seis workflows |
| [resumo-focus](https://github.com/jmagomez/resumo-focus) | a versão em Routine do Claude Code, com CI e workflow de download |

Se você chegou aqui procurando o resumo semanal do Focus, é um dos dois acima.

## O que sobreviveu, e ainda vale

Três peças deste repositório são independentes do que veio depois e continuam
corretas, com teste:

| módulo | o que resolve |
|---|---|
| `src/downloader.py` | acha o PDF da semana mesmo quando a publicação atrasa: tenta a data-alvo e retrocede dia a dia, até `MAX_LOOKBACK = 7`. O BCB publica na segunda, e na terça quando a segunda é feriado |
| `src/extractor.py` | extrai o texto com `pdfplumber`, junta as páginas, reaproveita o `.txt` se ele já existe e recusa PDF cujas páginas vieram todas vazias |
| `src/parser.py` | lê as medianas da tabela do boletim por posição de coluna, e calcula a tendência contra a leitura de uma semana antes |

`src/dashboard.py` é um Streamlit que exibe essas medianas. Ele lê o `.txt` já
extraído; não baixa nada.

Os testes de `downloader` e `extractor` não tocam a rede. São 11, e cobrem os
casos que importam: 404 em cadeia, erro de rede no meio da busca, arquivo que
já existe, página vazia, codificação do `.txt`.

## Rodar à mão

```bash
pip install -r requirements.txt
python -m src.baixar_focus        # baixa o PDF da semana para data/
python -m src.extractor           # gera o .txt ao lado do PDF mais recente
streamlit run src/dashboard.py    # painel das medianas
pytest -q
```

## O que este repositório não tem

Agendamento, CI, envio de e-mail e publicação. O `CLAUDE.md` descrevia uma
pasta `output/focus/` e workflows de agenda que nunca existiram aqui — foi
corrigido junto com este README, porque documentação que promete o que não
existe custa mais caro do que documentação ausente.
