import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================================
# KONFIGURASI HALAMAN
# =====================================================
st.set_page_config(
    page_title="Dashboard Energi Terbarukan",
    layout="wide"
)

st.title("🌱 Dashboard Penggunaan Energi Terbarukan Dunia")
st.caption("Sumber Data: World Bank – World Development Indicators")

# =====================================================
# LOAD & VALIDASI DATA
# =====================================================
DATA_PATH = "data/API_EG.FEC.RNEW.ZS_DS2_en_excel_v2_1167.xls"

try:
    df = pd.read_excel(
        DATA_PATH,
        sheet_name="Data",
        header=3
    )
except Exception as e:
    st.error("Gagal membaca file Excel. Pastikan file tersedia dan library xlrd sudah terpasang.")
    st.stop()

# Bersihkan nama kolom
df.columns = df.columns.astype(str).str.strip()

# Validasi kolom penting
required_cols = {"Country Name", "Country Code"}
if not required_cols.issubset(df.columns):
    st.error("Kolom 'Country Name' atau 'Country Code' tidak ditemukan pada dataset.")
    st.stop()

# =====================================================
# TRANSFORMASI DATA (WIDE -> LONG)
# =====================================================
year_cols = [col for col in df.columns if str(col).isdigit()]

df_long = df.melt(
    id_vars=["Country Name", "Country Code"],
    value_vars=year_cols,
    var_name="Year",
    value_name="Renewable Energy (%)"
)

# Konversi tipe data
df_long["Year"] = pd.to_numeric(df_long["Year"], errors="coerce")
df_long["Renewable Energy (%)"] = pd.to_numeric(
    df_long["Renewable Energy (%)"], errors="coerce"
)

# Hapus data tidak valid
df_long = df_long.dropna(subset=["Year", "Renewable Energy (%)"])

df_long["Year"] = df_long["Year"].astype(int)

# =====================================================
# SIDEBAR (FILTER & MENU)
# =====================================================
st.sidebar.header("⚙️ Pengaturan Dashboard")

menu = st.sidebar.radio(
    "Pilih Tampilan",
    [
        "🏠 Dashboard Utama",
        "📈 Chart",
        "📋 Tabel",
        "🗺 Map",
        "📖 Data Storytelling"
    ]
)

st.sidebar.markdown("---")

# Pilihan negara (aman kalau Indonesia tidak ada)
countries = sorted(df_long["Country Name"].unique())
default_country = "Indonesia" if "Indonesia" in countries else countries[0]

selected_country = st.sidebar.selectbox(
    "Pilih Negara",
    countries,
    index=countries.index(default_country)
)

# Rentang tahun untuk grafik
min_year = int(df_long["Year"].min())
max_year = int(df_long["Year"].max())

year_range = st.sidebar.slider(
    "Rentang Tahun (Grafik)",
    min_value=min_year,
    max_value=max_year,
    value=(1990 if min_year <= 1990 else min_year, max_year)
)

# Tahun snapshot untuk tabel & peta
selected_year = st.sidebar.selectbox(
    "Tahun (Tabel & Peta)",
    sorted(df_long["Year"].unique(), reverse=True)
)

# =====================================================
# FILTER DATA
# =====================================================
trend_df = df_long[
    (df_long["Country Name"] == selected_country) &
    (df_long["Year"] >= year_range[0]) &
    (df_long["Year"] <= year_range[1])
]

latest_df = df_long[df_long["Year"] == selected_year]

top10_df = (
    latest_df
    .sort_values("Renewable Energy (%)", ascending=False)
    .head(10)
)

# =====================================================
# DASHBOARD UTAMA
# =====================================================
if menu == "🏠 Dashboard Utama":

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📈 Tren Energi Terbarukan")
        fig_line = px.line(
            trend_df,
            x="Year",
            y="Renewable Energy (%)",
            markers=True
        )
        st.plotly_chart(fig_line, use_container_width=True)

    with col2:
        st.subheader(f"📋 Top 10 Negara ({selected_year})")
        st.dataframe(
            top10_df[["Country Name", "Renewable Energy (%)"]],
            use_container_width=True
        )

    st.subheader("🗺 Peta Sebaran Energi Terbarukan Dunia")
    fig_map = px.choropleth(
        latest_df,
        locations="Country Code",
        color="Renewable Energy (%)",
        hover_name="Country Name",
        color_continuous_scale="YlGn"
    )
    st.plotly_chart(fig_map, use_container_width=True)

# =====================================================
# MENU CHART
# =====================================================
elif menu == "📈 Chart":
    st.subheader(f"Tren Energi Terbarukan – {selected_country}")
    fig = px.line(
        trend_df,
        x="Year",
        y="Renewable Energy (%)",
        markers=True
    )
    st.plotly_chart(fig, use_container_width=True)

# =====================================================
# MENU TABEL
# =====================================================
elif menu == "📋 Tabel":
    st.subheader(f"Top 10 Negara Energi Terbarukan – {selected_year}")
    st.dataframe(
        top10_df[["Country Name", "Renewable Energy (%)"]],
        use_container_width=True
    )

    # Tombol download CSV
    csv = top10_df.to_csv(index=False)
    st.download_button(
        "⬇️ Download Tabel (CSV)",
        csv,
        file_name=f"top10_renewable_{selected_year}.csv",
        mime="text/csv"
    )

# =====================================================
# MENU MAP
# =====================================================
elif menu == "🗺 Map":
    st.subheader(f"Peta Energi Terbarukan Dunia – {selected_year}")
    fig = px.choropleth(
        latest_df,
        locations="Country Code",
        color="Renewable Energy (%)",
        hover_name="Country Name",
        color_continuous_scale="YlGn"
    )
    st.plotly_chart(fig, use_container_width=True)

# =====================================================
# DATA STORYTELLING
# =====================================================
elif menu == "📖 Data Storytelling":
    st.subheader("📖 Data Storytelling: Energi Terbarukan Dunia")

    st.markdown("""
### Insight 1 – Tren Jangka Panjang  
Beberapa negara menunjukkan penurunan persentase energi terbarukan seiring meningkatnya konsumsi energi fosil,
meskipun kapasitas energi hijau secara absolut bertambah.

### Insight 2 – Benchmark Internasional  
Negara dengan persentase energi terbarukan tinggi umumnya bergantung pada tenaga air dan biomassa,
yang dapat dijadikan referensi kebijakan bagi negara lain.

### Insight 3 – Pola Geografis  
Negara berkembang sering memiliki persentase energi terbarukan lebih tinggi dibanding negara industri,
namun hal ini tidak selalu mencerminkan tingkat emisi karbon yang lebih rendah secara absolut.
""")

# =====================================================
# FOOTER
# =====================================================
st.markdown("---")
st.caption("© 2026 – Dashboard Energi Terbarukan | Kelompok KBVD")
