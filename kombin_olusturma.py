
import pyodbc

# Veritabani baglantisi
sunucu = r".\SQLEXPRESS"
veritabani = "ModaVerseDB"

baglanti_metni = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={sunucu};"
    f"DATABASE={veritabani};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

mevsimler = {
    "1": "İlkbahar",
    "2": "Yaz",
    "3": "Sonbahar",
    "4": "Kış"
}


def katman_belirle(kategori_id):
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
    return katmanlar.get(kategori_id, "Diğer")


def main():

    baglanti = None

    try:
        print("\n" + "=" * 45)
        print("             MODAVERSEAI")
        print("          KOMBIN OLUSTURMA")
        print("=" * 45)

        kullanici_id = int(input("\nKullanıcı ID: "))

        print("\nMevsim seçiniz:")
        for numara, mevsim in mevsimler.items():
            print(f"{numara} - {mevsim}")

        secim = input("\nSeçiminiz: ").strip()

        if secim not in mevsimler:
            print("Geçersiz mevsim seçimi!")
            return

        mevsim = mevsimler[secim]

        baglanti = pyodbc.connect(baglanti_metni)
        imlec = baglanti.cursor()

        # Kullanici tercihlerini getir
        imlec.execute("""
            SELECT GiyimTarzi, FavoriRenkler, KacinilanRenkler
            FROM StilTercihleri
            WHERE KullaniciID = ?
        """, kullanici_id)

        tercih = imlec.fetchone()

        if tercih is None:
            print("Kullanıcı tercihi bulunamadı!")
            return

        giyim_tarzi = tercih[0] or ""
        favori_renkler = tercih[1] or ""
        kacinilan_renkler = tercih[2] or ""

        # Uygun kiyafetleri getir
                # Uygun kiyafetleri getir
        imlec.execute("""
            SELECT K.KiyafetID, K.UrunAdi, K.KategoriID,
                   K.Renk, K.Marka, K.Fiyat
            FROM Kiyafetler K
            WHERE K.Mevsim = ?
              AND K.Renk NOT IN (
                  SELECT LTRIM(RTRIM(value))
                  FROM STRING_SPLIT(?, ',')
                  WHERE LTRIM(RTRIM(value)) <> ''
              )
            ORDER BY
                CASE WHEN K.Stil = ? THEN 0 ELSE 1 END,
                CASE
                    WHEN K.Renk IN (
                        SELECT LTRIM(RTRIM(value))
                        FROM STRING_SPLIT(?, ',')
                    ) THEN 0
                    ELSE 1
                END,
                K.Fiyat ASC
        """, mevsim, kacinilan_renkler, giyim_tarzi, favori_renkler)

        kiyafetler = imlec.fetchall()

        # Kategoriye gore farkli kiyafetleri sec
        secilenler = []
        kategoriler = set()

        for kiyafet in kiyafetler:
            kategori_id = kiyafet[2]

            if kategori_id not in kategoriler:
                secilenler.append(kiyafet)
                kategoriler.add(kategori_id)

            if len(secilenler) == 3:
                break

        if len(secilenler) < 2:
            print("\nKombin için farklı kategorilerde yeterli ürün bulunamadı.")
            return

        # Kombin adini olustur
        kombin_adi = f"{giyim_tarzi} {mevsim} Kombini"
        kullanim_amaci = "Günlük Kullanım"

        # Kombini kaydet
        imlec.execute("""
            INSERT INTO Kombinler
            (KullaniciID, KombinAdi, KullanimAmaci, Mevsim)
            OUTPUT INSERTED.KombinID
            VALUES (?, ?, ?, ?)
        """, kullanici_id, kombin_adi, kullanim_amaci, mevsim)

        kombin_id = imlec.fetchone()[0]

        # Kombin detaylarini kaydet
        for kiyafet in secilenler:
            katman = katman_belirle(kiyafet[2])

            imlec.execute("""
                INSERT INTO KombinDetaylari
                (KombinID, KiyafetID, KatmanTipi)
                VALUES (?, ?, ?)
            """, kombin_id, kiyafet[0], katman)

        baglanti.commit()

        # Sonuclari goster
        print("\n" + "=" * 45)
        print("          KOMBIN BASARIYLA OLUSTURULDU")
        print("=" * 45)

        toplam_fiyat = 0

        for kiyafet in secilenler:
            print("\nÜrün:", kiyafet[1])
            print("Marka:", kiyafet[4])
            print("Renk:", kiyafet[3])
            print("Fiyat:", kiyafet[5], "TL")
            print("Katman:", katman_belirle(kiyafet[2]))
            toplam_fiyat += float(kiyafet[5] or 0)

        print("\nKombin Adı:", kombin_adi)
        print("Mevsim:", mevsim)
        print("Toplam Fiyat:", toplam_fiyat, "TL")
        print("Kombin ID:", kombin_id)

    except ValueError:
        print("Lütfen geçerli bir kullanıcı ID giriniz.")

    except pyodbc.Error as hata:
        if baglanti is not None:
            baglanti.rollback()
        print("\nVeritabanı hatası:", hata)

    except Exception as hata:
        if baglanti is not None:
            baglanti.rollback()
        print("\nHata:", hata)

    finally:
        if baglanti is not None:
            baglanti.close()
            print("\nVeritabanı bağlantısı kapatıldı.")


if __name__ == "__main__":
    main()
