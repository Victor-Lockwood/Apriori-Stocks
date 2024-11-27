import os

import numpy as np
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

df["positive_return"] = df["adjusted_close"] > df["open"]
# print(df.columns)
# print("Shape: {}".format(df.shape))

#print(df.head(4).to_string())

#print(df.info)

# Group by date, extract the date keys
# date_groups = df.groupby(df.number_date, sort=False)
# keys = [key for key, _ in date_groups]

# date_groups = df.groupby([df.number_date, df.ticker])['open'].sum() # , sort=False
# date_groups = date_groups.unstack().reset_index()
# date_groups.set_index('number_date')
# print(date_groups.head())

new_frame = df.pivot_table(index='number_date', columns='ticker', values='positive_return')
print(new_frame.shape)
print(new_frame.head())

# Dump em
# print("Dates size: {}".format(len(keys)))
# # print("Dates: {}".format(keys))
#
# first_group = date_groups.get_group(keys[0])
#
# print("Max group: {}".format(date_groups.max()))
# Debug statement - returns true
# print(pd.Series(keys).is_monotonic_increasing)

# sizes = df.groupby(df.number_date).size

# print(np.mean(sizes))