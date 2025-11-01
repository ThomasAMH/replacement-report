import csv
import json
from data_management import paths
from pathlib import Path


def prepare_needed_orig_order_nums():
    with open(paths.READ_REPL_DATA_JSON_PATH, 'r', encoding="utf-8-sig", newline='') as f:
        repl_data = json.load(f)
    with open(paths.NEEDED_ORIG_ORDERS_PATH, "w", encoding="utf-8-sig", newline='') as file:
        for order in repl_data.values():
            file.write(order["rma_original_order_number"] + ",")

def prepare_needed_order_lines():
    with open(paths.READ_REPL_DATA_JSON_PATH, 'r', encoding="utf-8-sig", newline='') as f:
        repl_data = json.load(f)
    with open(paths.READ_ORIG_ORDER_DATA_JSON_PATH, 'r', encoding="utf-8-sig", newline='') as f:
        orig_order_data = json.load(f)

    needed_lines = set()
    with open(paths.NEEDED_ORDER_LINES_PATH, "w", encoding="utf-8-sig", newline='') as file:
        for item in repl_data:
            needed_lines.add(item)
        for item in orig_order_data:
            needed_lines.add(item)
        for item in needed_lines:
            file.write(item+",")