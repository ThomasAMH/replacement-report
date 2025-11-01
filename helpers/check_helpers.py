import datetime as dt
from helpers import helpers


def get_orig_order_validity_str(orig_order_data):
    # Mock orders
    if orig_order_data["ship_to_addr_1"].lower().find("do not ship") != -1 or \
       orig_order_data["ship_to_addr_1"].lower() == ".":
        return "a mock order"

    if orig_order_data["ship_to_zip"].lower().find("do not ship") != -1 or \
       orig_order_data["ship_to_zip"].lower() == ".":
        return "a mock order"

    # If the replacement's original order was ship verified
    if orig_order_data["order_verify_init"] != "":
        return "ship verified"

    if orig_order_data["dist_id"] == "5807906":
        return "an ops account order"

    return ""

def get_date_diff(repl_data, orig_order_data):
    orig_date = dt.date.fromisoformat(orig_order_data.get("invoice_date", "2000-01-01"))
    repl_date = dt.date.fromisoformat(repl_data.get("invoice_date", "2000-01-01"))

    return (repl_date - orig_date).days


def get_address_diff_str(repl_data_dict, orig_order_data_dict):
    repl_data = repl_data_dict.get("ship_to_addr_1", "")
    orig_data = orig_order_data_dict.get("ship_to_addr_1", "")

    if repl_data != orig_data:
        return "Street address varies"

    repl_data = repl_data_dict.get("ship_to_city", "")
    orig_data = orig_order_data_dict.get("ship_to_city", "")

    if repl_data != orig_data:
        return "City varies"

    repl_data = repl_data_dict.get("ship_to_zip", "")
    orig_data = orig_order_data_dict.get("ship_to_zip", "")

    if repl_data != orig_data:
        return "Postal code varies"

    repl_data = helpers.get_country(repl_data_dict.get("ship_to_country", ""), repl_data_dict.get("ship_to_addr_3", ""))
    orig_data = helpers.get_country(orig_order_data_dict.get("ship_to_country", ""), orig_order_data_dict.get("ship_to_addr_3", ""))

    if repl_data != orig_data:
        return "Country varies"

    return ""

def get_single_item_repl_str(item_data, repl_data, config_data):
    #Check item replacements
    if len(item_data) == 1:
        repl_sku = item_data["1"]["ITEM_CODE"]
        for diffuser in config_data["diffuser_skus"]:
            if diffuser["sku"] == repl_sku:
                return "Replacing diffuser: " + diffuser["item"]

        repl_date = dt.date.fromisoformat(repl_data.get("invoice_date", "2000-01-01"))
        for item in config_data["other_individual_skus"]:
            if item["sku"] != repl_sku:
                continue

            start_date = dt.date.fromisoformat(item["date_range"]["start"])
            end_date = dt.date.fromisoformat(item["date_range"]["end"])
            if start_date <= repl_date <= end_date:
                return f"Replacing {item['item']} during promo period ({start_date.isoformat()}->{end_date.isoformat()})"
    return ""

def get_sku_bundle_str(data, config_data):
    # Run tests for various promo SKU's using the order size
    repl_data_skus = set()
    repl_date = dt.date.fromisoformat(data.get("invoice_date", "2000-01-01"))
    for line in data["order_lines"].values():
        repl_data_skus.add(line["ITEM_CODE"])
    for bundle in config_data["sku_sets"]:
        bundle_skus = set()
        for sku in bundle["skus_and_items"]:
            bundle_skus.add(sku["sku"])
        if bundle_skus == repl_data_skus:
            start_date = dt.date.fromisoformat(bundle["date_range"]["start"])
            end_date = dt.date.fromisoformat(bundle["date_range"]["end"])

            if start_date <= repl_date <= end_date:
                return bundle["set_name"]
    return ""


def get_exception_sku_str(repl_data, config_data):
    repl_data_skus = set()

    for line in repl_data["order_lines"].values():
        repl_data_skus.add(line["ITEM_CODE"])

    for e_sku_dict in config_data["exception_skus"]:
        size = e_sku_dict["promo_size"]
        sku = e_sku_dict["sku"]
        if len(repl_data_skus) == size + 1:
            if sku in repl_data_skus:
                return sku
    return ""