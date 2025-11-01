import csv

from data_management import paths
from data_management import json_handler
import json


def prepare_report():
    repl_data = json_handler.get_read_repl_data()
    sku_data = {}
    exception_sku_dict = prepare_except_sku_list()

    seen_skus = set()

    for order_line_data in repl_data.values():
        seen_skus = set()

        if "order_lines" not in order_line_data:
            continue
        for line in order_line_data["order_lines"].values():
            sku = line["ITEM_CODE"]
            q = line["QTY_ORDERED"]
            name = line["ITEM_NAME_1"]

            if sku not in sku_data:
                temp_obj = {}
                temp_obj.update({"sku": sku})
                temp_obj.update({"quantity_sent": 0})
                temp_obj.update({"num_repls": 0})
                temp_obj.update({"num_sirs": 0})
                temp_obj.update({"item_name": name})
                temp_obj.update({"category": exception_sku_dict.get(sku, "")})
                sku_data.update({sku: temp_obj})

            sku_data[sku]["quantity_sent"] += float(q)
            if sku not in seen_skus:
                sku_data[sku]["num_repls"] += 1
                seen_skus.add(sku)
            if len(order_line_data["order_lines"]) == 1:
                sku_data[sku]["num_sirs"] += 1

    with open(paths.SKU_REPORT_PATH, mode="w", encoding="utf-8-sig", newline='') as file:
        field_names = ["sku", "item_name", "quantity_sent", "num_repls", "num_sirs", "category"]
        writer = csv.DictWriter(file, field_names)
        writer.writeheader()
        for sku in sku_data.values():
            writer.writerow(sku)

def prepare_except_sku_list():
    with open(paths.REPL_REMOVAL_RULES_CONFIG_PATH, mode="r", encoding="utf-8-sig", newline='') as file:
        file_data = json.load(file)

        exception_sku_dict = {}
        for item in file_data["diffuser_skus"]:
            exception_sku_dict.update({item["sku"]: "diffuser"})
        for item in file_data["other_individual_skus"]:
            start_date = item['date_range']['start']
            end_date = item['date_range']['end']
            exception_sku_dict.update({item["sku"]: f"Exceptional item. Period: {start_date}->{end_date}; {item['reason']}"})
        for item in file_data["exception_skus"]:
            exception_sku_dict.update({item["sku"]: "Exception SKU"})
    return exception_sku_dict
