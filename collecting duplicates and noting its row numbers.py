import pandas as pd

# 1. Sample Excel sheet create panrom (Duplicates oda)
data = {
    "Name": ["Arun", "Priya", "Karthik", "Arun", "Divya", "Priya", "Suresh"],
    "Age": [25, 28, 30, 25, 22, 28, 35],
    "City": ["Chennai", "Madurai", "Coimbatore", "Chennai", "Salem", "Madurai", "Trichy"]
}

df = pd.DataFrame(data)
df.to_excel("original_data.xlsx", index=False)
print("1. 'original_data.xlsx' created successfully!")

# 2. Excel-la irukura exact Row Number-a add panrom
# Excel-la Row 1 Header-nu irukum, so data Row 2-la irunthu start aagum (index + 2)
df["Excel_Row_Number"] = df.index + 2

# 3. Duplicate rows-a mattum find panni separate-a edukurom
# keep='first' kudutha first occurrence-a vittutu, repeat aagura rows-a mattum edukum
# keep=False kudutha original + duplicate rendu row-me kaatum
duplicates_df = df[df.duplicated(subset=["Name", "Age", "City"], keep=False)]

# Duplicate rows-a oru Excel file-la save panrom
duplicates_df.to_excel("duplicates_report.xlsx", index=False)
print("2. 'duplicates_report.xlsx' saved with duplicate row numbers!")

# 4. Duplicates-a drop pannitu clean data-va innoru Excel file-la save panrom
cleaned_df = df.drop_duplicates(subset=["Name", "Age", "City"], keep="first")

# Clean data-la Row Number column thevai illai na drop pannikalam
cleaned_df = cleaned_df.drop(columns=["Excel_Row_Number"])
cleaned_df.to_excel("cleaned_data.xlsx", index=False)
print("3. 'cleaned_data.xlsx' saved without duplicates!")


