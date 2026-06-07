import pandas as pd
from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv("dataset_regresi_kemiskinan_2018_2025.csv")
X = df[["X1", "X2"]]
y = df["Y"]

# Langkah 1: pisahkan Testing (15%)
X_temp, X_test, y_temp, y_test = train_test_split(
    X, y, test_size=0.15, random_state=42
)

# Langkah 2: dari sisa (85%), pisahkan Validasi (~15% dari total)
X_train, X_val, y_train, y_val = train_test_split(
    X_temp, y_temp, test_size=0.15/0.85, random_state=42
)

# Rekonstruksi DataFrame lengkap per split
df_train = df.loc[X_train.index].reset_index(drop=True)
df_val   = df.loc[X_val.index].reset_index(drop=True)
df_test  = df.loc[X_test.index].reset_index(drop=True)

# Simpan ke CSV
df_train.to_csv("data_training.csv", index=False)
df_val.to_csv("data_validasi.csv",   index=False)
df_test.to_csv("data_testing.csv",   index=False)

# Ringkasan hasil
total = len(df)
print(f"Total data   : {total}")
print(f"Training     : {len(df_train)} ({len(df_train)/total*100:.1f}%)")
print(f"Validasi     : {len(df_val)}  ({len(df_val)/total*100:.1f}%)")
print(f"Testing      : {len(df_test)}  ({len(df_test)/total*100:.1f}%)")