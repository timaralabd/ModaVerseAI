
import customtkinter as ctk
import pyodbc
import hashlib
import re
from tkinter import messagebox


# ==========================================
# MODAVERSEAI
# Veritabani: ModaVerseDB
# Sunucu: .\SQLEXPRESS
# ==========================================

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

RENK = {
    "arka": "#F5F3EF",
    "kart": "#FFFFFF",
    "metin": "#252525",
    "ikincil": "#77736D",
    "vurgu": "#8B735B",
    "hover": "#705B47",
    "acik": "#EAE3D9",
    "cizgi": "#E5E0D8",
    "yesil": "#647C63",
    "kirmizi": "#A65D55"
}

BAGLANTI_METNI = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    r"SERVER=.\SQLEXPRESS;"
    "DATABASE=ModaVerseDB;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

MEVSIMLER = ["İlkbahar", "Yaz", "Sonbahar", "Kış"]
GIYIM_TARZLARI = [
    "Klasik", "Spor", "Günlük", "Romantik", "Sokak"
]
VUCUT_TIPLERI = [
    "Armut", "Kum Saati", "Dikdörtgen", "Elma", "Üçgen",
    "Belirtilmedi"
]
RENKLER = [
    "Siyah", "Beyaz", "Gri", "Bej", "Kahverengi",
    "Mavi", "Lacivert", "Kırmızı", "Pembe",
    "Yeşil", "Sarı", "Mor", "Turuncu"
]


class ModaVerse(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("ModaVerseAI | Kişisel Stil Asistanı")
        self.geometry("1280x850")
        self.minsize(1050, 700)
        self.configure(fg_color=RENK["arka"])

        self.aktif_kullanici_id = None
        self.aktif_kullanici_adi = ""
        self.urunler = []

        self.icerik = None
        self.ust_menu = None

        self.ad_giris = None
        self.soyad_giris = None
        self.email_giris = None
        self.sifre_giris = None

        self.mevsim_sec = None

        self.giris_ekrani()

    # ==========================================
    # VERITABANI
    # ==========================================

    def baglanti_ac(self):
        return pyodbc.connect(BAGLANTI_METNI, timeout=5)

    @staticmethod
    def sifre_hashle(sifre):
        return hashlib.sha256(
            sifre.encode("utf-8")
        ).hexdigest()

    # ==========================================
    # SAYFA YONETIMI
    # ==========================================

    def sayfa_temizle(self):

        if self.icerik is not None:
            if self.icerik.winfo_exists():
                self.icerik.destroy()

        self.icerik = ctk.CTkFrame(
            self,
            fg_color=RENK["arka"],
            corner_radius=0
        )
        self.icerik.pack(fill="both", expand=True)

    def baslik_olustur(self, baslik, aciklama=""):

        ctk.CTkLabel(
            self.icerik,
            text=baslik,
            font=("Georgia", 27, "bold"),
            text_color=RENK["metin"]
        ).pack(anchor="w", padx=35, pady=(25, 3))

        if aciklama:
            ctk.CTkLabel(
                self.icerik,
                text=aciklama,
                font=("Arial", 12),
                text_color=RENK["ikincil"]
            ).pack(anchor="w", padx=37, pady=(0, 15))

    def kart_olustur(self, parent, padding=15):
        kart = ctk.CTkFrame(
            parent,
            fg_color=RENK["kart"],
            corner_radius=14,
            border_width=1,
            border_color=RENK["cizgi"]
        )
        kart.pack(fill="x", padx=35, pady=8)
        return kart

    # ==========================================
    # GIRIS EKRANI
    # ==========================================

    def giris_ekrani(self):

        self.sayfa_temizle()

        kart = ctk.CTkFrame(
            self.icerik,
            fg_color=RENK["kart"],
            corner_radius=20,
            width=470,
            height=620,
            border_width=1,
            border_color=RENK["cizgi"]
        )
        kart.place(relx=0.5, rely=0.5, anchor="center")
        kart.pack_propagate(False)

        ctk.CTkLabel(
            kart,
            text="MODAVERSE",
            font=("Georgia", 35, "bold"),
            text_color=RENK["vurgu"]
        ).pack(pady=(30, 5))

        ctk.CTkLabel(
            kart,
            text="Kişisel Stil Asistanına Hoş Geldin",
            font=("Arial", 13),
            text_color=RENK["ikincil"]
        ).pack(pady=(0, 20))

        self.ad_giris = self.giris_alani(
            kart, "Ad", "Kayıt sırasında doldurunuz"
        )

        self.soyad_giris = self.giris_alani(
            kart, "Soyad", "Kayıt sırasında doldurunuz"
        )

        self.email_giris = self.giris_alani(
            kart, "E-posta", "ornek@mail.com"
        )

        self.sifre_giris = self.giris_alani(
            kart, "Şifre", "En az 6 karakter", True
        )

        ctk.CTkButton(
            kart,
            text="GİRİŞ YAP",
            width=340,
            height=44,
            fg_color=RENK["vurgu"],
            hover_color=RENK["hover"],
            font=("Arial", 13, "bold"),
            command=self.kullanici_giris
        ).pack(pady=(18, 8))

        ctk.CTkButton(
            kart,
            text="YENİ HESAP OLUŞTUR",
            width=340,
            height=44,
            fg_color=RENK["acik"],
            hover_color="#DCD2C5",
            text_color=RENK["metin"],
            font=("Arial", 13, "bold"),
            command=self.kullanici_kayit
        ).pack(pady=5)

        ctk.CTkLabel(
            kart,
            text="Giriş için e-posta ve şifre yeterlidir.",
            font=("Arial", 10),
            text_color=RENK["ikincil"]
        ).pack(pady=12)

        self.bind(
            "<Return>",
            lambda event: self.kullanici_giris()
        )

    def giris_alani(self, parent, baslik, placeholder, sifre=False):

        ctk.CTkLabel(
            parent,
            text=baslik,
            font=("Arial", 12, "bold"),
            text_color=RENK["metin"]
        ).pack(anchor="w", padx=65, pady=(5, 3))

        alan = ctk.CTkEntry(
            parent,
            width=340,
            height=38,
            placeholder_text=placeholder,
            show="*" if sifre else ""
        )
        alan.pack(pady=(0, 7))

        return alan

    # ==========================================
    # GIRIS BILGILERI
    # ==========================================

    def giris_bilgilerini_al(self, kayit=False):

        ad = self.ad_giris.get().strip()
        soyad = self.soyad_giris.get().strip()
        email = self.email_giris.get().strip().lower()
        sifre = self.sifre_giris.get()

        if not email or not sifre:
            messagebox.showwarning(
                "Eksik Bilgi",
                "E-posta ve şifre alanlarını doldurunuz."
            )
            return None

        if kayit and (not ad or not soyad):
            messagebox.showwarning(
                "Eksik Bilgi",
                "Kayıt için ad ve soyad alanlarını doldurunuz."
            )
            return None

        if not re.fullmatch(
            r"[^@\s]+@[^@\s]+\.[^@\s]+",
            email
        ):
            messagebox.showwarning(
                "E-posta Hatası",
                "Geçerli bir e-posta adresi giriniz."
            )
            return None

        if len(sifre) < 6:
            messagebox.showwarning(
                "Şifre Hatası",
                "Şifreniz en az 6 karakter olmalıdır."
            )
            return None

        return ad, soyad, email, sifre

    # ==========================================
    # KULLANICI GIRISI
    # ==========================================

    def kullanici_giris(self):

        bilgiler = self.giris_bilgilerini_al()

        if bilgiler is None:
            return

        _, _, email, sifre = bilgiler
        sifre_hash = self.sifre_hashle(sifre)

        baglanti = None

        try:
            baglanti = self.baglanti_ac()
            imlec = baglanti.cursor()

            imlec.execute("""
                SELECT KullaniciID, Ad, Soyad
                FROM Kullanicilar
                WHERE LOWER(LTRIM(RTRIM(Email))) = ?
                  AND SifreHash = ?
            """, email, sifre_hash)

            kullanici = imlec.fetchone()

            if not kullanici:
                messagebox.showerror(
                    "Giriş Başarısız",
                    "E-posta veya şifre hatalı."
                )
                return

            self.aktif_kullanici_id = kullanici[0]
            self.aktif_kullanici_adi = (
                f"{kullanici[1]} {kullanici[2]}"
            )

            self.stil_tercihini_kontrol_et(
                imlec,
                self.aktif_kullanici_id
            )

            baglanti.commit()

            self.bind("<Return>", lambda event: None)

            messagebox.showinfo(
                "ModaVerseAI",
                f"Hoş geldin {self.aktif_kullanici_adi}!"
            )

            self.ust_menu_olustur()
            self.ana_sayfa()

        except Exception as hata:
            if baglanti:
                baglanti.rollback()

            messagebox.showerror(
                "Giriş Hatası",
                str(hata)
            )

        finally:
            if baglanti:
                baglanti.close()

    # ==========================================
    # VARSAYILAN STIL TERCIHI
    # ==========================================

    def stil_tercihini_kontrol_et(self, imlec, kullanici_id):

        imlec.execute("""
            SELECT COUNT(*)
            FROM StilTercihleri
            WHERE KullaniciID = ?
        """, kullanici_id)

        if imlec.fetchone()[0] == 0:

            imlec.execute("""
                INSERT INTO StilTercihleri
                (
                    KullaniciID,
                    GiyimTarzi,
                    VucutTipi,
                    FavoriRenkler,
                    KacinilanRenkler
                )
                VALUES (?, ?, ?, ?, ?)
            """,
                kullanici_id,
                "Günlük",
                "Belirtilmedi",
                "Siyah",
                ""
            )

    # ==========================================
    # YENI KULLANICI KAYDI
    # ==========================================

    def kullanici_kayit(self):

        bilgiler = self.giris_bilgilerini_al(kayit=True)

        if bilgiler is None:
            return

        ad, soyad, email, sifre = bilgiler
        sifre_hash = self.sifre_hashle(sifre)

        baglanti = None

        try:
            baglanti = self.baglanti_ac()
            imlec = baglanti.cursor()

            imlec.execute("""
                SELECT KullaniciID
                FROM Kullanicilar
                WHERE LOWER(LTRIM(RTRIM(Email))) = ?
            """, email)

            if imlec.fetchone():
                messagebox.showwarning(
                    "Kayıt Uyarısı",
                    "Bu e-posta adresi zaten kayıtlı."
                )
                return

            imlec.execute("""
                INSERT INTO Kullanicilar
                (
                    Ad,
                    Soyad,
                    Email,
                    SifreHash
                )
                OUTPUT INSERTED.KullaniciID
                VALUES (?, ?, ?, ?)
            """,
                ad,
                soyad,
                email,
                sifre_hash
            )

            sonuc = imlec.fetchone()

            if not sonuc:
                raise Exception("Kullanıcı numarası alınamadı.")

            yeni_id = sonuc[0]

            self.stil_tercihini_kontrol_et(
                imlec,
                yeni_id
            )

            baglanti.commit()

            self.aktif_kullanici_id = yeni_id
            self.aktif_kullanici_adi = f"{ad} {soyad}"

            self.bind("<Return>", lambda event: None)

            messagebox.showinfo(
                "Kayıt Başarılı",
                f"Merhaba {ad}!\nHesabınız oluşturuldu."
            )

            self.ust_menu_olustur()
            self.ana_sayfa()

        except Exception as hata:
            if baglanti:
                baglanti.rollback()

            messagebox.showerror(
                "Kayıt Hatası",
                str(hata)
            )

        finally:
            if baglanti:
                baglanti.close()

    # ==========================================
    # UST MENU
    # ==========================================

    def ust_menu_olustur(self):

        if self.ust_menu is not None:
            if self.ust_menu.winfo_exists():
                self.ust_menu.destroy()

        self.ust_menu = ctk.CTkFrame(
            self,
            height=75,
            fg_color=RENK["kart"],
            corner_radius=0
        )
        self.ust_menu.pack(fill="x")
        self.ust_menu.pack_propagate(False)

        ctk.CTkLabel(
            self.ust_menu,
            text="MODAVERSE",
            font=("Georgia", 25, "bold"),
            text_color=RENK["metin"]
        ).pack(side="left", padx=25)

        menu = ctk.CTkFrame(
            self.ust_menu,
            fg_color="transparent"
        )
        menu.pack(side="right", padx=15)

        self.menu_butonu(
            menu, "Ana Sayfa", self.ana_sayfa, 100
        )

        self.menu_butonu(
            menu, "Tüm Ürünler", self.tum_urunleri_goster, 115
        )

        self.menu_butonu(
            menu, "Stil Tercihlerim", self.stil_tercihleri_sayfasi, 145
        )

        self.menu_butonu(
            menu, "Kombinlerim", self.kayitli_kombinleri_goster, 120
        )

        self.menu_butonu(
            menu, "Çıkış Yap", self.cikis_yap, 100
        )

    def menu_butonu(self, parent, yazi, komut, genislik=120):

        ctk.CTkButton(
            parent,
            text=yazi,
            command=komut,
            width=genislik,
            height=38,
            fg_color="transparent",
            hover_color=RENK["acik"],
            text_color=RENK["metin"],
            font=("Arial", 11, "bold"),
            corner_radius=8
        ).pack(side="left", padx=2)

    # ==========================================
    # CIKIS
    # ==========================================

    def cikis_yap(self):

        self.aktif_kullanici_id = None
        self.aktif_kullanici_adi = ""

        if self.ust_menu is not None:
            if self.ust_menu.winfo_exists():
                self.ust_menu.destroy()

        self.ust_menu = None
        self.giris_ekrani()

    # ==========================================
    # STIL TERCIHLERI SAYFASI
    # ==========================================

    def stil_tercihleri_sayfasi(self):

        self.sayfa_temizle()

        self.baslik_olustur(
            "Stil Tercihlerim",
            "Kişisel tercihlerini belirle, sana uygun kombinler oluşturalım."
        )

        ana_kart = ctk.CTkFrame(
            self.icerik,
            fg_color=RENK["kart"],
            corner_radius=16,
            border_width=1,
            border_color=RENK["cizgi"]
        )
        ana_kart.pack(
            fill="x",
            padx=35,
            pady=10
        )

        alan = ctk.CTkFrame(
            ana_kart,
            fg_color="transparent"
        )
        alan.pack(fill="x", padx=25, pady=20)

        ctk.CTkLabel(
            alan,
            text="Giyim Tarzı",
            font=("Arial", 13, "bold"),
            text_color=RENK["metin"]
        ).pack(anchor="w", pady=(5, 5))

        self.tarz_sec = ctk.CTkComboBox(
            alan,
            values=GIYIM_TARZLARI,
            width=300,
            height=38,
            state="readonly"
        )
        self.tarz_sec.pack(anchor="w", pady=(0, 15))

        ctk.CTkLabel(
            alan,
            text="Vücut Tipi",
            font=("Arial", 13, "bold"),
            text_color=RENK["metin"]
        ).pack(anchor="w", pady=(5, 5))

        self.vucut_sec = ctk.CTkComboBox(
            alan,
            values=VUCUT_TIPLERI,
            width=300,
            height=38,
            state="readonly"
        )
        self.vucut_sec.pack(anchor="w", pady=(0, 15))

        ctk.CTkLabel(
            alan,
            text="Favori Renkler",
            font=("Arial", 13, "bold"),
            text_color=RENK["metin"]
        ).pack(anchor="w", pady=(5, 5))

        self.favori_giris = ctk.CTkEntry(
            alan,
            width=500,
            height=38,
            placeholder_text="Örnek: Siyah, Beyaz, Bej"
        )
        self.favori_giris.pack(anchor="w", pady=(0, 15))

        ctk.CTkLabel(
            alan,
            text="Kaçınılan Renkler",
            font=("Arial", 13, "bold"),
            text_color=RENK["metin"]
        ).pack(anchor="w", pady=(5, 5))

        self.kacinilan_giris = ctk.CTkEntry(
            alan,
            width=500,
            height=38,
            placeholder_text="Örnek: Sarı, Turuncu"
        )
        self.kacinilan_giris.pack(anchor="w", pady=(0, 15))

        ctk.CTkLabel(
            alan,
            text="Birden fazla renk girebilirsiniz. Renkleri virgülle ayırınız.",
            font=("Arial", 11),
            text_color=RENK["ikincil"]
        ).pack(anchor="w", pady=(0, 15))

        ctk.CTkButton(
            alan,
            text="TERCİHLERİMİ KAYDET",
            width=250,
            height=43,
            fg_color=RENK["vurgu"],
            hover_color=RENK["hover"],
            font=("Arial", 12, "bold"),
            command=self.stil_tercihlerini_kaydet
        ).pack(anchor="w", pady=10)

        self.stil_tercihlerini_yukle()

    def stil_tercihlerini_yukle(self):

        baglanti = None

        try:
            baglanti = self.baglanti_ac()
            imlec = baglanti.cursor()

            imlec.execute("""
                SELECT
                    GiyimTarzi,
                    VucutTipi,
                    FavoriRenkler,
                    KacinilanRenkler
                FROM StilTercihleri
                WHERE KullaniciID = ?
            """, self.aktif_kullanici_id)

            tercih = imlec.fetchone()

            if tercih:
                self.tarz_sec.set(
                    tercih[0] or "Günlük"
                )
                self.vucut_sec.set(
                    tercih[1] or "Belirtilmedi"
                )
                self.favori_giris.insert(
                    0, tercih[2] or ""
                )
                self.kacinilan_giris.insert(
                    0, tercih[3] or ""
                )

        except Exception as hata:
            messagebox.showerror(
                "Tercih Yükleme Hatası",
                str(hata)
            )

        finally:
            if baglanti:
                baglanti.close()

    def stil_tercihlerini_kaydet(self):

        tarz = self.tarz_sec.get().strip()
        vucut = self.vucut_sec.get().strip()
        favori = self.favori_giris.get().strip()
        kacinilan = self.kacinilan_giris.get().strip()

        if not tarz or not vucut:
            messagebox.showwarning(
                "Eksik Bilgi",
                "Giyim tarzı ve vücut tipini seçiniz."
            )
            return

        baglanti = None

        try:
            baglanti = self.baglanti_ac()
            imlec = baglanti.cursor()

            imlec.execute("""
                UPDATE StilTercihleri
                SET
                    GiyimTarzi = ?,
                    VucutTipi = ?,
                    FavoriRenkler = ?,
                    KacinilanRenkler = ?
                WHERE KullaniciID = ?
            """,
                tarz,
                vucut,
                favori,
                kacinilan,
                self.aktif_kullanici_id
            )

            if imlec.rowcount == 0:
                imlec.execute("""
                    INSERT INTO StilTercihleri
                    (
                        KullaniciID,
                        GiyimTarzi,
                        VucutTipi,
                        FavoriRenkler,
                        KacinilanRenkler
                    )
                    VALUES (?, ?, ?, ?, ?)
                """,
                    self.aktif_kullanici_id,
                    tarz,
                    vucut,
                    favori,
                    kacinilan
                )

            baglanti.commit()

            messagebox.showinfo(
                "Başarılı",
                "Stil tercihleriniz kaydedildi.\n"
                "Artık kombinleriniz bu tercihlere göre oluşturulacak."
            )

        except Exception as hata:
            if baglanti:
                baglanti.rollback()

            messagebox.showerror(
                "Kayıt Hatası",
                str(hata)
            )

        finally:
            if baglanti:
                baglanti.close()

    # ==========================================
    # URUNLERI YUKLE
    # ==========================================

    def urunleri_yukle(self):

        baglanti = None

        try:
            baglanti = self.baglanti_ac()
            imlec = baglanti.cursor()

            imlec.execute("""
                SELECT
                    Y.KiyafetID,
                    Y.UrunAdi,
                    Y.KategoriID,
                    C.KategoriAdi,
                    Y.Renk,
                    Y.Marka,
                    Y.Fiyat,
                    Y.Stil,
                    Y.Mevsim
                FROM Kiyafetler AS Y
                LEFT JOIN Kategoriler AS C
                    ON Y.KategoriID = C.KategoriID
                ORDER BY Y.KiyafetID
            """)

            self.urunler = imlec.fetchall()

        except Exception as hata:
            self.urunler = []

            messagebox.showerror(
                "Ürün Hatası",
                str(hata)
            )

        finally:
            if baglanti:
                baglanti.close()

    # ==========================================
    # ANA SAYFA
    # ==========================================

    def ana_sayfa(self):

        self.sayfa_temizle()

        kapak = ctk.CTkFrame(
            self.icerik,
            fg_color=RENK["acik"],
            corner_radius=18,
            height=185
        )
        kapak.pack(fill="x", padx=34, pady=(25, 20))
        kapak.pack_propagate(False)

        ctk.CTkLabel(
            kapak,
            text="MODA VE STİLİN YENİ ADRESİ",
            font=("Arial", 11, "bold"),
            text_color=RENK["vurgu"]
        ).pack(anchor="w", padx=32, pady=(25, 5))

        ctk.CTkLabel(
            kapak,
            text="Tarzını Keşfet.",
            font=("Georgia", 37, "bold"),
            text_color=RENK["metin"]
        ).pack(anchor="w", padx=30)

        ctk.CTkLabel(
            kapak,
            text=f"Hoş geldin, {self.aktif_kullanici_adi}.",
            font=("Arial", 14),
            text_color=RENK["ikincil"]
        ).pack(anchor="w", padx=33, pady=5)

        filtre = ctk.CTkFrame(
            self.icerik,
            fg_color=RENK["kart"],
            corner_radius=14
        )
        filtre.pack(fill="x", padx=34, pady=(0, 20))

        ctk.CTkLabel(
            filtre,
            text="Mevsim",
            font=("Arial", 12, "bold"),
            text_color=RENK["metin"]
        ).pack(side="left", padx=(20, 8))

        self.mevsim_sec = ctk.CTkComboBox(
            filtre,
            values=MEVSIMLER,
            width=145,
            state="readonly"
        )
        self.mevsim_sec.pack(side="left", padx=4, pady=12)
        self.mevsim_sec.set("İlkbahar")

        ctk.CTkButton(
            filtre,
            text="KOMBİN OLUŞTUR",
            command=self.kombin_olustur,
            width=180,
            height=42,
            fg_color=RENK["vurgu"],
            hover_color=RENK["hover"],
            font=("Arial", 12, "bold")
        ).pack(side="right", padx=18, pady=12)

        ctk.CTkLabel(
            self.icerik,
            text="Öne Çıkan Ürünler",
            font=("Georgia", 24, "bold"),
            text_color=RENK["metin"]
        ).pack(anchor="w", padx=36, pady=(0, 8))

        self.urun_alani = ctk.CTkScrollableFrame(
            self.icerik,
            fg_color="transparent"
        )
        self.urun_alani.pack(
            fill="both",
            expand=True,
            padx=26,
            pady=(0, 15)
        )

        self.urunleri_yukle()
        self.urunleri_goster(self.urunler[:9])

    # ==========================================
    # TUM URUNLER
    # ==========================================

    def tum_urunleri_goster(self):

        self.sayfa_temizle()
        self.urunleri_yukle()

        self.baslik_olustur(
            "Tüm Ürünler",
            f"ModaVerse koleksiyonunda {len(self.urunler)} ürün bulunuyor."
        )

        self.urun_alani = ctk.CTkScrollableFrame(
            self.icerik,
            fg_color="transparent"
        )
        self.urun_alani.pack(
            fill="both",
            expand=True,
            padx=26,
            pady=15
        )

        self.urunleri_goster(self.urunler)

    # ==========================================
    # URUN KARTLARI
    # ==========================================

    def urunleri_goster(self, urunler):

        for widget in self.urun_alani.winfo_children():
            widget.destroy()

        if not urunler:
            ctk.CTkLabel(
                self.urun_alani,
                text="Gösterilecek ürün bulunamadı.",
                font=("Arial", 14),
                text_color=RENK["ikincil"]
            ).pack(pady=40)
            return

        for sutun in range(3):
            self.urun_alani.grid_columnconfigure(
                sutun,
                weight=1
            )

        for sira, urun in enumerate(urunler):
            self.urun_karti(
                urun,
                sira // 3,
                sira % 3
            )

    def urun_karti(self, urun, satir, sutun):

        kart = ctk.CTkFrame(
            self.urun_alani,
            fg_color=RENK["kart"],
            corner_radius=14,
            border_width=1,
            border_color=RENK["cizgi"]
        )
        kart.grid(
            row=satir,
            column=sutun,
            padx=9,
            pady=9,
            sticky="nsew"
        )

        gorsel = ctk.CTkFrame(
            kart,
            fg_color=RENK["acik"],
            height=115,
            corner_radius=10
        )
        gorsel.pack(fill="x", padx=11, pady=11)
        gorsel.pack_propagate(False)

        ctk.CTkLabel(
            gorsel,
            text=str(urun[3] or "MODA").upper(),
            font=("Georgia", 19, "bold"),
            text_color=RENK["vurgu"]
        ).place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            kart,
            text=str(urun[1]),
            font=("Arial", 15, "bold"),
            text_color=RENK["metin"]
        ).pack(anchor="w", padx=15, pady=(3, 2))

        ctk.CTkLabel(
            kart,
            text=(
                f"{urun[5] or 'Marka belirtilmemiş'}  •  "
                f"{urun[4] or 'Renk belirtilmemiş'}"
            ),
            font=("Arial", 11),
            text_color=RENK["ikincil"]
        ).pack(anchor="w", padx=15)

        alt = ctk.CTkFrame(
            kart,
            fg_color="transparent"
        )
        alt.pack(fill="x", padx=15, pady=12)

        fiyat = float(urun[6] or 0)

        ctk.CTkLabel(
            alt,
            text=f"{fiyat:,.2f} TL",
            font=("Arial", 15, "bold"),
            text_color=RENK["metin"]
        ).pack(side="left")

        ctk.CTkLabel(
            alt,
            text=str(urun[7] or urun[8] or ""),
            font=("Arial", 11),
            text_color=RENK["vurgu"]
        ).pack(side="right")

    # ==========================================
    # RENKLERI AYIR
    # ==========================================

    @staticmethod
    def renkleri_ayir(metin):

        if not metin:
            return []

        return [
            renk.strip().casefold()
            for renk in str(metin).split(",")
            if renk.strip()
        ]

    # ==========================================
    # KOMBİN OLUŞTUR
    # ==========================================

    def kombin_olustur(self):

        kullanici_id = self.aktif_kullanici_id

        if kullanici_id is None:
            messagebox.showwarning(
                "Uyarı",
                "Önce giriş yapmalısınız."
            )
            return

        mevsim = self.mevsim_sec.get().strip()

        if mevsim not in MEVSIMLER:
            messagebox.showwarning(
                "Uyarı",
                "Lütfen mevsim seçiniz."
            )
            return

        baglanti = None

        try:
            baglanti = self.baglanti_ac()
            imlec = baglanti.cursor()

            imlec.execute("""
                SELECT
                    GiyimTarzi,
                    FavoriRenkler,
                    KacinilanRenkler
                FROM StilTercihleri
                WHERE KullaniciID = ?
            """, kullanici_id)

            tercih = imlec.fetchone()

            if not tercih:
                messagebox.showwarning(
                    "Eksik Bilgi",
                    "Stil tercihleriniz bulunamadı."
                )
                return

            giyim_tarzi = str(
                tercih[0] or ""
            ).strip().casefold()

            favori_renkler = self.renkleri_ayir(
                tercih[1]
            )

            kacinilan_renkler = self.renkleri_ayir(
                tercih[2]
            )

            imlec.execute("""
                SELECT
                    KiyafetID,
                    UrunAdi,
                    KategoriID,
                    Renk,
                    Marka,
                    Fiyat,
                    Stil,
                    Mevsim
                FROM Kiyafetler
                WHERE Mevsim = ?
                ORDER BY Fiyat ASC
            """, mevsim)

            uygun_urunler = imlec.fetchall()

            puanli_urunler = []

            for urun in uygun_urunler:

                renkler = self.renkleri_ayir(
                    urun[3]
                )

                if set(renkler).intersection(kacinilan_renkler):
                    continue

                stil = str(
                    urun[6] or ""
                ).strip().casefold()

                stil_puani = (
                    0 if stil == giyim_tarzi else 1
                )

                renk_puani = (
                    0 if set(renkler).intersection(favori_renkler)
                    else 1
                )

                puanli_urunler.append((
                    stil_puani,
                    renk_puani,
                    float(urun[5] or 0),
                    urun
                ))

            puanli_urunler.sort(
                key=lambda x: (x[0], x[1], x[2])
            )

            secilenler = []
            kategoriler = set()

            for _, _, _, urun in puanli_urunler:

                kategori_id = urun[2]

                if kategori_id not in kategoriler:
                    secilenler.append(urun)
                    kategoriler.add(kategori_id)

                if len(secilenler) == 3:
                    break

            if len(secilenler) < 2:
                messagebox.showinfo(
                    "Yeterli Ürün Yok",
                    "Bu mevsim için yeterli uygun ürün bulunamadı."
                )
                return

            kombin_adi = (
                f"{giyim_tarzi.title() or 'Kişisel'} "
                f"{mevsim} Kombini"
            )

            imlec.execute("""
                INSERT INTO Kombinler
                (
                    KullaniciID,
                    KombinAdi,
                    KullanimAmaci,
                    Mevsim
                )
                OUTPUT INSERTED.KombinID
                VALUES (?, ?, ?, ?)
            """,
                kullanici_id,
                kombin_adi,
                "Günlük Kullanım",
                mevsim
            )

            sonuc = imlec.fetchone()

            if not sonuc:
                raise Exception("Kombin numarası alınamadı.")

            kombin_id = sonuc[0]

            katmanlar = {
                1: "Elbise",
                2: "Alt Giyim",
                3: "Üst Giyim",
                4: "Dış Giyim",
                5: "Alt Giyim",
                11: "Ayakkabı",
                12: "Çanta",
                13: "Aksesuar"
            }

            for urun in secilenler:

                katman = katmanlar.get(
                    urun[2], "Diğer"
                )

                imlec.execute("""
                    INSERT INTO KombinDetaylari
                    (
                        KombinID,
                        KiyafetID,
                        KatmanTipi
                    )
                    VALUES (?, ?, ?)
                """,
                    kombin_id,
                    urun[0],
                    katman
                )

            baglanti.commit()

            toplam = sum(
                float(urun[5] or 0)
                for urun in secilenler
            )

            self.kombin_detay_goster(kombin_id)

            messagebox.showinfo(
                "Kombin Oluşturuldu",
                f"Kombin başarıyla kaydedildi.\n\n"
                f"Kombin No: {kombin_id}\n"
                f"Ürün sayısı: {len(secilenler)}\n"
                f"Toplam tutar: {toplam:,.2f} TL"
            )

        except Exception as hata:

            if baglanti:
                baglanti.rollback()

            messagebox.showerror(
                "Kombin Oluşturma Hatası",
                str(hata)
            )

        finally:
            if baglanti:
                baglanti.close()

    # ==========================================
    # KAYITLI KOMBİNLER
    # ==========================================

    def kayitli_kombinleri_goster(self):

        kullanici_id = self.aktif_kullanici_id

        if kullanici_id is None:
            messagebox.showwarning(
                "Uyarı",
                "Önce giriş yapmalısınız."
            )
            return

        baglanti = None

        try:
            baglanti = self.baglanti_ac()
            imlec = baglanti.cursor()

            imlec.execute("""
                SELECT
                    KombinID,
                    KombinAdi,
                    Mevsim,
                    OlusturmaTarihi
                FROM Kombinler
                WHERE KullaniciID = ?
                ORDER BY OlusturmaTarihi DESC, KombinID DESC
            """, kullanici_id)

            kombinler = imlec.fetchall()

            self.sayfa_temizle()

            self.baslik_olustur(
                "Kayıtlı Kombinlerim",
                f"{self.aktif_kullanici_adi} için kayıtlı kombinler."
            )

            liste = ctk.CTkScrollableFrame(
                self.icerik,
                fg_color="transparent"
            )
            liste.pack(
                fill="both",
                expand=True,
                padx=35,
                pady=15
            )

            if not kombinler:
                ctk.CTkLabel(
                    liste,
                    text="Henüz kayıtlı kombin bulunmuyor.",
                    font=("Arial", 14),
                    text_color=RENK["ikincil"]
                ).pack(pady=35)
                return

            for kombin in kombinler:

                kart = ctk.CTkFrame(
                    liste,
                    fg_color=RENK["kart"],
                    corner_radius=13,
                    border_width=1,
                    border_color=RENK["cizgi"]
                )
                kart.pack(fill="x", pady=7)

                sol = ctk.CTkFrame(
                    kart,
                    fg_color="transparent"
                )
                sol.pack(
                    side="left",
                    padx=18,
                    pady=15
                )

                ctk.CTkLabel(
                    sol,
                    text=str(kombin[1]),
                    font=("Arial", 15, "bold"),
                    text_color=RENK["metin"]
                ).pack(anchor="w")

                tarih = (
                    kombin[3].strftime("%d.%m.%Y %H:%M")
                    if kombin[3] else ""
                )

                ctk.CTkLabel(
                    sol,
                    text=f"{kombin[2]}  •  {tarih}",
                    font=("Arial", 11),
                    text_color=RENK["ikincil"]
                ).pack(anchor="w", pady=(4, 0))

                ctk.CTkButton(
                    kart,
                    text="Detayları Gör",
                    width=130,
                    fg_color=RENK["vurgu"],
                    hover_color=RENK["hover"],
                    command=lambda kid=kombin[0]:
                        self.kombin_detay_goster(kid)
                ).pack(
                    side="right",
                    padx=18,
                    pady=15
                )

        except Exception as hata:
            messagebox.showerror(
                "Kombin Listesi Hatası",
                str(hata)
            )

        finally:
            if baglanti:
                baglanti.close()

    # ==========================================
    # KOMBİN DETAYLARI
    # ==========================================

    def kombin_detay_goster(self, kombin_id):

        baglanti = None

        try:
            baglanti = self.baglanti_ac()
            imlec = baglanti.cursor()

            imlec.execute("""
                SELECT
                    K.KombinAdi,
                    K.Mevsim,
                    Y.UrunAdi,
                    C.KategoriAdi,
                    Y.Renk,
                    Y.Marka,
                    Y.Fiyat,
                    D.KatmanTipi
                FROM Kombinler AS K
                INNER JOIN KombinDetaylari AS D
                    ON K.KombinID = D.KombinID
                INNER JOIN Kiyafetler AS Y
                    ON D.KiyafetID = Y.KiyafetID
                LEFT JOIN Kategoriler AS C
                    ON Y.KategoriID = C.KategoriID
                WHERE K.KombinID = ?
                  AND K.KullaniciID = ?
                ORDER BY D.KombinDetayID
            """,
                kombin_id,
                self.aktif_kullanici_id
            )

            detaylar = imlec.fetchall()

            if not detaylar:
                messagebox.showinfo(
                    "Bilgi",
                    "Bu kombin için ürün bulunamadı."
                )
                return

            self.sayfa_temizle()

            self.baslik_olustur(
                str(detaylar[0][0]),
                f"{detaylar[0][1]} mevsimi için oluşturulan kombin"
            )

            liste = ctk.CTkScrollableFrame(
                self.icerik,
                fg_color="transparent"
            )
            liste.pack(
                fill="both",
                expand=True,
                padx=35,
                pady=10
            )

            toplam = 0

            for urun in detaylar:

                kart = ctk.CTkFrame(
                    liste,
                    fg_color=RENK["kart"],
                    corner_radius=12,
                    border_width=1,
                    border_color=RENK["cizgi"]
                )
                kart.pack(fill="x", pady=6)

                sol = ctk.CTkFrame(
                    kart,
                    fg_color="transparent"
                )
                sol.pack(
                    side="left",
                    padx=18,
                    pady=14
                )

                ctk.CTkLabel(
                    sol,
                    text=str(urun[2]),
                    font=("Arial", 15, "bold"),
                    text_color=RENK["metin"]
                ).pack(anchor="w")

                ctk.CTkLabel(
                    sol,
                    text=(
                        f"{urun[3] or 'Kategori yok'}  •  "
                        f"{urun[4] or 'Renk yok'}  •  "
                        f"{urun[5] or 'Marka yok'}"
                    ),
                    font=("Arial", 11),
                    text_color=RENK["ikincil"]
                ).pack(anchor="w", pady=4)

                fiyat = float(urun[6] or 0)
                toplam += fiyat

                ctk.CTkLabel(
                    kart,
                    text=f"{fiyat:,.2f} TL",
                    font=("Arial", 14, "bold"),
                    text_color=RENK["metin"]
                ).pack(side="right", padx=18)

            alt = ctk.CTkFrame(
                self.icerik,
                fg_color="transparent"
            )
            alt.pack(
                fill="x",
                padx=40,
                pady=18
            )

            ctk.CTkLabel(
                alt,
                text=f"Toplam Tutar: {toplam:,.2f} TL",
                font=("Arial", 20, "bold"),
                text_color=RENK["metin"]
            ).pack(side="left")

            ctk.CTkButton(
                alt,
                text="Kombinlerime Dön",
                command=self.kayitli_kombinleri_goster,
                fg_color=RENK["vurgu"],
                hover_color=RENK["hover"]
            ).pack(side="right")

        except Exception as hata:
            messagebox.showerror(
                "Kombin Detay Hatası",
                str(hata)
            )

        finally:
            if baglanti:
                baglanti.close()


# ==========================================
# UYGULAMAYI BASLAT
# ==========================================

if __name__ == "__main__":

    uygulama = ModaVerse()
    uygulama.mainloop()
