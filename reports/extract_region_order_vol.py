import csv
from pathlib import Path
import json
import datetime as dt

"""
Extract the order volumes from all regions in DataExtract data
into a csv with the following headers:
Country	Area	Order Volume	Period

This is not used often, as the data regarding order volume comes from the warehouses

"""


def main():
    json_path = Path("./Replacement_Cleaner/program_data/order_data_dict.json")
    with open(json_path, encoding="utf-8-sig", newline='') as json_file:
        json_data = json.load(json_file)

    return_file = Path("./Replacement_Cleaner/Completed Reports/reg_vol.csv")

    summary_object = {}
    for order_details in json_data.values():
        invoice_date = dt.date.fromisoformat(order_details["invoice_date"])
        date_stamp = invoice_date.replace(day=1).isoformat()

        region = order_details["region"]
        country = order_details["country"]

        if country not in summary_object.keys():
            summary_object.update({country: {}})

        if region not in summary_object[country].keys():
            summary_object[country].update({region: {}})

        if date_stamp not in summary_object[country][region].keys():
            summary_object[country][region].update({date_stamp: 0})

        summary_object[country][region][date_stamp] = \
            summary_object[country][region][date_stamp] + 1

    with open(return_file, mode="w", encoding="utf-8-sig", newline='')\
       as return_file:
        return_file.write("Country;Area;Order Volume;Period\n")
        for country, region_dict in summary_object.items():
            for region, date_dict in region_dict.items():
                for date_stamp, count in date_dict.items():
                    return_file.write(f"{country};{region};"
                                      f"{date_stamp};{count}\n")


if __name__ == "__main__":
    main()
    print(f"Execution complete")
