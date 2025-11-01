def get_partiality(repl_data_lines, orig_order_lines, exception_skus):
    if repl_data_lines == "" or orig_order_lines == "":
        return "Unknown Partiality - missing order lines"

    # Consolidate orders into dictionaries with only sku and quantity
    repl_items = _consolidate_line_data(repl_data_lines, exception_skus)
    orig_items = _consolidate_line_data(orig_order_lines, exception_skus)

    #Classify replacement order based on similarity
    tests = [_is_sir_test,
             _is_full_plus_repl_test, _is_full_repl_test,
             _is_partial_plus_repl_test, _is_partial_repl_test,
             _edge_case_test]

    for test in tests:
        partiality_str = test(repl_items, orig_items)
        if bool(partiality_str):
            return partiality_str
    return "Unknown Partiality - all partiality tests failed"

def _is_sir_test(repl_items, orig_items):
    """
    Return partiality string if repl is single item repl, and False if not
    """
    if len(repl_items) == 1 and len(orig_items) > 1:
        key = next(iter(repl_items.keys()))
        if key in orig_items:
            if repl_items[key] == orig_items[key]:
                return "Single Item"
            else:
                return "Single SKU - Quantities do not match"
        else:
            if repl_items[key] == 1:
                return "Single Item - Item Not in Orig Order"
            else:
                return "Single SKU - Item Not in Orig Order"
    return False

def _is_full_repl_test(repl_items, orig_items):
    """
    Return partiality string if repl is full repl, and False if not
    """
    if _is_full_repl(repl_items, orig_items):
        return "Full"
    else:
        return False

def _is_full_plus_repl_test(repl_items, orig_items):
    """
    Return partiality string if repl is full+ repl (has more products than original), and False if not
    Full+: More that what is in the original order was sent in the repl
    """
    if not _is_full_repl(repl_items, orig_items):
        return False

    for sku, detail in repl_items.items():
        if sku not in orig_items:
            return "Full+ (sku)"
        o_q = orig_items[sku]
        if detail > o_q:
            return "Full+ (quantity)"
    return False

def _is_partial_plus_repl_test(repl_items, orig_items):
    if not _is_partial_repl(repl_items, orig_items):
        return False

    for sku, detail in repl_items.items():
        if sku not in orig_items:
            return "Partial+ (sku)"
        o_q = orig_items[sku]
        if detail > o_q:
            return "Partial+ (quantity)"
    return False

def _is_partial_repl_test(repl_items, orig_items):
    if _is_partial_repl(repl_items, orig_items):
        return "Partial"
    else:
        return False

def _edge_case_test(repl_items, orig_items):
    # Edge cases are where there are NO items of the original order in the repl.
    # This is a catch-all
    # For potentially where promos are sent that are not in the original order
    return "EX: All Repl Items Not in Orig Order"


def _is_full_repl(repl_items, orig_items):
    """
    Return True if repl is full, False if not
    Full: All original item quantities are in repl.
    """
    for sku, detail in orig_items.items():
        if sku not in repl_items:
            return False
        r_q = repl_items[sku]
        if detail != r_q:
            return False
    return True

def _is_partial_repl(repl_items, orig_items):
    """
    Return True if repl is partial, False if not
    Partial: at least 1 skus (not single item repl, as those were already filtered out) from the original order are in the repl
    """
    for sku in orig_items:
        if sku in repl_items:
            return True
    return False

def _consolidate_line_data(order_data_dict, exception_skus):
    return_dict = {}
    for item in order_data_dict.values():
        sku = item["ITEM_CODE"]
        if sku in exception_skus:
            continue
        if sku not in return_dict:
            return_dict.update({sku: 0})
        return_dict[sku] += int(float(item["QTY_ORDERED"]))

    return return_dict
