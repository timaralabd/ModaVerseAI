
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


def main():

    baglanti = None

    try:
        print("\n" + "=" * 45)
        print("             MODAVERSEAI")
        print("          KAYITLI KOMBINLER")
        print("=" * 45)

        kullanici_id = int(input("\nKullanıcı ID: "))

        if kullanici_id <= 0:
            print("Geçersiz kullanıcı ID!")
            return

        baglanti = pyodbc.connect(baglanti_metni)
        imlec = baglanti.cursor()

        # Kullanici kombinlerini getir
        imlec.execute("""
            SELECT
                K.KombinID,
                K.KombinAdi,
                K.KullanimAmaci,
                K.Mevsim,
                K.OlusturmaTarihi
            FROM Kombinler K
            WHERE K.KullaniciID = ?
            ORDER BY K.OlusturmaTarihi DESC
        """, kullanici_id)

        kombinler = imlec.fetchall()

        if not kombinler:
            print("\nBu kullanıcıya ait kayıtlı kombin bulunamadı.")
            return

        print("\nToplam kayıtlı kombin:", len(kombinler))

        for kombin in kombinler:

            kombin_id = kombin[0]

            print("\n" + "=" * 45)
            print("Kombin ID:", kombin_id)
            print("Kombin Adı:", kombin[1])
            print("Kullanım Amacı:", kombin[2])
            print("Mevsim:", kombin[3])
            print("Oluşturma Tarihi:", kombin[4])
            print("-" * 45)

            # Kombin icindeki kiyafetleri getir
            imlec.execute("""
                SELECT
                    Y.UrunAdi,
                    Y.Marka,
                    Y.Renk,
                    Y.Fiyat,
                    D.KatmanTipi
                FROM KombinDetaylari D
                INNER JOIN Kiyafetler Y
                    ON D.KiyafetID = Y.KiyafetID
                WHERE D.KombinID = ?
            """, kombin_id)

            kiyafetler = imlec.fetchall()

            toplam_fiyat = 0

            for kiyafet in kiyafetler:
                print("\nÜrün:", kiyafet[0])
                print("Marka:", kiyafet[1])
                print("Renk:", kiyafet[2])
                print("Katman:", kiyafet[4])
                print("Fiyat:", kiyafet[3], "TL")

                toplam_fiyat += float(kiyafet[3] or 0)

            print("\nToplam Fiyat:", toplam_fiyat, "TL")
            print("=" * 45)

    except ValueError:
        print("Lütfen geçerli bir kullanıcı ID giriniz.")

    except pyodbc.Error as hata:
        print("Veritabanı hatası:", hata)

    except Exception as hata:
        print("Hata:", hata)

    finally:
        if baglanti is not None:
            baglanti.close()
            print("\nVeritabanı bağlantısı kapatıldı.")


if __name__ == "__main__":
    main()
