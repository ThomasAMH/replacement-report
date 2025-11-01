from helpers import check_helpers

def is_orig_order_present(data, orig_order_data, order):
    """
    Check 1: If original order data is present
    returns True if test is passed
    False if not
    """
    if order == "80921777":
        data["status"] = "Unknown"
        data["detail"] = "Original order data masked: 80921777"
        return False
    if order not in orig_order_data:
        data["status"] = "Unknown"
        data["detail"] = "Missing original order data"
        return False
    return True

def is_orig_order_valid(orig_order_data, data):
    """
    # Check 2: Original order is invalid
    Returns True if order is valid
    False if not
    """
    orig_order_valid_str = check_helpers.get_orig_order_validity_str(orig_order_data)
    if orig_order_valid_str != "":
        data["status"] = "Dirty"
        data["detail"] = "Original order is " + orig_order_valid_str
        return False
    return True

def are_order_lines_present(data, orig_order_lines, repl_order_lines):
    if orig_order_lines == "":
        data["status"] = "Dirty"
        data["detail"] = "Missing original order line data"
        return False
    if repl_order_lines == "":
        data["status"] = "Dirty"
        data["detail"] = "Missing repl order line data"
        return False
    return True

def is_partiality_valid(data):
    if data["partiality"].lower().find("unknown") != -1:
        data["status"] = "Dirty"
        data["detail"] = data["partiality"]
        return False
    if data["partiality"].lower().find("ex:") != -1:
        data["status"] = "Dirty"
        data["detail"] = data["partiality"]
        return False
    if data["partiality"].lower().find("not in orig") != -1:
        data["status"] = "Dirty"
        data["detail"] = "Partiality - Replacing item not in original order"
        return False
    return True

def is_orig_order_returned(order, returns_data, data):
    """
    Check 3: If order was returned, return True and fix status & detail. Else False
    """
    if order in returns_data:
        date = returns_data[order]["date"]
        reason = date + " " + returns_data[order]["reason"]
        data["status"] = "Dirty"
        data["detail"] = "Order returned on " + date + ". Reason: " + reason
        return True
    return False


def is_repl_within_time_limit(data, orig_order_data, cutoff_day_count):
    """
    Check 5: Check if replacement was sent within the config data's specified timeline
    """
    days_between_orig_and_repl = check_helpers.get_date_diff(data, orig_order_data[data["rma_original_order_number"]])
    if days_between_orig_and_repl > cutoff_day_count:
        data["status"] = "Dirty"
        data["detail"] = "Orders placed too far apart: " + str(days_between_orig_and_repl) + "/" + str(cutoff_day_count)
        return False
    return True

def are_addresses_identical(data, orig_order_data, order):
    """
    Check 6: Check if the addresses of the two orders are the same
    """
    address_diff_str = check_helpers.get_address_diff_str(data, orig_order_data[data["rma_original_order_number"]])
    if address_diff_str != "":
        data["status"] = "Dirty"
        data["detail"] = "Address data inconsistency: " + address_diff_str
        return False
    return True

def is_repl_invalid_sir(data, repl_removal_rules_data):
    """
    Check 7: Perform single item replacement checks
    """
    single_item_test_str = check_helpers.get_single_item_repl_str(data["order_lines"], data, repl_removal_rules_data)
    if single_item_test_str != "":
        data["status"] = "Dirty"
        data["detail"] = "Order content: " + single_item_test_str
        return True
    return False

def is_repl_bundle_repl(data, repl_removal_rules_data):
    """
    Check 8: Check SKU bundles
    """
    bundle_test_str = check_helpers.get_sku_bundle_str(data, repl_removal_rules_data)
    if bundle_test_str != "":
        data["status"] = "Dirty"
        data["detail"] = "SKU Bundle: " + bundle_test_str
        return True
    return False

def is_repl_exception_sku_repl(data, repl_removal_rules_data):
    """
    Check 9: Check other promo SKUs
    """
    exception_sku_test_str = check_helpers.get_exception_sku_str(data, repl_removal_rules_data)
    if exception_sku_test_str != "":
        data["status"] = "Dirty"
        data["detail"] = "Exception SKU-only Order: " + exception_sku_test_str
        return True
    return False