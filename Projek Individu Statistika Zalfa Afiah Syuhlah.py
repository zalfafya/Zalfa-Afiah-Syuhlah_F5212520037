import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

# ==========================
# 1. LOAD DATASET
# ==========================
df = pd.read_csv("dataset_regresi_kemiskinan_2018_2025.csv")

X = df[["X1", "X2"]]
y = df["Y"]

# ==========================
# 2. SPLIT DATA
# ==========================

# Testing = 15%
X_temp, X_test, y_temp, y_test = train_test_split(
    X, y,
    test_size=0.15,
    random_state=42
)

# Validation ≈ 15% total data
X_train, X_val, y_train, y_val = train_test_split(
    X_temp, y_temp,
    test_size=0.15/0.85,
    random_state=42
)

print("=== SPLIT DATASET ===")
print(f"Training  : {len(X_train)}")
print(f"Validasi  : {len(X_val)}")
print(f"Testing   : {len(X_test)}")

# ==========================
# 3. TRAINING REGRESI OLS
# ==========================

X1_train = X_train["X1"].values
X2_train = X_train["X2"].values
Y_train = y_train.values

n_train = len(Y_train)

X_matrix_train = np.column_stack((
    np.ones(n_train),
    X1_train,
    X2_train
))

beta = np.linalg.inv(
    X_matrix_train.T @ X_matrix_train
) @ X_matrix_train.T @ Y_train

b0, b1, b2 = beta

print("\n=== HASIL MODEL ===")
print(f"Konstanta (b0)     : {b0:.4f}")
print(f"Koefisien TPT      : {b1:.4f}")
print(f"Koefisien IPM      : {b2:.4f}")

print(
    f"\nPersamaan:\nY = {b0:.4f} + ({b1:.4f})X1 + ({b2:.4f})X2"
)

# ==========================
# 4. EVALUASI VALIDASI
# ==========================

Y_val_pred = (
    b0
    + b1 * X_val["X1"].values
    + b2 * X_val["X2"].values
)

ss_res_val = np.sum((y_val.values - Y_val_pred) ** 2)
ss_tot_val = np.sum((y_val.values - np.mean(y_val.values)) ** 2)

r2_val = 1 - (ss_res_val / ss_tot_val)

print("\n=== VALIDATION SET ===")
print(f"R² Validasi : {r2_val:.4f}")

# ==========================
# 5. EVALUASI TESTING
# ==========================

Y_test_pred = (
    b0
    + b1 * X_test["X1"].values
    + b2 * X_test["X2"].values
)

ss_res_test = np.sum((y_test.values - Y_test_pred) ** 2)
ss_tot_test = np.sum((y_test.values - np.mean(y_test.values)) ** 2)

r2_test = 1 - (ss_res_test / ss_tot_test)

print("\n=== TESTING SET ===")
print(f"R² Testing : {r2_test:.4f}")