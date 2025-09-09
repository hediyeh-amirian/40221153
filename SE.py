# SE.py
import pandas as pd
import os

DATA_PATH = os.path.join("data", "pubmed.csv")

# 1. Load dataset
def load_data():
    if os.path.exists(DATA_PATH):
        df = pd.read_csv(DATA_PATH)
    else:
        # create empty dataframe with columns if file not exists
        columns = ['deep_learning','covid_19','human_connectome','virtual_reality',
                   'brain_machine_interfaces','electroactive_polymers','pedot_electrodes',
                   'neuroprosthetics']
        df = pd.DataFrame(columns=columns)
    return df

# 2. Add new record
def add_record(df, record_dict):
    new_row = pd.DataFrame([record_dict])
    df = pd.concat([df, new_row], ignore_index=True)
    return df

# 3. Save dataset
def save_data(df):
    os.makedirs("data", exist_ok=True)
    df.to_csv(DATA_PATH, index=False)
    print(f"Dataset saved: {DATA_PATH}")

# 4. Search in a column
def search(df, column, keyword):
    results = df[df[column].str.contains(keyword, case=False, na=False)]
    return results

# 5. Display results
def display_results(df):
    print(f"Number of results: {len(df)}")
    print(df.head(10))  # show first 10 results

