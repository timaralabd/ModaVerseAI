USE master;
GO

IF EXISTS (SELECT * FROM sys.databases WHERE name = 'ModaYapayZekaDB')
BEGIN
    ALTER DATABASE ModaYapayZekaDB SET SINGLE_USER WITH ROLLBACK IMMEDIATE;
    DROP DATABASE ModaYapayZekaDB;
END
GO

CREATE DATABASE ModaYapayZekaDB;
GO

USE ModaYapayZekaDB;
GO

-- 2. Kullanıcılar Tablosu
CREATE TABLE Kullanicilar (
    KullaniciID INT IDENTITY(1,1) PRIMARY KEY,
    Ad NVARCHAR(50) NOT NULL,
    Soyad NVARCHAR(50) NOT NULL,
    Email VARCHAR(100) NOT NULL UNIQUE,
    SifreHash VARCHAR(255) NOT NULL,
    Cinsiyet NVARCHAR(15),
    DogumTarihi DATE,
    KayitTarihi DATETIME DEFAULT GETDATE()
);
GO

-- 3. Stil Tercihleri Tablosu (1:1 İlişki)
CREATE TABLE StilTercihleri (
    TercihID INT IDENTITY(1,1) PRIMARY KEY,
    KullaniciID INT UNIQUE NOT NULL,
    GiyimTarzi NVARCHAR(50),
    VucutTipi NVARCHAR(50),
    FavoriRenkler NVARCHAR(255),
    KacinilanRenkler NVARCHAR(255),
    CONSTRAINT FK_StilTercihleri_Kullanicilar FOREIGN KEY (KullaniciID) 
        REFERENCES Kullanicilar(KullaniciID) ON DELETE CASCADE
);
GO

-- 4. Kategoriler Tablosu (Hiyerarşik Yapı)
CREATE TABLE Kategoriler (
    KategoriID INT IDENTITY(1,1) PRIMARY KEY,
    UstKategoriID INT NULL,
    KategoriAdi NVARCHAR(100) NOT NULL,
    Aciklama NVARCHAR(MAX),
    CONSTRAINT FK_Kategoriler_UstKategori FOREIGN KEY (UstKategoriID) 
        REFERENCES Kategoriler(KategoriID)
);
GO

-- 5. Kıyafetler Tablosu
CREATE TABLE Kiyafetler (
    KiyafetID INT IDENTITY(1,1) PRIMARY KEY,
    KategoriID INT NOT NULL,
    KullaniciID INT NULL,
    UrunAdi NVARCHAR(150) NOT NULL,
    Marka NVARCHAR(100),
    Renk NVARCHAR(50) NOT NULL,
    Desen NVARCHAR(50),
    Mevsim NVARCHAR(50),
    Fiyat DECIMAL(10,2),
    GorselURL VARCHAR(255),
    EklenmeTarihi DATETIME DEFAULT GETDATE(),
    CONSTRAINT FK_Kiyafetler_Kategoriler FOREIGN KEY (KategoriID) 
        REFERENCES Kategoriler(KategoriID),
    CONSTRAINT FK_Kiyafetler_Kullanicilar FOREIGN KEY (KullaniciID) 
        REFERENCES Kullanicilar(KullaniciID) ON DELETE CASCADE
);
GO

-- 6. Kombinler Tablosu
CREATE TABLE Kombinler (
    KombinID INT IDENTITY(1,1) PRIMARY KEY,
    KullaniciID INT NOT NULL,
    KombinAdi NVARCHAR(100) NOT NULL,
    KullanimAmaci NVARCHAR(100),
    Mevsim NVARCHAR(50),
    OlusturmaTarihi DATETIME DEFAULT GETDATE(),
    CONSTRAINT FK_Kombinler_Kullanicilar FOREIGN KEY (KullaniciID) 
        REFERENCES Kullanicilar(KullaniciID) ON DELETE CASCADE
);
GO

-- 7. Kombin Detayları Tablosu (N:M Çözücü)
CREATE TABLE KombinDetaylari (
    KombinDetayID INT IDENTITY(1,1) PRIMARY KEY,
    KombinID INT NOT NULL,
    KiyafetID INT NOT NULL,
    KatmanTipi NVARCHAR(50),
    CONSTRAINT FK_KombinDetaylari_Kombinler FOREIGN KEY (KombinID) 
        REFERENCES Kombinler(KombinID) ON DELETE CASCADE,
    CONSTRAINT FK_KombinDetaylari_Kiyafetler FOREIGN KEY (KiyafetID) 
        REFERENCES Kiyafetler(KiyafetID) ON DELETE NO ACTION
);
GO

-- 8. AI Önerileri Tablosu
CREATE TABLE Oneriler (
    OneriID INT IDENTITY(1,1) PRIMARY KEY,
    KullaniciID INT NOT NULL,
    KombinID INT NOT NULL,
    YapayZekaSkoru DECIMAL(5,2),
    OneriTarihi DATETIME DEFAULT GETDATE(),
    KullaniciDonutu NVARCHAR(20) DEFAULT N'Bekliyor',
    CONSTRAINT FK_Oneriler_Kullanicilar FOREIGN KEY (KullaniciID) 
        REFERENCES Kullanicilar(KullaniciID) ON DELETE CASCADE,
    CONSTRAINT FK_Oneriler_Kombinler FOREIGN KEY (KombinID) 
        REFERENCES Kombinler(KombinID) ON DELETE NO ACTION
);
GO

-- 9. Favoriler Tablosu (N:M Çözücü)
CREATE TABLE Favoriler (
    FavoriID INT IDENTITY(1,1) PRIMARY KEY,
    KullaniciID INT NOT NULL,
    KiyafetID INT NOT NULL,
    EklenmeTarihi DATETIME DEFAULT GETDATE(),
    CONSTRAINT FK_Favoriler_Kullanicilar FOREIGN KEY (KullaniciID) 
        REFERENCES Kullanicilar(KullaniciID) ON DELETE CASCADE,
    CONSTRAINT FK_Favoriler_Kiyafetler FOREIGN KEY (KiyafetID) 
        REFERENCES Kiyafetler(KiyafetID) ON DELETE NO ACTION,
    CONSTRAINT UQ_Favoriler_Kullanici_Kiyafet UNIQUE (KullaniciID, KiyafetID)
);
GO