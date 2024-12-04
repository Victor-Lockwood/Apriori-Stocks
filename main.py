import itertools
import os
from datetime import datetime
import pandas as pd

from helper_functions import apriori, association_rules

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

# Tutorial code from here: https://python.plainenglish.io/pioneering-portfolio-management-with-market-basket-analysis-and-the-apriori-algorithm-96530e75755c

# If we restructure the original frame and process that we can actually get the frequent-1 item sets quicker than the tutorial by
# pivoting and doing a sum on the old frame.  Doing this now means we can knock out a lot of unnecessary processing of items that aren't frequent later.
# The longest part of this is converting the 0s and 1s to Trues and Falses.  We probably don't actually need to do that.

# Add in a new column that lets us know if there was a positive return for that day
df["positive_return"] = df["adjusted_close"] > df["open"]

# Pivot the table - our index is the numerical date, our tickers are now columns, and the values are the positive return column's values
df = df.pivot_table(index='number_date', columns='ticker', values='positive_return')
# Fill any NaNs as 0s
df.fillna(0, inplace=True)
# Change to True and False values
#df = df.map(is_pos_return)

support_threshold = .32
frequent_item_sets = apriori(df, support_threshold)

item_set_file = open(f"itemset-{100*support_threshold}-" + datetime.now().strftime("%m-%d-%Y-%H%M%S") + ".txt", "w")
for item_set in frequent_item_sets:
    print(item_set)
    item_set_file.write(str(item_set) + "\n")

item_set_file.close()

confidence_threshold = .60
rules = association_rules(df, frequent_item_sets, confidence_threshold)

counter = 1

rule_file = open(f"rules-{100*confidence_threshold}-support-{100*support_threshold}-" + datetime.now().strftime("%m-%d-%Y-%H%M%S") + ".txt", "w")
for rule in rules:
    rule_string = f"Rule {counter}: {rule['antecedent']} -> {rule['consequent']}, confidence: {rule['confidence']}, lift: {rule['lift']}"
    print(rule_string)
    rule_file.write(rule_string + "\n")
    counter+=1
rule_file.close()