

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Dashboard Futsal Kelas",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ Dashboard Skor Tim Futsal Kelas")
st.write("Informasi hasil pertandingan dan klasemen futsal kelas")

# Upload file CSV
file = st.sidebar.file_uploader(
    "Unggah Data Pertandingan (CSV)",
    type="csv"
)

if file is not None:
    df = pd.read_csv(file)

    # Filter nama tim
    tim = st.sidebar.selectbox(
        "Pilih Tim",
        df["tim"].unique()
    )

    data = df[df["tim"] == tim]

    # Menghitung statistik
    total_main = len(data)
    menang = (data["hasil"] == "Menang").sum()
    kalah = (data["hasil"] == "Kalah").sum()
    seri = (data["hasil"] == "Seri").sum()
    total_skor = data["skor"].sum()

    # Tampilan statistik
    st.subheader(f"Statistik Tim: {tim}")

    kol1, kol2, kol3, kol4 = st.columns(4)

    kol1.metric("Jumlah Pertandingan", total_main)
    kol2.metric("Menang 🏆", menang)
    kol3.metric("Kalah", kalah)
    kol4.metric("Total Gol ⚽", total_skor)

    # Tab dashboard
    tab1, tab2, tab3 = st.tabs([
        "📋 Data Pertandingan",
        "📊 Grafik Skor",
        "🏆 Klasemen"
    ])

    with tab1:
        st.subheader("Riwayat Pertandingan")
        st.dataframe(data, use_container_width=True)

    with tab2:
        st.subheader("Grafik Skor Tim")
        st.bar_chart(data, x="lawan", y="skor")

    with tab3:
        st.subheader("Klasemen Tim Futsal")

        klasemen = df.groupby("tim").agg(
            Main=("hasil", "count"),
            Menang=("hasil", lambda x: (x == "Menang").sum()),
            Kalah=("hasil", lambda x: (x == "Kalah").sum()),
            Seri=("hasil", lambda x: (x == "Seri").sum()),
            Gol=("skor", "sum")
        ).reset_index()

        klasemen["Poin"] = (
            klasemen["Menang"] * 3 +
            klasemen["Seri"]
        )

        klasemen = klasemen.sort_values(
            by="Poin",
            ascending=False
        )

        st.dataframe(
            klasemen,
            use_container_width=True,
            hide_index=True
        )

else:
    st.info(
        "Silakan unggah file CSV dengan kolom: "
        "tim, lawan, skor, hasil"
    )

    st.write("Contoh format data CSV:")
    contoh = pd.DataFrame({
        "tim": ["Kelas A", "Kelas A", "Kelas B", "Kelas B"],
        "lawan": ["Kelas B", "Kelas C", "Kelas C", "Kelas A"],
        "skor": [3, 2, 1, 4],
        "hasil": ["Menang", "Menang", "Kalah", "Menang"]
    })

    st.dataframe(contoh, hide_index=True)
