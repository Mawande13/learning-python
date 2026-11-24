
import requests
import csv
from bs4 import BeautifulSoup


url = "https://quotes.toscrape.com/"

# connect to website safely
try:

    response = requests.get(url, timeout=10)

    response.raise_for_status()

    print("Status:", response.status_code)

except requests.exceptions.RequestException as error:
    print("Something went wrong:",error)
    raise SystemExit

# Parse HTML
soup = BeautifulSoup(response.text,"html.parser")
print(soup.prettify()[:3000])

# Extract the website title
website_title = soup.title.get_text()

#Extract a paragraph
p_tag = soup.find('p')
first_paragraph= p_tag.get_text(strip=True) if p_tag else "No paragraph found"


print("Website Title", website_title)
print("First paragraph:", first_paragraph)

# Etraxt all hyperlinks
links = soup.find_all("a")

for link in links:
    link_text = link.get_text(strip=True)
    link_url = link.get("href")
    print("Link text:", link_text)
    print("Link Url:", link_url)

#find all qoute containers
quotes = soup.find_all("div", class_="quote")

print("Number of qoutes found:", len(quotes))

all_quotes= []

for quote in quotes:

    quote_text = quote.find("span", class_="text").get_text(strip=True)

    author = quote.find("small", class_="author").get_text(strip=True)

    if not quote_text or not author:
        continue
        

    print("Quote:", quote_text)
    print("Author:", author)
    print("-------------------------")

    tag_elements = quote.find_all("a", class_="tag")

    tags= []

    for tag in tag_elements:
        tags.append(tag.get_text(strip=True))
    print("Tags",tags)
# Storing the scraped informationinsude a dictionary
quote_data={
    "quote": quote_text,
    "author": author,
    "tags": tags
}
#Store dictionary in the list
all_quotes.append(quote_data)

# Display all collected records
print(all_quotes)

print("Total qoutes collected:", len(all_quotes))


print(all_quotes[0]["author"])

print(all_quotes[0]["quote"])

print(all_quotes[0]["tags"])

# Saving scraped information to csv

if all_quotes:

 with open("quotes.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["quote","author","tags"]
    )

    writer.writeheader()

    writer.writerows(all_quotes)

    print("\n Scraping completed!")
    print("Total qoutes collected:",len(all_quotes))    
    print("Data successfully saved to quotes,csv")

else: 
    print("no quotes were found. Csv file was not created")