import requests
from bs4 import BeautifulSoup

# Step 1: Website URL
url = "http://quotes.toscrape.com/"

# Step 2: Send request
response = requests.get(url)

# Step 3: Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Step 4: Find quotes
quotes = soup.find_all("span", class_="text")

print("Quotes from website:\n")

# Step 5: Print data
for quote in quotes:
    print(quote.text)
