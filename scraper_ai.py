
import os
import requests
from bs4 import BeautifulSoup
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("Error: GROQ_API_KEY not found in .env file")
    raise SystemExit

url = "https://news.ycombinator.com/"
headers = {"User-Agent": "Mozilla/5.0"}

try:
    response = requests.get(url, headers=headers, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    articles = soup.select("tr.athing")

    headlines = []

    for article in articles[:10]:
        title_tag = article.select_one(".titleline > a")

        if title_tag:
            title = title_tag.get_text(strip=True)
            headlines.append(title)

    print("Total headlines scraped:", len(headlines))

    if not headlines:
        print("No headlines found.")
        raise SystemExit

    news_text = "\n".join(
        f"{i}. {title}" for i, title in enumerate(headlines, 1)
    )

    client = Groq(api_key=api_key)

    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are a news summarization assistant."
            },
            {
                "role": "user",
                "content": (
                    "Summarize these news headlines in simple English. "
                    "Identify the main topics and provide 5 key points.\n\n"
                    + news_text
                )
            }
        ],
        temperature=0.3,
        max_tokens=500
    )

    summary = completion.choices[0].message.content

    print("\n========== AI NEWS SUMMARY ==========")
    print(summary)
    print("\nAI summarization completed successfully!")

    with open("ai_news_summary.txt", "w", encoding="utf-8") as file:
        file.write("SCRAPED HEADLINES\n\n")
        file.write(news_text)
        file.write("\n\nAI NEWS SUMMARY\n\n")
        file.write(summary)

    print("Summary saved in ai_news_summary.txt")

except requests.RequestException as error:
    print("Website Error:", error)

except Exception as error:
    print("Error:", error)
