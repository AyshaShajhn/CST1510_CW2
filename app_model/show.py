"""
show.py - Classes for filtering TV shows and analysing ratings, genres and release years.
"""

import pandas as pd

class ShowFilter:
    def __init__(self, df):
        self.df = df

    def apply(self, search, genres, types, languages, rating):
        df = self.df.copy()
        if search:
            df = df[df["name"].str.contains(search, case=False, na=False, regex=False)]
        if genres:
            matches = []
            for text in df["genres"].fillna(""):
                found = False
                for genre in genres:
                    if genre in text.split(", "):
                        found = True
                matches.append(found)
            df = df.loc[matches]
        if types:
            df = df[df["type"].isin(types)]
        if languages:
            df = df[df["language"].isin(languages)]
        df = df[df["rating"] >= rating]

        return df

class ShowAnalysis:
    def __init__(self, df):
        self.df = df

    def average_by_type(self):
        return self.df.groupby("type")["rating"].mean()

    def popular_genres(self):
        genres = self.df["genres"].dropna().str.split(", ").explode()
        genres = genres[genres != ""]
        return genres.value_counts().head(10)

    def shows_by_year(self):
        years = pd.to_datetime(self.df["premiered"], errors="coerce").dt.year
        return years.dropna().astype(int).value_counts().sort_index()