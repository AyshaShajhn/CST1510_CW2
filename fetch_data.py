"""
fetch_data.py - Week 8: get data from an API and save it as DATA/raw.csv.

Run it:  python fetch_data.py
"""

from pathlib import Path
from html import unescape

import pandas as pd
import requests
import time

# ---- Settings: the only part you change for your own data ----------------

URL = "https://api.tvmaze.com/shows"
PARAMS = {}
RECORDS_KEY = None                # the key that holds the list of records (None if the reply is already a list)

RENAME = {"rating_average": "rating"}                       # ugly column name -> short column name
KEEP = ["id","name","type","language","runtime","premiered", "rating","genres", "summary"]
MUST_HAVE = ["name", "type", "rating"]                    # drop any row that is empty in these columnsRAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"

RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"
# ---- The functions ----------------------------------------------------------


def get_data(url, params):
    """Ask the API for data. Returns the JSON reply, or None if something went wrong."""
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()          # turns 404, 500 ... into an error
        return response.json()
    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None


def make_table(data, records_key):
    """Turn the JSON reply into a pandas table."""
    records = data[records_key] if records_key else data
    return pd.json_normalize(records, sep="_")      # nested {"a": {"b": 1}} becomes column a_b


def clean_summary(summary):
    if not isinstance(summary, str):
        return ""
    summary = summary.replace("<p>", "")
    summary = summary.replace("</p>", "")
    summary = summary.replace("<br>", " ")
    summary = summary.replace("<b>", "")
    summary = summary.replace("</b>", "")
    summary = summary.replace("<i>", "")
    summary = summary.replace("</i>", "")
    return summary


def tidy_data(df):
    """Rename, keep and clean the columns."""
    df = df.rename(columns=RENAME)
    # Extra cleaning for your own data can go here (the earthquake example in Step 5 shows two lines).
    df["genres"] = df["genres"].str.join(", ").fillna("")
    if "summary" not in df.columns:
        df["summary"] = ""
    df["summary"] = df["summary"].apply(clean_summary)
    df = df[KEEP]
    df = df.dropna(subset=MUST_HAVE)
    return df


def save_data(df, path): 
    """Save the table as a CSV file."""
    path.parent.mkdir(exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")


if __name__ == "__main__":
    shows = []
    page = 0
    while True:
        r = requests.get(URL, params={"page": page}, timeout=30)
        if r.status_code == 404:
            break

        r.raise_for_status()
        shows.extend(r.json())
        print(f"Downloaded page {page}")
        page += 1
        time.sleep(1)

    df = tidy_data(make_table(shows, RECORDS_KEY))
    save_data(df, RAW_FILE)
