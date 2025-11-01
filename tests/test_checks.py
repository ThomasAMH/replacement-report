import unittest
from pathlib import Path
from helpers import checks
from data_management import csv_handler, json_handler, paths
import csv

class TestClassifiers(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.order_data = csv_handler._csv_to_json(paths.TEST_ORIG_ORDER_DATA_DIR, csv_handler.dex_headers[0],
                                                  csv_handler.dex_headers)
        cls.repl_data = csv_handler._csv_to_json(paths.TEST_REPL_DATA_DIR, csv_handler.dex_headers[0],
                                                  csv_handler.dex_headers)
        cls.headers = ["ITEM_CODE", "ITEM_NAME_1", "QTY_ORDERED", "PV", "POINTS", "KIT_TYPE"]
        cls.order_lines_data = csv_handler._csv_to_json(paths.TEST_ORDER_LINES_DIR, "ORDER_NUMBER", cls.headers)

        cls.country_config_data = json_handler.read_json(paths.COUNTRY_CONFIG_PATH)
        cls.repl_removal_rules_data = json_handler.read_json(paths.REPL_REMOVAL_RULES_CONFIG_PATH)

    def test_orig_order_presence_invaild(self):
        """
        Check 1.1: Order status should be unknown, and detail should be missing original order data
        """
        # Check 1.1: If original order data is not present
        order = "no_orig_data_test"
        data = self.repl_data[order]
        self.assertFalse(checks.is_orig_order_present(data, self.order_data, order))
        self.assertEqual(data["status"], "Unknown",
                         "Status is expected to be unknown, is currently: " + data["status"])
        self.assertEqual(data["detail"], "Missing original order data",
                         "Detail should be Missing original order data, and is currently: " + data["detail"])

    def test_orig_order_presence_valid(self):

        # Check 1.2: If original order data is present
        order = "orig_data_test"
        data = self.repl_data["orig_data_test"]
        self.assertTrue(checks.is_orig_order_present(data, self.order_data, order),
                        "Original order number missing: " + data["order_number"])

    def test_partiality(self):
        """

        """
        #Establish partiality
        # data["partiality"] =_get_partiality(repl_data[order]["order_lines"], orig_order_data[order]["order_lines"])


    # #Check 2: Original order is invalid
    # orig_order_valid_str = checks.get_orig_order_validity_str(data)
    # if orig_order_valid_str != "":
    #     data["status"] = "Dirty"
    #     data["detail"] = "Original order is " + orig_order_valid_str
    #     continue

    # #Check 3: If order was returned
    # if order in returns_data:
    #     date = returns_data[order]["date"]
    #     reason = date = returns_data[order]["reason"]
    #     data["status"] = "Dirty"
    #     data["detail"] = "Order returned on " + date + ". Reason: " + reason
    #     continue

    # #Check 4: Check for the special case of 80921777,
    # if order == 80921777:
    #     data["status"] = "Unknown"
    #     data["detail"] = "Original order data masked: 80921777"
    #     continue

    # #Check 5: Check if replacement was sent within the config data
    # days_between_orig_and_repl = checks.get_date_diff(data, orig_order_data[order])
    # if days_between_orig_and_repl > cutoff_day_count:
    #     data["status"] = "Dirty"
    #     data["detail"] = "Orders placed too far apart: " + days_between_orig_and_repl + "/" + cutoff_day_count
    #     continue

    # #Check 6: Check if the addresses of the two orders are the same
    # address_diff_str = checks.get_address_diff_str(data, orig_order_data[order])
    # if address_diff_str != "":
    #     data["status"] = "Dirty"
    #     data["detail"] = "Address data inconsistency: " + address_diff_str
    #     continue

# #Check 7: Perform single item replacement checks, as appropriate
# single_item_test_str = checks.get_single_item_repl_str(repl_data, repl_removal_rules_data)
# if single_item_test_str != "":
#     data["status"] = "Dirty"
#     data["detail"] = "Order content: " + single_item_test_str
#     continue
#
# #Check 8: Check SKU bundles & promotions
# bundle_test_str = checks.get_sku_bundle_str(repl_data)
# if bundle_test_str != "":
#     data["status"] = "Dirty"
#     data["detail"] = "SKU Bundle: " + single_item_test_str
#     continue
#
# #Check 9: Check other promo SKUs
# exception_sku_test_str = checks.get_exception_sku_str(repl_data, repl_removal_rules_data)
# if exception_sku_test_str != "":
#     data["status"] = "Dirty"
#     data["detail"] = "Exception SKU-only Order:" + exception_sku_test_str
#     continue
#
# data["status"] = "Clean"
# data["detail"] = ""

if __name__ == '__main__':
    unittest.main()
