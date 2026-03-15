from extract import extract_all
from transform import transform
from load_mongo import load_to_mongo

df_raw = extract_all("01/01/2024", "31/12/2024")
df_clean = transform(df_raw)

load_to_mongo(df_clean)