# import necessary typing from cleaner code
from typing import Tuple

# import path for robust filesystem paths
from pathlib import Path

# import pandas for data manipulation 
import pandas as pd
# define the main data processing class
class DataProcessor:

    # Initialize the class with raw and processed data paths
    def __init__(self, raw_data_path: Path, processed_data_path: Path):
        self.raw_path = raw_data_path
        self.processed_path = processed_data_path

    # Method to load the data from the raw directory
    def load_data(self, filename: str) -> pd.DataFrame:
        file_path = self.raw_path / filename
        return pd.read_csv(file_path)

    # Method to apply basic cleaning and save to the processed directory
    def clean_and_save(self, df: pd.DataFrame, output_filename: str) -> None:
        
        
        #initate count of columns before cleaning
        print(f"initial number of columns: {len(df)}")
        
        # Drop missing values and drop them from the dataset
        cleaned_df = df.dropna().drop_duplicates()
        
       #initate count of columns after cleaning
        print(f"initial number of columns: {len(cleaned_df)}")
        
        # Define output path
        output_path = self.processed_path / output_filename
        
        # Save the cleaned dataframe
        cleaned_df.to_csv(output_path, index=False)

# Entry point of the script
if __name__ == "__main__":
    
    # Define project root relative to this file
    # We use parents[2] because the path is now: project_root/my_ml_project/data/make_dataset.py
    project_root = Path(__file__).resolve().parents[2]
    
    # Define raw and processed directories in the main project folder
    raw_dir = project_root / "data" / "raw"
    processed_dir = project_root / "data" / "processed"
    
    # Instantiate the processor
    processor = DataProcessor(raw_dir, processed_dir)
    
    #loading the raw data
    df = processor.load_data("sample.csv")
    #cleaning and saving the processed data
    processor.clean_and_save(df, "cleaned_sample.csv")
    print("Data processing complete. Cleaned data saved to processed directory.")   