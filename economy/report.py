
from datetime import datetime

class ReportGenerator:
    @staticmethod
    def generate(data):
        print("\n=== Economic Report ===")
        print(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("--- Inflation Data ---")
        for record in data.get('inflation', []):
            print(f"From {record['from']} to {record['to']}: {record['rate']:.2f}%")
        print("--- GDP Data ---")
        for record in data.get('gdp', []):
            print(f"Year {record['year']}: GDP = {record['value']}")
        print("========================")
