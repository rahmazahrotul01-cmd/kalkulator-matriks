import streamlit as st 
import numpy as np

st.set_page_config(
    page_title="Kalkulator Matriks",
    page_icon="🧮",
    layout="centered"
)

st.title("🧮 Kalkulator Matriks 2x2")
st.write("Aplikasi untuk membantu pembelajaran operasi matriks.")

st.divider()

def input_matriks(nama_matriks):
    st.subheader(f"Matriks {nama_matriks}")
    col1, col2 = st.columns(2)
    with col1:
        a11 = st.number_input(f"{nama_matriks}[1][1]", value=0.0, key=f"{nama_matriks}11")
        a21 = st.number_input(f"{nama_matriks}[2][1]", value=0.0, key=f"{nama_matriks}21")
    with col2:
        a12 = st.number_input(f"{nama_matriks}[1][2]", value=0.0, key=f"{nama_matriks}12")
        a22 = st.number_input(f"{nama_matriks}[2][2]", value=0.0, key=f"{nama_matriks}22")
    return np.array([[a11, a12], [a21, a22]])

matriks_a = input_matriks("A")
matriks_b = input_matriks("B")

st.divider()
st.subheader("Pilih Operasi")

operasi = st.selectbox(
    "Operasi matriks",
    [
        "Penjumlahan (A + B)",
        "Pengurangan (A - B)",
        "Perkalian (A x B)",
        "Transpose Matriks A",
        "Determinan Matriks A",
        "Invers Matriks A"
    ]
)

hitung = st.button("Hitung", use_container_width=True)

if hitung:
    st.divider()
    st.subheader("Hasil Perhitungan")

    if operasi == "Penjumlahan (A + B)":
        st.write("Hasil A + B:")
        st.write(matriks_a + matriks_b)

    elif operasi == "Pengurangan (A - B)":
        st.write("Hasil A - B:")
        st.write(matriks_a - matriks_b)

    elif operasi == "Perkalian (A x B)":
        st.write("Hasil A x B:")
        st.write(np.dot(matriks_a, matriks_b))

    elif operasi == "Transpose Matriks A":
        st.write("Hasil Transpose Matriks A:")
        st.write(matriks_a.T)

    elif operasi == "Determinan Matriks A":
        determinan = np.linalg.det(matriks_a)
        st.write("Determinan Matriks A:")
        st.write(round(determinan, 4))

    elif operasi == "Invers Matriks A":
        determinan = np.linalg.det(matriks_a)
        if abs(determinan) < 1e-10:
            st.error("Matriks A tidak memiliki invers karena determinannya 0.")
        else:
            st.write("Invers Matriks A:")
            st.write(np.linalg.inv(matriks_a))
else:
    st.info("Masukkan angka matriks, pilih operasi, lalu klik tombol Hitung.")

st.divider()
st.caption("Aplikasi Kalkulator Matriks Berbasis Web Menggunakan Streamlit")