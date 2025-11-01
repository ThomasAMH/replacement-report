import reports.sku_report
from data_management import csv_handler
from data_management import json_handler
from helpers import prepare_needed_data
from helpers import helpers
from helpers import categorize_data
from reports import sku_report
from reports import export_repl_data
from reports import export_repl_removal_rules

def main_control_loop():
    menu_string = """
        1. Read repl csv's & get needed original orders
        2. Read orig order data & get needed order lines
        3. Read return csv's
        4. Add order lines
        5. Create SKU Report
        6. Categorize replacements
        7. Export replacement report
        8. Export sku config file
        S. Supplementary functions
        M. Print Menu
    """
    print(menu_string)
    user_input = input("Selection: ")
    while user_input != "q":
        if user_input == "1":
            csv_handler.read_repl_csvs()
            prepare_needed_data.prepare_needed_orig_order_nums()
            print("Ready for original order data")
        elif user_input == "2":
            csv_handler.read_orig_order_csvs()
            prepare_needed_data.prepare_needed_order_lines()
            print("Ready for order lines")
        elif user_input == "3":
            csv_handler.read_return_csvs()
            print("Returns read")
        elif user_input == "4":
            csv_handler.item_line_csvs_to_json()
            helpers.add_order_lines()
            print("Ready for SKU report")
        elif user_input == "5":
            sku_report.prepare_report()
            print("SKU Report Created")
        elif user_input == "6":
            json_handler.combine_read_and_master_repl_data()
            json_handler.combine_read_and_master_orig_order_data()
            categorize_data.categorize_data()
            print("Data categorized, prepared for export")
        elif user_input == "7":
            export_repl_data.export_repl_data()
            print("Data exported")
        elif user_input == "8":
            export_repl_removal_rules.export_repl_removal_rules()
            print("Data exported")
        elif user_input.lower() == "s":
            supplementary_menu()
            print(menu_string)
        elif user_input.lower() == "m":
            print(menu_string)
        user_input = input("\nSelection: ")

def supplementary_menu():
    menu_string = """
    1. Add original order data to main
    2. Add order lines to main
    Else: return to main menu
    """
    print(menu_string)
    user_input = input("Selection: ")
    if user_input == "1":
        csv_handler.read_orig_order_csvs()
        json_handler.combine_read_and_master_orig_order_data()
        print("Additional data added to master record")
        return
    if user_input == "2":
        csv_handler.item_line_csvs_to_json()
        helpers.update_master_files_with_order_lines()
        print("Additional order lines added to master record")
        return
    return

if __name__ == "__main__":
    print("--Replacement Report Helper--")
    main_control_loop()
