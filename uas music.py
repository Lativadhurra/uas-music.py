import streamlit as st

# Class untuk Lagu
class Lagu:
    def __init__(self, judul, artis):
        self.judul = judul
        self.artis = artis

    def tampilkan_info(self):
        print(f"{self.judul} - {self.artis}")
 
 # Data disimpan di list session_state
if 'data_Musik' not in st.session_state:
    st.session_state.data_Musik = []

#format penulisan biasa
st.write("### Playlist Musik: ")
st.write("1. Tampilkan Semua Lagu")
st.write("2. Tambah Lagu")
st.write("3. Cari Lagu")
st.write("4. Urutkan Lagu")
st.write("5. Hapus Lagu")
st.write("6. Keluar")

menu = st.text_input("Masukkan angka playlist (1-6):")

#fungsi cari lagu
if playlist == "1":
    st.subheader("Tampilan Semua Lagu")
    if st.session_state.tampilan_semua_lagu:
        for i, lagu in enumerate(st.session_state.tampilan_semua_lagu):
            st.write(f"{i+1}. {lagu}")
    else:
        st.info("Belum Ada Lagu")

elif playlist == "2":
    st.subheader("Tambahkan Lagu")
    judul = st.text_input("Masukan judul")
    if st.button("Simpan"):
        if judul:
            lagu = Lagu(judul)
            st.session_state.tampilan_semua_lagu.append(lagu)
            st.success("lagu berhasil ditambahkan. ")
        else:
            st.warning("Lagu tidak ditemukan. ")

elif playlist == "3":
    st.subheader("Cari Lagu")
    kata_kunci = st.text_input("Masukkan kata kunci judul/artis")
    if kata_kunci:
        hasil = cari_lagu(st.session_state.playlist, kata_kunci)
        if not hasil:
            st.info("Lagu tidak ditemukan.")
        else:
            st.write("### Hasil Pencarian:")
            for lagu in hasil:
                st.write(lagu.tampilkan_semua_lagu())
            
elif playlist == "4":
    st.subheader("Playlist Urut Judul")
    if not st.session_state.playlist:
        st.info("Playlist kosong.")
    else:
        playlist_sorted = sorted(st.session_state.playlist, key=lambda x: x.judul.lower())
        for lagu in playlist_sorted:
            st.write(lagu.tampilkan_semua_lagu())

elif playlist == "5":
    st.subheader("Hapus Lagu")

elif playlist != "":
    st.warning("Masukan angka 1 - 6 sesuai Playlist musik")

            