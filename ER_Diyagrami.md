# Yapay Zeka Destekli Moda ve Stil Veritabanı - ER Diyagramı

```mermaid
%%{init: {'theme': 'dark'}}%%
erDiagram
    Kullanicilar {
        INT KullaniciID PK
        NVARCHAR Ad
        NVARCHAR Soyad
        VARCHAR Email UK
        VARCHAR SifreHash
        NVARCHAR Cinsiyet
        DATE DogumTarihi
        DATETIME KayitTarihi
    }

    StilTercihleri {
        INT TercihID PK
        INT KullaniciID FK
        NVARCHAR GiyimTarzi
        NVARCHAR VucutTipi
        NVARCHAR FavoriRenkler
        NVARCHAR KacinilanRenkler
    }

    Kategoriler {
        INT KategoriID PK
        INT UstKategoriID FK
        NVARCHAR KategoriAdi
        NVARCHAR Aciklama
    }

    Kiyafetler {
        INT KiyafetID PK
        INT KategoriID FK
        INT KullaniciID FK
        NVARCHAR UrunAdi
        NVARCHAR Marka
        NVARCHAR Renk
        NVARCHAR Desen
        NVARCHAR Mevsim
        DECIMAL Fiyat
        VARCHAR GorselURL
        DATETIME EklenmeTarihi
    }

    Kombinler {
        INT KombinID PK
        INT KullaniciID FK
        NVARCHAR KombinAdi
        NVARCHAR KullanimAmaci
        NVARCHAR Mevsim
        DATETIME OlusturmaTarihi
    }

    KombinDetaylari {
        INT KombinDetayID PK
        INT KombinID FK
        INT KiyafetID FK
        NVARCHAR KatmanTipi
    }

    Oneriler {
        INT OneriID PK
        INT KullaniciID FK
        INT KombinID FK
        DECIMAL YapayZekaSkoru
        DATETIME OneriTarihi
        NVARCHAR KullaniciDonutu
    }

    Favoriler {
        INT FavoriID PK
        INT KullaniciID FK
        INT KiyafetID FK
        DATETIME EklenmeTarihi
    }

    Kullanicilar ||--o| StilTercihleri : "sahiptir (1:1)"
    Kullanicilar ||--o{ Kiyafetler : "gardirobuna_ekler (1:N)"
    Kullanicilar ||--o{ Kombinler : "olusturur (1:N)"
    Kullanicilar ||--o{ Oneriler : "alir (1:N)"
    Kullanicilar ||--o{ Favoriler : "begenir (1:N)"

    Kategoriler ||--o{ Kategoriler : "alt_kategori (1:N)"
    Kategoriler ||--o{ Kiyafetler : "siniflandirir (1:N)"

    Kiyafetler ||--o{ KombinDetaylari : "yer_alir (1:N)"
    Kiyafetler ||--o{ Favoriler : "favorilenir (1:N)"

    Kombinler ||--o{ KombinDetaylari : "icerir (1:N)"
    Kombinler ||--o{ Oneriler : "onerilir (1:N)"
```