import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


df = pd.read_csv('./pizza_sales.csv')


category_sales = df.groupby('pizza_category')['total_price'].sum().reset_index()


labels = [f'{cat}\n${price:,.0f}' for cat, price in zip(category_sales['pizza_category'], category_sales['total_price'])]

plt.pie(category_sales['total_price'], 
        labels=labels,
        autopct='%.0f%%')
plt.title('Pizza Categories')
plt.show()



