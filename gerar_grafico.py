"""
Lê os indicadores salvos em data/indicadores.db e gera gráficos
de evolução para cada um, salvando em charts.
"""

import sqlite3
import matplotlib.pyplot as plt
from datetime import datetime

DB_PATH = "data/indicadores.db"

TITULOS = {
    "selic": "Taxa Selic (% a.a.)",
    "ipca": "IPCA - variação mensal (%)",
    "dolar": "Dólar comercial - venda (R$)",
}

def carregar_indicador(conexao, nome):
    cursor = conexao.execute(
        "SELECT data, valor FROM indicadores WHERE indicador = ? ORDER BY data",
        (nome,),
    )
    linhas = cursor.fetchall()
    datas = [datetime.strptime(d, "%Y-%m-%d") for d, v in linhas]
    valores = [v for d, v in linhas]
    return datas, valores

def plotar(nome, datas, valores):
    if not datas:
        print(f"Sem dados para {nome}, pulando.")
        return

    plt.figure(figsize=(9, 4))
    plt.plot(datas, valores, linewidth=1.8)
    plt.title(TITULOS.get(nome, nome))
    plt.xlabel("Data")
    plt.ylabel("Valor")
    plt.grid(alpha=0.3)
    plt.tight_layout()

    caminho = f"charts/{nome}.png"
    plt.savefig(caminho, dpi=120)
    plt.close()
    print(f"Gráfico salvo em {caminho}")

def main():
    conexao = sqlite3.connect(DB_PATH)
    for nome in TITULOS:
        datas, valores = carregar_indicador(conexao, nome)
        plotar(nome, datas, valores)
    conexao.close()

if __name__ == "__main__":
    main()