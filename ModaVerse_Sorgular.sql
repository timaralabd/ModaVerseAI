USE ModaVerseDB;
GO

SELECT
    U.Ad,
    U.Soyad,
    COUNT(F.FavoriID) AS FavoriSayisi
FROM Kullanicilar U
LEFT JOIN Favoriler F
ON U.KullaniciID = F.KullaniciID
GROUP BY U.Ad, U.Soyad;
GO