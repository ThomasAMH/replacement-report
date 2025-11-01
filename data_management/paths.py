from pathlib import Path
import platform

download_dir = Path.home() / 'Downloads'

# Config data paths
COUNTRY_CONFIG_PATH = Path("./config/country_config.json")
REPL_REMOVAL_RULES_CONFIG_PATH = Path("./config/repl_removal_rules.json")
RETURN_FILE_HEADERS_CONFIG_PATH = Path("./config/return_files_headers.json")

# Output Needed Data Paths
NEEDED_ORIG_ORDERS_PATH = download_dir / "Needed Orig Order Nums.txt"
NEEDED_ORDER_LINES_PATH = download_dir / "Needed Order Lines.txt"

# Program data paths
READ_REPL_DATA_JSON_PATH = Path("./program_data/read_data/read_repl_data.json")
READ_ORIG_ORDER_DATA_JSON_PATH = Path("./program_data/read_data/read_orig_order_data.json")
READ_ORDER_LINES_JSON_PATH = Path("./program_data/read_data/read_order_lines_data.json")
READ_RETURNS_DATA_PATH = Path("./program_data/read_data/returns_data.json")

MASTER_REPL_DATA_PATH = Path("./program_data/persistent_data/repl_data_master.json")
MASTER_ORDER_DATA_PATH = Path("./program_data/persistent_data/orig_order_data_master.json")
MASTER_RETURNS_DATA_PATH = Path("./program_data/persistent_data/returns_data_master.json")

# Input data processing paths
ORDER_DATA_DIR =  Path("./input_data/order_data/")
REPL_DATA_DIR =  Path("./input_data/repl_data/")

READ_DATA_DIR = Path("./input_data/read_data/")

ORDER_LINES_DIR = Path("./input_data/order_lines_data/")

MERCURY_DATA_DIR = Path("./input_data/returns_data/mercury_data/")
RADIAL_UD_DATA_DIR = Path("./input_data/returns_data/radial_ud_data/")

# Report paths
PREP_REPL_DATA_REPORT_PATH = download_dir / "repl_data_report.csv"
PREP_ORDER_LINES_REPORT_PATH = download_dir / "repl_lines_report.csv"
SKU_REPORT_PATH = download_dir / "sku_report.csv"
REPL_REMOVAL_RULES_REPORT_PATH = download_dir / "repl_removal_rules.csv"

# Test paths
TEST_ORDER_DATA_DIR = Path("./tests/test_data/orig_order_files/")
TEST_REPL_DATA_DIR = Path("./tests/test_data/repl_data_files/")
TEST_ORDER_LINES_DIR = Path("./tests/test_data/order_lines_files/")
TEST_RETURNS_DATA_DIR = Path("./tests/test_data/return_files/")

TEST_READ_REPL_DATA_JSON_PATH = Path("./tests/test_data/test_program_data/read_repl_data.json")
TEST_READ_ORIG_ORDER_DATA_JSON_PATH = Path("./tests/test_data/test_program_data/read_orig_order_data.json")
TEST_READ_ORDER_LINES_JSON_PATH = Path("./tests/test_data/test_program_data/read_order_lines_data.json")
TEST_READ_RETURNS_DATA_PATH = Path("./tests/test_data/test_program_data/returns_data.json")

PREP_TEST_REPL_DATA_REPORT_PATH = Path("./tests/test_results/repl_report_results.csv")
PREP_TEST_ORDER_LINES_REPORT_PATH = Path("./tests/test_results/order_lines_report_results.csv")
