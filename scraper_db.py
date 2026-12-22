
import requests
import mysql.connector
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://news.ycombinator.com/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    response = requests.get(
        url,
        headers=headers,
        timeout=20
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    articles = soup.select("tr.athing")

    news_data = []

    for article in articles:
        title_tag = article.select_one(".titleline > a")

        if title_tag:
            title = title_tag.get_text(strip=True)
            link = urljoin(url, title_tag.get("href", ""))

            news_data.append((title, link))

    print("Total articles scraped:", len(news_data))

    conn = mysql.connector.connect(
        host="localhost",
        port=3006,
        user="root",
        password="1234",
        database="doctors_spot"
    )

    cursor = conn.cursor()

    query = """
    INSERT IGNORE INTO scraped_news (title, link)
    VALUES (%s, %s)
    """

    cursor.executemany(query, news_data)

    conn.commit()

    print("New records inserted:", cursor.rowcount)

    cursor.execute("SELECT COUNT(*) FROM scraped_news")
    total = cursor.fetchone()[0]

    print("Total records in database:", total)

    cursor.close()
    conn.close()

    print("Scraping and database insertion completed!")

except requests.RequestException as error:
    print("Website Error:", error)

except mysql.connector.Error as error:
    print("Database Error:", error)
