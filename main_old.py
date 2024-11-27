import itertools
import os

import numpy as np
import pandas as pd

from multiprocessing import Process, Manager

from task_2 import task_2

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

# print(new_frame)
#
# columns = ['A', 'AAL', 'YUM']
# k_3 = [True, True, True]
# print(len(new_frame.loc[(new_frame['A'] == True) & (new_frame['AAL'] == True) & (new_frame['YUM'] == True)]))
#
# # Thanks to Google AI overview for this...
# print((new_frame[columns] == k_3).all(axis=1).sum())



# 1 -   Get list of columns (tickers) as our item set, then generate the frequent 1 item set
manager = Manager()

total_transactions = len(new_frame)

threshold = 0.3 * total_transactions

# All available items
item_set = new_frame.columns

# Gives us back our frequent 1 item set
frequent_1_item_set = np.sum(new_frame, axis=0) # Sum up the occurrences - False sums to 0, True sums to 1
frequent_1_item_set = frequent_1_item_set[frequent_1_item_set > threshold] # Get rid of everything not in the threshold

# 2 -   Find the frequent 2 item set
# Create the combinations
combinations = list(itertools.combinations(frequent_1_item_set.keys(), 2))
k_2 = [True, True]

def processes_combinations(combs, processing_item_set):
    for comb in combs:
        list_comb = comb.tolist()
        freq = (new_frame[list_comb] == k_2).all(axis=1).sum()
        if freq > threshold:
            #print(comb, freq)
            processing_item_set.update({tuple(list_comb): freq.item()})

frequent_2_item_set = manager.dict()
processing_combinations = np.array_split(combinations, 5)
job = [Process(target=processes_combinations, args=(i, frequent_2_item_set)) for i in processing_combinations]

_ = [p.start() for p in job]
_ = [p.join() for p in job]

# Sort it all
frequent_2_item_set = manager.dict(sorted(frequent_2_item_set.items()))
print(frequent_2_item_set)

# Call task 2 methods
# task_2(new_frame)
