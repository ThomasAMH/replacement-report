import pandas as pd
from pathlib import Path
import json


def single_item_handler(json_file_path, file_name):
    print("Preparing single item lists")
    sku_counts = {}
    with open(Path(json_file_path), "r", encoding="utf-8-sig") as f:
        repl_data = json.load(f)

    for data in repl_data.values():
        if data.get("partiality", "") == "single item":
            for sku, count in data["repl_products"].items():
                if sku not in sku_counts.keys():
                    sku_counts.update({sku: 0})
                sku_counts[sku] += int(count)

        skus = list(sku_counts.keys())
        counts = list(sku_counts.values())
        total = sum(counts)
        percents = [f"{((x/total)*100):.2f}%" for x in counts]
        dict = {"skus": skus,
                "counts": counts,
                "percents": percents}
        df = pd.DataFrame.from_dict(dict)

        output_path = Path(f"./Completed Reports/{file_name}.csv")
        df.sort_values(by="counts",ascending=False).to_csv(output_path,index=False)

    print(f"{file_name}.csv created")


if __name__ == "__main__":
    single_item_handler("./program_data/repl_data_dict.json","clean_sirs")
    single_item_handler("./program_data/repl_data_dirty.json","dirty_sirs")