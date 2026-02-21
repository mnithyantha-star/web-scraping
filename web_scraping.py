import requests
from bs4 import BeautifulSoup
import csv

# Website URL (practice site)
url = "https://books.toscrape.com/"

# Get webpage
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Find all books
books = soup.find_all("article", class_="product_pod")

# Create CSV file
with open("products.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Price", "Rating"])  # Header

    for book in books:
        name = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        rating = book.p["class"][1]   # Rating word (One, Two, Three...)

        writer.writerow([name, price, rating])

print("Data saved to products.csv")