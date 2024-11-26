import os
from unittest.mock import inplace

import pandas as pd

# The following line was for debugging
# pd.options.display.float_format = "{:.18f}".format

# Folder for the CSVs
csv_folder = os.path.curdir + "/stock_data/"

csv_list = [
                csv_folder + 'forbes2000.csv',
                csv_folder + 'nasdaq.csv',
                csv_folder + 'nyse.csv',
                csv_folder + 'sp500.csv'
           ]

# Load them in, sort them, then drop dupes (ignoring market ID)
df = pd.concat(map(pd.read_csv, csv_list))

# TODO: This knocks out a lot of duplicates
df = df.round(2)
df.sort_values(by=['number_date', 'ticker', 'marketID'], inplace=True)
df.drop_duplicates(subset=df.columns.difference(['marketID']), inplace=True)
df.reset_index(drop=True, inplace=True)

print(df.columns)
print("Shape: {}".format(df.shape))

print(df.head(4).to_string())

print(df.info)

# Group by date, extract the date keys
date_groups = df.groupby(df.number_date, sort=False)
keys = [key for key, _ in date_groups]

# Dump em
# print("Dates size: {}".format(len(keys)))
# print("Dates: {}".format(keys))

first_group = date_groups.get_group(keys[0])
print("First group: {}".format(first_group))
# Debug statement - returns true
# print(pd.Series(keys).is_monotonic_increasing)
