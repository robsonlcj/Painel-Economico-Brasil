"""
Coleta indicadores econômicos do Brasil via API do Banco Central (SGS)
e os salva em um banco SQLite local.
"""

import sqlite3
import time
import requests
from datetime import datetime, date, timedelta

# Códigos das séries no SGS (Sistema Gerenciador de Séries Temporais do BC)
SERIES = {
    "selic": 432,       # Taxa Selic (% a.a.)
    "ipca": 433,        # IPCA - variação mensal (%)
    "dolar": 1,         # Dólar comercial - venda (R$)
}

DB_PATH = "data/indicadores.db"

def buscar_serie(codigo, nome, dias=365):
    """
    Busca os dados de uma série do SGS num intervalo de datas.

    Endpoint por intervalo (dataInicial/dataFinal) em vez de
    'ultimos/N', porque o BCB passou a limitar/rejeitar (erro 400) esse
    segundo endpoint para valores grandes de N.
    """
    data_final = date.today()
    data_inicial = data_final - timedelta(days=dias)

    url = (
        f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"
        f"?formato=json"
        f"&dataInicial={data_inicial.strftime('%d/%m/%Y')}"
        f"&dataFinal={data_final.strftime('%d/%m/%Y')}"
    )

    ultima_excecao = None
    for tentativa in range(1, 4):
        try:
            resposta = requests.get(url, timeout=30)
            resposta.raise_for_status()
            dados = resposta.json()
            break
        except Exception as erro:
            ultima_excecao = erro
            print(f"  tentativa {tentativa}/3 falhou ({erro}), tentando de novo...")
            time.sleep(2)
    else:
        raise ultima_excecao

    registros = []
    for item in dados:
        data = datetime.strptime(item["data"], "%d/%m/%Y").date()
        valor = float(item["valor"].replace(",", "."))
        registros.append((nome, data.isoformat(), valor))

    return registros

def criar_tabela(conexao):
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS indicadores (
            indicador TEXT NOT NULL,
            data TEXT NOT NULL,
            valor REAL NOT NULL,
            PRIMARY KEY (indicador, data)
        )
    """)

def salvar_registros(conexao, registros):
    conexao.executemany(
        "INSERT OR REPLACE INTO indicadores (indicador, data, valor) VALUES (?, ?, ?)",
        registros,
    )

def main():
    conexao = sqlite3.connect(DB_PATH)
    criar_tabela(conexao)

    for nome, codigo in SERIES.items():
        print(f"Buscando {nome} (código {codigo})...")
        try:
            registros = buscar_serie(codigo, nome)
            salvar_registros(conexao, registros)
            conexao.commit()
            print(f"  -> {len(registros)} registros salvos.")
        except Exception as erro:
            print(f"  -> Falhou ao buscar {nome}: {erro}")

    conexao.close()
    print(f"\nDados salvos em {DB_PATH}")

if __name__ == "__main__":
    main()