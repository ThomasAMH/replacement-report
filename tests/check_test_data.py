import reports.sku_report
from data_management import csv_handler
from data_management import json_handler
from helpers import prepare_needed_data
from helpers import helpers
from helpers import categorize_data
from reports import sku_report
from reports import export_repl_data

csv_handler.read_test_repl_csvs()
csv_handler.read_test_orig_order_csvs()
csv_handler.read_test_return_csvs()

csv_handler.test_item_line_csvs_to_json()
helpers.test_add_order_lines()

categorize_data.categorize_test_data()

export_repl_data.export_test_repl_data()