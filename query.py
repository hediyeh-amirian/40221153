# query.py
from SE import load_data, add_record, save_data, search, display_results

# 1. Load dataset
df = load_data()
print("Dataset loaded successfully!\n")

# 2. Optional: Add a new record
new_record = {
    "deep_learning": "This is a test article",
    "covid_19": "",
    "human_connectome": "",
    "virtual_reality": "",
    "brain_machine_interfaces": "",
    "electroactive_polymers": "",
    "pedot_electrodes": "",
    "neuroprosthetics": ""
}

df = add_record(df, new_record)
print("New record added!\n")

# 3. Save dataset
save_data(df)

# 4. Search for a keyword
keyword = "convolutional"
results = search(df, "deep_learning", keyword)

# 5. Display search results
display_results(results)
