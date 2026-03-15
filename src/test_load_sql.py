from extract import extract_all
from transform import transform
from load_sql import load_to_postgres

df_raw = extract_all("01/01/2024", "31/12/2024")
df_clean = transform(df_raw)

load_to_postgres(df_clean)