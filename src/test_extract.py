from extract import extract_all

df = extract_all(
    start_date="01/01/2024",
    end_date="31/12/2024"
)

print(df.head())
print(df["serie"].value_counts())
print(df.shape)
