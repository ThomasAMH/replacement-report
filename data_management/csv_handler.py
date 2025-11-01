from data_management import paths
import csv
from helpers import helpers
from data_management import json_handler
import json

dex_headers = ["order_number", "dist_id", "order_verify_init", "invoice_date", "rma_original_order_number", "ship_via",
           "ship_to_addr_1", "ship_to_addr_3", "ship_to_city", "ship_state", "ship_to_zip", "ship_to_country"]

def read_repl_csvs():
    _csv_to_json(paths.REPL_DATA_DIR, "order_number", dex_headers, paths.READ_REPL_DATA_JSON_PATH)
    _move_read_files(paths.REPL_DATA_DIR, paths.READ_DATA_DIR)

def read_orig_order_csvs():
    _csv_to_json(paths.ORDER_DATA_DIR, "order_number", dex_headers, paths.READ_ORIG_ORDER_DATA_JSON_PATH)
    _move_read_files(paths.ORDER_DATA_DIR, paths.READ_DATA_DIR)

def read_test_repl_csvs():
    _csv_to_json(paths.TEST_REPL_DATA_DIR, "order_number", dex_headers, paths.TEST_READ_REPL_DATA_JSON_PATH)

def read_test_orig_order_csvs():
    _csv_to_json(paths.TEST_ORDER_DATA_DIR, "order_number", dex_headers, paths.TEST_READ_ORIG_ORDER_DATA_JSON_PATH)

def read_test_return_csvs():
    rud_headers = ["RMA Ref","Returns Date"]
    #Note: Format is yyyy-mm-dd hh:mm:ms. The file is also broken out by lines. DT152985661-01_DOTERRA
    radial_ud_data = _csv_to_json(paths.TEST_RETURNS_DATA_DIR, rud_headers[0], rud_headers)

    read_returns_data = {}

    for order, data in radial_ud_data.items():
        temp = {}
        order_num = helpers.clean_order_number(order)
        date = data["Returns Date"][:10]
        temp.update({"date": date})
        temp.update({"reason": ""})
        read_returns_data.update({order_num: temp})

    json_handler.write_json(paths.TEST_READ_RETURNS_DATA_PATH, read_returns_data)

def test_item_line_csvs_to_json():
    headers = ["ITEM_CODE", "ITEM_NAME_1", "QTY_ORDERED", "PV", "POINTS", "KIT_TYPE"]
    _csv_to_json(paths.TEST_ORDER_LINES_DIR, "ORDER_NUMBER", headers, paths.TEST_READ_ORDER_LINES_JSON_PATH)

    for file in paths.TEST_ORDER_LINES_DIR.iterdir():
        with open(file, mode="r", encoding="utf-8-sig", newline='') as csv_file:
            reader = csv.DictReader(csv_file, delimiter=',')
            file_data = {}
            order_lines = {}
            line_data = {}
            curr_order_num = ""
            for line in reader:
                if curr_order_num == "":
                    curr_order_num = line["ORDER_NUMBER"]
                if curr_order_num != line["ORDER_NUMBER"]:
                    file_data.update({curr_order_num: order_lines})
                    order_lines = {}
                    curr_order_num = line["ORDER_NUMBER"]
                for header in headers:
                    line_data.update({header: line[header]})
                order_lines.update({line["ORDER_LINE"]: line_data})
                line_data = {}

            file_data.update({line["ORDER_NUMBER"]: order_lines})
            order_lines = {}

    json_handler.write_json(paths.TEST_READ_ORDER_LINES_JSON_PATH, file_data)

def read_return_csvs():
    mercury_headers = ["Shipment Reference", "Return Reason", "Return Received Date"]
    #Note: 2025-04-04 02:01 pm is the screwy return date received format. The file is also broken out by lines. DT162158537_DOTERRAR
    mercury_data = _csv_to_json(paths.MERCURY_DATA_DIR, mercury_headers[0], mercury_headers)

    rud_headers = ["RMA Ref","Returns Date"]
    #Note: Format is yyyy-mm-dd hh:mm:ms. The file is also broken out by lines. DT152985661-01_DOTERRA
    radial_ud_data = _csv_to_json(paths.RADIAL_UD_DATA_DIR, rud_headers[0], rud_headers)

    read_returns_data = {}

    for order, data in mercury_data.items():
        temp = {}
        order_num = helpers.clean_order_number(order)
        date = data["Return Received Date"][:10]
        temp.update({"date": date})
        temp.update({"reason": data["Return Reason"]})
        read_returns_data.update({order_num: temp})

    for order, data in radial_ud_data.items():
        temp = {}
        order_num = helpers.clean_order_number(order)
        date = data["Returns Date"][:10]
        temp.update({"date": date})
        temp.update({"reason": ""})
        read_returns_data.update({order_num: temp})

    json_handler.update_master_returns_data(read_returns_data)

    _move_read_files(paths.MERCURY_DATA_DIR, paths.READ_DATA_DIR)
    _move_read_files(paths.RADIAL_UD_DATA_DIR, paths.READ_DATA_DIR)

def item_line_csvs_to_json():
    headers = ["ITEM_CODE", "ITEM_NAME_1", "QTY_ORDERED", "PV", "POINTS", "KIT_TYPE"]

    for file in paths.ORDER_LINES_DIR.iterdir():
        with open(file, mode="r", encoding="utf-8-sig", newline='') as csv_file:
            reader = csv.DictReader(csv_file, delimiter=',')
            file_data = {}
            order_lines = {}
            line_data = {}
            curr_order_num = ""
            for line in reader:
                if curr_order_num == "":
                    curr_order_num = line["ORDER_NUMBER"]
                if curr_order_num != line["ORDER_NUMBER"]:
                    file_data.update({curr_order_num: order_lines})
                    order_lines = {}
                    curr_order_num = line["ORDER_NUMBER"]
                for header in headers:
                    line_data.update({header: line[header]})
                order_lines.update({line["ORDER_LINE"]: line_data})
                line_data = {}

            file_data.update({line["ORDER_NUMBER"]: order_lines})
            order_lines = {}

    json_handler.write_json(paths.READ_ORDER_LINES_JSON_PATH, file_data)
    _move_read_files(paths.ORDER_LINES_DIR, paths.READ_DATA_DIR)

def _csv_to_json(input_dir, key_header, headers, output_path = None):
    file_data = {}
    for file in input_dir.iterdir():
        with open(file, mode="r", encoding="utf-8-sig", newline='') as csv_file:
            reader = csv.DictReader(csv_file, delimiter=',')
            for item in reader:
                temp_obj = {}
                for header in headers:
                    temp_obj.update({header: item[header]})
                file_data.update({item[key_header]: temp_obj})
    if output_path == "":
        return file_data
    else:
        with open(output_path, mode="w", encoding="utf-8-sig", newline='') as result_file:
            json.dump(file_data, result_file)

def _move_read_files(move_from_dir, move_to_dir):
    for file in move_from_dir.iterdir():
        move_to_path = move_to_dir.joinpath(file.name)
        file.rename(move_to_path)