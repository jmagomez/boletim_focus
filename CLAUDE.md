# CLAUDE.md — guia operacional do repositório

**Protótipo aposentado.** Este repositório não roda sozinho: não há
agendamento nem CI, e o único dado em `data/` é o PDF de 19/06/2026. A rotina
do Focus em produção está em
[resumo-focus-public](https://github.com/jmagomez/resumo-focus-public). O
`README.md` explica o que sobreviveu daqui e ainda vale.

Antes de reativar qualquer coisa aqui, decida se o lugar certo não é o
sucessor. Um quarto repositório fazendo Focus é mais caro do que útil.

## O que existe de verdade

```
src/downloader.py   acha e baixa o PDF da semana        (testado)
src/extractor.py    PDF -> .txt com pdfplumber          (testado)
src/parser.py       .txt -> medianas, por posição       (testado)
src/dashboard.py    Streamlit sobre as medianas         (sem teste)
src/baixar_focus.py script de linha de comando
tests/              nenhum toca a rede
```

Não existem, apesar do que a versão anterior deste arquivo afirmava:
`output/focus/`, workflow de agendamento e workflow de CI. O único workflow é
`sincronizar-convencoes.yml`, que apenas traz o arquivo de convenções comuns.

## Regras de domínio (continuam válidas)

1. **O Focus sai na segunda-feira.** Quando a segunda é feriado nacional, o BCB
   publica na terça. `downloader.py` não codifica calendário: tenta a data-alvo
   e retrocede dia a dia, com `MAX_LOOKBACK = 7`.
2. **Padrão da URL:** `https://www.bcb.gov.br/content/focus/focus/R{AAAAMMDD}.pdf`.
   404 é esperado durante a busca e não é falha; falha é esgotar a janela.
3. **Nunca inventar número.** Toda mediana citada em qualquer resumo tem de
   estar literalmente no texto extraído do PDF. Sem inferência e sem projeção.
4. **Nomes carregam a data de publicação:** `data/focus_AAAA-MM-DD.pdf` e o
   `.txt` ao lado.
5. **PDF cujas páginas vieram todas vazias é recusado**, não aceito como texto
   em branco. Extração silenciosa e vazia viraria resumo sem números.
6. **O `.txt` já existente é reaproveitado**, em vez de reabrir o PDF.

## Comandos

```bash
pip install -r requirements.txt
python -m src.baixar_focus        # baixa o PDF da semana para data/
python -m src.extractor           # gera o .txt ao lado do PDF mais recente
streamlit run src/dashboard.py    # painel das medianas
pytest -q
```

Não há gate automático: `pytest` aqui é manual, e é o único que existe.

## Dívida conhecida

- `src/parser.py` lê a tabela **por posição de coluna** (`_ANN_HOJ`,
  `_MON_SEM` e companhia). Mudança de layout do boletim desloca tudo em
  silêncio. Os anos e os meses saem do cabeçalho do próprio boletim, e
  `tests/test_parser.py` confere o PDF de 19/06/2026 e a virada do ano.
- Os testes estão nomeados em inglês (`test_download_on_first_try`), contra a
  convenção de português do conjunto. Renomear exige só cuidado, não decisão.

## Convenções comuns a todos os pipelines

@CONVENCOES-COMUNS.md

Esse arquivo é uma cópia sincronizada de
https://github.com/jmagomez/convencoes-claude. Não edite a cópia daqui: a
próxima sincronização a sobrescreve sem avisar. Mude a fonte, e o workflow
"Sincronizar convenções" traz a mudança de volta.
