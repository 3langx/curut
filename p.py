import streamlit as st

st.set_page_config(page_title="Ajakan Main Kartu", page_icon="🃏")

st.title("🃏 INFO LAWAN MALAM INI!")

st.write("""
Halo para curut 👋  
Adakah lawan malam ini.
""")

st.subheader("Detail Acara")
st.write("📅 Waktu : Malam ini")
st.write("📍 Tempat : Rumah siapa?")
st.write("🎮 Permainan : remi/song")

if st.button("Saya Ikut!"):
    st.success("Mantap! Sampai ketemu malam ini curut 😄")
    st.image("https://www.startpage.com/av/proxy-image?piurl=https%3A%2F%2Ftse3.mm.bing.net%2Fth%2Fid%2FOIP.X1eJAVr8HDl2bcYj4niAeAHaEs%3Fpid%3DApi&sp=1773395661T88482cc76e5f569cc9d77b6bedd3ddee9162bda01cc71a2b1ae4cf5cc664be1e", width=200)