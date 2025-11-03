import pandas as pd
import re

df = pd.read_excel("Data/Results groupgroup.xls", header=[0])[:-2]

def get_data(x_axis, y_axis, *args):

    # Cleaning Data
    df.dropna(how='all')
    df.replace("NaN", 0, inplace=True)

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
    print(df.columns)

    # Reformat Time Data
    units_dict["Elapsed Time"] = "s"
    df["Elapsed Time"] = range(0, 10*len(df["Elapsed Time"]), 10)

    # Core X/Y
    x_data = df[x_axis]
    y_data = df[y_axis]

    x_units = units_dict[x_axis] if x_axis in units_dict else ""
    y_units = units_dict[y_axis] if y_axis in units_dict else ""

    # Additional Y data/units
    add_y_data = []
    add_y_units = []

    if args:
        for arg in args:
            add_y_units.append(units_dict[arg] if arg in units_dict else "")
            add_y_data.append(df[arg])

    if args:
        return [x_units, y_units], [x_data, y_data], add_y_units, add_y_data
    else:
        return [x_units, y_units], [x_data, y_data]
