import uuid
import pandas as pd

# ==========================================
# 1. COLLECT DATA
# ==========================================
df = pd.read_csv('titanic_large_dataset.csv')
print(f"Dataset Loaded: {df.shape[0]} rows, {df.shape[1]} columns\n")


# ==========================================
# 2. INSPECT ISSUES (Missing & Duplicates)
# ==========================================
# Check missing values 
missing_counts = df.isnull().sum()
print("--- Columns with Missing Values ---")
print(missing_counts[missing_counts > 0])

# Check total duplicate rows
duplicate_rows = df.duplicated().sum()
print(f"\nTotal Duplicate Rows: {duplicate_rows}\n")


# ==========================================
# 3. VERIFY UNIQUENESS
# ==========================================
print("--- Uniqueness Check ---")
# Check if PassengerId exists and is strictly unique
if 'PassengerId' in df.columns:
  print(f"Is 'PassengerId' unique?: {df['PassengerId'].is_unique}")
  print(f"Unique PassengerIds: {df['PassengerId'].nunique()} out of {len(df)}")

# Find all columns in the 130+ features that are 100% unique
unique_cols = [col for col in df.columns if df[col].is_unique]
print(f"Columns with 100% unique values: {unique_cols}\n")


# ==========================================
# 4. CLEAN DATA (Impute & Drop Duplicates)
# ==========================================
# Drop exact duplicate rows first
df = df.drop_duplicates().reset_index(drop=True)

# Fill missing numeric columns with Median (safer against outliers than Mean)
num_cols = df.select_dtypes(include=['number']).columns
for col in num_cols:
  if df[col].isnull().sum() > 0:
    df[col] = df[col].fillna(df[col].median())

# Fill missing text/categorical columns with Mode (most frequent value)
cat_cols = df.select_dtypes(include=['object', 'category']).columns
for col in cat_cols:
  if df[col].isnull().sum() > 0:
    df[col] = df[col].fillna(df[col].mode()[0])

print("Missing values filled and duplicates removed.\n")


# ==========================================
# 5. GENERATE IDs & VERIFY
# ==========================================
# Assign Sequential ID (1, 2, 3...)
df['Sequential_ID'] = range(1, len(df) + 1)

# Assign Universally Unique Identifier (UUID)
df['Record_UUID'] = [str(uuid.uuid4()) for _ in range(len(df))]

# Final Validation
print("--- Final Verification ---")
print(f"Remaining Missing Values: {df.isnull().sum().sum()}")
print(f"Remaining Duplicate Rows: {df.duplicated().sum()}")
print(f"Is Sequential_ID unique?: {df['Sequential_ID'].is_unique}")
print(f"Is Record_UUID unique?:   {df['Record_UUID'].is_unique}")
print(f"Final Clean Shape:        {df.shape}")

# Export clean dataset
df.to_csv('titanic_clean_final.csv', index=False)
