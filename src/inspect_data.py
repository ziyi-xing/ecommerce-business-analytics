import pandas as pd
orders = pd.read_csv("data/raw/olist_orders_dataset.csv")

#print(orders.head())
#print(orders.shape)
#print(orders.columns)
#print(orders.isna().sum())
#print(orders['order_status'].value_counts())
#print(orders.loc[
     #orders["order_delivered_customer_date"].isna(),
      #"order_status"].value_counts()
     ##)    
orders["order_delivered_customer_date"]=pd.to_datetime(orders["order_delivered_customer_date"])
orders["order_purchase_timestamp"]=pd.to_datetime(orders["order_purchase_timestamp"])
orders.info()
orders["delivery_days"]=(orders["order_delivered_customer_date"]-orders["order_purchase_timestamp"]).dt.days
print(orders["delivery_days"].describe())
print((orders["delivery_days"]>60).sum())
print(orders.nlargest(5, "delivery_days")[["order_id","order_status","order_purchase_timestamp",
                                           "order_delivered_customer_date","delivery_days"]])