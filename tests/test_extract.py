import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pytest
from unittest.mock import Mock
from utils import extract
import re

sample_html = """
<div class="collection-grid" id="collectionList">
    <div class="collection-card">
        <h3 class="product-title">T-shirt 2</h3>
        <div class="price-container"><span class="price">$102.15</span></div>
        <p>Rating: ⭐ 4.8 / 5</p>
        <p>3 Colors</p>
        <p>Size: M</p>
        <p>Gender: Women</p>
    </div>
    <div class="collection-card">
        <h3 class="product-title">Unknown Product</h3>
        <div class="price-container"><span class="price">$90.00</span></div>
        <p>Rating: ⭐ 3.5 / 5</p>
        <p>2 Colors</p>
        <p>Size: S</p>
        <p>Gender: Men</p>
    </div>
</div>
"""

def fake_requests_get(url):
    mock_resp = Mock()
    mock_resp.status_code = 200
    mock_resp.text = sample_html
    mock_resp.raise_for_status = lambda: None  # no-op
    return mock_resp

def test_scrape_page():
    # Save the original requests.get function so we can restore it later
    original_get = extract.requests.get
    
    # Replace requests.get with our fake function
    extract.requests.get = fake_requests_get
    
    try:
        data = extract.scrape_page(1)
        
        # Check results
        assert len(data) == 1  # skips "Unknown Product"
        item = data[0]
        assert item["Title"] == "T-shirt 2"
        assert item["Price"] == "$102.15"
        assert item["Rating"] == "4.8 / 5"
        assert item["Colors"] == "3 Colors"
        assert item["Size"] == "M"
        assert item["Gender"] == "Women"
        
        iso_format = r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}"
        import re
        assert re.match(iso_format, item["Timestamp"]) is not None
    finally:
        # Restore original requests.get
        extract.requests.get = original_get

def test_scrape_all():
    original_get = extract.requests.get
    extract.requests.get = fake_requests_get

    # Save the original scrape_page before patching
    original_scrape_page = extract.scrape_page
    extract.scrape_page = lambda page: original_scrape_page(1)  # always returns same

    try:
        all_data = extract.scrape_all()
        # Because scrape_page always returns 1 item, scrape_all returns 50 * 1 = 50
        assert len(all_data) == 50
        for item in all_data:
            assert item["Title"] == "T-shirt 2"
    finally:
        extract.requests.get = original_get
        extract.scrape_page = original_scrape_page
