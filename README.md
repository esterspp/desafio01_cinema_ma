# Desafio 02 — Cinema no Maranhão: o que move o público nas salas ?

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/USUARIO/REPOSITORIO/blob/main/desafio02_cinema_maranhao.ipynb)

> Análise exploratória com dados **fictícios**, criados para este desafio.

**Equipe Pingu:** Ediney dos Passos Tavares e Ester Santos Pereira

## Perguntas

1. Em quais dias da semana e horários as sessões têm mais público?
2. Quais gêneros e cidades têm maior ocupação das salas?
3. Sessões dubladas têm ocupação maior que as legendadas? (teste de hipótese)

## Principais conclusões

- Sexta, sábado e domingo concentram 60% das sessões e têm ocupação média de ~62%, contra 46–48% de segunda a quinta. O horário das 20h é o mais cheio (63%).
- Animação é o gênero com maior ocupação (65%); São Luís e Imperatriz têm as salas mais cheias.
- Sessões dubladas têm ocupação média 9,4 pontos percentuais maior que as legendadas (teste t de Welch, valor-p < 0,05): rejeitamos a hipótese nula. A diferença se mantém (6,9 p.p.) sem os filmes de animação.
- Limitações: dados fictícios e análise de associação, não de causa.

## Arquivos

- `desafio02_cinema_maranhao.ipynb`: notebook com a análise completa
- `dados/sessoes_cinema_ma_original.csv`: base original, sem alterações
- `dados/sessoes_cinema_ma_tratado.csv`: base depois da limpeza (gerada pelo notebook)
- `gerar_base.py`: script que cria a base fictícia (seed fixa)
- `requirements.txt`: bibliotecas necessárias

## Como rodar

**Só para ver:** clique em `desafio02_cinema_maranhao.ipynb` aqui no GitHub.

**No Google Colab:** clique no botão "Open in Colab" no topo e use *Ambiente de execução → Executar tudo*. O notebook baixa os dados sozinho do repositório.

**No seu computador:** Python 3.10+, depois
```
pip install -r requirements.txt
python -m jupyter lab
```
e abra o notebook (ele precisa estar na mesma pasta que `dados/`).
