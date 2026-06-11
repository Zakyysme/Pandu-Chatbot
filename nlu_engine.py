import re

class NLUEngine:
    @staticmethod
    def extract_intent(user_input: str) -> str:
        # Menghapus spasi berlebih di awal/akhir untuk akurasi
        input_lower = user_input.lower().strip()
        
        # =========================================================
        # 1. DETEKSI DARURAT (PRIORITAS OVERRIDE TERTINGGI)
        # =========================================================
        if re.search(r'\b(bunuh|pisau|mati|ancam|tolong|darurat|gawat|sekap|kritis|kabur)\b', input_lower):
            return 'intent_emergency'

        # =========================================================
        # 2. SUB-KATEGORI (SANGAT SPESIFIK - DIEVALUASI LEBIH DULU)
        # Mencegah input "cara lapor kdrt" malah terbaca "kdrt" saja
        # =========================================================
        # Sub-Keluarga
        if re.search(r'\b(cerai|pisah|gugat|talak|janda)\b', input_lower):
            return 'intent_cerai'
        elif re.search(r'\b(hak asuh|asuh|anak|perwalian|wali)\b', input_lower):
            return 'intent_hak_asuh'
        elif re.search(r'\b(harta|gono gini|gono-gini|pembagian)\b', input_lower):
            return 'intent_harta_bersama'
        elif re.search(r'\b(nafkah|uang|biaya|spp|susu|makan)\b', input_lower):
            return 'intent_nafkah'
            
        # Sub-KDRT
        elif re.search(r'\b(lapor|cara lapor|polisi|visum|bukti|saksi|pengaduan)\b', input_lower):
            return 'intent_cara_lapor'
        elif re.search(r'\b(hak korban|perlindungan|dilindungi|aman|rumah aman|shelter)\b', input_lower): 
            return 'intent_hak_korban'

        # =========================================================
        # 3. KATEGORI UTAMA (LEBIH UMUM)
        # =========================================================
        elif re.search(r'\b(kdrt|kekerasan|pukul|tampar|kasar|aniaya|siksa|tendang|hajar)\b', input_lower):
            return 'intent_lapor_kekerasan'
        elif re.search(r'\b(keluarga|perkawinan|nikah|rumah tangga|suami|istri)\b', input_lower):
            return 'intent_hukum_keluarga'
        elif re.search(r'\b(lbh|pengacara|bantuan hukum|gratis|advokat|pro bono|lawyer)\b', input_lower):
            return 'intent_info_lbh'
        elif re.search(r'\b(konsultasi|ngobrol|sapa|komnas|curhat|psikolog|konselor|cerita)\b', input_lower):
            return 'intent_konsultasi'

        # =========================================================
        # 4. RESPON KONFIRMASI & NAVIGASI
        # =========================================================
        elif re.search(r'\b(ya|bisa|oke|iya|y|yoi|sip|baik)\b', input_lower):
            return 'intent_yes'
        elif re.search(r'\b(tidak|gak|enggak|nggak|takut|t|kaga|ndak|bukan)\b', input_lower):
            return 'intent_no'
        elif re.search(r'\b(terkendali|sudah|selesai)\b', input_lower): # Kata 'aman' dihapus dari sini karena bentrok dengan 'rumah aman' (hak korban)
            return 'intent_aman'
        elif re.search(r'\b(kembali|awal|back|batal|home|reset)\b', input_lower):
            return 'intent_back'

        # =========================================================
        # 5. GREETING & CLOSING (PALING UMUM - DIEVALUASI TERAKHIR)
        # Mencegah input "Halo saya mau cerai" terbaca "Halo" saja
        # =========================================================
        elif re.search(r'\b(halo|hai|bantuan|mulai|menu|pagi|siang|sore|malam|assalamualaikum)\b', input_lower):
            return 'intent_greeting'
        elif re.search(r'\b(terima kasih|makasih|thanks|tq|suwun|syukur)\b', input_lower):
            return 'intent_thanks'

        # =========================================================
        # 6. FALLBACK
        # =========================================================
        return 'intent_unknown'