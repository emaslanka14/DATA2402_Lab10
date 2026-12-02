import pandas as pd

def task1_load_explore():
    task1 = dict()

    prices_df = pd.read_csv('prices.csv')
    trades_df = pd.read_csv('trades.csv')
    task1['prices_df'] = prices_df
    task1['trades_df'] = trades_df

    prices_first_five = prices_df.head(5)
    trades_first_five = trades_df.head(5)
    task1['prices_first_five'] = prices_first_five
    task1['trades_first_five'] = trades_first_five

    prices_info = prices_df.info()
    trades_info = trades_df.info()
    prices_dtypes = prices_df.dtypes
    trades_dtypes = trades_df.dtypes
    task1['prices_info'] = prices_info
    task1['trades_info'] = trades_info
    task1['prices_dtypes'] = prices_dtypes
    task1['trades_dtypes'] = trades_dtypes

    prices_nan = prices_df.isna().sum()
    trades_nan = trades_df.isna().sum()
    task1['prices_nan'] = prices_nan
    task1['trades_nan'] = trades_nan
    
    trades_stock = trades_df['stock']
    trade_purchase_date = trades_df['purchase_date']
    prices_stock = prices_df['stock']
    task1['trade_stock'] = trades_stock
    task1['trade_purchase_date'] = trade_purchase_date
    task1['prices_stock'] = prices_stock

    return prices_df, trades_df, task1



def task2_group_trades(df):
    task2 = dict()

    # Part A
    trades_grouped_stock = df.groupby('stock')
    stockgroup_sum = trades_grouped_stock['qty'].sum()
    avg_qty = trades_grouped_stock['qty'].mean()
    trade_count = trades_grouped_stock['trade_id'].count()

    task2['trades_grouped_stock'] = trades_grouped_stock
    task2['stockgroup_sum'] = stockgroup_sum
    task2['avg_qty'] = avg_qty
    task2['trade_count'] = trade_count

    # Part B
    trades_grouped_purchase = df.groupby('purchase_date')
    purchasegroup_sum = trades_grouped_purchase['qty'].sum()
    trade_count_day = trades_grouped_purchase['trade_id'].count()
    trade_avg_qty = trades_grouped_purchase['qty'].mean()

    task2['trades_grouped_purchase'] = trades_grouped_purchase
    task2['purchasegroup_sum'] = purchasegroup_sum
    task2['trade_count_day'] = trade_count_day
    task2['trade_avg_qty'] = trade_avg_qty

    return trades_grouped_stock, trades_grouped_purchase, task2

def task3_group_prices(df):
    task3 = dict()
    
    price_grouped_stock = df.groupby('stock')

    stock_avg_price = price_grouped_stock['price'].mean()

    stock_min_price = price_grouped_stock['price'].min()
    stock_max_price = price_grouped_stock['price'].max()

    multiple_stats = price_grouped_stock['price'].agg(['sum', 'mean', 'min', 'max', 'std'])

    task3['price_grouped_stock'] = price_grouped_stock
    task3['stock_avg_price'] = stock_avg_price
    task3['stock_min_price'] = stock_min_price
    task3['stock_max_price'] = stock_max_price
    task3['multiple_stats'] = multiple_stats

    return task3

def task4_group_multiple_columns(trades_df:pd.DataFrame):
    grouped = trades_df.groupby(['stock', 'purchase_date'])
    result = grouped['qty'].agg(
        total_qty='sum',
        trade_count='count',
        avg_qty='mean'
    )
    return grouped, result


if __name__ == '__main__':
    
    df1, df2, task1 = task1_load_explore()

    trades_grouped_stock, trades_grouped_purchase, task2 = task2_group_trades(df2)

    task3 = task3_group_prices(df1)

    






    

    






