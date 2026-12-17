# Apriori-Stocks

## Implementation
The data from the original dataset was cleaned using methods I built to process the data previously in [this project](https://github.com/Victor-Lockwood/bplus-tree).  Anything with missing or malformed data was thrown away.  In this implementation, the cleaned data was pulled into the program, and then processed further by rounding all floating point values to 2 decimal places, then dropping any duplicates (ignoring the market ID column).  From there, an extra column is added, with a True/False value for whether or not the adjusted close was greater than the day’s open for that row. The data frame is then pivoted, partially using instructions from here for preparation to use a library that I did not use, as well as various online searches to handle my specific case; I did not need to do any aggregation, so I simply pivoted the table, setting the index to number_date, the columns to the ticker values, and the values set to the positive_return column.  Any NaN values are filled with 0s. 
	
To calculate the frequent 1 itemset, I sum up the columns (tickers), then divide the results by the number of transactions.  If the threshold is greater than or equal to the specified threshold, it is added to the frequent itemset list.  The individual items in this set are then used to make a sorted list of candidate itemsets for the frequent 2 item set.  This is used as the “current” item set  The initial k (number of items in an item set) is then set to two, and the main loop is started.  The current item set is then set again by calculating the support of the 2 item set.  The support calculation is accomplished by taking each combination, finding the number of times the columns in the dataframe are all true, and dividing that by the number of transactions.  If the support meets the threshold, the itemset is added to the final list.  k is incremented and new combinations for the k candidates are created, by taking the k-1 itemset and merging the combinations that start with the first 0 through k-1 entries are the same (eg. {AB} and {AC} merge to create {ABC}).  This continues until no more itemsets meeting threshold requirements can be created.

Association rules are generated using the full list of frequent itemsets, the original dataframe and the confidence threshold.  Each itemset is run through.  If it’s of size 1, it gets skipped.  Otherwise, combinations of the same size of its itemset are generated using those elements.  Each combination is looped through, the antecedent starting as all except the last element and the consequent as the last element.  While there is something in the antecedent list and the last generated confidence meets the specified threshold, the confidence value is calculated by taking the number of occurrences of the full itemset (ie. antecedent and consequent), calculated the same way as before for the support, and dividing that by the number of occurrences of just the antecedent.  Lift is calculated by taking that calculation and dividing it by the support of the antecedent.  The rule entry is added to the final list so long as the confidence meets the threshold.  The last element of the antecedent is then popped and added to the consequent.  The final frequency list and rule list are written to a file.

## Code References
A myriad of sources were used for figuring out various ways to accomplish tasks (summing in dataframes, checking if multiple columns equal a specific value), but the substantial ones are listed here:

Code was implemented [this way](https://python.plainenglish.io/pioneering-portfolio-management-with-market-basket-analysis-and-the-apriori-algorithm-96530e75755c), then significantly modified to make better use of dataframes (the code in this link uses a brute-force approach to handle a smaller dataset).  Other references are [here](https://www.ibm.com/topics/apriori-algorithm) and [here](https://developer.ibm.com/tutorials/awb-implementing-apriori-algorithm-python/).

Google’s AI was actually surprisingly helpful for generating smaller bits of code (eg. showing how to rotate a list using deque).  Only for the smaller bits though!


## Usage
Data is from [here](https://www.kaggle.com/datasets/paultimothymooney/stock-market-data) cleaned using methods I built to process the data previously over in [this repo](https://github.com/Victor-Lockwood/bplus-tree).

The main script is `main.py` and expects data to be in the path `stock_data/<market ID>.csv`.  The expected market IDs are `forbes2000`, `nasdaq`, `nyse` and `sp500`.  Run [this](https://github.com/Victor-Lockwood/bplus-tree) code with the dataset specified there to get the cleaned CSVs.

Outputs are saved in the root directory as `.txt` files.

Memory monitoring: `watch -n 5 free -m`
