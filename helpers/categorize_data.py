from helpers import helpers
from data_management import paths
from data_management import json_handler
from helpers import checks
from helpers import partiality_helper
import json
import string

def categorize_data():
    orig_order_data = json_handler.get_master_orig_order_data()
    repl_data = json_handler.get_master_repl_data()
    country_config_data = json_handler.read_json(paths.COUNTRY_CONFIG_PATH)
    repl_removal_rules_data = json_handler.read_json(paths.REPL_REMOVAL_RULES_CONFIG_PATH)
    returns_data = json_handler.get_master_returns_data()

    cutoff_day_count = repl_removal_rules_data["cutoff_day"]
    exception_skus = set([entry["sku"] for entry in repl_removal_rules_data["exception_skus"]])

    for order, data in repl_data.items():
        _run_checks(order, data, repl_data, orig_order_data, returns_data,
                    country_config_data, repl_removal_rules_data, cutoff_day_count, exception_skus)

    json_handler.update_master_repl_data(repl_data)

def categorize_test_data():
    orig_order_data = json_handler.read_json(paths.TEST_READ_ORIG_ORDER_DATA_JSON_PATH)
    repl_data = json_handler.read_json(paths.TEST_READ_REPL_DATA_JSON_PATH)
    returns_data = json_handler.read_json(paths.TEST_READ_RETURNS_DATA_PATH)

    country_config_data = json_handler.read_json(paths.COUNTRY_CONFIG_PATH)
    repl_removal_rules_data = json_handler.read_json(paths.REPL_REMOVAL_RULES_CONFIG_PATH)

    cutoff_day_count = repl_removal_rules_data["cutoff_day"]
    exception_skus = set([entry["sku"] for entry in repl_removal_rules_data["exception_skus"]])

    for order, data in repl_data.items():
        _run_checks(order, data, repl_data, orig_order_data, returns_data,
                    country_config_data, repl_removal_rules_data, cutoff_day_count, exception_skus)

    json_handler.write_json(paths.TEST_READ_REPL_DATA_JSON_PATH, repl_data)

def _run_checks(order, data, repl_data, orig_order_data, returns_data,
                country_config_data, repl_removal_rules_data, cutoff_day_count, exception_skus):
    """
    Run all checks against an order's data, modifying the provided order data dictionary based on test results
    """
    data["country"] = helpers.get_country(data["ship_to_country"], data["ship_to_addr_3"])
    data.update({"warehouse": _get_warehouse(data["country"], country_config_data)})
    data["region"] = _get_region(data, country_config_data)
    data["partiality"] = "Not calculated"
    data["ship_via"] = _sort_ship_via(data["ship_via"])

    # Check 1: If original order data and order lines are present
    orig_order_num = data["rma_original_order_number"]
    if not checks.is_orig_order_present(data, orig_order_data, data["rma_original_order_number"]):
        return

    # Check 2: Original order is invalid
    if not checks.is_orig_order_valid(orig_order_data[orig_order_num], data):
        return

    # Establish and check partiality
    repl_order_lines = repl_data[order].get("order_lines", "")
    orig_order_lines = orig_order_data[orig_order_num].get("order_lines", "")

    # Partiality checks
    if not checks.are_order_lines_present(data, orig_order_lines, repl_order_lines):
        return

    data["partiality"] = partiality_helper.get_partiality(repl_order_lines, orig_order_lines, exception_skus)


   # Check 3: Perform single item replacement checks, as appropriate
    if checks.is_repl_invalid_sir(data, repl_removal_rules_data):
        return

    # Check 4: Check SKU bundles & promotions
    if checks.is_repl_bundle_repl(data, repl_removal_rules_data):
        return

    # Check 5: Check other promo SKUs
    if checks.is_repl_exception_sku_repl(data, repl_removal_rules_data):
        return

    # Check 6: Check if the addresses of the two orders are the same
    if not checks.are_addresses_identical(data, orig_order_data, order):
        return
    
    # Check 7: If order was returned
    if checks.is_orig_order_returned(orig_order_num, returns_data, data):
        return

    # Check 8: Check if replacement was sent within the config data timeframe
    if not checks.is_repl_within_time_limit(data, orig_order_data, cutoff_day_count):
        return
    
    # Check 9: If all else passes, check partiality
    if not checks.is_partiality_valid(data):
        return

    data["status"] = "Clean"
    data["detail"] = ""

def _get_warehouse(order, country_config_dict):
    """
    Assign the correct warehouse to an object's warehouse property
    by refering to the warehouse property of each country
    """
    try:
        return country_config_dict[order]["country"]["warehouse"]
    except KeyError:
        return "Unknown"

def _get_region(order, country_config_dict):
    """
    Assign the region based on the given country's configuration
    """
    clean_postal_code = _clean_postal_code(order.get("ship_to_zip", ""))

    country = order.get("country", "")
    no_postal_code_restrictions = ["Ireland", "N/A"]
    if country in no_postal_code_restrictions:
        return "Unknown"

    try:
        sort_method = country_config_dict[country]['sorting_method']
        match sort_method:
            case "single_digit_prefix":
                first_digit = clean_postal_code[0]
                country_data = country_config_dict[country]
                region = country_data['region_data'][str(first_digit)]
                return region

            case "double_digit_prefix":
                first_digits = clean_postal_code[0:2]
                country_data = country_config_dict[country]
                region = country_data['region_data'][str(first_digits)]
                return region

            case "range":
                lower_bound = 0
                upper_bound = 0
                ranges = country_config_dict[country]['region_data']

                for single_range in ranges:
                    lower_bound = int(single_range['lower_bound'])
                    upper_bound = int(single_range['upper_bound'])

                    try:
                        postal_code_int = int(clean_postal_code)
                    except ValueError:
                        return "Unknown"

                    if lower_bound <= int(clean_postal_code) <= upper_bound:
                        return single_range["region_name"]
                    return "Unknown"

            case "uk":
                # Note: the UK uses letters,
                # so the clean postal code from above is not used
                if order['ship_to_zip'][1].isdigit():
                    country_data = country_config_dict[country]
                    region_data_set =\
                        country_data['region_data']['single_char_prefixes']
                    region = region_data_set[order['ship_to_zip'][0]]
                    return region
                else:
                    country_data = country_config_dict[country]
                    region_data_set =\
                        country_data['region_data']['double_char_prefixes']
                    region = region_data_set[order['ship_to_zip'][0:2]]
                    return region
            case "none":
                return "N/A"
    except KeyError:
        return "Unknown"
    except IndexError:
        return "Unknown"
    except TypeError:
        return "Unknown"

def _clean_postal_code(postal_code):
    """
    Remove all spaces and letters
    from postal codes for sorting (LV, LT)
    Input: postal code to clean
    Return: cleaned postal code as an integer
    If the code cannot be cleaned, return "Unknown"
    """

    cleaned_postal_code = ""

    # Remove all letters in the ascii alphabet
    bad_chars = list(string.ascii_lowercase +
                     string.ascii_uppercase + "-" + " ")

    for char in str(postal_code):
        if char not in bad_chars:
            cleaned_postal_code += char
    # Try casting to int
    # If successful, return the string. If not, return "N/A"
    if cleaned_postal_code.isdigit():
        return cleaned_postal_code
    else:
        return "N/A"

def _sort_ship_via(ship_via):
    if ship_via.lower().find("prem") == -1:
        return "standard"
    return "premium"


