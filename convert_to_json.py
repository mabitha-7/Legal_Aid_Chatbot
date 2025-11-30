import pandas as pd

df = pd.read_excel("laws_data_new.xlsx")


# Step 2: Convert to JSON format
json_data = df.to_json(orient="records", force_ascii=False, indent=4)

# Step 3: Save JSON file
with open("data/laws.json", "w", encoding="utf-8") as f:
    f.write(json_data)

print("✅ laws_data.xlsx converted successfully to laws.json")
