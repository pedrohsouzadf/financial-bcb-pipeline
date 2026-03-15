import pandas as pd

def transform (df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    #Padronizar nomes das colunas
    df.columns = [col.strip().lower() for col in df.columns]

    #Converter tipos
    df["data"] = pd.to_datetime(df["data"], errors="coerce")
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")

    #Remover linhas com valores nulos
    df = df.dropna(subset=["data", "valor", "series"])

    #Remover duplicados
    df = df.drop_duplicates()

    #Criar colunas derivadas
    df["ano"] = df["data"].dt.year
    df["mes"] = df["data"].dt.month
    df["dia"] = df["data"].dt.day

    # Data/hora da carga
    df["data_extracao"] = pd.Timestamp.now()

    #Ordenar
    df = df.sort_values(["series", "data"]).reset_index(drop=True)

    print(f"Quantidade final de linhas: {len(df)}")

    return df