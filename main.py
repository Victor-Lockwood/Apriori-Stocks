import itertools
import os

import numpy as np
import pandas as pd

from helper_functions import apriori, apriori_tutorial

from task_2 import task_2


tutorial = False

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

if tutorial:
    print("*** TUTORIAL APRIORI ***")

    transactions = []

    for date, group in df.groupby('number_date'):
        # Turn each group array into lists of only the tickers that sold on that day
        purchased = group[group['adjusted_close'] > group['open']]['ticker'].tolist()

        # Makes sure that if nothing was purchased on a given day, it doesn't get added
        if purchased:
            transactions.append(purchased)

    frequent_item_sets_tutorial = apriori_tutorial(transactions, 0.3)
    for item_set in frequent_item_sets_tutorial:
        print(item_set)

else:
    frequent_item_sets = apriori(df, 0.3)

    for item_set in frequent_item_sets:
        print(item_set)