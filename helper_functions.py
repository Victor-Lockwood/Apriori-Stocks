"""
Calculate the support of a given item set.

Returns the total number of occurrences / the total number of transactions.
"""
import itertools

import numpy as np


"""
Tutorial code uses calculate_support, but if we use this method - processing via the dataframe - it's much faster.
"""
def process_combinations(df, combs, k, frequent_item_sets, threshold_scale):
    current_items = []

    # Go through our column combinations
    for comb in combs:
        support = calculate_support(df, comb, k)
        if support >= threshold_scale:
            frequent_item_sets.append((comb, support))
            current_items.append(comb)

    return current_items


"""
Calculate the support for a given combination of items.
"""
def calculate_support(df, item_set, k):
    num_rows = df.shape[0]

    freq = calculate_frequency(df, item_set, k)

    return freq / num_rows

"""
Calculate the frequency of an item set in the dataframe.
"""
def calculate_frequency(df, item_set, k):
    if k > 1:
        # Need a value to match against for each column
        val_list = [True] * k

        # Isolate the columns in the dataframe, then count up the rows where they are all true
        freq = (df[list(item_set)] == val_list).all(axis=1).sum()
    else:
        freq = (df[item_set] == True).sum()

    return freq.item()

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
Modified from apriori_tutorial.  Makes use of the dataframe and its available functions to process the data.
"""
def apriori(df, support_threshold):

    num_transactions = df.shape[0]

    print("Calculating item sets of size 1")

    # This works because Trues are treated as 1s and Falses are treated as 0s
    frequent_1_item_set = np.divide(np.sum(df, axis=0), num_transactions)
    frequent_1_item_set = frequent_1_item_set[frequent_1_item_set >= support_threshold]

    frequent_item_sets = []

    for key in frequent_1_item_set.keys():
        frequent_item_sets.append((key , frequent_1_item_set.get(key).item()))

    k = 2

    # Generate the first set of combos of size 2
    # Use the frequent 1 set first instead of pulling the raw item set from transactions - if it's not in the frequent 1 set, it's not gonna be frequent anywhere else
    current_item_sets = sorted(set(itertools.combinations(frequent_1_item_set.keys(), k)))

    # Go forth!
    while current_item_sets:
        print(f"Calculating item sets of size {k}")

        # Use the dataframe for this - it's a lot zippier!
        current_item_sets = process_combinations(df, current_item_sets, k, frequent_item_sets, support_threshold)

        current_item_sets = generate_new_combinations(current_item_sets, k+1)

        k+=1

    return frequent_item_sets


def association_rules(df, frequent_item_sets, confidence_threshold):
    item_sets = list(dict(frequent_item_sets).keys())
    rule_list = []

    for item_set_full in item_sets:
        # If it's a string, it's just one item
        if isinstance(item_set_full, str):
            continue
        else:
            item_set_combinations = sorted(set(itertools.combinations(item_set_full, len(item_set_full))))

            for item_set in item_set_combinations:
                # https://www.ibm.com/topics/apriori-algorithm for some help with calculations
                # Confidence A (antecedent) and b (consequent): occurrences of A and B / occurrences of only A
                antecedent = list(item_set)
                full_occur = calculate_frequency(df, tuple(antecedent), len(antecedent))
                consequent = [antecedent.pop()]
                confidence = 100

                # Previous confidence should be greater than the next generated rule's confidence,
                # so as we go deeper, if we don't make the confidence threshold on a rule, we can move onto the next item set
                while len(antecedent) > 0 and confidence >= confidence_threshold:
                    a_occur = 0

                    if len(antecedent) == 1:
                        a_occur = calculate_frequency(df, antecedent[0], 1)
                        a_support = calculate_support(df, antecedent[0], 1)
                    else:
                        a_occur = calculate_frequency(df, tuple(antecedent), len(antecedent))
                        a_support = calculate_support(df, tuple(antecedent), len(antecedent))

                    confidence = full_occur / a_occur
                    lift = confidence / a_support

                    if confidence >= confidence_threshold:
                        rule_list.append({
                            'antecedent': antecedent.copy(),
                            'consequent': consequent.copy(),
                            'confidence': confidence,
                            "lift": lift
                        })

                    consequent.append(antecedent.pop())

                    #antecedent.pop()

    return rule_list
