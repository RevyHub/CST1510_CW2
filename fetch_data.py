from pathlib import Path
import json
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import urlopen
import pandas as pd
import requests

URL = "https://disease.sh/v3/covid-19/countries"
PARAMS = {}
RECORDS_KEY = None
RENAME = {}
KEEP = [
    "country",
    "continent",
    "cases",
    "deaths",
    "recovered",
    "tests",
    "population",
    "active"
]

MUST_HAVE = [
    "cases",
    "continent"
]

RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"

def get_data(url, params):
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        return response.json()
    except (requests.RequestException, json.JSONDecodeError) as error:
        print("Could not get the data:", error)
        return None

def make_table(data, records_key):
    records = data[records_key] if records_key else data
    return pd.json_normalize(records, sep="_")

def tidy_data(df):
    df = df.rename(columns=RENAME)
    missing = [col for col in MUST_HAVE if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    df = df.reindex(columns=KEEP)
    df = df.dropna(subset=MUST_HAVE)
    numeric_columns = [
        "cases",
        "deaths",
        "recovered",
        "tests",
        "population",
        "active"
    ]
    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["cases"])
    return df

def save_data(df, path):
    path.parent.mkdir(exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")

if __name__ == "__main__":
    data = get_data(URL, PARAMS)
    if data is not None:
        try:
            table = make_table(data, RECORDS_KEY)
            table = tidy_data(table)
            if table.empty:
                print("No valid COVID data was found.")
            else:
                print(table.head())
                save_data(table, RAW_FILE)
        except (ValueError, KeyError, TypeError) as error:
            print("Could not process the data:", error)
