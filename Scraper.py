from bs4 import BeautifulSoup

import requests
import csv
PageToScrape = requests.get("https://books.toscrape.com/")
print(PageToScrape.status_code)
soup = BeautifulSoup(PageToScrape.text,"html.parser")
Books =soup.select("article.product_pod")


Ratings = ["One", "Two", "Three", "Four", "Five"]


AllTheBooks=[]

for Book in Books:
    title = Book.select_one("h3 a").get("title")
    
    price = Book.select_one("p.price_color").get_text()
    
    
    rating = Book.select_one("p.star-rating").get("class")[1]
    AllTheBooks.append({"Title": title, "Price": price, "Rating": rating})
    
with open("books.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["Title", "Price", "Rating"])
    w.writeheader()
    w.writerows(AllTheBooks)

print(AllTheBooks)