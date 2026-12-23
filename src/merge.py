import pandas as pd
orders = pd.read_csv("data/raw/olist_orders_dataset.csv")
customers = pd.read_csv("data/raw/olist_customers_dataset.csv")
order_items = pd.read_csv("data/raw/olist_order_items_dataset.csv")
orders_customers = orders.merge(customers,on="customer_id", how="left")
#print(orders_customers.head())
#print(orders_customers.shape)
#print(orders_customers.columns)
#orders_customers.info()
analysis =order_items.merge(orders_customers, on="order_id", how="left")
#print(order_items.shape)
#print(analysis.shape)
#print(analysis.columns)
#print(analysis[["customer_id","customer_state"]].isna().sum())
analysis["item_total"] =(analysis["price"]+analysis["freight_value"])
print(analysis[["price","freight_value","item_total"]].sum())

state_gmv = analysis.groupby("customer_state")["price"].sum().sort_values(ascending=False)
print(state_gmv.head(10))

state_gmv_share =(state_gmv/state_gmv.sum()*100)
print(state_gmv_share.head(10).round(2))

state_orders = analysis.groupby("customer_state")["order_id"].nunique().sort_values(ascending=False)
print(state_orders.head(10))

state_aov = (state_gmv/state_orders).sort_values(ascending=False)
print(state_aov.head(10).round(2))

overall_aov = (analysis["price"].sum()/analysis["order_id"].nunique())
print(overall_aov.round(2))