
import customtkinter as ctk
import pyodbc
from tkinter import messagebox

# ==========================================
# MODAVERSEAI - MAGAZA UYGULAMASI
# ==========================================

ctk.set_appearance_mode("light")

RENK = {
    "arka": "#F7F6F2",
    "beyaz": "#FFFFFF",
    "siyah": "#292825",
    "gri": "#858078",
    "bej": "#EAE2D7",
    "bej2": "#D9CBBB",
    "cizgi": "#E8E4DD",
    "kahve": "#A58C72"
}

sunucu = r".\SQLEXPRESS"
veritabani = "ModaVerseDB"

baglanti_metni = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={sunucu};"
    f"DATABASE={veritabani};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)


class ModaVerse(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("ModaVerseAI")
        self.geometry("1300x850")
        self.minsize(1100, 700)
        self.configure(fg_color=RENK["arka"])

        self.urunler = []

        self.kategoriler = {
            1: "Elbise",
            2: "Pantolon",
            3: "Gömlek",
            4: "Ceket",
            5: "Etek",
            11: "Ayakkabı",
            12: "Çanta",
            13: "Aksesuar"
        }

        self.kullanicilari_yukle()
        self.ust_menu_olustur()
        self.ana_sayfa()

        self.urunleri_yukle()
        self.urunleri_goster(self.urunler[:9])

    # ==========================================
    # VERITABANI BAGLANTISI
    # ==========================================

    def baglanti_ac(self):
        return pyodbc.connect(baglanti_metni)

    # ==========================================
    # KULLANICILARI GETIR
    # ==========================================

    def kullanicilari_yukle(self):

        baglanti = None

        try:
            baglanti = self.baglanti_ac()
            imlec = baglanti.cursor()

            imlec.execute("""
                SELECT KullaniciID, Ad, Soyad
                FROM Kullanicilar
                ORDER BY KullaniciID
            """)

            self.kullanicilar = imlec.fetchall()

        except Exception as hata:
            self.kullanicilar = []
            messagebox.showerror("Veritabanı Hatası", str(hata))

        finally:
            if baglanti:
                baglanti.close()

    # ==========================================
    # UST MENU
    # ==========================================

    def ust_menu_olustur(self):

        ust = ctk.CTkFrame(
            self,
            height=75,
            fg_color=RENK["beyaz"],
            corner_radius=0
        )
        ust.pack(fill="x")
        ust.pack_propagate(False)

        ctk.CTkLabel(
            ust,
            text="MODAVERSE",
            font=("Georgia", 27, "bold"),
            text_color=RENK["siyah"]
        ).pack(side="left", padx=(35, 5))

        ctk.CTkLabel(
            ust,
            text="AI",
            font=("Arial", 12, "bold"),
            text_color=RENK["kahve"]
        ).pack(side="left")

        menu = ctk.CTkFrame(
            ust,
            fg_color="transparent"
        )
        menu.pack(side="right", padx=25)

        self.menu_butonu(
            menu, "Ana Sayfa", self.ana_sayfa
        )

        self.menu_butonu(
            menu, "Ürünler", self.tum_urunleri_goster
        )

        self.menu_butonu(
            menu, "Kayıtlı Kombinlerim",
            self.kayitli_kombinleri_goster
        )

    def menu_butonu(self, parent, yazi, komut):

        ctk.CTkButton(
            parent,
            text=yazi,
            command=komut,
            width=125,
            height=38,
            fg_color="transparent",
            hover_color=RENK["bej"],
            text_color=RENK["siyah"],
            font=("Arial", 12, "bold"),
            corner_radius=5
        ).pack(side="left", padx=3)

    # ==========================================
    # ANA ICERIK ALANI
    # ==========================================

    def icerik_alani_olustur(self):

        if hasattr(self, "icerik"):
            self.icerik.destroy()

        self.icerik = ctk.CTkFrame(
            self,
            fg_color=RENK["arka"],
            corner_radius=0
        )
        self.icerik.pack(
            fill="both",
            expand=True
        )

    # ==========================================
    # ANA SAYFA
    # ==========================================

    def ana_sayfa(self):

        self.icerik_alani_olustur()

        # KAPAK
        kapak = ctk.CTkFrame(
            self.icerik,
            height=200,
            fg_color=RENK["bej"],
            corner_radius=7
        )
        kapak.pack(
            fill="x",
            padx=35,
            pady=(25, 18)
        )
        kapak.pack_propagate(False)

        ctk.CTkLabel(
            kapak,
            text="MODA VE STİLİN YENİ ADRESİ",
            font=("Arial", 11, "bold"),
            text_color=RENK["gri"]
        ).pack(anchor="w", padx=35, pady=(28, 5))

        ctk.CTkLabel(
            kapak,
            text="Tarzını Keşfet.",
            font=("Georgia", 38, "bold"),
            text_color=RENK["siyah"]
        ).pack(anchor="w", padx=35)

        ctk.CTkLabel(
            kapak,
            text="Sana özel kombinler ve stil önerileri.",
            font=("Arial", 14),
            text_color=RENK["siyah"]
        ).pack(anchor="w", padx=38, pady=7)

        # FILTRE ALANI
        filtre = ctk.CTkFrame(
            self.icerik,
            fg_color=RENK["beyaz"],
            corner_radius=7
        )
        filtre.pack(
            fill="x",
            padx=35,
            pady=(0, 20)
        )

        ctk.CTkLabel(
            filtre,
            text="Kullanıcı",
            font=("Arial", 12, "bold"),
            text_color=RENK["siyah"]
        ).pack(side="left", padx=(18, 8), pady=15)

        kullanici_degerleri = [
            f"{k[0]} - {k[1]} {k[2]}"
            for k in self.kullanicilar
        ]

        self.kullanici_sec = ctk.CTkComboBox(
            filtre,
            values=kullanici_degerleri,
            width=190,
            height=38,
            fg_color=RENK["arka"],
            border_color=RENK["cizgi"],
            text_color=RENK["siyah"],
            button_color=RENK["bej2"]
        )
        self.kullanici_sec.pack(side="left", padx=5)

        if kullanici_degerleri:
            self.kullanici_sec.set(kullanici_degerleri[0])

        ctk.CTkLabel(
            filtre,
            text="Mevsim",
            font=("Arial", 12, "bold"),
            text_color=RENK["siyah"]
        ).pack(side="left", padx=(20, 8))

        self.mevsim_sec = ctk.CTkComboBox(
            filtre,
            values=["İlkbahar", "Yaz", "Sonbahar", "Kış"],
            width=145,
            height=38,
            fg_color=RENK["arka"],
            border_color=RENK["cizgi"],
            text_color=RENK["siyah"],
            button_color=RENK["bej2"]
        )
        self.mevsim_sec.pack(side="left", padx=5)
        self.mevsim_sec.set("İlkbahar")

        ctk.CTkButton(
            filtre,
            text="KOMBİN OLUŞTUR",
            command=self.kombin_olustur,
            width=175,
            height=40,
            fg_color=RENK["siyah"],
            hover_color="#4A4742",
            text_color=RENK["beyaz"],
            font=("Arial", 12, "bold"),
            corner_radius=5
        ).pack(side="right", padx=18, pady=12)

        # URUN BASLIGI
        baslik = ctk.CTkFrame(
            self.icerik,
            fg_color="transparent"
        )
        baslik.pack(
            fill="x",
            padx=35,
            pady=(0, 10)
        )

        ctk.CTkLabel(
            baslik,
            text="Öne Çıkan Ürünler",
            font=("Georgia", 25, "bold"),
            text_color=RENK["siyah"]
        ).pack(side="left")

        ctk.CTkButton(
            baslik,
            text="Tümünü Gör",
            command=self.tum_urunleri_goster,
            width=105,
            fg_color="transparent",
            hover_color=RENK["bej"],
            text_color=RENK["siyah"]
        ).pack(side="right")

        # URUN ALANI
        self.urun_alani = ctk.CTkScrollableFrame(
            self.icerik,
            fg_color="transparent",
            corner_radius=0
        )
        self.urun_alani.pack(
            fill="both",
            expand=True,
            padx=27,
            pady=(0, 15)
        )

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
                    KiyafetID,
                    UrunAdi,
                    KategoriID,
                    Renk,
                    Marka,
                    Fiyat,
                    Stil,
                    Mevsim
                FROM Kiyafetler
                ORDER BY KiyafetID
            """)

            self.urunler = imlec.fetchall()

        except Exception as hata:
            messagebox.showerror("Ürün Hatası", str(hata))

        finally:
            if baglanti:
                baglanti.close()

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
                text_color=RENK["gri"]
            ).pack(pady=40)
            return

        for sutun in range(3):
            self.urun_alani.grid_columnconfigure(
                sutun,
                weight=1
            )

        for sira, urun in enumerate(urunler):

            satir = sira // 3
            sutun = sira % 3

            self.urun_karti(
                self.urun_alani,
                urun,
                satir,
                sutun
            )

    def urun_karti(self, parent, urun, satir, sutun):

        kart = ctk.CTkFrame(
            parent,
            fg_color=RENK["beyaz"],
            corner_radius=7,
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

        # URUN GORSEL ALANI
        gorsel = ctk.CTkFrame(
            kart,
            fg_color=RENK["bej"],
            height=145,
            corner_radius=5
        )
        gorsel.pack(
            fill="x",
            padx=10,
            pady=(10, 5)
        )
        gorsel.pack_propagate(False)

        kategori = self.kategoriler.get(
            urun[2], "Moda"
        )

        ctk.CTkLabel(
            gorsel,
            text=kategori.upper(),
            font=("Georgia", 19, "bold"),
            text_color=RENK["gri"]
        ).place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        ctk.CTkLabel(
            kart,
            text=urun[1],
            font=("Arial", 15, "bold"),
            text_color=RENK["siyah"]
        ).pack(
            anchor="w",
            padx=15,
            pady=(8, 2)
        )

        ctk.CTkLabel(
            kart,
            text=f"{urun[4] or 'Marka belirtilmemiş'}  •  {urun[3]}",
            font=("Arial", 11),
            text_color=RENK["gri"]
        ).pack(
            anchor="w",
            padx=15
        )

        alt = ctk.CTkFrame(
            kart,
            fg_color="transparent"
        )
        alt.pack(
            fill="x",
            padx=15,
            pady=(10, 13)
        )

        fiyat = float(urun[5] or 0)

        ctk.CTkLabel(
            alt,
            text=f"{fiyat:,.0f} TL",
            font=("Arial", 15, "bold"),
            text_color=RENK["siyah"]
        ).pack(side="left")

        ctk.CTkLabel(
            alt,
            text=urun[6] or "",
            font=("Arial", 11),
            text_color=RENK["kahve"]
        ).pack(side="right")

    # ==========================================
    # TUM URUNLER
    # ==========================================

    def tum_urunleri_goster(self):

        self.ana_sayfa()

        for widget in self.urun_alani.winfo_children():
            widget.destroy()

        ctk.CTkLabel(
            self.urun_alani,
            text="Tüm Ürünler",
            font=("Georgia", 25, "bold"),
            text_color=RENK["siyah"]
        ).pack(anchor="w", pady=10)

        self.urunleri_goster(self.urunler)

    # ==========================================
    # SECILI KULLANICI
    # ==========================================

    def secili_kullanici_id(self):

        if not hasattr(self, "kullanici_sec"):
            return None

        secim = self.kullanici_sec.get()

        try:
            return int(secim.split(" - ")[0])
        except (ValueError, IndexError):
            return None

    # ==========================================
    # KOMBIN OLUSTUR
    # ==========================================

    def kombin_olustur(self):

        kullanici_id = self.secili_kullanici_id()
        mevsim = self.mevsim_sec.get()

        if kullanici_id is None:
            messagebox.showwarning(
                "Uyarı",
                "Lütfen kullanıcı seçin."
            )
            return

        baglanti = None

        try:
            baglanti = self.baglanti_ac()
            imlec = baglanti.cursor()

            # KULLANICI TERCIHLERI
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
                    "Uyarı",
                    "Kullanıcı stil tercihi bulunamadı."
                )
                return

            giyim_tarzi = tercih[0] or ""
            favori_renkler = tercih[1] or ""
            kacinilan_renkler = tercih[2] or ""

            # UYGUN URUNLER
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
                  AND Renk NOT IN (
                      SELECT LTRIM(RTRIM(value))
                      FROM STRING_SPLIT(?, ',')
                      WHERE LTRIM(RTRIM(value)) <> ''
                  )
                ORDER BY
                    CASE WHEN Stil = ? THEN 0 ELSE 1 END,
                    CASE
                        WHEN Renk IN (
                            SELECT LTRIM(RTRIM(value))
                            FROM STRING_SPLIT(?, ',')
                            WHERE LTRIM(RTRIM(value)) <> ''
                        ) THEN 0
                        ELSE 1
                    END,
                    Fiyat ASC
            """,
                mevsim,
                kacinilan_renkler,
                giyim_tarzi,
                favori_renkler
            )

            uygun_urunler = imlec.fetchall()

            # FARKLI KATEGORILERDEN URUN SEC
            secilenler = []
            secilen_kategoriler = set()

            for urun in uygun_urunler:

                if urun[2] not in secilen_kategoriler:
                    secilenler.append(urun)
                    secilen_kategoriler.add(urun[2])

                if len(secilenler) == 3:
                    break

            if len(secilenler) < 2:
                messagebox.showinfo(
                    "Bilgi",
                    "Bu mevsim için yeterli ürün bulunamadı."
                )
                return

            # KOMBIN KAYDET
            kombin_adi = f"{giyim_tarzi} {mevsim} Kombini"

            imlec.execute("""
                INSERT INTO Kombinler
                (KullaniciID, KombinAdi, KullanimAmaci, Mevsim)
                OUTPUT INSERTED.KombinID
                VALUES (?, ?, ?, ?)
            """,
                kullanici_id,
                kombin_adi,
                "Günlük Kullanım",
                mevsim
            )

            kombin_id = imlec.fetchone()[0]

            katmanlar = {
                1: "Üst Giyim",
                2: "Alt Giyim",
                3: "Üst Giyim",
                4: "Dış Giyim",
                5: "Alt Giyim",
                11: "Ayakkabı",
                12: "Çanta",
                13: "Aksesuar"
            }

            # KOMBIN DETAYLARINI KAYDET
            for urun in secilenler:

                katman = katmanlar.get(
                    urun[2], "Diğer"
                )

                imlec.execute("""
                    INSERT INTO KombinDetaylari
                    (KombinID, KiyafetID, KatmanTipi)
                    VALUES (?, ?, ?)
                """,
                    kombin_id,
                    urun[0],
                    katman
                )

            baglanti.commit()

            # YENI KOMBINI GOSTER
            self.ana_sayfa()
            self.urunleri_goster(secilenler)

            toplam = sum(
                float(urun[5] or 0)
                for urun in secilenler
            )

            messagebox.showinfo(
                "Kombin Hazır!",
                f"Kombinin başarıyla kaydedildi.\n\n"
                f"Kombin No: {kombin_id}\n"
                f"Toplam Tutar: {toplam:,.2f} TL"
            )

        except Exception as hata:

            if baglanti:
                baglanti.rollback()

            messagebox.showerror(
                "Kombin Hatası",
                str(hata)
            )

        finally:
            if baglanti:
                baglanti.close()

    # ==========================================
    # KAYITLI KOMBINLER
    # ==========================================

    def kayitli_kombinleri_goster(self):

        kullanici_id = self.secili_kullanici_id()

        if kullanici_id is None:
            messagebox.showwarning(
                "Uyarı",
                "Önce ana sayfadan kullanıcı seçin."
            )
            return

        baglanti = None

        try:
            baglanti = self.baglanti_ac()
            imlec = baglanti.cursor()

            imlec.execute("""
                SELECT KombinID, KombinAdi, Mevsim
                FROM Kombinler
                WHERE KullaniciID = ?
                ORDER BY OlusturmaTarihi DESC
            """, kullanici_id)

            kombinler = imlec.fetchall()

            self.icerik_alani_olustur()

            ctk.CTkLabel(
                self.icerik,
                text="Kayıtlı Kombinlerim",
                font=("Georgia", 30, "bold"),
                text_color=RENK["siyah"]
            ).pack(
                anchor="w",
                padx=40,
                pady=(30, 20)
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

            if not kombinler:
                ctk.CTkLabel(
                    liste,
                    text="Henüz kayıtlı kombin bulunmuyor.",
                    font=("Arial", 15),
                    text_color=RENK["gri"]
                ).pack(pady=40)
                return

            for kombin in kombinler:

                kart = ctk.CTkFrame(
                    liste,
                    fg_color=RENK["beyaz"],
                    corner_radius=8,
                    border_width=1,
                    border_color=RENK["cizgi"]
                )
                kart.pack(
                    fill="x",
                    pady=7
                )

                ctk.CTkLabel(
                    kart,
                    text=kombin[1],
                    font=("Arial", 15, "bold"),
                    text_color=RENK["siyah"]
                ).pack(
                    side="left",
                    padx=20,
                    pady=20
                )

                ctk.CTkLabel(
                    kart,
                    text=kombin[2],
                    font=("Arial", 12),
                    text_color=RENK["gri"]
                ).pack(side="left", padx=10)

                ctk.CTkButton(
                    kart,
                    text="Detayları Gör",
                    width=125,
                    height=36,
                    fg_color=RENK["siyah"],
                    hover_color="#494641",
                    text_color=RENK["beyaz"],
                    command=lambda kid=kombin[0]:
                        self.kombin_detay_goster(kid)
                ).pack(
                    side="right",
                    padx=20
                )

        except Exception as hata:
            messagebox.showerror(
                "Hata",
                str(hata)
            )

        finally:
            if baglanti:
                baglanti.close()

    # ==========================================
    # KOMBIN DETAYLARI
    # ==========================================

    def kombin_detay_goster(self, kombin_id):

        baglanti = None

        try:
            baglanti = self.baglanti_ac()
            imlec = baglanti.cursor()

            imlec.execute("""
                SELECT
                    K.KombinAdi,
                    Y.UrunAdi,
                    Y.Renk,
                    Y.Marka,
                    Y.Fiyat
                FROM Kombinler K
                INNER JOIN KombinDetaylari D
                    ON K.KombinID = D.KombinID
                INNER JOIN Kiyafetler Y
                    ON D.KiyafetID = Y.KiyafetID
                WHERE K.KombinID = ?
            """, kombin_id)

            detaylar = imlec.fetchall()

            self.icerik_alani_olustur()

            if not detaylar:
                messagebox.showinfo(
                    "Bilgi",
                    "Kombin detayı bulunamadı."
                )
                return

            ctk.CTkLabel(
                self.icerik,
                text=detaylar[0][0],
                font=("Georgia", 30, "bold"),
                text_color=RENK["siyah"]
            ).pack(
                anchor="w",
                padx=40,
                pady=30
            )

            liste = ctk.CTkScrollableFrame(
                self.icerik,
                fg_color="transparent"
            )
            liste.pack(
                fill="both",
                expand=True,
                padx=35
            )

            toplam = 0

            for urun in detaylar:

                kart = ctk.CTkFrame(
                    liste,
                    fg_color=RENK["beyaz"],
                    corner_radius=8
                )
                kart.pack(
                    fill="x",
                    pady=7
                )

                ctk.CTkLabel(
                    kart,
                    text=urun[1],
                    font=("Arial", 15, "bold"),
                    text_color=RENK["siyah"]
                ).pack(
                    side="left",
                    padx=20,
                    pady=18
                )

                ctk.CTkLabel(
                    kart,
                    text=f"{urun[3] or ''}  •  {urun[2]}",
                    font=("Arial", 12),
                    text_color=RENK["gri"]
                ).pack(side="left", padx=10)

                fiyat = float(urun[4] or 0)
                toplam += fiyat

                ctk.CTkLabel(
                    kart,
                    text=f"{fiyat:,.2f} TL",
                    font=("Arial", 14, "bold"),
                    text_color=RENK["siyah"]
                ).pack(
                    side="right",
                    padx=20
                )

            ctk.CTkLabel(
                self.icerik,
                text=f"Toplam Tutar: {toplam:,.2f} TL",
                font=("Arial", 21, "bold"),
                text_color=RENK["siyah"]
            ).pack(
                anchor="e",
                padx=45,
                pady=20
            )

            ctk.CTkButton(
                self.icerik,
                text="Kombinlerime Dön",
                command=self.kayitli_kombinleri_goster,
                fg_color=RENK["siyah"],
                hover_color="#494641",
                width=170,
                height=40
            ).pack(
                anchor="e",
                padx=45,
                pady=(0, 20)
            )

        except Exception as hata:
            messagebox.showerror(
                "Hata",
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
