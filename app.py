import streamlit as st
import pandas as pd
import plotly.express as px

# ======================
# KONFIGURASI HALAMAN
# ======================
st.set_page_config(
    page_title="Dashboard Energi Terbarukan",
    layout="wide"
)

# ======================
# LOAD DATA
# ======================
df = pd.read_excel(
    "data/API_EG.FEC.RNEW.ZS_DS2_en_excel_v2_1167.xls",
    sheet_name="Data",
    header=3
)

df.columns = df.columns.astype(str).str.strip()

# Ubah format wide ke long
year_cols = [col for col in df.columns if col.isdigit()]
df_long = df.melt(
    id_vars=["Country Name", "Country Code"],
    value_vars=year_cols,
    var_name="Year",
    value_name="Renewable Energy (%)"
)

df_long["Year"] = df_long["Year"].astype(int)
df_long = df_long.dropna()

# ======================
# SIDEBAR MENU
# ======================
st.sidebar.title("Menu Dashboard")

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

selected_country = st.sidebar.selectbox(
    "Pilih Negara",
    sorted(df_long["Country Name"].unique()),
    index=sorted(df_long["Country Name"].unique()).index("Indonesia")
)

year_range = st.sidebar.slider(
    "Rentang Tahun (Grafik)",
    min_value=int(df_long["Year"].min()),
    max_value=int(df_long["Year"].max()),
    value=(1990, int(df_long["Year"].max()))
)

selected_year = st.sidebar.selectbox(
    "Tahun (Tabel & Peta)",
    sorted(df_long["Year"].unique(), reverse=True)
)

# ======================
# DATA FILTER
# ======================
trend_df = df_long[
    (df_long["Country Name"] == selected_country) &
    (df_long["Year"] >= year_range[0]) &
    (df_long["Year"] <= year_range[1])
]

latest_df = df_long[df_long["Year"] == selected_year]

top10_df = (
    latest_df.sort_values("Renewable Energy (%)", ascending=False)
    .head(10)
)

# ======================
# DASHBOARD UTAMA
# ======================
if menu == "🏠 Dashboard Utama":
    st.title("Dashboard Penggunaan Energi Terbarukan Dunia")
    st.caption("Sumber Data: World Bank – World Development Indicators")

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
        st.subheader("📋 Top 10 Negara Energi Terbarukan")
        st.dataframe(top10_df, use_container_width=True)

    st.subheader("🗺 Peta Sebaran Energi Terbarukan Dunia")
    fig_map = px.choropleth(
        latest_df,
        locations="Country Code",
        color="Renewable Energy (%)",
        hover_name="Country Name",
        color_continuous_scale="YlGn"
    )
    st.plotly_chart(fig_map, use_container_width=True)

# ======================
# MENU CHART
# ======================
elif menu == "📈 Chart":
    st.title("Tren Energi Terbarukan")
    fig = px.line(
        trend_df,
        x="Year",
        y="Renewable Energy (%)",
        markers=True
    )
    st.plotly_chart(fig, use_container_width=True)

# ======================
# MENU TABEL
# ======================
elif menu == "📋 Tabel":
    st.title("Tabel Perbandingan Energi Terbarukan")
    st.dataframe(top10_df, use_container_width=True)

# ======================
# MENU MAP
# ======================
elif menu == "🗺 Map":
    st.title("Peta Energi Terbarukan Dunia")
    fig = px.choropleth(
        latest_df,
        locations="Country Code",
        color="Renewable Energy (%)",
        hover_name="Country Name",
        color_continuous_scale="YlGn"
    )
    st.plotly_chart(fig, use_container_width=True)

# ======================
# DATA STORYTELLING
# ======================
elif menu == "📖 Data Storytelling":
    st.title("Data Storytelling: Energi Terbarukan Dunia")

    st.markdown("""
    **Insight 1 – Tren Global**  
    Grafik menunjukkan bahwa beberapa negara mengalami penurunan persentase energi terbarukan
    karena peningkatan konsumsi energi fosil, meskipun kapasitas energi hijau meningkat.

    **Insight 2 – Perbandingan Negara**  
    Negara dengan tingkat energi terbarukan tinggi umumnya memiliki ketergantungan besar
    pada tenaga air dan biomassa.

    **Insight 3 – Pola Geografis**  
    Negara berkembang cenderung memiliki persentase energi terbarukan lebih tinggi
    dibandingkan negara industri, namun bukan berarti lebih ramah lingkungan secara absolut.
    """)
# ====================== END OF FILE ======================