import requests

from bs4 import BeautifulSoup as BS

response = requests.get("https://kun.uz/news/category/texnologiya")

yangiliklar = BS(response.content, "html.parser")

news_title = yangiliklar.find_all("h3")

for images in yangiliklar.find_all("img"):
    
    with open("images.txt", "a") as f:
            f.write(images.get('src') + "\n")

for linklar in yangiliklar.find_all('a', {"class": "news-page__item"}):

    with open("news_link.txt", "a") as f:
            f.write(linklar.get('href') + "\n")


for h3 in news_title:
    with open("news_titles.txt", "a") as f:
        f.write(h3.get_text() + "\n")


