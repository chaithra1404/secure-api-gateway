# utils/csv_exporter.py

import csv

def export_logs_to_csv(logs, filename="rate_limit_logs.csv"):
    if not logs:
        return None

    keys = logs[0].keys()

    with open(filename, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=keys)
        writer.writeheader()
        writer.writerows(logs)

    return filename
