from data_management import paths, json_handler
import csv

def export_repl_data():
    repl_data = json_handler.get_master_repl_data()

    with open(paths.PREP_REPL_DATA_REPORT_PATH, mode="w", encoding="utf-8-sig", newline='') as file:
        field_names = ["order_number","rma_original_order_number","dist_id","invoice_date",
                       "ship_via","country","region","partiality","status","detail"]
        writer = csv.DictWriter(file,field_names)
        writer.writeheader()
        for repl in repl_data.values():
            temp_item = {}
            for header in field_names:
                temp_item.update({header: repl[header]})
            writer.writerow(temp_item)

    with open(paths.PREP_ORDER_LINES_REPORT_PATH, mode="w", encoding="utf-8-sig", newline='') as file:
        field_names = ["ORDER_NUMBER", "ITEM_CODE", "ITEM_NAME_1", "QTY_ORDERED", "PV", "POINTS", "KIT_TYPE"]
        iter_field_names = field_names[1:]
        writer = csv.DictWriter(file, field_names)
        writer.writeheader()
        for repl in repl_data.values():
            order_line_data = repl.get("order_lines","")
            if order_line_data == "":
                for header in iter_field_names:
                    temp_item.update({header: "Missing order data"})
                writer.writerow(temp_item)
            else:
                for line in repl["order_lines"].values():
                    temp_item = {}
                    temp_item.update({"ORDER_NUMBER": repl["order_number"]})
                    for header in iter_field_names:
                        temp_item.update({header: line[header]})
                    writer.writerow(temp_item)

def export_test_repl_data():
    repl_data = json_handler.read_json(paths.TEST_READ_REPL_DATA_JSON_PATH)

    with open(paths.PREP_TEST_REPL_DATA_REPORT_PATH, mode="w", encoding="utf-8-sig", newline='') as file:
        field_names = ["order_number","rma_original_order_number","dist_id","invoice_date",
                       "ship_via","country","region","partiality","status","detail"]
        writer = csv.DictWriter(file, field_names)
        writer.writeheader()
        for repl in repl_data.values():
            temp_item = {}
            for header in field_names:
                temp_item.update({header: repl[header]})
            writer.writerow(temp_item)

    with open(paths.PREP_TEST_ORDER_LINES_REPORT_PATH, mode="w", encoding="utf-8-sig", newline='') as file:
        field_names = ["ORDER_NUMBER", "ITEM_CODE", "ITEM_NAME_1", "QTY_ORDERED", "PV", "POINTS", "KIT_TYPE"]
        iter_field_names = field_names[1:]
        writer = csv.DictWriter(file, field_names)
        writer.writeheader()
        for repl in repl_data.values():
            order_line_data = repl.get("order_lines","")
            if order_line_data == "":
                for header in iter_field_names:
                    temp_item.update({header: "Missing order data"})
            else:
                for line in repl["order_lines"].values():
                    temp_item = {}
                    temp_item.update({"ORDER_NUMBER": repl["order_number"]})
                    for header in iter_field_names:
                        temp_item.update({header: line[header]})
                writer.writerow(temp_item)