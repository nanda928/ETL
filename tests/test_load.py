import os
import pandas as pd
import tempfile
from utils.load import save_to_csv

def test_save_to_csv():
    # Sample DataFrame
    df = pd.DataFrame({
        "Title": ["Shirt A", "Hoodie B"],
        "Price": [160000, 320000],
        "Rating": [4.5, 3.9],
        "Colors": [3, 5],
        "Size": ["M", "L"],
        "Gender": ["Men", "Women"],
        "Timestamp": ["2025-05-22T00:00:00", "2025-05-22T00:05:00"]
    })

    # Create temporary file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as tmp_file:
        temp_filename = tmp_file.name

    try:
        # Call the function
        save_to_csv(df, temp_filename)

        # Check file exists
        assert os.path.exists(temp_filename)

        # Read and validate contents
        loaded_df = pd.read_csv(temp_filename)
        pd.testing.assert_frame_equal(df, loaded_df)
    finally:
        os.remove(temp_filename)
