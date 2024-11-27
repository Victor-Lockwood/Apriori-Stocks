import os

import numpy as np
import pandas as pd

from task_2 import task_2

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

# Use this to appropriately map data in the pivoted table
def is_pos_return(x):
    if x <= 0:
        return False
    else:
        return True

# Load them in
df = pd.concat(map(pd.read_csv, csv_list))


# Round the decimal places in float values to 2 places, knock out duplicates
df = df.round(2)
#TODO: I don't think the sort is actually necessary
df.sort_values(by=['number_date', 'ticker', 'marketID'], inplace=True)
df.drop_duplicates(subset=df.columns.difference(['marketID']), inplace=True)
df.reset_index(drop=True, inplace=True)

df["positive_return"] = df["adjusted_close"] > df["open"]

# Reshape the data - only include the information we need and pivot it
new_frame = df.pivot_table(index='number_date', columns='ticker', values='positive_return')
new_frame.fillna(0, inplace=True)
new_frame = new_frame.map(is_pos_return)

# Call task 2 methods
# task_2(new_frame)
