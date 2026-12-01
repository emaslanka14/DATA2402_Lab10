import pandas as pd

def task1_load_explore():

    prices_df = pd.read_csv('prices.csv')
    trades_df = pd.read_csv('trades.csv')

    prices_first_five = prices_df.head(5)
    trade_first_five = trades_df.head(5)

    prices_info = print(prices_df.info, prices_df.dtypes)
    trades_info = print(trades_df.info, trades_df.dtypes)

    prices_nan = print(prices_df.isna().sum())
    trades_nan = print(trades_df.isna().sum())
    
    common_cols = prices_df.columns.intersection(trades_df.columns)

    return prices_df, trades_df


def task2_group_trades(df):
    trades_grouped = df.groupby(['stock'])

    


