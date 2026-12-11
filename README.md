# 🕷️ Automated E-Commerce Web Scraper & Database Pipeline

A robust, automated Python web scraper that extracts structured product data (Title, Price, Description) from e-commerce websites and securely stores it in a PostgreSQL database.

## 🚀 Features
- **Defensive Programming:** Includes error handling to skip malformed data without crashing the entire pipeline.
- **Database Integration:** Directly inserts cleaned data into a PostgreSQL database using `psycopg2`.
- **Encoding Handling:** Automatically resolves UTF-8 character encoding issues (e.g., currency symbols).
- **Reproducible Environment:** Includes `requirements.txt` for easy dependency installation.

## 🛠️ Tech Stack
- **Language:** Python 3.12
- **Libraries:** `requests`, `BeautifulSoup4`, `psycopg2-binary`
- **Database:** PostgreSQL 16
- **OS:** Linux (Ubuntu)

## 📦 Installation & Setup
1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd scraper_project
