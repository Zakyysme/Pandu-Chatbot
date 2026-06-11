class FSMMachine:
    def __init__(self, start_state='START'):
        self.current_state = start_state

    def process_transition(self, intent: str) -> str:
        # ==========================================
        # 1. OVERRIDE DARURAT & RESPONS SOPAN (Bisa di state manapun)
        # ==========================================
        if intent == 'intent_emergency':
            self.current_state = 'EMERGENCY_SOS'
            return "⚠️ BAHAYA TERDETEKSI. Segera hubungi Polisi (112) atau SAPA 129. Apakah Anda dalam kondisi aman untuk menelepon sekarang? (Ketik: Ya / Tidak)"
            
        if intent == 'intent_thanks':
            return "Sama-sama. Ingatlah bahwa Anda berhak merasa aman dan dilindungi oleh hukum. Jangan ragu untuk bertanya lagi jika ada yang mengganjal. (Ketik 'kembali' untuk ke menu awal)."

        # ==========================================
        # 2. LOGIKA STATE DARURAT (State Lock / Trap)
        # ==========================================
        if self.current_state == 'EMERGENCY_SOS':
            if intent == 'intent_yes':
                return "Bagus. Segera tekan tombol panggil di HP Anda. Jika tidak bisa bicara, kirim SMS ke 119 atau WhatsApp SAPA 129 di 08111-129-129. Beritahu saya jika Anda 'sudah aman'."
            elif intent == 'intent_no':
                return "Jika menelepon berbahaya, cari alasan untuk keluar rumah atau kunci pintu. Anda juga bisa menggunakan fitur 'Pesan Darurat' di HP Anda. (Ketik 'sudah aman' jika situasi terkendali)."
            elif intent in ['intent_aman', 'intent_back']:
                self.current_state = 'MENU_UTAMA'
                return "Syukurlah jika Anda sudah lebih aman. Ada hal lain yang ingin Anda ketahui? (KDRT / Hukum Keluarga / Konsultasi)"
            else:
                return "Fokus pada keselamatan Anda terlebih dahulu. Segera cari pertolongan warga sekitar atau 112. (Ketik 'sudah aman' untuk keluar dari mode darurat)."

        # ==========================================
        # 3. GLOBAL NAVIGASI BACK & GREETING
        # ==========================================
        if intent == 'intent_back':
            self.current_state = 'MENU_UTAMA'
            return "Kembali ke menu utama. Silakan ketik topik yang ingin dicari (KDRT / Keluarga / LBH / Konsultasi)."
            
        # Greeting hanya berlaku jika di Start atau Menu Utama agar tidak merusak sub-menu
        if intent == 'intent_greeting' and self.current_state in ['START', 'MENU_UTAMA']:
            self.current_state = 'MENU_UTAMA'
            return "Halo, saya Asisten Layanan Hukum PPA.\n\nPilih topik yang ingin Anda ketahui:\n• **KDRT** (Kekerasan Dalam Rumah Tangga)\n• **Keluarga** (Cerai, Hak Asuh, Nafkah)\n• **LBH** (Bantuan Hukum)\n• **Konsultasi** (Layanan Langsung)"

        # ==========================================
        # 4. GLOBAL TRANSITIONS (Menu Navigasi Utama)
        # Diizinkan pindah menu utama KAPAN SAJA (Lateral Jump Enabled)
        # ==========================================
        if intent == 'intent_konsultasi':
            self.current_state = 'KONSULTASI_HUKUM'
            return "Untuk perlindungan rahasia dan konsultasi hukum dengan paralegal/psikolog, silakan hubungi:\n\n1. **SAPA 129** (Call Center: 129 / WA: 08111-129-129)\n2. **Komnas Perempuan**: 021-3903963\n3. **LBH APIK** (Lembaga Bantuan Hukum khusus perempuan)\n\n(Ketik 'kembali' untuk ke menu awal)."

        elif intent == 'intent_info_lbh':
            self.current_state = 'INFO_BANTUAN'
            return "Berdasarkan **UU No. 16 Tahun 2011 tentang Bantuan Hukum**, warga negara berhak mendapat pendampingan pengacara gratis (Pro Bono) melalui LBH terakreditasi.\n\nSyarat pengajuan umumnya:\n1. Dokumen identitas (KTP/KK).\n2. Surat Keterangan Tidak Mampu (SKTM).\n3. Uraian pokok perkara / kronologi.\n\n(Ketik 'konsultasi' untuk kontak, atau 'kembali' ke menu awal)."

        elif intent == 'intent_lapor_kekerasan':
            self.current_state = 'INFO_KDRT'
            return "**UU No. 23 Tahun 2004 tentang Penghapusan KDRT** (UU PKDRT) melindungi Anda dari Kekerasan Fisik, Psikis, Seksual, dan Penelantaran Ekonomi.\n\nApa yang ingin Anda ketahui?\n• Ketik **Cara Lapor**\n• Ketik **Hak Korban**\n• Ketik **Kembali**"

        elif intent == 'intent_hukum_keluarga':
            self.current_state = 'INFO_KELUARGA'
            return "Informasi Hukum Perkawinan & Keluarga (Sesuai UU No. 1/1974 dan Kompilasi Hukum Islam/KHI).\n\nTopik spesifik apa yang Anda butuhkan?\n• Ketik **Syarat Cerai**\n• Ketik **Hak Asuh Anak**\n• Ketik **Nafkah**\n• Ketik **Harta Bersama**\n• Ketik **Kembali**"

        # ==========================================
        # 5. STATE-SPECIFIC TRANSITIONS (Sub-Menu)
        # ==========================================
        if self.current_state == 'INFO_KDRT':
            if intent == 'intent_cara_lapor':
                return "Berdasarkan prosedur hukum, langkah pelaporan KDRT:\n1. Amankan diri dan jangan mengubah/merusak barang bukti.\n2. Lakukan **Visum et Repertum** di RS (Pasal 55 UU PKDRT).\n3. Lapor ke Unit PPA Polresta setempat dengan membawa hasil visum dan saksi (minimal 1 saksi dengan alat bukti lain).\n4. Minta Surat Tanda Penerimaan Laporan (STPL)."
            elif intent == 'intent_hak_korban':
                return "Menurut **Pasal 10 UU PKDRT**, korban berhak mendapatkan:\n1. Perlindungan dari kepolisian, pengadilan, dan lembaga sosial.\n2. Pelayanan kesehatan medis sesuai kebutuhan medis.\n3. Penanganan secara khusus yang berkaitan dengan kerahasiaan korban.\n4. Pendampingan pekerja sosial dan bantuan hukum."

        if self.current_state == 'INFO_KELUARGA':
            if intent == 'intent_cerai':
                return "**Pasal 39 UU Perkawinan**: Perceraian hanya dapat dilakukan di depan sidang pengadilan setelah ada cukup alasan bahwa suami istri tidak dapat rukun kembali.\n\nSyarat administrasi:\n1. Buku Nikah asli.\n2. Fotokopi KTP & KK (bermeterai legalisir kantor pos).\n3. Surat gugatan cerai.\n4. Minimal 2 orang saksi."
            elif intent == 'intent_hak_asuh':
                return "**Pasal 105 KHI** mengatur:\n1. Anak yang belum *mumayyiz* (di bawah 12 tahun), hak asuhnya mutlak jatuh kepada Ibu.\n2. Anak yang sudah *mumayyiz* bebas memilih untuk diasuh ayah atau ibunya.\n\n**Pasal 14 UU Perlindungan Anak (UU 35/2014)** juga menjamin hak anak untuk diasuh oleh orang tuanya sendiri demi tumbuh kembangnya."
            elif intent == 'intent_nafkah':
                return "Jika cerai diajukan suami (Cerai Talak), **Pasal 149 KHI** mewajibkan mantan suami:\n1. Memberikan *Mut'ah* (kenang-kenangan/pemberian layak).\n2. Memberikan nafkah, maskan (tempat tinggal), dan kiswah (pakaian) selama masa Iddah.\n3. Melunasi mahar yang masih terutang.\n\nSerta **Pasal 41 UU Perkawinan**: Bapak tetap bertanggung jawab atas biaya pemeliharaan dan pendidikan anak."
            elif intent == 'intent_harta_bersama':
                return "**Pasal 35 UU Perkawinan**: Harta yang diperoleh selama perkawinan menjadi 'harta bersama' (gono-gini), sedangkan harta bawaan masing-masing dikuasai masing-masing pihak.\n\n**Pasal 97 KHI**: Janda atau duda cerai hidup masing-masing berhak **seperdua (1/2)** dari harta bersama, sepanjang tidak ditentukan lain dalam perjanjian perkawinan (pisah harta)."

        # ==========================================
        # 6. CONTEXTUAL FALLBACK MECHANISM (Selesai Disempurnakan)
        # ==========================================
        if self.current_state == 'INFO_KDRT':
            return "Maaf, di menu KDRT ini silakan ketik: **Cara Lapor**, **Hak Korban**, atau **Kembali**."
        elif self.current_state == 'INFO_KELUARGA':
            return "Maaf, di menu Keluarga ini silakan ketik: **Syarat Cerai**, **Hak Asuh**, **Nafkah**, **Harta Bersama**, atau **Kembali**."
        elif self.current_state == 'INFO_BANTUAN':
            return "Anda sedang berada di informasi Bantuan LBH. Ketik 'konsultasi' untuk melihat kontak darurat, atau ketik 'kembali'."
        elif self.current_state == 'KONSULTASI_HUKUM':
            return "Anda sedang berada di menu Konsultasi. Silakan catat nomor layanan di atas, atau ketik 'kembali' untuk ke menu awal."
        
        # Fallback Default (Hanya aktif jika di START atau MENU_UTAMA)
        return "Maaf, saya belum memahami maksud Anda. Untuk memastikan ketepatan informasi, silakan ketik topik utama seperti: **KDRT**, **Hukum Keluarga**, **LBH**, atau **Konsultasi**."