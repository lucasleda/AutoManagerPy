import pandas as pd

def ler_csv(caminho_csv):
    df = pd.read_csv(caminho_csv)
    return df

def gerar_resumo(df):
    total_vendas = df["Valor"].sum()
    media_vendas = df["Valor"].mean()
    resumo = {
        "Total de Vendas": total_vendas,
        "Média de Vendas": media_vendas,
        "Número de Registros": len(df)
    }
    return resumo
