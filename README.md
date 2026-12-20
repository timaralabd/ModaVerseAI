# ModaVerseAI
### Yapay Zekâ Destekli Moda ve Stil Veritabanı Yönetim Sistemi

## Proje Hakkında

ModaVerseAI, kullanıcıların kişisel stil tercihlerine, favori renklerine ve mevsimsel ihtiyaçlarına göre kıyafet önerileri sunmayı ve kombin oluşturmayı amaçlayan Python ve SQL Server tabanlı bir moda uygulamasıdır.

Proje, veritabanı yönetimi ile kişiselleştirilmiş kıyafet önerilerini bir araya getirerek kullanıcıların kendi tarzlarına uygun kombinler oluşturmasını sağlar.

## Projenin Özellikleri

- Kullanıcıların stil tercihlerinin veritabanında saklanması
- Mevsime göre kıyafet önerileri sunulması
- Favori ve kaçınılan renklere göre filtreleme yapılması
- Kullanıcıya uygun kombinlerin oluşturulması
- Oluşturulan kombinlerin SQL Server veritabanına kaydedilmesi
- Kayıtlı kombinlerin listelenmesi ve detaylarının görüntülenmesi
- Grafiksel kullanıcı arayüzü üzerinden işlemlerin gerçekleştirilmesi

## Kullanılan Teknolojiler

| Teknoloji | Kullanım Amacı |
|---|---|
| Python | Uygulama geliştirme |
| SQL Server | Veritabanı yönetimi |
| SSMS | Veritabanı işlemleri |
| PyODBC | Python ve SQL Server bağlantısı |
| CustomTkinter | Grafiksel kullanıcı arayüzü |

## Veritabanı Yapısı

Projede aşağıdaki tablolar bulunmaktadır:

1. Kullanicilar
2. Kategoriler
3. Kiyafetler
4. StilTercihleri
5. Kombinler
6. KombinDetaylari
7. Favoriler
8. Oneriler

Tablolar arasında Primary Key ve Foreign Key ilişkileri kullanılarak ilişkisel veritabanı yapısı oluşturulmuştur.

## Proje Dosyaları

```text
ModaVerse/
│
├── arayuz.py
├── veritabani_baglanti.py
├── kiyafet_onerisi.py
├── kombin_olusturma.py
├── kombinleri_listele.py
│
├── ER_Diyagrami.md
├── ModaVerse_Sorgular.sql
├── ModaYapayZekaDB.sql
└── README.md
```

## Kurulum

**1.** Projeyi bilgisayarınıza indirin:

```bash
git clone https://github.com/timaralabd/ModaVerseAI.git
```

**2.** Proje klasörüne girin:

```bash
cd ModaVerseAI
```

**3.** Gerekli Python kütüphanelerini yükleyin:

```bash
pip install customtkinter pyodbc
```

**4.** SQL Server üzerinde `ModaVerseDB` veritabanını oluşturun ve gerekli SQL tablolarını hazırlayın.

**5.** `veritabani_baglanti.py` dosyasındaki SQL Server bağlantı ayarlarını kendi bilgisayarınıza göre düzenleyin.

## Çalıştırma

Grafiksel arayüzü başlatmak için:

```bash
python arayuz.py
```

Diğer Python dosyaları öneri, kombin oluşturma ve kayıtlı kombinleri listeleme işlemlerini ayrı ayrı gerçekleştirmek için kullanılabilir.

## Projenin Amacı

ModaVerseAI'nin temel amacı, veritabanı yönetimi ve Python programlama teknolojilerini bir araya getirerek kişiselleştirilmiş moda önerileri sunan kullanıcı dostu bir sistem geliştirmektir.

---

**ModaVerseAI – Kendi Tarzını Keşfet!** 