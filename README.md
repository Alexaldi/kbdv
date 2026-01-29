# Dashboard Penggunaan Energi Terbarukan di Indonesia

## Ringkasan
Proyek tugas mata kuliah KBVD untuk membangun dashboard interaktif berbasis web yang menampilkan tren penggunaan energi terbarukan di Indonesia. Aplikasi dibuat dengan Python dan Streamlit menggunakan data resmi World Bank – World Development Indicators (WDI).

## Tujuan
- Menyajikan tren penggunaan energi terbarukan secara interaktif.
- Memberikan insight strategis berbasis data untuk mendukung pemahaman transisi energi.
- Memenuhi kriteria penilaian tugas sesuai rubrik dosen.

## Sumber Data
- Dataset: Renewable Energy Consumption (% of Total Final Energy Consumption)
- Sumber: World Bank – World Development Indicators
- Periode: 1960–2023
- Wilayah: Indonesia (dapat diperluas ke global)
- Format: Excel (.xls)
- Lokasi berkas: data/API_EG.FEC.RNEW.ZS_DS2_en_excel_v2_1167.xls

## Transformasi Data
Data asli berformat wide (tiap kolom adalah tahun). Untuk analisis/visualisasi, data diubah ke long format dengan struktur:
- Country Name: nama negara
- Year: tahun pengamatan
- Renewable Energy (%): persentase energi terbarukan terhadap total konsumsi energi

## Teknologi
- Python 3.x
- Streamlit
- Pandas
- Plotly Express
- OpenPyXL atau xlrd
- Virtual environment (.venv) untuk konsistensi dependensi

## Struktur Proyek
kbdv/
│
├── .venv/ # Virtual environment
├── data/
│ └── API_EG.FEC.RNEW.ZS_DS2_en_excel_v2_1167.xls
├── app.py # File utama dashboard
└── README.md # Dokumentasi proyek


---

## 📈 Informasi Strategis
Dashboard menyajikan minimal tiga informasi strategis:
1. Tren penggunaan energi terbarukan dari waktu ke waktu
2. Perbandingan nilai energi terbarukan antar periode
3. Analisis nilai rata-rata dan nilai tertinggi energi terbarukan

Visualisasi disajikan dalam bentuk grafik interaktif dan tabel.

---

## ▶️ Cara Menjalankan Aplikasi
1. Aktifkan virtual environment
2. Pastikan seluruh library telah terinstal
3. Jalankan perintah berikut:

```bash
streamlit run app.py
```

Dashboard akan terbuka otomatis di browser
---
## ⚠️ Catatan

Dashboard dijalankan secara lokal menggunakan Streamlit

Proyek ini dibuat untuk keperluan akademik

Data bersifat agregat nasional (tidak mencakup level provinsi/kabupaten)
---
## 👥 Tim Pengembang

Kelompok 5 – KBVD

Rixky Faturahman

Gilang Aldiano

Gading Pamungkas

---

## 📚 Referensi

World Bank, Renewable energy consumption (% of total final energy consumption), World Development Indicators.
https://data.worldbank.org/indicator/EG.FEC.RNEW.ZS
