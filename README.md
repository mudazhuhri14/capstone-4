# 🍽️ Indonesian Food Calory Detection
### Capstone Project Module 4 — Purwadhika Digital Technology School

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![YOLOv8](https://img.shields.io/badge/Model-YOLOv8-orange)
![Streamlit](https://img.shields.io/badge/App-Streamlit-red)
![License](https://img.shields.io/badge/License-CC%20BY%204.0-green)

---

## 📌 Deskripsi Project

Aplikasi ini merupakan sistem deteksi makanan Indonesia berbasis **YOLOv8** yang mampu:
- Mendeteksi jenis makanan dari sebuah gambar
- Menghitung jumlah item makanan yang terdeteksi
- Mengkalkulasi **total kalori** berdasarkan makanan yang terdeteksi
- Menampilkan hasil deteksi secara visual dengan bounding box

Dataset yang digunakan adalah **Calory Dataset** dari Roboflow (974 gambar, 13 kelas makanan Indonesia).

---

## 🗂️ Struktur Project

```
capstone4/
├── main_calories.py     # Streamlit app utama
├── detections.py        # Logic deteksi & kalkulasi kalori
├── best.pt              # Model YOLOv8 hasil training
├── requirements.txt     # Dependencies
└── README.md
```

---

## 🍛 Kelas Makanan & Kalori

| No | Nama Makanan | Kalori |
|----|-------------|--------|
| 0 | Ayam Goreng | 260 kal / 100 gr |
| 1 | Capcay | 67 kal / 100 gr |
| 2 | Nasi | 129 kal / 100 gr |
| 3 | Sayur Bayam | 36 kal / 100 gr |
| 4 | Sayur Kangkung | 98 kal / 100 gr |
| 5 | Sayur Sop | 22 kal / 100 gr |
| 6 | Tahu | 80 kal / 100 gr |
| 7 | Telur Dadar | 93 kal / 100 gr |
| 8 | Telur Mata Sapi | 110 kal / 1 butir |
| 9 | Telur Rebus | 78 kal / 1 butir |
| 10 | Tempe | 225 kal / 100 gr |
| 11 | Tumis Buncis | 65 kal / 100 gr |
| 12 | food-z7P4 | - (label noise, diabaikan) |

---

## ⚙️ Instalasi & Menjalankan App

### 1. Clone repository
```bash
git clone https://github.com/username/capstone4-calory-detection.git
cd capstone4-calory-detection
```

### 2. Buat virtual environment
```powershell
python -m venv venv-calory-defect
.\venv-calory-defect\Scripts\Activate.ps1
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Jalankan aplikasi
```bash
streamlit run main_calories.py
```

Aplikasi akan terbuka otomatis di browser: `http://localhost:8501`

---

## 📦 Requirements

```
ultralytics
streamlit
opencv-python-headless
pillow
numpy
pandas
pyyaml
```

---

## 🧠 Model & Training

- **Arsitektur**: YOLOv8n (nano) — fine-tuned dari pretrained COCO weights
- **Dataset**: Calory v1 (Roboflow) — 974 gambar, 13 kelas
- **Split**: Train 721 / Valid 147 / Test 106
- **Training**: Google Colab (GPU Tesla T4)
- **Epochs**: 50 | **Image size**: 640×640 | **Batch**: 16
- **Metric Evaluasi**: mAP50, Precision, Recall

### ⚠️ Catatan Class Imbalance

Distribusi label pada dataset tidak merata:

| Kelas | Jumlah Sampel Train |
|-------|-------------------|
| Tempe | 151 |
| Tahu | 80 |
| Ayam Goreng | 78 |
| Telur Rebus | 72 |
| Nasi | 65 |
| Telur Dadar | 54 |
| Sayur Kangkung | 44 |
| Telur Mata Sapi | 36 |
| Capcay | 1 ⚠️ |
| Sayur Bayam, Sayur Sop, Tumis Buncis, food-z7P4 | 0 ⚠️ |

Beberapa kelas memiliki data sangat sedikit atau tidak ada sama sekali, sehingga model mungkin tidak dapat mendeteksi kelas tersebut dengan baik. Hal ini menjadi **limitasi utama** dari model ini.

---

## 🔍 Cara Kerja Aplikasi

```
Upload Gambar
     ↓
YOLOv8 Inference (conf=0.3)
     ↓
Bounding Box + Label per Objek
     ↓
Count per Class → Kalori/Item × Jumlah
     ↓
Total Kalori = Σ semua deteksi
     ↓
Tampilkan: Gambar Anotasi + Tabel + Total Kalori
```

---

## 🚀 Demo

🔗 [Streamlit Community Cloud](https://your-app-link.streamlit.app) ← ganti dengan link deploy kamu

---

## 👤 Author

**Muda** — AI Engineering Bootcamp, Purwadhika Digital Technology School
