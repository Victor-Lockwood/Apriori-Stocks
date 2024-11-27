import itertools
import os

import numpy as np
import pandas as pd

from helper_functions import apriori

from task_2 import task_2

# Folder for the CSVs
csv_folder = os.path.curdir + "/stock_data/"

csv_list = [
                csv_folder + 'forbes2000.csv',
                csv_folder + 'nasdaq.csv',
                csv_folder + 'nyse.csv',
                csv_folder + 'sp500.csv'
           ]

# Load them in
df = pd.concat(map(pd.read_csv, csv_list))


# Round the decimal places in float values to 2 places, knock out duplicates
df = df.round(2)
#TODO: I don't think the sort is actually necessary
df.sort_values(by=['number_date', 'ticker', 'marketID'], inplace=True)
df.drop_duplicates(subset=df.columns.difference(['marketID']), inplace=True)
df.reset_index(drop=True, inplace=True)

transactions = []

for date, group in df.groupby('number_date'):
    purchased = group[group['adjusted_close'] > group['open']]['ticker'].tolist()
    if purchased:
        transactions.append(purchased)


frequent_item_sets = apriori(transactions, 0.3)

for item_set in frequent_item_sets:
    print(item_set)