import requests

from bs4 import BeautifulSoup


def news():
    
    r = requests.get("https://kun.uz/news/2025/04/09/olimlar-10-ming-yil-avval-qirilib-ketgan-vahshiy-borini-tiriltirganini-davo-qilmoqda-ammo-bunga-ishonsa-boladimi")

    soup = BeautifulSoup(r.content, "html.parser")

    div = soup.find("div", {'class': "news-inner__content-page"})

 
    return div.get_text()


if __name__ == "__main__":
    print(type(news()))
    print(news())
