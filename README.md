
# Doctors Spot – Python Internship Machine Tests

## Project Overview
Completed seven machine test tasks covering Python, MySQL, Web Scraping, AI Integration and Machine Learning.

## Technologies Used
- Python 3.12
- MySQL
- MySQL Connector
- Requests
- BeautifulSoup
- Groq AI API
- Pandas
- NumPy
- Scikit-learn
- Matplotlib

## Machine Tests Completed

1. MySQL Installation and Database Setup
2. Basic Python Web Scraper
3. Python MySQL INSERT Operations
4. Web Scraper with MySQL Integration
5. Read and Insert Data Using Two Tables
6. Web Scraper with Groq AI Summarization
7. Basic Machine Learning – Student Marks Prediction

## How to Run

Install dependencies:

```bash
pip install requests beautifulsoup4 mysql-connector-python groq python-dotenv pandas numpy scikit-learn matplotlib
```

Configure your `.env` file:

```env
GROQ_API_KEY=your_api_key
```

Run individual programs:

```bash
python scraper.py
python db_insert.py
python scraper_db.py
python read_insert.py
python scraper_ai.py
python basic_ml.py
```

## Security
API keys and database passwords are stored in environment variables and are not included in this repository.
