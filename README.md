# Painel de Indicadores Econômicos do Brasil

Projeto simples que coleta indicadores econômicos brasileiros direto da API
pública do Banco Central (SGS), salva em um banco SQLite local e gera
gráficos de evolução.

## Indicadores coletados

- **Selic** — taxa básica de juros (% a.a.)
- **IPCA** — inflação oficial, variação mensal (%)
- **Dólar comercial** — cotação de venda (R$)

## Como funciona

1. `coletar_dados.py` busca os dados históricos na API do Banco Central
   ([documentação aqui](https://dadosabertos.bcb.gov.br/)) e salva em
   `data/indicadores.db` (SQLite).
2. `gerar_grafico.py` lê o banco e gera um gráfico `.png` por indicador
   na pasta `charts/`.

## Como rodar

```bash
pip install -r requirements.txt
python coletar_dados.py
python gerar_grafico.py
```

## Estrutura

```
painel-economico/
├── coletar_dados.py     # busca os dados na API do BC e salva no SQLite
├── gerar_grafico.py      # lê o SQLite e gera os gráficos
├── data/
│   └── indicadores.db    # banco gerado após rodar coletar_dados.py
├── charts/
│   ├── selic.png
│   ├── ipca.png
│   └── dolar.png
├── requirements.txt
└── README.md
```

## Possíveis melhorias futuras

- Adicionar mais indicadores (desemprego, PIB trimestral)
- Comparar indicadores no mesmo gráfico (ex: Selic x IPCA)
- Automatizar a atualização diária dos dados
- Criar um dashboard interativo em vez de imagens estáticas

## Tecnologias

Python · SQLite · requests · matplotlib
