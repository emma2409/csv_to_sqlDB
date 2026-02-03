import pandas as pd
import sqlite3
import os

def csv_to_sqlite(folder_path, db_name):
    # Create a connection to the SQLite database

    # If the file doesn't exist, it will be created automatically
    conn = sqlite3.connect(db_name)
    
    # Loop through every file in the folder
    for filename in os.listdir(folder_path):
        if filename.endswith(".csv"):
            # Clean the filename to use as a table name (e.g., "customer_data.csv" -> "customer_data")
            table_name = os.path.splitext(filename)[0]
            
            # Read the CSV into a pandas DataFrame
            file_path = os.path.join(folder_path, filename)
            df = pd.read_csv(file_path)
            
            # Write the data to the SQLite database
            # 'replace' will overwrite the table if it exists
            df.to_sql(table_name, conn, if_exists='replace', index=False)
            print(f"Created table: {table_name} from {filename}")
            
    conn.close()
    print(f"\n Success! Database '{db_name}' is ready.")

# Usage:
# csv_to_sqlite('path/to/your/csv_folder', 'BusinessData.db')