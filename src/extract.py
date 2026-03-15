import requests
import pandas as pd

SERIES = {
    "selic": 11,
    "ipca": 433,
}


def extract_series(series_name: str, code: int, start_date: str, end_date: str) -> pd.DataFrame:
    url = (
        f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{code}"
        f"/dados?formato=json&dataInicial={start_date}&dataFinal={end_date}"
    )
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
    
        data = response.json()
        df = pd.DataFrame(data)
    
        if df.empty:
            print(f"Nenhum dado encontrado para a série {series_name}.")
            return df
    
        df["data"] = pd.to_datetime(df["data"], format = "%d/%m/%Y")
        df["valor"] = df["valor"].astype(float)
        df["series"] = series_name
        df["data_extracao"] = pd.Timestamp.now()

        return df
        
    except requests.RequestException as e:
        print(f"Erro ao extrair a série {series_name}: {e}")
        return pd.DataFrame()
        

def extract_all(start_date: str, end_date: str) -> pd.DataFrame:
    frames = []

    for series_name, code in SERIES.items():
        df = extract_series(series_name, code, start_date, end_date)

        if not df.empty:
            frames.append(df)

    if not frames:
        return pd.DataFrame()

    return pd.concat(frames, ignore_index=True)