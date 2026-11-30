
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

# Website URL
base_url = "https://books.toscrape.com/catalogue/page-{}.html"

# Headers
headers = {
    "User-Agent": "Mozilla/5.0"
}

# Empty list for storing data
books_data = []

# Scrape all 50 pages
for page in range(1, 51):

    url = base_url.format(page)

    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.find_all("article", class_="product_pod")

        for book in books:

            # Extract book name
            name = book.h3.a["title"]

            # Extract price
            price = book.find(
           "p", class_="price_color"
          ).get_text(strip=True)
            price = price.replace("£", "").replace("Â", "")
            price = float(price)
            # Extract availability
            availability = book.find(
                "p", class_="instock availability"
            ).text.strip()

            # Extract rating
            rating = book.p["class"][1]

            # Store data
            books_data.append({
                "Book Name": name,
                "Price": price,
                "Availability": availability,
                "Rating": rating
            })

        print(f"Page {page} scraped successfully")

        time.sleep(0.5)

    except requests.exceptions.RequestException as e:
        print(f"Error on page {page}: {e}")

# Convert data into DataFrame
df = pd.DataFrame(books_data)

# Remove duplicate records
# Remove duplicate books
df = df.drop_duplicates(subset=["Book Name"])

# Convert price to numeric
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# Save data
df.to_csv("scraped_data.csv", index=False)

# Display results
print("\nWeb Scraping Completed!")
print("Total Books:", len(df))

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nRating Distribution:")
print(df["Rating"].value_counts())

print("\nAverage Book Price:")
print(df["Price"].mean())

print("\nData saved to scraped_data.csv")
