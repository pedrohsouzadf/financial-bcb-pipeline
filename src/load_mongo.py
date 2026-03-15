import os 
import pandas as pd
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

def load_to_mongo(df: pd.DataFrame):
    uri = os.getenv("MONGO_URI")
    db_name = os.getenv("MONGO_DB")
    collection_name = os.getenv("MONGO_COLLECTION")

    try:

        client = MongoClient(uri)
        db = client[db_name]
        collection = db[collection_name]

        collection.delete_many({})
    
        records = df.to_dict(orient="records")
        collection.insert_many(records)

        print(f"{len(records)} registros carregados no MongoDB.")

    except Exception as e:
        
        print("DataFrame vazio. Nenhum dado foi carregado.")