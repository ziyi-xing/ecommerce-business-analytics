import pandas as pd
orders = pd.read_csv("data/raw/olist_orders_dataset.csv")

print(orders.head())
print(orders.shape)
print(orders.columns)
(orders.info())
print(orders.isna().sum())
print(orders['order_status'].value_counts())
print(orders.loc[
     orders["order_delivered_customer_date"].isna(),
      "order_status"].value_counts()
     )    