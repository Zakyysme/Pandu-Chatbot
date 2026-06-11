import streamlit as st
import base64
from nlu_engine import NLUEngine
from fsm_logic import FSMMachine

# --- FUNGSI BANTUAN UNTUK MEMBACA GAMBAR LOKAL ---
def get_base64_of_bin_file(bin_file):
    try:
        with open(bin_file, 'rb') as f:
            data = f.read()
        return base64.b64encode(data).decode()
    except FileNotFoundError:
        return ""

def inject_landing_and_ui_css():
    st.markdown("""
        <style>
        /* Pengaturan Dasar & Font */
        .stApp { 
            background-color: #F8F9FA; 
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2rem;
            max-width: 98%;
        }
        
        header[data-testid="stHeader"] { display: none; }

        /* Panic Button */
        .panic-button {
            background-color: #FF3B30;
            color: white;
            padding: 12px 20px;
            text-align: center;
            text-decoration: none;
            display: block;
            font-weight: 800;
            font-size: 15px;
            border-radius: 50px;
            width: 100%;
            margin-bottom: 20px;
            box-shadow: 0 6px 12px rgba(255, 59, 48, 0.2);
        }

        /* =========================================================
           HERO SECTION & KARTU (Halaman Beranda)
           ========================================================= */
        .hero-section {
            display: flex;
            align-items: center;
            justify-content: space-between;
            background-color: #EDF2F7; 
            padding: 60px 50px;
            border-radius: 24px;
            margin-bottom: 40px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.02);
            gap: 40px;
        }
        
        .hero-text { flex: 1.2; }
        .hero-text h1 {
            color: #1A202C;
            font-size: 44px;
            font-weight: 900;
            margin-bottom: 20px;
            line-height: 1.2;
        }
        .hero-text p {
            color: #718096;
            font-size: 18px;
            line-height: 1.6;
            margin-bottom: 0;
            max-width: 90%;
        }
        
        .hero-image {
            flex: 0.8;
            display: flex;
            justify-content: center;
        }
        .hero-image img {
            width: 100%;
            max-width: 400px;
            height: auto;
            border-radius: 20px;
            box-shadow: 0 15px 35px rgba(0,0,0,0.1);
            object-fit: cover;
        }

        @media (max-width: 768px) {
            .hero-section { flex-direction: column; text-align: center; }
            .hero-text { padding-right: 0; margin-bottom: 30px; }
            .hero-text p { max-width: 100%; }
        }

        .card-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 25px;
            margin-bottom: 35px;
        }
        .menu-card {
            padding: 35px 25px;
            border-radius: 20px;
            color: white;
            box-shadow: 0 10px 25px rgba(0,0,0,0.05);
            transition: transform 0.2s;
        }
        .menu-card:hover { transform: translateY(-5px); }
        
        .card-kdrt { background: linear-gradient(135deg, #D4A347 0%, #33291F 100%); }
        .card-keluarga { background: linear-gradient(135deg, #F5B041 0%, #D35400 100%); }
        .card-lbh { background: linear-gradient(135deg, #3498DB 0%, #1A5276 100%); }
        
        .menu-card h3 { font-size: 22px; font-weight: 800; margin-bottom: 12px; color: white; }
        .menu-card p { font-size: 14px; opacity: 0.95; margin-bottom: 0; line-height: 1.6; }

        /* =========================================================
           WIDGET MELAYANG CHATBOT
           ========================================================= */
        span.floating-btn-anchor, span.floating-widget-anchor { display: none; }
        div.element-container:has(span.floating-btn-anchor), 
        div.element-container:has(span.floating-widget-anchor) { display: none !important; }

        div[data-testid="stVerticalBlock"]:has(> div.element-container span.floating-btn-anchor) {
            position: fixed !important;
            bottom: 30px !important;
            right: 30px !important;
            width: auto !important;
            z-index: 999999 !important;
        }
        
        div[data-testid="stVerticalBlock"]:has(> div.element-container span.floating-btn-anchor) button {
            background-color: #1E698D !important;
            color: white !important;
            border-radius: 50px !important;
            padding: 16px 32px !important;
            font-weight: 700 !important;
            font-size: 16px !important;
            box-shadow: 0 8px 24px rgba(30, 105, 141, 0.4) !important;
            border: none !important;
            transition: transform 0.2s;
        }
        div[data-testid="stVerticalBlock"]:has(> div.element-container span.floating-btn-anchor) button:hover {
            transform: translateY(-5px);
        }

        div[data-testid="stVerticalBlock"]:has(> div.element-container span.floating-widget-anchor) {
            position: fixed !important;
            bottom: 30px !important;
            right: 30px !important;
            width: 380px !important;
            z-index: 999999 !important;
            background-color: #FFFFFF !important;
            border-radius: 20px !important;
            box-shadow: 0 12px 40px rgba(0,0,0,0.2) !important;
            border: 1px solid #EAECEE !important;
            padding: 20px !important;
        }

        .chat-scroll-area {
            height: 380px; 
            overflow-y: auto;
            padding-right: 10px;
            margin-bottom: 15px;
            display: flex;
            flex-direction: column;
        }
        .chat-scroll-area::-webkit-scrollbar { width: 6px; }
        .chat-scroll-area::-webkit-scrollbar-track { background: #F8F9FA; }
        .chat-scroll-area::-webkit-scrollbar-thumb { background: #D8BFD8; border-radius: 10px; }

        .chat-bot-mini {
            background-color: #F8F9FA;
            border-left: 4px solid #1E698D;
            padding: 12px;
            border-radius: 4px 12px 12px 12px;
            margin-bottom: 12px;
            font-size: 14px;
            color: #333333;
            align-self: flex-start;
            max-width: 90%;
            box-shadow: 0 2px 5px rgba(0,0,0,0.02);
        }
        .chat-user-mini {
            background-color: #1E698D;
            color: white;
            padding: 12px;
            border-radius: 12px 4px 12px 12px;
            margin-bottom: 12px;
            font-size: 14px;
            align-self: flex-end;
            max-width: 90%;
            text-align: left;
            box-shadow: 0 2px 5px rgba(0,0,0,0.05);
        }
        </style>
    """, unsafe_allow_html=True)

def handle_chat_input():
    user_input = st.session_state.widget_input
    if user_input.strip() != "":
        st.session_state.chat_history.append({"role": "user", "text": user_input})
        intent = NLUEngine.extract_intent(user_input)
        response = st.session_state.fsm.process_transition(intent)
        st.session_state.chat_history.append({"role": "bot", "text": response})
        st.session_state.widget_input = ""

# ==========================================
# KOMPONEN NAVIGASI (Perbaikan SPA Bebas Bug)
# ==========================================
def navigate_to(page_name):
    """Fungsi Callback untuk mengubah halaman secara instan"""
    st.session_state.page = page_name

def render_navbar():
    # Menggunakan Native st.button Streamlit
    col_logo, col1, col2, col3 = st.columns([4, 1.2, 1.2, 1.5])
    
    with col_logo:
        st.markdown("<div style='font-weight: 900; font-size: 32px; color: #1A365D; margin-top: -5px;'>PANDU</div>", unsafe_allow_html=True)
        
    with col1:
        st.button("Beranda", use_container_width=True, 
                  type="primary" if st.session_state.page == "Beranda" else "secondary", 
                  on_click=navigate_to, args=("Beranda",))
    with col2:
        st.button("Informasi", use_container_width=True, 
                  type="primary" if st.session_state.page == "Informasi" else "secondary", 
                  on_click=navigate_to, args=("Informasi",))
    with col3:
        st.button("Hubungi Kami", use_container_width=True, 
                  type="primary" if st.session_state.page == "Hubungi Kami" else "secondary", 
                  on_click=navigate_to, args=("Hubungi Kami",))
        
    st.markdown("<hr style='margin-top: 0px; margin-bottom: 25px; border:0; border-top:1px solid #EAECEE;' />", unsafe_allow_html=True)

# ==========================================
# HALAMAN 1: BERANDA
# ==========================================
def render_beranda():
    nama_file_gambar = "law.jpg" 
    img_base64 = get_base64_of_bin_file(nama_file_gambar)
    
    if img_base64:
        img_html = f'<img src="data:image/jpeg;base64,{img_base64}" alt="Gambar Ilustrasi Hukum">'
    else:
        img_html = '<div style="width:100%; height:300px; background:#ccc; border-radius:20px; display:flex; align-items:center; justify-content:center;">Gambar law.jpg tidak ditemukan</div>'
    
    st.markdown(f"""
        <div class="hero-section">
            <div class="hero-text">
                <h1>Sistem Panduan &<br>Perlindungan Hukum</h1>
                <p>Platform informasi digital terpadu yang menyediakan bantuan hukum terstruktur, aman, dan rahasia untuk kasus kekerasan dalam rumah tangga serta hukum keluarga.</p>
            </div>
            <div class="hero-image">
                {img_html}
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
        <div class="card-grid">
            <div class="menu-card card-kdrt">
                <h3>Kekerasan Domestik</h3>
                <p>Panduan langkah darurat, pelaporan KDRT, dan perlindungan hak perempuan.</p>
            </div>
            <div class="menu-card card-keluarga">
                <h3>Hukum Keluarga</h3>
                <p>Informasi dokumentasi pernikahan, hak asuh anak, dan tuntutan nafkah sesuai undang-undang.</p>
            </div>
            <div class="menu-card card-lbh">
                <h3>Bantuan LBH</h3>
                <p>Daftar Lembaga Bantuan Hukum (LBH) terdekat untuk pendampingan pengacara gratis.</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

# ==========================================
# HALAMAN 2: INFORMASI
# ==========================================
def render_informasi():
    st.markdown("""
        <div style="background-color: white; padding: 40px; border-radius: 20px; box-shadow: 0 4px 15px rgba(0,0,0,0.03);">
            <h2 style="color: #1A365D; border-bottom: 2px solid #EDF2F7; padding-bottom: 15px;">Pusat Informasi Hukum</h2>
            <br>
            <h4 style="color: #2D3748;">1. Undang-Undang PKDRT</h4>
            <p style="color: #4A5568; line-height: 1.6;">UU No. 23 Tahun 2004 tentang Penghapusan Kekerasan Dalam Rumah Tangga memberikan perlindungan tegas terhadap hak-hak korban kekerasan fisik, psikis, seksual, maupun penelantaran ekonomi.</p>
            <br>
            <h4 style="color: #2D3748;">2. Hukum Perkawinan dan Hak Asuh</h4>
            <p style="color: #4A5568; line-height: 1.6;">Menurut Kompilasi Hukum Islam (KHI) dan UU Perkawinan No. 1 Tahun 1974, hak asuh anak di bawah umur 12 tahun secara mutlak berada di tangan ibu, kecuali terbukti dapat membahayakan anak.</p>
            <br>
            <h4 style="color: #2D3748;">3. Bantuan Lembaga Hukum (LBH)</h4>
            <p style="color: #4A5568; line-height: 1.6;">Negara menjamin hak konstitusional setiap warga negara untuk mendapatkan perlakuan yang sama di mata hukum melalui pendampingan LBH Pro Bono (Gratis).</p>
        </div>
    """, unsafe_allow_html=True)

# ==========================================
# HALAMAN 3: HUBUNGI KAMI
# ==========================================
def render_kontak():
    st.markdown("""
        <div style="background-color: white; padding: 40px; border-radius: 20px; box-shadow: 0 4px 15px rgba(0,0,0,0.03);">
            <h2 style="color: #1A365D; border-bottom: 2px solid #EDF2F7; padding-bottom: 15px;">Direktori Kontak Darurat</h2>
            <br>
            <p style="color: #4A5568; line-height: 1.6;">Jika Anda atau seseorang yang Anda kenal berada dalam bahaya, segera hubungi otoritas terkait:</p>
            <ul style="color: #4A5568; line-height: 2;">
                <li>🚨 <b>Panggilan Darurat Polisi:</b> 112 atau 110</li>
                <li>📞 <b>Layanan Sahabat Perempuan dan Anak (SAPA 129):</b> 129</li>
                <li>📱 <b>WhatsApp SAPA 129:</b> 08111-129-129</li>
                <li>🏢 <b>Komnas Perempuan:</b> 021-3903963</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

def main():
    st.set_page_config(page_title="Portal Perlindungan Hukum", page_icon="⚖️", layout="wide")
    inject_landing_and_ui_css()

    # Inisialisasi State FSM, Obrolan, dan Halaman
    if 'page' not in st.session_state:
        st.session_state.page = "Beranda"
        
    if 'show_chat' not in st.session_state:
        st.session_state.show_chat = False
        
    if 'fsm' not in st.session_state:
        st.session_state.fsm = FSMMachine()
        st.session_state.chat_history = [
            {"role": "bot", "text": "Halo, saya Chatbot Layanan Hukum Perempuan & Anak. Apakah Anda ingin info tentang KDRT/Kekerasan, Hukum Keluarga/Perceraian, atau Butuh Konsultasi?"}
        ]

    # 1. Tampilkan Navbar
    render_navbar()
    
    # 2. Routing Halaman Berdasarkan State Terkini
    if st.session_state.page == "Beranda":
        render_beranda()
    elif st.session_state.page == "Informasi":
        render_informasi()
    elif st.session_state.page == "Hubungi Kami":
        render_kontak()

    # 3. Widget Melayang Chatbot
    if not st.session_state.show_chat:
        with st.container():
            st.markdown('<span class="floating-btn-anchor"></span>', unsafe_allow_html=True)
            if st.button("💬 Buka Konsultasi", key="btn_open_chat"):
                st.session_state.show_chat = True
                st.rerun()
    else:
        with st.container():
            st.markdown('<span class="floating-widget-anchor"></span>', unsafe_allow_html=True)
            
            col_head, col_close = st.columns([5, 1])
            with col_head:
                st.markdown("<b style='color:#2C3E50; font-size:16px; margin-top:5px;'>⚖️ Asisten Hukum PPA</b>", unsafe_allow_html=True)
            with col_close:
                if st.button("✖", key="btn_close_chat", help="Tutup Chatbot"):
                    st.session_state.show_chat = False
                    st.rerun()
            
            st.markdown("<hr style='margin:10px 0; border:0; border-top:1px solid #EAECEE;' />", unsafe_allow_html=True)
            
            messages_html = "<div class='chat-scroll-area'>"
            for chat in st.session_state.chat_history:
                if chat['role'] == 'bot':
                    messages_html += f"<div class='chat-bot-mini'>🤖 {chat['text']}</div>"
                else:
                    messages_html += f"<div class='chat-user-mini'>{chat['text']}</div>"
            messages_html += "</div>"
            st.markdown(messages_html, unsafe_allow_html=True)
            
            st.text_input(
                "Tulis pesan...", 
                key="widget_input", 
                placeholder="Ketik pesan lalu tekan Enter...", 
                label_visibility="collapsed",
                on_change=handle_chat_input
            )

if __name__ == "__main__":
    main()