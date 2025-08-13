import pandas as pd
import os

def csv_to_excel(csv_file, excel_file=None):
    """
    Converts a CSV file to Excel (.xlsx) format using pandas.
    
    Args:
        csv_file (str): Path to the CSV file.
        excel_file (str, optional): Desired Excel output file name. Defaults to None.
    """
    if not os.path.exists(csv_file):
        raise FileNotFoundError(f"File '{csv_file}' not found.")

    # Read CSV
    df = pd.read_csv(csv_file)

    # If no output name is provided, use same name as CSV
    if excel_file is None:
        excel_file = os.path.splitext(csv_file)[0] + ".xlsx"

    # Save to Excel
    df.to_excel(excel_file, index=False)
    print(f"✅ Successfully converted '{csv_file}' to '{excel_file}'.")

if __name__ == "__main__":
    csv_path = input("Enter CSV file path: ").strip()
    output_path = input("Enter desired Excel file name (or leave blank): ").strip()
    output_path = output_path if output_path else None
    
    try:
        csv_to_excel(csv_path, output_path)
    except Exception as e:
        print(f"❌ Error: {e}")