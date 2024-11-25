import os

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
df.sort_values(by=['number_date', 'ticker', 'marketID'], inplace=True)
df.drop_duplicates(subset=df.columns.difference(['marketID']), inplace=True)
df.reset_index(drop=True, inplace=True)

print(df.columns)
print("Shape: {}".format(df.shape))

print(df.head(4).to_string())

print(df.info)