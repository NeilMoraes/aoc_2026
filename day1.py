import pandas as pd

from utils import import_data

if __name__ == "__main__":
    # Load the data from the text file
    data = import_data("data/day1.txt")

    # Get 3 most common values in the data
    df = pd.Series(data).astype(int).value_counts()

    # Multiply top 3 indexes
    result = pd.Series(df.index[:3]).prod()

    print(result)
