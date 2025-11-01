import csv
import json
from pathlib import Path
from data_management import paths
from data_management import json_handler

def export_repl_removal_rules():
    """
    Turn the json repl_removal_rules file into a csv
    DOES NOT export sku sets
    """
    config_data = json_handler.read_json(paths.REPL_REMOVAL_RULES_CONFIG_PATH)

    csv_headers = ["category", "sku", "item", "date_range_start", "date_range_end", "reason"]

    with open(paths.REPL_REMOVAL_RULES_REPORT_PATH, mode="w", newline='', encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, csv_headers)
        writer.writeheader()

        for item in config_data["diffuser_skus"]:
            line = initialize_write_obj(csv_headers)
            line["category"] = "Diffuser SKU"
            line["sku"] = item["sku"]
            line["item"] = item["item"]
            writer.writerow(line)

        for item in config_data["other_individual_skus"]:
            line = initialize_write_obj(csv_headers)
            line["category"] = "Other SKU"
            line["sku"] = item["sku"]
            line["item"] = item["item"]
            line["date_range_start"] = item["date_range"]["start"]
            line["date_range_end"] = item["date_range"]["end"]
            line["reason"] = item["reason"]
            writer.writerow(line)

        for item in config_data["exception_skus"]:
            line = initialize_write_obj(csv_headers)
            line["category"] = "Exception SKU"
            line["sku"] = item["sku"]
            line["reason"] = item["reason"]
            writer.writerow(line)


def initialize_write_obj(headers):
    return_obj = {}
    for header in headers:
        return_obj.update({header: ""})
    return return_obj


if __name__ == "__main__":
    export_repl_removal_rules()