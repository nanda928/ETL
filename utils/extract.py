import requests
from bs4 import BeautifulSoup
from datetime import datetime, UTC

def scrape_page(page):
    url = "https://fashion-studio.dicoding.dev" if page == 1 else f"https://fashion-studio.dicoding.dev/page{page}"
    response = requests.get(url)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    cards = soup.find_all("div", class_="collection-card")

    data = []
    timestamp = datetime.now(UTC).isoformat()

    for card in cards:
        title_tag = card.find("h3", class_="product-title")
        price_tag = card.find("span", class_="price")
        detail_paragraphs = card.find_all("p")

        # Skip if title is missing or unknown
        if not title_tag or "Unknown Product" in title_tag.text:
            continue

        title = title_tag.text.strip()
        price = price_tag.text.strip() if price_tag else None

        # Initialize with None
        rating = colors = size = gender = None

        for p in detail_paragraphs:
            text = p.text.strip()
            if "Rating:" in text:
                rating = text.replace("Rating: ⭐", "").strip()
            elif "Colors" in text:
                colors = text.strip()
            elif "Size:" in text:
                size = text.replace("Size:", "").strip()
            elif "Gender:" in text:
                gender = text.replace("Gender:", "").strip()

        data.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Colors": colors,
            "Size": size,
            "Gender": gender,
            "Timestamp": timestamp
        })

    return data

def scrape_all():
    all_data = []
    for page in range(1, 51): 
        # print(f"Scraping page {page}...")
        page_data = scrape_page(page)
        # print(f"Found {len(page_data)} items.")
        all_data.extend(page_data)
    # print(f"Total records scraped: {len(all_data)}")
    return all_data
