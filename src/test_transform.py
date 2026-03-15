from extract import extract_all
from transform import transform

df_raw = extract_all("01/01/2024", "31/12/2024")
df_clean = transform(df_raw)

print("\n=== Dados transformados ===")
print(df_clean.head())

print("\n=== Tipos das colunas ===")
print(df_clean.dtypes)

print("\n=== Quantidade de linhas ===")
print(df_clean.shape)

print("\n=== Valores nulos ===")
print(df_clean.isnull().sum())