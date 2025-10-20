"""
MoodMasak Chatbot - Streamlit Web App
Aplikasi web chatbot sederhana menggunakan Streamlit
"""

import streamlit as st
from chatbot import MoodMasakChatbot

# Konfigurasi halaman
st.set_page_config(
    page_title="MoodMasak Chatbot",
    page_icon="🍳",
    layout="centered"
)

# Inisialisasi chatbot di session state
if 'chatbot' not in st.session_state:
    st.session_state.chatbot = MoodMasakChatbot()
    st.session_state.messages = []

# Header
st.title("🍳 MoodMasak Chatbot")
st.markdown("**Asisten AI untuk Rekomendasi Resep Berdasarkan Mood & Cuaca**")
st.divider()

# Tombol Reset
col1, col2 = st.columns([4, 1])
with col2:
    if st.button("🔄 Reset", use_container_width=True):
        st.session_state.chatbot.reset_conversation()
        st.session_state.messages = []
        st.rerun()

# Tampilkan pesan selamat datang jika belum ada pesan
if len(st.session_state.messages) == 0:
    with st.chat_message("assistant"):
        st.markdown("""
        **Halooo! 👋**
        
        Aku MoodMasak, teman ngobrol yang juga jago masak! 😊
        
        Gimana kabarnya hari ini? Udah makan belum? Atau lagi pengen ngobrol aja?
        
        Aku bisa:
        - Ngobrol santai dan bercanda 💬
        - Kasih rekomendasi resep kalau kamu butuh 🍳
        - Bantu cari resep yang cocok sama mood kamu 🎭
        - Kasih ide masakan sesuai cuaca ☀️
        
        Yuk ngobrol! Cerita aja, lagi ngapain? 😄
        """)

# Tampilkan riwayat chat
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Input dari user
if prompt := st.chat_input("Ketik pesan kamu di sini..."):
    # Tambahkan pesan user ke riwayat
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Tampilkan pesan user
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate response dari chatbot
    with st.chat_message("assistant"):
        with st.spinner("Sedang berpikir..."):
            response = st.session_state.chatbot.generate_response(prompt)
            st.markdown(response)
    
    # Tambahkan response ke riwayat
    st.session_state.messages.append({"role": "assistant", "content": response})

# Sidebar dengan informasi
with st.sidebar:
    st.header("💡 Tips Ngobrol")
    st.markdown("""
    - Ngobrol aja santai kayak sama teman
    - Cerita mood kamu, aku bakal dengerin
    - Kalau butuh resep, tinggal bilang aja
    - Bisa bercanda, curhat, atau nanya-nanya
    - Ketik `help` kalau butuh bantuan
    """)
    
    st.divider()
    
    st.header("🗣️ Contoh Obrolan")
    
    if st.button("Halo! 👋", use_container_width=True):
        st.session_state.messages.append({"role": "user", "content": "Halo!"})
        st.rerun()
    
    if st.button("Aku lagi bete nih 😔", use_container_width=True):
        st.session_state.messages.append({"role": "user", "content": "Aku lagi bete nih"})
        st.rerun()
    
    if st.button("Lagi hujan, enak makan apa ya? 🌧️", use_container_width=True):
        st.session_state.messages.append({"role": "user", "content": "Lagi hujan, enak makan apa ya?"})
        st.rerun()
    
    if st.button("Pengen masak yang gampang 🍳", use_container_width=True):
        st.session_state.messages.append({"role": "user", "content": "Pengen masak yang gampang"})
        st.rerun()
    
    st.divider()
    
    st.caption("Dibuat dengan ❤️ menggunakan Streamlit & Python")
