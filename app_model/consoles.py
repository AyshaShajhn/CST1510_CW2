"""
consoles.py -  Classes for analysing datasets and calculating console statistics.
"""

class OperationsAnalysis:
    def __init__(self, df):
        self.df = df

    def total_readings(self):
        return len(self.df)

    def down_readings(self):
        return len(self.df[self.df["status"] == "Down"])

    def average_response(self):
        return self.df["response_ms"].mean()

    def status_counts(self):
        return self.df["status"].value_counts()

    def response_by_service(self):
        return self.df.groupby("service")["response_ms"].mean()

class CyberAnalysis:
    def __init__(self, data):
        self.data = data

    def total_logs(self):
        return len(self.data)

    def active_incidents(self):
        return int((self.data["Status"] == "Active Incident").sum())

    def average_response(self):
        return self.data["Response_Time_ms"].mean()

    def severity_counts(self):
        return self.data["Severity"].value_counts()

    def event_counts(self):
        return self.data["Event_Type"].value_counts()