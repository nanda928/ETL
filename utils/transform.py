import pandas as pd

def clean_price(price_str):
    if not price_str or "Unavailable" in price_str:
        return None
    return int(float(price_str.replace("$", "").strip()) * 16000)

def clean_rating(rating_str):
    try:
        return float(rating_str.split("/")[0].strip())
    except:
        return None

def clean_colors(color_str):
    try:
        return int(color_str.split()[0])
    except:
        return None

def clean_size(size_str):
    if not size_str:
        return ""
    return size_str.replace("Size:", "").strip()

def clean_gender(gender_str):
    if not gender_str:
        return ""
    return gender_str.replace("Gender:", "").strip()

def transform(data):
    df = pd.DataFrame(data)
    required_columns = ["Price", "Rating", "Colors", "Size", "Gender", "Title"]
    for col in required_columns:
        if col not in df.columns:
            df[col] = None

    df["Price"] = df["Price"].apply(clean_price)
    df["Rating"] = df["Rating"].apply(clean_rating)
    df["Colors"] = df["Colors"].apply(clean_colors)
    df["Size"] = df["Size"].apply(clean_size)
    df["Gender"] = df["Gender"].apply(clean_gender)

    df = df.drop_duplicates()
    df = df[df["Title"] != "Unknown Product"]
    df = df.dropna(subset=["Title", "Price"])

    return df