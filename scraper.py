import requests
from bs4 import BeautifulSoup
import psycopg2

# 1. Connect to the PostgreSQL database
conn = psycopg2.connect(
    dbname="scraper_db",
    user="postgres",
    password="mysecretpassword",
    host="localhost"
)
cursor = conn.cursor()

# 2. Target URL
target_url = "https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops"
print(f"Fetching data from {target_url}...")
response = requests.get(target_url)
response.encoding = 'utf-8'

# 3. Parse the HTML
soup = BeautifulSoup(response.text, 'html.parser')

# 4. Find the product cards
products = soup.find_all('div', class_='thumbnail')

count = 0

# 5. Loop through the products and extract data
for product in products:
    # Extract Title
    title_tag = product.find('a', class_='title')
    title = title_tag.text.strip() if title_tag else "Unknown Title"
    
    # Extract Price (Targeting the span with itemprop="price" is much more reliable!)
    price_span = product.find('span', itemprop='price')
    if price_span:
        price_text = price_span.text.strip()
        price = float(price_text.replace('$', ''))
    else:
        continue # Skip this item if we can't find the price
    
    # Extract Description
    desc_p = product.find('p', class_='description card-text')
    description = desc_p.text.strip() if desc_p else "No description"

    # 6. Insert the data into the database 
    insert_query = """
        INSERT INTO items (name, price, url) 
        VALUES (%s, %s, %s)
    """
    cursor.execute(insert_query, (title, price, description))
    count += 1

# 7. Save changes and close connection
conn.commit()
cursor.close()
conn.close()

print(f"Success! Scraped and saved {count} e-commerce items to the database.")

