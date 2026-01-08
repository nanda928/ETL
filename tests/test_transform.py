import pytest
import pandas as pd
from utils.transform import (
    clean_price,
    clean_rating,
    clean_colors,
    clean_size,
    clean_gender,
    transform
)

def test_clean_price():
    assert clean_price("$10") == 160000
    assert clean_price("$100.50") == 1608000
    assert clean_price("Price Unavailable") is None
    assert clean_price("") is None
    assert clean_price(None) is None

def test_clean_rating():
    assert clean_rating("4.8 / 5") == 4.8
    assert clean_rating("3.2 / 5") == 3.2
    assert clean_rating("Invalid Rating") is None
    assert clean_rating("") is None
    assert clean_rating(None) is None

def test_clean_colors():
    assert clean_colors("3 Colors") == 3
    assert clean_colors("12 Colors") == 12
    assert clean_colors("No Colors") is None
    assert clean_colors("") is None
    assert clean_colors(None) is None

def test_clean_size():
    assert clean_size("Size: M") == "M"
    assert clean_size("Size: XL") == "XL"
    assert clean_size("Size: ") == ""

def test_clean_gender():
    assert clean_gender("Gender: Men") == "Men"
    assert clean_gender("Gender: Women") == "Women"
    assert clean_gender("Gender: Unisex") == "Unisex"
    assert clean_gender("Gender: ") == ""

def test_transform():
    raw_data = [
        {
            "Title": "T-shirt 2",
            "Price": "$102.15",
            "Rating": "4.8 / 5",
            "Colors": "3 Colors",
            "Size": "Size: M",
            "Gender": "Gender: Women",
            "Timestamp": "2025-05-22T00:00:00"
        },
        {
            "Title": "Unknown Product",
            "Price": "$90.00",
            "Rating": "3.5 / 5",
            "Colors": "2 Colors",
            "Size": "Size: S",
            "Gender": "Gender: Men",
            "Timestamp": "2025-05-22T00:01:00"
        },
        {
            "Title": "Hoodie",
            "Price": "Price Unavailable",
            "Rating": "3.9 / 5",
            "Colors": "5 Colors",
            "Size": "Size: L",
            "Gender": "Gender: Unisex",
            "Timestamp": "2025-05-22T00:02:00"
        }
    ]

    df = transform(raw_data)

    # Should remove rows with "Unknown Product" or Price unavailable
    assert len(df) == 1
    row = df.iloc[0]
    assert row["Title"] == "T-shirt 2"
    assert row["Price"] == 1634400
    assert row["Rating"] == 4.8
    assert row["Colors"] == 3
    assert row["Size"] == "M"
    assert row["Gender"] == "Women"

def test_transform_missing_columns():
    # Data missing some required columns
    raw_data = [
        {
            "Title": "T-shirt 2",
            "Price": "$102.15",
            "Timestamp": "2025-05-22T00:00:00"
        }
    ]
    df = transform(raw_data)
    assert "Rating" in df.columns
    assert "Colors" in df.columns
    assert "Size" in df.columns
    assert "Gender" in df.columns
    assert df.iloc[0]["Price"] == 1634400
