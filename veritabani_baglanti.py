
import pyodbc

sunucu = r".\SQLEXPRESS"
veritabani = "ModaVerseDB"

baglanti_metni = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={sunucu};"
    f"DATABASE={veritabani};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

try:
    baglanti = pyodbc.connect(baglanti_metni)
    imlec = baglanti.cursor()

    imlec.execute("""
        SELECT
            K.KiyafetID,
            K.UrunAdi,
            C.KategoriAdi,
            K.Marka,
            K.Renk,
            K.Mevsim,
            K.Fiyat
        FROM Kiyafetler K
        INNER JOIN Kategoriler C
            ON K.KategoriID = C.KategoriID
        ORDER BY K.KiyafetID
    """)

    veriler = imlec.fetchall()

    print("\n================================")
    print("       MODAVERSEAI")
    print("================================")
    print(f"Toplam kıyafet sayısı: {len(veriler)}")
    print("--------------------------------")

    for urun in veriler:
        print(f"""
Ürün ID: {urun.KiyafetID}
Ürün: {urun.UrunAdi}
Kategori: {urun.KategoriAdi}
Marka: {urun.Marka}
Renk: {urun.Renk}
Mevsim: {urun.Mevsim}
Fiyat: {urun.Fiyat} TL
--------------------------------""")

    print("Veritabanı bağlantısı başarılı!")

except Exception as hata:
    print("Bağlantı hatası:", hata)

finally:
    if "baglanti" in locals():
        baglanti.close()
