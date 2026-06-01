import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, r2_score, classification_report, accuracy_score

# =====================================================================
# 1. LOAD DATASET
# =====================================================================
try:
    df = pd.read_csv('dataset_regresi_kemiskinan_2018_2025.csv')
    print("Dataset berhasil dimuat!")
except FileNotFoundError:
    print("File dataset_regresi_kemiskinan_2018_2025.csv tidak ditemukan.")
    exit()

print("\n--- Lima Data Pertama ---")
print(df.head())

# Menentukan fitur (X) dan target (Y)
# X1 = Pengangguran, X2 = IPM, Y = Tingkat Kemiskinan
X = df[['X1', 'X2']]
Y = df['Y']

# =====================================================================
# 2. IMPLEMENTASI TEORI REGRESI LINEAR BERGANDA
# =====================================================================
print("\n=== [1] ANALISIS REGRESI LINEAR BERGANDA ===")

# Split data untuk Regresi
X_train_reg, X_test_reg, y_train_reg, y_test_reg = train_test_split(
    X, Y, test_size=0.2, random_state=42
)

# Inisialisasi dan Training Model Regresi
reg_model = LinearRegression()
reg_model.fit(X_train_reg, y_train_reg)

# Prediksi dan Evaluasi Regresi
y_pred_reg = reg_model.predict(X_test_reg)
mse = mean_squared_error(y_test_reg, y_pred_reg)
r2 = r2_score(y_test_reg, y_pred_reg)

print(f"Konstanta (Intercept)  : {reg_model.intercept_:.4f}")
print(f"Koefisien X1 (Pengangguran): {reg_model.coef_[0]:.4f}")
print(f"Koefisien X2 (IPM)         : {reg_model.coef_[1]:.4f}")
print(f"Mean Squared Error (MSE)   : {mse:.4f}")
print(f"R-squared (R2 Score)       : {r2:.4f}")

# =====================================================================
# 3. IMPLEMENTASI SUPPORT VECTOR CLASSIFICATION (SVC)
# =====================================================================
print("\n=== [2] SUPPORT VECTOR CLASSIFICATION (SVC) ===")

# Mengubah Y (kontinu) menjadi kategori biner (0 dan 1) berdasarkan rata-rata
threshold = Y.mean()
y_class = np.where(Y >= threshold, 1, 0)

print(f"Threshold pembagian kelas (Rata-rata Kemiskinan): {threshold:.2f}%")
print(f"Jumlah sampel Kelas 0 (Rendah): {np.sum(y_class == 0)}")
print(f"Jumlah sampel Kelas 1 (Tinggi): {np.sum(y_class == 1)}")

# Split data untuk SVC
X_train_svc, X_test_svc, y_train_svc, y_test_svc = train_test_split(
    X, y_class, test_size=0.2, random_state=42
)

# SVC sangat sensitif terhadap skala, lakukan Scaling (Standardization)
scaler = StandardScaler()
X_train_svc_scaled = scaler.fit_transform(X_train_svc)
X_test_svc_scaled = scaler.transform(X_test_svc)

# Inisialisasi dan Training Model SVC
svc_model = SVC(kernel='linear', random_state=42)
svc_model.fit(X_train_svc_scaled, y_train_svc)

# Prediksi dan Evaluasi SVC
y_pred_svc = svc_model.predict(X_test_svc_scaled)
accuracy = accuracy_score(y_test_svc, y_pred_svc)

print(f"Akurasi Model SVC: {accuracy * 100:.2f}%")
print("\nLaporan Klasifikasi (Classification Report):")
print(classification_report(y_test_svc, y_pred_svc, target_names=['Kemiskinan Rendah', 'Kemiskinan Tinggi']))

# =====================================================================
# 4. VISUALISASI DATA (HANYA MENGGUNAKAN MATPLOTLIB)
# =====================================================================
print("\nMenampilkan grafik hasil analisis...")
plt.figure(figsize=(12, 5))

# Plot 1: Grafik Regresi (Aktual vs Prediksi)
plt.subplot(1, 2, 1)
plt.scatter(y_test_reg, y_pred_reg, color='blue', edgecolors='k', alpha=0.7)
plt.plot([y_test_reg.min(), y_test_reg.max()], [y_test_reg.min(), y_test_reg.max()], 'r--', lw=2)
plt.xlabel('Nilai Aktual (Y)')
plt.ylabel('Nilai Prediksi')
plt.title('Regresi: Aktual vs Prediksi')
plt.grid(True, linestyle='--', alpha=0.5)

# Plot 2: Scatter Plot Kelas Kemiskinan (Tanpa Seaborn Heatmap)
plt.subplot(1, 2, 2)
X1_vals = X['X1'].values
X2_vals = X['X2'].values
plt.scatter(X1_vals[y_class == 0], X2_vals[y_class == 0], color='green', marker='o', label='Kemiskinan Rendah')
plt.scatter(X1_vals[y_class == 1], X2_vals[y_class == 1], color='red', marker='x', label='Kemiskinan Tinggi')
plt.xlabel('Pengangguran (X1)')
plt.ylabel('IPM (X2)')
plt.title('Sebaran Kategori Kemiskinan')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.show()