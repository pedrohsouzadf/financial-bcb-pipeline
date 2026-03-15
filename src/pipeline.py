from extract import extract_all
from transform import transform
from load_sql import load_to_postgres
from load_mongo import load_to_mongo

def run_pipeline():
    raw_df = extract_all(start_date="01/01/2023", end_date="31/12/2024")
    clean_df = transform(raw_df)

    load_to_postgres(clean_df)
    load_to_mongo(clean_df)

    print("Pipeline executado com sucesso.")
    print(clean_df.head())

if __name__ == "__main__":
    run_pipeline()