# 📊 Pengaruh TPT dan IPM terhadap Tingkat Kemiskinan
### di Provinsi Sulawesi Tengah (2018–2025)

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.x-orange?logo=scikit-learn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

---

## 📋 Deskripsi Proyek

Proyek ini bertujuan untuk menganalisis **pengaruh Tingkat Pengangguran Terbuka (TPT) dan Indeks Pembangunan Manusia (IPM) terhadap tingkat kemiskinan** di 14 kabupaten/kota Provinsi Sulawesi Tengah menggunakan metode **regresi linear berganda**. Data yang digunakan mencakup periode 2018 hingga 2025.

---

## 📂 Struktur Proyek

```
📁 Zalfa-Afiah-Syuhlah_F5212520037/
├── README.md
├── 📄 Projek Individu Statistika Zalfa Afiah Syuhlah.py
├── 📊 dataset_regresi_kemiskinan_2018_2025.csv
├── data_training.csv
├── data_validasi.csv
└── data_testing.csv
```

---

## 📊 Dataset

| Keterangan | Detail |
|---|---|
| Sumber | Badan Pusat Statistik (BPS) Sulawesi Tengah |
| Periode | 2018 – 2025 |
| Cakupan | 14 Kabupaten/Kota di Provinsi Sulawesi Tengah |
| Total Data | 112 baris |

### Variabel yang Digunakan

| Variabel | Nama | Tipe | Keterangan |
|---|---|---|---|
| **Y** | Tingkat Kemiskinan | Numerik | Persentase penduduk miskin (%) |
| **X1** | TPT | Numerik | Tingkat Pengangguran Terbuka (%) |
| **X2** | IPM | Numerik | Indeks Pembangunan Manusia |

---

## ⚙️ Alur Pemrosesan Data

```
Dataset CSV
    │
    ▼
Load Dataset
  └── 112 data × 5 kolom
    │
    ▼
Definisi Fitur & Target
  ├── X = [X1 (TPT), X2 (IPM)]
  └── y = Y (Tingkat Kemiskinan)
    │
    ▼
Split Data (Random Split, random_state=42)
  └── 70% Training | 15% Validasi | 15% Testing
    │
    ▼
Simpan Hasil Split
  ├── data_training.csv
  ├── data_validasi.csv
  └── data_testing.csv
```

---

## ✂️ Split Data

Dataset dibagi menjadi 3 subset menggunakan metode **random split** dengan proporsi **70 / 15 / 15**.

| Subset | File | Jumlah Data | Proporsi | Kegunaan |
|---|---|---|---|---|
| Training | `data_training.csv` | 78 baris | 69.6% | Melatih model regresi |
| Validasi | `data_validasi.csv` | 17 baris | 15.2% | Evaluasi & tuning model |
| Testing | `data_testing.csv` | 17 baris | 15.2% | Uji performa akhir model |

```python
# Langkah 1: pisahkan Testing (15%)
X_temp, X_test, y_temp, y_test = train_test_split(
    X, y, test_size=0.15, random_state=42
)

# Langkah 2: dari sisa (85%), pisahkan Validasi (~15% dari total)
X_train, X_val, y_train, y_val = train_test_split(
    X_temp, y_temp, test_size=0.15/0.85, random_state=42
)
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
pip install pandas scikit-learn
```

### 3. Jalankan Program
```bash
python "Projek Individu Statistika Zalfa Afiah Syuhlah.py"
```

### Output
```
Total data   : 112
Training     : 78 (69.6%)
Validasi     : 17 (15.2%)
Testing      : 17 (15.2%)
```

---

## 📦 Requirements

```
pandas>=1.5.0
scikit-learn>=1.1.0
```

---

## 👤 Author

**Zalfa Afiah Syuhlah**
- 🎓 NIM: F5212520037
- 🏫 Universitas: Universitas Tadulako
- 📚 Mata Kuliah: Statistika & Probabilitas
- 📅 Tahun: 2026

---

## 📄 Lisensi
Proyek ini dibuat untuk keperluan akademik. Bebas digunakan dengan mencantumkan sumber.
