USE ModaVerseDB;
GO

-- 1. Kıyafetleri kategorileriyle listeleme
SELECT K.UrunAdi, K.Fiyat, C.KategoriAdi
FROM Kiyafetler K
INNER JOIN Kategoriler C
ON K.KategoriID = C.KategoriID;
GO

-- 2. Fiyatı 600'den büyük kıyafetler
SELECT *
FROM Kiyafetler
WHERE Fiyat > 600;
GO

-- 3. Kıyafetleri fiyata göre sıralama
SELECT *
FROM Kiyafetler
ORDER BY Fiyat DESC;
GO

-- 4. Kategorilere göre kıyafet sayısı
SELECT C.KategoriAdi, COUNT(K.KiyafetID) AS KiyafetSayisi
FROM Kategoriler C
LEFT JOIN Kiyafetler K
ON C.KategoriID = K.KategoriID
GROUP BY C.KategoriAdi;
GO

-- 5. Kullanıcıların kombinlerini listeleme
SELECT U.Ad, U.Soyad, K.KombinAdi
FROM Kullanicilar U
INNER JOIN Kombinler K
ON U.KullaniciID = K.KullaniciID;
GO

-- 6. Ortalama kıyafet fiyatı
SELECT AVG(Fiyat) AS OrtalamaFiyat
FROM Kiyafetler;
GO

-- 7. Siyah renkli kıyafetleri bulma
SELECT *
FROM Kiyafetler
WHERE Renk LIKE N'%Siyah%';
GO

-- 8. En yüksek ve en düşük kıyafet fiyatı
SELECT MAX(Fiyat) AS EnYuksekFiyat,
       MIN(Fiyat) AS EnDusukFiyat
FROM Kiyafetler;
GO

-- 9. Kullanıcıların favori sayıları
SELECT U.Ad, U.Soyad,
       COUNT(F.FavoriID) AS FavoriSayisi
FROM Kullanicilar U
LEFT JOIN Favoriler F
ON U.KullaniciID = F.KullaniciID
GROUP BY U.Ad, U.Soyad;
GO
