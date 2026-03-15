import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

def get_engine():
    user = os.getenv("POSTGRES_USER")
    password = os.getenv("POSTGRES_PASSWORD")
    host = os.getenv("POSTGRES_HOST")
    port = os.getenv("POSTGRES_PORT")
    db = os.getenv("POSTGRES_DB")

    return create_engine(
        f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}"
    )
    

def load_to_postgres(df: pd.DataFrame, table_name: str = "bcb_series"):
    if df.empty:
        print("DataFrame vazio. Nenhum dado foi carregado.")
        return
        
    engine = get_engine()

    try:
        df.to_sql(table_name, engine, if_exists="replace", index=False)
        print(f"Dados carregados com sucesso na tabela {table_name}.")
    except Exception as e:
        print(f"Erro ao carregar dados no PostgreSQL: {e}")