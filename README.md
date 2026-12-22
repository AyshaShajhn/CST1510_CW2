# WatchNext

WatchNext is an interactive app for discovering TV shows, comparing ratings and exploring genres. It is designed for TV viewers who want to find their next favourite series.

**Data:** [TVmaze API](https://www.tvmaze.com/api) for TV show data. IT Operations and cybersecurity uses a synthetic CSV dataset.

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run Home.py       # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it (never upload that file).

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | Gets TV show data from the API |
| `load_data.py` | Loads data into the database |
| `Home.py` | Starts the Streamlit app |
| `pages/` | Contains the app pages |
| `app_model/` | Contains classes and functions |
| `DATA/` | Contains datasets |
| `tests/` | Contains automated tests |
