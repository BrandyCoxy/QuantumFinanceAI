import csv

def load_market_data(file_path):
    try:
        with open(file_path, "r") as f:
            reader = csv.DictReader(f)
            return list(reader)
    except FileNotFoundError:
        print("Market data file not found.")
        return []
