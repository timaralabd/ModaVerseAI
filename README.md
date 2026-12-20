# 👗 ModaVerseAI
### Yapay Zekâ Destekli Moda ve Stil Öneri Sistemi

ModaVerseAI, kullanıcıların kişisel stil tercihlerini dikkate alarak kıyafetleri keşfetmesini ve kendilerine uygun kombinler oluşturmasını sağlayan web tabanlı bir moda uygulamasıdır.

Projenin amacı, moda deneyimini dijitalleştirerek kullanıcıların kendi tarzlarını daha kolay keşfetmelerine yardımcı olmaktır.

---

## ✨ Proje Özellikleri

- **Kullanıcı Kaydı ve Girişi:** Kullanıcıların sisteme kayıt olması ve giriş yapması.
- **Ürün Koleksiyonu:** Kıyafetlerin, markaların, renklerin ve fiyatların görüntülenmesi.
- **Kişisel Stil Tercihleri:** Giyim tarzı, vücut tipi, favori renkler ve kaçınılan renklerin belirlenmesi.
- **Kombin Oluşturma:** Kullanıcının stil tercihleri ve seçtiği mevsime göre kombin oluşturulması.
- **Kombinleri Görüntüleme:** Oluşturulan kombinlerin listelenmesi ve ürün detaylarının incelenmesi.
- **Modern Web Arayüzü:** Kullanıcı dostu, responsive ve şık tasarım.

---

## 🛠️ Kullanılan Teknolojiler

| Teknoloji | Kullanım Amacı |
|---|---|
| Python | Backend geliştirme |
| FastAPI | Web API ve sunucu |
| HTML5 | Web sayfası yapısı |
| CSS3 | Arayüz tasarımı |
| JavaScript | Dinamik işlemler |
| Microsoft SQL Server | Veritabanı yönetimi |
| pyodbc | Python - SQL Server bağlantısı |
| Uvicorn | Uygulamayı çalıştırma |

---

## 🗄️ Veritabanı

Proje, Microsoft SQL Server üzerinde oluşturulan **ModaVerseDB** veritabanını kullanmaktadır.

Temel veritabanı tabloları:

- `Kullanicilar`
- `Kategoriler`
- `Kiyafetler`
- `StilTercihleri`
- `Kombinler`
- `KombinDetaylari`
- `Favoriler`
- `Oneriler`

---

## ⚙️ Kurulum ve Çalıştırma

### 1. Projeyi klonlayın

```bash
git clone https://github.com/timaralabd/ModaVerseAI.git
```

### 2. Proje klasörüne girin

```bash
cd ModaVerseAI
```

### 3. Gerekli Python kütüphanelerini yükleyin

```bash
py -m pip install fastapi uvicorn pyodbc pydantic
```

### 4. SQL Server bağlantısını yapılandırın

`web_app.py` dosyasındaki bağlantı ayarlarının kendi SQL Server ortamınıza uygun olduğundan emin olun.

Varsayılan ayarlar:

- Server: `.\SQLEXPRESS`
- Database: `ModaVerseDB`
- Driver: `ODBC Driver 18 for SQL Server`

SQL Server ve gerekli veritabanı tabloları önceden hazırlanmış olmalıdır.

### 5. Uygulamayı çalıştırın

```bash
py web_app.py
```

### 6. Web uygulamasını açın

```text
http://127.0.0.1:8000
```

---

## 📁 Proje Yapısı

```text
ModaVerseAI/
│
├── web_app.py
├── README.md
├── .gitignore
└── __pycache__/
```

---

## 🎯 Projenin Amacı

ModaVerseAI, moda ve teknolojiyi bir araya getirerek kişiselleştirilmiş bir stil deneyimi sunmayı hedeflemektedir.

Kullanıcıların stil tercihlerini sisteme kaydetmesi, ürünleri incelemesi ve mevsime uygun kombinler oluşturması sağlanmaktadır.

---

## 👩‍💻 Geliştirici

**Timar Alabd**

GitHub: https://github.com/timaralabd

---

© 2026 ModaVerseAI. All Rights Reserved.