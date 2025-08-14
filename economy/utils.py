from tinydb import TinyDB, Query
import re
from datetime import datetime
import os

class DatabaseManager:
    DB_PATH = "data/db.json"

    def __init__(self):
        os.makedirs(os.path.dirname(self.DB_PATH), exist_ok=True)
        self.db = TinyDB(self.DB_PATH)
        self.inflation_table = self.db.table("inflation")
        self.gdp_table = self.db.table("gdp")

    def get_all_data(self):
        return {
            "inflation": self.inflation_table.all(),
            "gdp": self.gdp_table.all()
        }

    def insert_record(self, category, record):
        if category == "inflation":
            self.inflation_table.insert(record)
        elif category == "gdp":
            self.gdp_table.insert(record)
        else:
            raise ValueError("Unknown category")

    def clear_all(self):
        self.inflation_table.truncate()
        self.gdp_table.truncate()

class InputValidator:
    @staticmethod
    def get_year(prompt):
        while True:
            year = input(prompt)
            if re.match(r"^\d{4}$", year):
                return int(year)
            print("Invalid year format. Please enter a 4-digit year.")
