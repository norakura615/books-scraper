import requests
from bs4 import BeautifulSoup
import csv

books = []

for page in range(1, 51):  # 1〜50ページ
    if page == 1:
        url = "http://books.toscrape.com/"
    else:
        url = f"http://books.toscrape.com/catalogue/page-{page}.html"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")


    for book in soup.select("article.product_pod"):
        title = book.select_one("h3 a")["title"]
        price = book.select_one(".price_color").text
        rating = book.select_one("p.star-rating")["class"][1]
        books.append([title, price, rating])

with open("books.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["タイトル", "価格", "評価"])
    writer.writerows(books)

print(f"{len(books)}件取得しました")