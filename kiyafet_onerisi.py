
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

# Mevsim secenekleri
mevsimler = {
    "1": "İlkbahar",
    "2": "Yaz",
    "3": "Sonbahar",
    "4": "Kış"
}


def main():

    print("\n" + "=" * 45)
    print("             MODAVERSEAI")
    print("       AKILLI KIYAFET ONERI SISTEMI")
    print("=" * 45)

    baglanti = None

    try:
        # Kullanici ID kontrolu
        kullanici_id = int(input("\nKullanıcı ID: "))

        if kullanici_id <= 0:
            print("Gecersiz kullanici ID!")
            return

        # Mevsim secimi
        print("\nMevsim seçiniz:")
        print("1 - İlkbahar")
        print("2 - Yaz")
        print("3 - Sonbahar")
        print("4 - Kış")

        secim = input("Seçiminiz (1-4): ").strip()

        if secim not in mevsimler:
            print("Lutfen 1, 2, 3 veya 4 giriniz.")
            return

        mevsim = mevsimler[secim]

        # Veritabanina baglan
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
            print("\nBu kullanici icin stil tercihi bulunamadi.")
            return

        giyim_tarzi = tercih[0] or ""
        favori_renkler = tercih[1] or ""
        kacinilan_renkler = tercih[2] or ""

        print("\n" + "=" * 45)
        print("          KULLANICI BILGILERI")
        print("=" * 45)
        print("Giyim Tarzi:", giyim_tarzi)
        print("Favori Renkler:", favori_renkler)
        print("Kacinilan Renkler:", kacinilan_renkler)
        print("Secilen Mevsim:", mevsim)

        # Uygun kiyafetleri getir
        # Favori renklere oncelik verilir.
        # Kacinilan renkler onerilmez.
        imlec.execute("""
            SELECT UrunAdi, Marka, Renk, Mevsim, Stil, Fiyat
            FROM Kiyafetler
            WHERE Mevsim = ?
              AND Stil = ?
              AND Renk NOT IN (
                  SELECT LTRIM(RTRIM(value))
                  FROM STRING_SPLIT(?, ',')
                  WHERE LTRIM(RTRIM(value)) <> ''
              )
            ORDER BY
                CASE
                    WHEN Renk IN (
                        SELECT LTRIM(RTRIM(value))
                        FROM STRING_SPLIT(?, ',')
                        WHERE LTRIM(RTRIM(value)) <> ''
                    ) THEN 0
                    ELSE 1
                END,
                Fiyat ASC
        """, mevsim, giyim_tarzi, kacinilan_renkler, favori_renkler)

        oneriler = imlec.fetchall()

        # Onerileri ekrana yazdir
        print("\n" + "=" * 45)
        print("           KIYAFET ONERILERI")
        print("=" * 45)

        if not oneriler:
            print("\nBu mevsim ve giyim tarzina uygun kiyafet bulunamadi.")

        else:
            for sira, urun in enumerate(oneriler, start=1):
                print(f"\n{ sira }. KIYAFET")
                print("-" * 35)
                print("Urun:", urun[0])
                print("Marka:", urun[1])
                print("Renk:", urun[2])
                print("Mevsim:", urun[3])
                print("Stil:", urun[4])
                print("Fiyat:", urun[5], "TL")

            print("\n" + "=" * 45)
            print("Toplam öneri:", len(oneriler))

    except ValueError:
        print("\nKullanici ID sayi olmalidir.")

    except pyodbc.Error as hata:
        print("\nVeritabani hatasi:", hata)

    except Exception as hata:
        print("\nBeklenmeyen hata:", hata)

    finally:
        if baglanti is not None:
            baglanti.close()
            print("\nVeritabani baglantisi kapatildi.")


if __name__ == "__main__":
    main()
