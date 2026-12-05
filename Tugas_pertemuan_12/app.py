import os
import streamlit as st
import pandas as pd

st.title("Dashboard Pengeluaran Bulanan")

folder_saat_ini = os.path.dirname(__file__)
path_csv = os.path.join(folder_saat_ini, "pengeluaran.csv")

@st.cache_data
def muat_data(path):
    return pd.read_csv(path)

df = muat_data(path_csv)

# Membaca file CSV langsung dari folder proyek
df = muat_data(path_csv)

# --- BAGIAN SIDEBAR (FILTER) ---
st.sidebar.header("Filter Data")

# Filter multiselect berdasarkan kolom kategori
daftar_kategori = df["kategori"].unique()
kategori_pilihan = st.sidebar.selectbox(
    "Pilih Kategori",
    daftar_kategori,
index=0
)

# Menyaring data sesuai pilihan di sidebar
data_terfilter = df[df["kategori"] == kategori_pilihan]

# --- BAGIAN KONTEN UTAMA ---
# 1. Menampilkan 2 Metric menggunakan st.columns                        
kol1, kol2 = st.columns(2)

total_pengeluaran = data_terfilter["jumlah"].sum()
rata_pengeluaran = round(data_terfilter["jumlah"].mean())

kol1.metric("Total Pengeluaran", f"Rp {total_pengeluaran:,}")
kol2.metric("Rata-rata Transaksi", f"Rp {rata_pengeluaran:,}")

# 2. Menampilkan Tabel dan Grafik menggunakan st.tabs
tab1, tab2 = st.tabs(["Tabel Data", "Grafik Pengeluaran"])

with tab1:
    st.dataframe(data_terfilter, use_container_width=True)
    st.write("Jumlah transaksi:", len(data_terfilter))

with tab2:
    # Grafik batang pengeluaran per tanggal
    st.bar_chart(data_terfilter, x="tanggal", y="jumlah")
