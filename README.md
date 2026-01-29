# Dashboard Penggunaan Energi Terbarukan di Indonesia

## Deskripsi Proyek
Proyek ini merupakan tugas mata kuliah **KBVD (Komputasi Basis Visualisasi Data)** yang bertujuan untuk membangun sebuah **dashboard interaktif berbasis web** guna memvisualisasikan **tren penggunaan energi terbarukan di Indonesia**.

Dashboard dikembangkan menggunakan **Python** dengan framework **Streamlit**, serta memanfaatkan data publik resmi dari **World Bank**. Visualisasi yang dihasilkan diharapkan dapat memberikan informasi strategis terkait perkembangan transisi energi di Indonesia dari waktu ke waktu.

---

## Tujuan
Tujuan dari pembuatan dashboard ini adalah:
1. Menyajikan tren penggunaan energi terbarukan di Indonesia secara interaktif.
2. Memberikan informasi strategis berbasis data untuk mendukung pemahaman transisi energi.
3. Memenuhi kriteria penilaian tugas dashboard sesuai dengan rubrik dosen.

---

## Sumber Data
- **Nama Dataset**: Renewable Energy Consumption (% of Total Final Energy Consumption)
- **Sumber**: World Bank – World Development Indicators (WDI)
- **Periode Data**: 1960 – 2023
- **Negara Fokus**: Indonesia
- **Format Data**: Excel (.xls)

Dataset disimpan pada folder `data/` di dalam direktori proyek.

---

## Deskripsi Tabel Data
Data awal memiliki format **wide**, dengan kolom tahun (1960–2023). Data kemudian ditransformasikan menjadi **long format** untuk memudahkan proses analisis dan visualisasi.

### Struktur Tabel Setelah Transformasi

| Nama Kolom | Deskripsi |
|-----------|----------|
| Country Name | Nama negara |
| Year | Tahun pengamatan |
| Renewable Energy (%) | Persentase energi terbarukan terhadap total konsumsi energi |

---

## Tools dan Teknologi
Tools yang digunakan dalam proyek ini:
- Python 3.x
- Streamlit (web dashboard)
- Pandas (pengolahan data)
- Plotly (visualisasi interaktif)
- OpenPyXL (membaca file Excel)

Virtual environment (`.venv`) digunakan untuk menjaga konsistensi dependensi.

---

## Struktur Folder
Struktur direktori proyek adalah sebagai berikut:

kbdv/
│
├── .venv/ # Virtual environment
│
├── data/
│ └── API_EG.FEC.RNEW.ZS_DS2_en_excel_v2_1167.xls
│
├── app.py # File utama dashboard (Streamlit)
│
└── README.md # Dokumentasi proyek


---

## Informasi Strategis yang Disajikan
Dashboard ini menyajikan minimal tiga informasi strategis, yaitu:
1. **Tren penggunaan energi terbarukan di Indonesia dari tahun ke tahun**
2. **Perbandingan penggunaan energi terbarukan antar periode waktu**
3. **Nilai rata-rata dan nilai tertinggi penggunaan energi terbarukan**

---

## Cara Menjalankan Dashboard
Pastikan seluruh library telah terinstall dan virtual environment sudah aktif, kemudian jalankan perintah berikut:

```bash
streamlit run app.py
Dashboard akan terbuka secara otomatis melalui browser.

Catatan

Dashboard ini bersifat web-based dan dijalankan secara lokal menggunakan Streamlit. Proyek ini dibuat untuk keperluan akademik dan pembelajaran.

Penulis

Kelompok 5 – KBVD

Faturahman

Gilang

Gading
---