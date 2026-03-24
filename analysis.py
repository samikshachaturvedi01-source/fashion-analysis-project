import pandas as pd

df = pd.read_csv("fashion_data.csv")

print(df.head())
print(df.shape)
print(df.columns)
print(df.info())
#average price 
print("Average Price:", df['price'].mean())
#Max Price
print("Max Price:", df['price'].max())
#Min Price
print("min Price", df['price'].min())
#Discount Analysis
print("average discount:", df['discount'].mean())
#Top Sellers
print(df['seller'].value_counts().head(10))
print("Average Rating:", df['rating'].mean())
#Top Rated products
top_rated = df.sort_values(by='rating', ascending=False).head(5)
print(top_rated[['name', 'rating', 'price']])
import matplotlib.pyplot as plt

top_sellers = df['seller'].value_counts().head(10)

top_sellers.plot(kind='bar')
plt.title("Top 10 sellers")
plt.xlabel("Seller")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.show()

df['price'].plot(kind='hist')
plt.title("Price Distribution")
plt.xlabel("Price")
plt.show()

plt.scatter(df['price'],df['rating'])
plt.xlabel("Price")
plt.ylabel("Rating")
plt.title("Price vs Rating")
plt.show()
small_df=df.head(10000)
small_df.to_csv("fashion_small.csv", index=False)
print("Small file created!")
