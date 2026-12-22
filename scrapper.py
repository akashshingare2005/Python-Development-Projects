
import requests
import csv
from bs4 import BeautifulSoup

url = "https://news.ycombinator.com/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers, timeout=20)

if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    articles = soup.select("tr.athing")

    news_data = []

    for article in articles:
        title_tag = article.select_one(".titleline > a")

        if title_tag:
            title = title_tag.get_text(strip=True)
            link = title_tag.get("href")

            news_data.append([title, link])

    print("Total articles scraped:", len(news_data))

    for i, news in enumerate(news_data, 1):
        print("\nArticle:", i)
        print("Title:", news[0])
        print("Link:", news[1])

    with open("news_data.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Title", "Link"])
        writer.writerows(news_data)

    print("\nData saved successfully in news_data.csv")

else:
    print("Failed to fetch website:", response.status_code)
