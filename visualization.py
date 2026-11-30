import pandas as pd
import matplotlib.pyplot as plt

# Load scraped data
df = pd.read_csv("scraped_data.csv")

# Convert price to numeric
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# 1. Top 10 Expensive Books
top_books = df.nlargest(10, "Price")

plt.figure(figsize=(12, 6))

plt.bar(top_books["Book Name"], top_books["Price"])

plt.title("Top 10 Most Expensive Books")
plt.xlabel("Book Name")
plt.ylabel("Price (£)")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig("top_10_expensive_books.png")

plt.show()


# 2. Rating Distribution
rating_counts = df["Rating"].value_counts()

plt.figure(figsize=(8, 5))

plt.bar(rating_counts.index, rating_counts.values)

plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")

plt.tight_layout()

plt.savefig("rating_distribution.png")

plt.show()


# 3. Price Analysis
print("Total Books:", len(df))

print("Average Price:", round(df["Price"].mean(), 2))

print("Maximum Price:", df["Price"].max())

print("Minimum Price:", df["Price"].min())

print("\nRating Distribution:")
print(rating_counts)
# 2. Rating Distribution

rating_counts = df["Rating"].value_counts()

plt.figure(figsize=(8, 5))

plt.bar(rating_counts.index, rating_counts.values)

plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")

plt.tight_layout()

plt.savefig("rating_distribution.png")

plt.show()