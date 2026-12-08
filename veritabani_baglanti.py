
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
        SELECT UrunAdi, Marka, Renk, Mevsim, Fiyat
        FROM Kiyafetler
    """)

    veriler = imlec.fetchall()

    print("\n--- ModaVerseAI Kıyafet Listesi ---")

    for urun in veriler:
        print(
            f"Ürün: {urun.UrunAdi} | "
            f"Marka: {urun.Marka} | "
            f"Renk: {urun.Renk} | "
            f"Mevsim: {urun.Mevsim} | "
            f"Fiyat: {urun.Fiyat}"
        )

    baglanti.close()

except Exception as hata:
    print("Hata:", hata)
