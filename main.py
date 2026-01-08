from utils.extract import scrape_all
from utils.transform import transform
from utils.load import save_to_csv

def main():
    raw_data = scrape_all()
    clean_data = transform(raw_data)
    save_to_csv(clean_data)

if __name__ == "__main__":
    main()
