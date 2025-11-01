import json
from data_management import paths

def get_read_repl_data():
    return read_json(paths.READ_REPL_DATA_JSON_PATH)

def get_read_order_data():
    return read_json(paths.READ_ORIG_ORDER_DATA_JSON_PATH)

def get_read_order_lines_data():
    return read_json(paths.READ_ORDER_LINES_JSON_PATH)

def get_master_repl_data():
    return read_json(paths.MASTER_REPL_DATA_PATH)

def get_master_orig_order_data():
    return read_json(paths.MASTER_ORDER_DATA_PATH)

def get_master_returns_data():
    return read_json(paths.MASTER_RETURNS_DATA_PATH)

def combine_read_and_master_repl_data():
    read_repl_data = get_read_repl_data()
    master_repl_data = get_master_repl_data()

    for order in read_repl_data:
        if order not in master_repl_data:
            master_repl_data.update({order: read_repl_data[order]})
    write_json(paths.MASTER_REPL_DATA_PATH, master_repl_data)

def update_master_repl_data(master_repl_data):
    write_json(paths.MASTER_REPL_DATA_PATH, master_repl_data)


def update_master_orig_data(master_orig_order_data):
    write_json(paths.MASTER_ORDER_DATA_PATH, master_orig_order_data)

def combine_read_and_master_orig_order_data():
    read_orig_order_data = get_read_order_data()
    master_order_data = get_master_orig_order_data()

    for order in read_orig_order_data:
        if order not in master_order_data:
            master_order_data.update({order: read_orig_order_data[order]})
    write_json(paths.MASTER_ORDER_DATA_PATH, master_order_data)

def update_master_returns_data(read_returns_data):
    master_returns_data = get_master_returns_data()

    for order in read_returns_data:
        if order not in master_returns_data:
            master_returns_data.update({order: read_returns_data[order]})
    write_json(paths.MASTER_RETURNS_DATA_PATH, master_returns_data)


def write_json(path, data):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        return json.dump(data, f)

def read_json(path):
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        return json.load(f)