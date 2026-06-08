# 📊 Analisis Pengaruh TPT dan IPM terhadap Tingkat Kemiskinan Kabupaten/Kota di Provinsi Sulawesi Tengah (2018–2025)

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-1.x-013243?logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.x-F7931E?logo=scikit-learn&logoColor=white)
![Status](https://img.shields.io/badge/Status-Selesai-brightgreen)

---

## 📋 Deskripsi Proyek

Proyek ini merupakan tugas individu mata kuliah **Statistika & Probabilitas** yang bertujuan menganalisis **pengaruh Tingkat Pengangguran Terbuka (TPT) dan Indeks Pembangunan Manusia (IPM) terhadap tingkat kemiskinan** di 14 kabupaten/kota Provinsi Sulawesi Tengah.

Metode yang digunakan adalah **Regresi Linear Berganda (OLS — Ordinary Least Squares)** yang diimplementasikan secara manual menggunakan NumPy tanpa bergantung pada fungsi regresi bawaan scikit-learn. Data mencakup periode **2018 hingga 2025**.

---

## 📂 Struktur Proyek

```
📁 Zalfa-Afiah-Syuhlah_F5212520037/
├── README.md
├── Projek Individu Statistika Zalfa Afiah Syuhlah.py
├── dataset_regresi_kemiskinan_2018_2025.csv
```

---

## 📊 Dataset

| Keterangan | Detail |
|---|---|
| Sumber | Badan Pusat Statistik (BPS) Sulawesi Tengah |
| Periode | 2018 – 2025 |
| Cakupan | 14 Kabupaten/Kota di Provinsi Sulawesi Tengah |
| Total Data | 112 baris |
| File | `dataset_regresi_kemiskinan_2018_2025.csv` |

### Variabel yang Digunakan

| Variabel | Nama | Tipe | Keterangan |
|---|---|---|---|
| **Y** | Tingkat Kemiskinan | Numerik | Persentase penduduk miskin (%) |
| **X1** | TPT | Numerik | Tingkat Pengangguran Terbuka (%) |
| **X2** | IPM | Numerik | Indeks Pembangunan Manusia |

---

## ⚙️ Alur Pemrosesan

```
dataset_regresi_kemiskinan_2018_2025.csv
    │
    ▼
1. Load Dataset
   └── 112 baris × 5 kolom
    │
    ▼
2. Definisi Fitur & Target
   ├── X = [X1 (TPT), X2 (IPM)]
   └── y = Y (Tingkat Kemiskinan)
    │
    ▼
3. Split Data  (random_state=42)
   ├── Training  : 70% → 78 baris
   ├── Validasi  : 15% → 17 baris
   └── Testing   : 15% → 17 baris
    │
    ▼
4. Training Model OLS (manual via NumPy)
   └── β = (XᵀX)⁻¹ Xᵀy
    │
    ▼
5. Evaluasi
   ├── R² pada Validation Set
   └── R² pada Testing Set
```

---

## ✂️ Pembagian Data

Dataset dibagi menjadi 3 subset menggunakan **random split** dengan proporsi **70 / 15 / 15**.

| Subset | File | Jumlah Data | Proporsi | Kegunaan |
|---|---|---|---|---|
| Training | `data_training.csv` | 78 baris | 69.6% | Melatih parameter model |
| Validasi | `data_validasi.csv` | 17 baris | 15.2% | Evaluasi awal & monitoring |
| Testing | `data_testing.csv` | 17 baris | 15.2% | Uji performa akhir model |

```python
# Langkah 1: Pisahkan Testing (15%)
X_temp, X_test, y_temp, y_test = train_test_split(
    X, y, test_size=0.15, random_state=42
)

# Langkah 2: Dari sisa (85%), pisahkan Validasi (~15% dari total)
X_train, X_val, y_train, y_val = train_test_split(
    X_temp, y_temp, test_size=0.15/0.85, random_state=42
)
```

---

## 🧮 Metode: OLS Manual dengan NumPy

Model dilatih menggunakan rumus matriks OLS secara eksplisit — **tanpa** menggunakan `LinearRegression` dari scikit-learn.

```python
# Membentuk matriks desain X dengan kolom bias (intercept)
X_matrix = np.column_stack((np.ones(n), X1_train, X2_train))

# Menghitung koefisien: β = (XᵀX)⁻¹ Xᵀy
beta = np.linalg.inv(X_matrix.T @ X_matrix) @ X_matrix.T @ Y_train

b0, b1, b2 = beta  # intercept, koef. TPT, koef. IPM
```

**Persamaan regresi yang dihasilkan:**

```
Ŷ = b0 + b1·X1 + b2·X2
```

| Parameter | Simbol | Keterangan |
|---|---|---|
| b0 | Konstanta | Nilai Y saat X1 = X2 = 0 |
| b1 | Koefisien TPT | Pengaruh setiap kenaikan 1% TPT terhadap kemiskinan |
| b2 | Koefisien IPM | Pengaruh setiap kenaikan 1 poin IPM terhadap kemiskinan |

---

## 📈 Evaluasi Model

Model dievaluasi menggunakan metrik **R² (Koefisien Determinasi)**:

```
R² = 1 - (SS_res / SS_tot)
```

Evaluasi dilakukan pada dua tahap:

```python
# Validasi
ss_res_val  = np.sum((y_val - Y_val_pred) ** 2)
ss_tot_val  = np.sum((y_val - np.mean(y_val)) ** 2)
r2_val      = 1 - (ss_res_val / ss_tot_val)

# Testing
ss_res_test = np.sum((y_test - Y_test_pred) ** 2)
ss_tot_test = np.sum((y_test - np.mean(y_test)) ** 2)
r2_test     = 1 - (ss_res_test / ss_tot_test)
```

---

## 🛠️ Cara Menjalankan

### 1. Clone Repository
```bash
git clone https://github.com/zalfafya/Zalfa-Afiah-Syuhlah_F5212520037
cd Zalfa-Afiah-Syuhlah_F5212520037
```

### 2. Install Dependencies
```bash
pip install numpy pandas scikit-learn
```

### 3. Jalankan Program
```bash
python "Projek Individu Statistika Zalfa Afiah Syuhlah.py"
```

### Contoh Output
```
=== SPLIT DATASET ===
Training  : 78
Validasi  : 17
Testing   : 17

=== HASIL MODEL ===
Konstanta (b0)     : xx.xxxx
Koefisien TPT      : x.xxxx
Koefisien IPM      : -x.xxxx

Persamaan:
Y = xx.xxxx + (x.xxxx)X1 + (-x.xxxx)X2

=== VALIDATION SET ===
R² Validasi : x.xxxx

=== TESTING SET ===
R² Testing  : x.xxxx
```

---

## 📦 Requirements

```
numpy>=1.21.0
pandas>=1.5.0
scikit-learn>=1.1.0
```

---

## 👤 Author

**Zalfa Afiah Syuhlah**

| | |
|---|---|
| 🎓 NIM | F5212520037 |
| 🏫 Universitas | Universitas Tadulako |
| 📚 Mata Kuliah | Statistika & Probabilitas |
| 📅 Tahun | 2026 |

---

## 📄 Lisensi

Proyek ini dibuat untuk keperluan akademik. Bebas digunakan dengan mencantumkan sumber.