# Pengaruh TPT dan IPM terhadap Tingkat Kemiskinan di Provinsi Sulawesi Tengah

> Projek Individu — Mata Kuliah Statistika & Probabilitas  
> Program Studi Sistem Informasi

---

## Deskripsi

Studi kasus ini menganalisis pengaruh **Tingkat Pengangguran Terbuka (TPT)** dan **Indeks Pembangunan Manusia (IPM)** terhadap **tingkat kemiskinan** di 14 kabupaten/kota Provinsi Sulawesi Tengah pada periode 2018–2025, menggunakan metode **regresi linear berganda**.

---

## Variabel Penelitian

| Variabel | Keterangan | Satuan |
|---|---|---|
| **Y** | Tingkat Kemiskinan | % |
| **X1** | Tingkat Pengangguran Terbuka (TPT) | % |
| **X2** | Indeks Pembangunan Manusia (IPM) | Indeks |

---

## Dataset

| Keterangan | Detail |
|---|---|
| File | `dataset_regresi_kemiskinan_2018_2025.csv` |
| Periode | 2018 – 2025 |
| Cakupan | 14 Kabupaten/Kota di Sulawesi Tengah |
| Total Data | 112 baris |

---

## Split Data

Dataset dibagi menjadi 3 subset menggunakan **random split** dengan proporsi **70 / 15 / 15**.

| Subset | File | Jumlah | Proporsi |
|---|---|---|---|
| Training | `data_training.csv` | 78 baris | 69.6% |
| Validasi | `data_validasi.csv` | 17 baris | 15.2% |
| Testing | `data_testing.csv` | 17 baris | 15.2% |

- **Training** — digunakan untuk melatih model regresi
- **Validasi** — digunakan untuk evaluasi dan tuning model
- **Testing** — digunakan untuk uji performa akhir model

---

## Struktur Repository

```
📁 repository
├── Projek Individu Statistika Zalfa Afiah Syuhlah.py   # Script utama split data
├── dataset_regresi_kemiskinan_2018_2025.csv             # Dataset asli
├── data_training.csv                                    # Hasil split: data training
├── data_validasi.csv                                    # Hasil split: data validasi
└── data_testing.csv                                     # Hasil split: data testing
```

---

## Cara Menjalankan

**1. Install dependensi**
```bash
pip install pandas scikit-learn
```

**2. Jalankan script**
```bash
python "Projek Individu Statistika Zalfa Afiah Syuhlah.py"
```

**3. Output**
```
Total data   : 112
Training     : 78 (69.6%)
Validasi     : 17 (15.2%)
Testing      : 17 (15.2%)
```

---

## Informasi

| | |
|---|---|
| **Nama** | Zalfa Afiah Syuhlah |
| **NIM** | F5212520037 |
| **Mata Kuliah** | Statistika & Probabilitas |
| **Program Studi** | Sistem Informasi |
