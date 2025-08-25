import pandas as pd
from program import Data


def main():
    df = Data(pd.read_csv('var1.csv'))
    df.similar_count()
    df.divide()
    ~df
    


if __name__ == "__main__":
    main()