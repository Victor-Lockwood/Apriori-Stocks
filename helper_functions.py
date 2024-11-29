"""
Calculate the support of a given item set.

Returns the total number of occurrences / the total number of transactions.
"""
import itertools

import numpy as np


def calculate_support(item_set, transactions):
    # For each transaction, if the given item_set is a subset of the transaction, increment the count by 1
    count = sum(1 for transaction in transactions if set(item_set).issubset(transaction))
    return count/len(transactions)


"""
Given previous item sets, create a new combination by adding in items not already in the set.
Return those with a length of k.
"""
def generate_new_combinations_tutorial(old_combinations, k, items):
    new_combinations = set()

    for combination in old_combinations:
        for item in items:
            if item not in combination:
                candidate = tuple(sorted(set(combination) | { item }))
                if len(candidate) == k:
                    new_combinations.add(candidate)

    return new_combinations

"""
Given the previous item set of length k-1, generate new sets of length k by combining sets where items 0 - (k-2) match.
This throws out a lot of extra/unnecessary items.  This is the Fk-1 x Fk-2 pattern.

Only works if k-2 >= 0 (eg. used for k=3 and above).
"""
def generate_new_combinations(old_combinations, k):
    new_combinations = set()

    if (k - 2) <= 0:
        print("Invalid k for this function")
        return new_combinations

    for i in range(len(old_combinations)):
        current_set = list(old_combinations)[i]
        for j in range(i+1, len(old_combinations)):
            compare_set = list(old_combinations)[j]
            if current_set[:(k-2)] == compare_set[:(k-2)]:
                new_combinations.add(tuple(sorted(set(current_set).union(set(compare_set)))))

    return sorted(new_combinations)

# Use this to appropriately map data in the pivoted table
def is_pos_return(x):
    if x <= 0:
        return False
    else:
        return True

"""
Modified from apriori_tutorial
"""
def apriori(df, transactions, support_threshold):
    num_transactions = len(transactions)

    # While we have the transactions processed already, if we restructure the original frame and process that we can actually get the frequent-1 item sets quicker by
    # pivoting and doing a sum on the old frame.  Doing this now means we can knock out a lot of unnecessary processing of items that aren't frequent later

    # Add in a new column that lets us know if there was a positive return for that day
    df["positive_return"] = df["adjusted_close"] > df["open"]

    # Pivot the table - our index is the numerical date, our tickers are now columns, and the values are the positive return column's values
    df = df.pivot_table(index='number_date', columns='ticker', values='positive_return')
    # Fill any NaNs as 0s
    df.fillna(0, inplace=True)
    # Change to True and False values
    df = df.map(is_pos_return)

    # This works because Trues are treated as 1s and Falses are treated as 0s
    frequent_1_item_set = np.divide(np.sum(df, axis=0), num_transactions)
    frequent_1_item_set = frequent_1_item_set[frequent_1_item_set > support_threshold]

    #TODO: It's a bit stickier to do this for multiple columns, but I might be able to use my old code in main_old.py

    # Crunched up for loop - our initial list is a list of sets of individual items
    # Use this instead of pulling the raw item set from transactions - if it's not in the frequent 1 set, it's not gonna be frequent anywhere else
    current_item_sets = [{item} for item in frequent_1_item_set.keys()]
    frequent_item_sets = list(current_item_sets)
    k = 2

    # Generate the first set of combos of size 2
    current_item_sets = sorted(set(itertools.combinations(frequent_1_item_set.keys(), k)))

    # Debugging for generating size 3
    #current_item_sets_test_tutorial = generate_new_combinations_tutorial(current_item_sets, k + 1, items)
    #current_item_sets_test_new = generate_new_combinations(current_item_sets, k + 1)

    # Go forth!
    while current_item_sets:
        print(f"Calculating itemsets of size {k}")

        # For each item set in the current list of item sets, make a tuple of that and its calculated support
        item_set_support = [(item_set, calculate_support(item_set, transactions)) for item_set in current_item_sets]

        # Go through the item_sets in our just calculated list of item sets with supports, add in the item set if the support is >= the threshold
        current_item_sets = [item_set for item_set, support in item_set_support if support >= support_threshold]

        frequent_item_sets.extend(current_item_sets)

        # Sorting happens inside generate_new_combinations, so we're alright here
        current_item_sets = generate_new_combinations(current_item_sets, k+1)
        # current_item_sets_test = generate_new_combinations_tutorial(current_item_sets, k + 1, items)
        k+=1

    return frequent_item_sets

"""
Code from the tutorial
"""
def apriori_tutorial(transactions, support_threshold):
    items = set(item for transaction in transactions for item in transaction)
    first_sets = set()
    current_item_sets = [{item} for item in items]
    frequent_item_sets = []
    k = 1

    while current_item_sets:
        print(f"Calculating itemsets of size {k}")
        item_set_support = [(item_set, calculate_support(item_set, transactions)) for item_set in current_item_sets]
        current_item_sets = [item_set for item_set, support in item_set_support if support >= support_threshold]
        frequent_item_sets.extend(current_item_sets)

        # We don't want to generate sets with infrequent items - build off prior sets
        if k == 1:
            first_sets = set(item for current_item_set  in current_item_sets for item in current_item_set)

        current_item_sets = generate_new_combinations_tutorial(current_item_sets, k+1, first_sets)
        k+=1

    return frequent_item_sets