import json

from data_management import paths
from data_management import json_handler

def clean_order_number(order_number):
    good_on = ""
    for char in order_number:
        if str.isnumeric(char):
            good_on += char

    return good_on

def add_order_lines():
    order_lines = json_handler.get_read_order_lines_data()
    orig_order_data = json_handler.get_read_order_data()
    repl_order_data = json_handler.get_read_repl_data()

    for order, data in order_lines.items():
        if order in orig_order_data:
            orig_order_data[order].update({"order_lines": data})
        if order in repl_order_data:
            repl_order_data[order].update({"order_lines": data})

    json_handler.write_json(paths.READ_ORIG_ORDER_DATA_JSON_PATH, orig_order_data)
    json_handler.write_json(paths.READ_REPL_DATA_JSON_PATH, repl_order_data)

def update_master_files_with_order_lines():
    order_lines = json_handler.get_read_order_lines_data()
    master_order_data = json_handler.get_master_orig_order_data()
    master_repl_order_data = json_handler.get_master_repl_data()

    for order, data in order_lines.items():
        if order in master_order_data:
            master_order_data[order].update({"order_lines": data})
        if order in master_repl_order_data:
            master_repl_order_data[order].update({"order_lines": data})
    
    json_handler.update_master_repl_data(master_repl_order_data)
    json_handler.update_master_orig_data(master_order_data)


def test_add_order_lines():
    with open(paths.TEST_READ_ORDER_LINES_JSON_PATH, mode="r", encoding="utf-8-sig", newline='') as file:
        order_lines = json.load(file)
    with open(paths.TEST_READ_ORIG_ORDER_DATA_JSON_PATH, mode="r", encoding="utf-8-sig", newline='') as file:
        orig_order_data = json.load(file)
    with open(paths.TEST_READ_REPL_DATA_JSON_PATH, mode="r", encoding="utf-8-sig", newline='') as file:
        repl_order_data = json.load(file)

    for order, data in order_lines.items():
        if order in orig_order_data:
            orig_order_data[order].update({"order_lines": data})
        if order in repl_order_data:
            repl_order_data[order].update({"order_lines": data})

    with open(paths.TEST_READ_ORIG_ORDER_DATA_JSON_PATH, mode="w", encoding="utf-8-sig", newline='') as file:
        json.dump(orig_order_data, file)
    with open(paths.TEST_READ_REPL_DATA_JSON_PATH, mode="w", encoding="utf-8-sig", newline='') as file:
        json.dump(repl_order_data, file)

def get_country(ship_to_country, addr_line_3):
    match ship_to_country:
        case "EO":
            return addr_line_3
        case "DEU":
            return "Germany"
        case "ITA":
            return "Italy"
        case "FRA":
            return "France"
        case "ISR":
            return "Israel"
        case "GBR":
            return "United Kingdom"
        case "POL":
            return "Poland"
        case _:
            return "Unknown"