import pandas as pd

def clean_ev_data(input_file: str, output_file: str):
    # This function loads EV charging station data, cleans it, and exports it.
    # It takes an input CSV file and an output CSV file as arguments.
    try:
        columns_to_keep = [
            'Station Name', 'City', 'State', 'ZIP',
            'Latitude', 'Longitude',
            'Status Code',
            'EV Network',
            'EV Connector Types',
            'EV DC Fast Count',
            'Access Days Time',
            'Facility Type'
        ]

        print(f"Loading data from '{input_file}'...")
        ev_data = pd.read_csv(input_file)
        print("Data loaded successfully.")

        print("Filtering DataFrame to keep only the specified columns...")
        cleaned_ev_data = ev_data[columns_to_keep]

        print("Cleaning data...")
        cleaned_ev_data['EV Network'].fillna('Non-Networked', inplace=True)
        cleaned_ev_data['EV Connector Types'] = cleaned_ev_data['EV Connector Types'].astype(str).fillna('Unknown').replace('nan', 'Unknown')
        cleaned_ev_data['EV DC Fast Count'] = cleaned_ev_data['EV DC Fast Count'].fillna(0).astype(int)

        print(f"Exporting cleaned data to '{output_file}'...")
        cleaned_ev_data.to_csv(output_file, index=False)
        print("Cleaned data exported successfully.")

        print("\n--- Cleaned Data Summary ---")
        print(f"The cleaned data has {cleaned_ev_data.shape[0]} rows and {cleaned_ev_data.shape[1]} columns.")
        print("\nFirst 5 rows:")
        print(cleaned_ev_data.head())
        print("\nData Types:")
        cleaned_ev_data.info()
        print("---------------------------\n")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' was not found.")
    except KeyError as e:
        print(f"Error: A required column was not found in the CSV file: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    input_file = 'alt_fuel_stations (Nov 25 2025).csv'
    output_file = 'Cleaned_EV_Data.csv'
    clean_ev_data(input_file, output_file)
