"""
Calculate the support of a given item set.

Returns the total number of occurrences / the total number of transactions.
"""


def calculate_support(item_set, transactions):
    # For each transaction, if the given item_set is a subset of the transaction, increment the count by 1
    count = sum(1 for transaction in transactions if set(item_set).issubset(transaction))
    return count/len(transactions)


"""
Given previous item sets, create a new combination by adding in items not already in the set.
Return those with a length of k.
"""
def generate_new_combinations(old_combinations, k, items):
    new_combinations = set()

    for combination in old_combinations:
        for item in items:
            if item not in combination:
                candidate = tuple(sorted(set(combination) | { item }))
                if len(candidate) == k:
                    new_combinations.add(candidate)

    return new_combinations

def apriori(transactions, support_threshold):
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

        current_item_sets = generate_new_combinations(current_item_sets, k+1, first_sets)
        k+=1

    return frequent_item_sets