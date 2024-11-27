from mlxtend.frequent_patterns import apriori, association_rules

def task_2(df):
    # ****   TASK 2    ****
    frq_items = apriori(df, min_support=0.3, use_colnames=True, verbose=1)
    frq_items.sort_values(['support'], ascending=[False], inplace=True)
    print(frq_items)

    rules = association_rules(frq_items, metric='lift', min_threshold=.6)
    # rules.sort_values(['confidence'], ascending=[False], inplace=True)
    print(rules)