# =============================================================================
    #Averages
# =============================================================================
from preprocessing import get_data
import pandas as pd
import re

def write(*args):
    
    # Empty case writes all means
    if args == ():

        df = pd.read_excel("Data/Results groupgroup.xls", header=[0])

        # Clean Column Names and Extract Units
        units_dict = {}
        clean_columns = []

        for col in df.columns:
            # Clean the column name (remove \n and units)
            clean_col = col.replace('\n', ' ').strip()
            clean_col = re.sub(r'\[.*?\]', '', clean_col).strip()  # Remove [unit]
            clean_col = re.sub(r'\s+', ' ', clean_col)  # Remove extra spaces

            # Extract unit if present
            match = re.search(r'\[(.*?)\]', col)
            if match:
                units_dict[clean_col] = match.group(1)  # Store the unit
            
            clean_columns.append(clean_col)
        
        df.columns = clean_columns

        # Cleaning Data
        df.dropna(how='all', inplace=True)
        df.reset_index(drop=True, inplace=True)

        # Write Means to File
        file_name = "Means.txt"
        with open(file_name, 'w', encoding="utf-8") as file:
            file.write("Mean (Whole Dataset)\n")

            for col in df.columns[2:]:  # Skip first 2 columns (Sample No. & Elapsed Time)
                try:
                    # Get data for this column
                    result = get_data(col, col)
                    col_data = result[1][1]  # y_data from the result
                    
                    # Convert to numeric and filter non-zero
                    numeric_data = pd.to_numeric(col_data, errors='coerce')
                    nzero_data = numeric_data[numeric_data != 0].dropna()
                    
                    if len(nzero_data) > 0:
                        mean_val = nzero_data.mean()
                        unit = units_dict.get(col, "")
                        unit_str = f"[{unit}]" if unit else ""
                        file.write(f"{col} Mean: {mean_val} {unit_str}\n")
                    else:
                        continue  # Skip columns with no non-zero data
                except Exception as e:
                    file.write(f"{col} Mean: Error calculating ({str(e)})\n")

        print(f"Means written to {file_name}")
        return
    

    # Selected columns case, takes in args
    else: 
        file_name = "Means_Selected.txt"
        with open(file_name, 'w', encoding="utf-8") as file:
            file.write("Mean (Selected Columns)\n")

            for col in args:
                try:
                    # Get data for this column
                    result = get_data(col, col)
                    col_data = result[1][1]  # y_data from the result
                    
                    # Convert to numeric and filter non-zero
                    numeric_data = pd.to_numeric(col_data, errors='coerce')
                    nzero_data = numeric_data[numeric_data != 0].dropna()
                    
                    if len(nzero_data) > 0:
                        mean_val = nzero_data.mean()
                        file.write(f"{col} Mean: {mean_val}\n")
                        print(f"{col} Mean: {mean_val}")
                    else:
                        file.write(f"{col} Mean: No non-zero data available\n")
                        print(f"{col} Mean: No non-zero data available")
                except Exception as e:
                    file.write(f"{col} Mean: Error calculating ({str(e)})\n")
                    print(f"{col} Mean: Error calculating ({str(e)})")
        
        print(f"Means written to {file_name}")
        return