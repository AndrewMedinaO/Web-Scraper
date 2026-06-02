from bs4 import BeautifulSoup

import requests
import csv
import time

AllTheBooks=[]


#base url
url = "https://books.toscrape.com/catalogue/page-1.html"


#recursive function
def PageScrape(nexturl):
    #Error handling to not flood site
    try:
        PageToScrape = requests.get(nexturl)
        PageToScrape.raise_for_status()
    except:
        print(f"{nexturl} cannot be accessed.")
        return
    #Space out requests
    time.sleep(.02)
    soup = BeautifulSoup(PageToScrape.text, "html.parser")
    #Books wrapper
    Books =soup.select("article.product_pod")

    print(nexturl)
#Grab the books in the wrapper, the their, title, price, rating, append to list as dict
    for Book in Books:
        title = Book.select_one("h3 a").get("title")
        
        price = Book.select_one("p.price_color").get_text()
        
        
        rating = Book.select_one("p.star-rating").get("class")[1]
        #Dict append
        AllTheBooks.append({"Title": title, "Price": price, "Rating": rating})


    NextButton = soup.select_one("li.next a")
    #NoneType Error Handling
    if NextButton is None:
        return          
    NextUrlNew = NextButton.get("href")
    #Recursion
    PageScrape(f"https://books.toscrape.com/catalogue/{NextUrlNew}")
    
PageScrape(url)
#Create the csv file
with open("books.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["Title", "Price", "Rating"])
    w.writeheader()
    w.writerows(AllTheBooks)



print(AllTheBooks)