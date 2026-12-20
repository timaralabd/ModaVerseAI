
import threading
import webbrowser

import pyodbc
import uvicorn

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel


# =========================================================
# MODAVERSEAI - DATABASE
# =========================================================

app = FastAPI(title="ModaVerseAI")

CONNECTION_STRING = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    r"SERVER=.\SQLEXPRESS;"
    "DATABASE=ModaVerseDB;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)


def get_connection():
    return pyodbc.connect(CONNECTION_STRING, timeout=10)


def rows_to_dict(cursor, rows):
    columns = [column[0] for column in cursor.description]
    return [dict(zip(columns, row)) for row in rows]


# =========================================================
# DATA MODELS
# =========================================================

class LoginData(BaseModel):
    email: str


class RegisterData(BaseModel):
    ad: str
    soyad: str
    email: str


class StyleData(BaseModel):
    giyim_tarzi: str
    vucut_tipi: str
    favori_renkler: str = ""
    kacinilan_renkler: str = ""


class CombinationData(BaseModel):
    kullanici_id: int
    mevsim: str


# =========================================================
# WEBSITE
# =========================================================

HTML = r"""
<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ModaVerseAI | Your Personal Style</title>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap" rel="stylesheet">

<style>
:root {
    --background: #f8f5f2;
    --white: #ffffff;
    --ink: #282326;
    --wine: #71394e;
    --wine-light: #92566b;
    --pink: #ead9dd;
    --gold: #b69a72;
    --muted: #82777a;
    --border: #eee5e5;
    --soft: #f3ebeb;
}

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {
    background: var(--background);
    color: var(--ink);
    font-family: "DM Sans", sans-serif;
}

button, input, select {
    font: inherit;
}

button {
    cursor: pointer;
}

.hidden {
    display: none !important;
}

/* NAVIGATION */

header {
    height: 84px;
    padding: 0 6%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: rgba(255,255,255,.96);
    border-bottom: 1px solid var(--border);
    position: sticky;
    top: 0;
    z-index: 100;
}

.logo {
    font-family: "Playfair Display", serif;
    font-size: 27px;
    font-weight: 700;
    letter-spacing: 2px;
    color: var(--wine);
}

.logo span {
    color: var(--gold);
}

nav {
    display: flex;
    gap: 8px;
    align-items: center;
}

nav button {
    border: 0;
    background: transparent;
    color: #62565b;
    padding: 12px 14px;
    border-radius: 8px;
    font-size: 13px;
    font-weight: 600;
    transition: .2s;
}

nav button:hover,
nav button.active {
    background: var(--soft);
    color: var(--wine);
}

main {
    max-width: 1320px;
    padding: 35px 30px 80px;
    margin: auto;
}

/* NOTIFICATIONS */

#mesaj {
    padding: 15px 20px;
    background: #f0e3e6;
    color: var(--wine);
    border: 1px solid #e7d5da;
    border-radius: 10px;
    margin-bottom: 22px;
    font-size: 14px;
}

/* HERO */

.hero {
    min-height: 490px;
    border-radius: 18px;
    overflow: hidden;
    position: relative;
    display: flex;
    align-items: center;
    padding: 65px;
    margin-bottom: 38px;
    color: white;
    background:
        linear-gradient(90deg, rgba(35,25,29,.82), rgba(35,25,29,.08)),
        url("https://images.unsplash.com/photo-1483985988355-763728e1935b?auto=format&fit=crop&w=1800&q=85")
        center 40% / cover;
}

.hero-content {
    max-width: 570px;
}

.eyebrow {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: #e7c9d1;
    margin-bottom: 22px;
}

.hero h1 {
    font-family: "Playfair Display", serif;
    font-size: clamp(40px, 5vw, 66px);
    line-height: 1.12;
    font-weight: 500;
    margin-bottom: 20px;
}

.hero p {
    color: #f2e9eb;
    font-size: 15px;
    line-height: 1.8;
    margin-bottom: 28px;
}

.primary-button {
    border: 0;
    padding: 15px 25px;
    background: #fff;
    color: var(--wine);
    border-radius: 4px;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
    transition: .25s;
}

.primary-button:hover {
    background: var(--pink);
    transform: translateY(-2px);
}

/* SECTION HEADINGS */

.section-heading {
    display: flex;
    justify-content: space-between;
    align-items: end;
    gap: 20px;
    margin: 42px 0 22px;
}

.section-heading h2 {
    font-family: "Playfair Display", serif;
    font-size: 30px;
    font-weight: 500;
    color: var(--wine);
}

.section-heading p {
    font-size: 13px;
    color: var(--muted);
    margin-top: 7px;
}

/* CATEGORY CARDS */

.category-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
}

.category-card {
    min-height: 230px;
    position: relative;
    border-radius: 12px;
    overflow: hidden;
    display: flex;
    align-items: end;
    padding: 25px;
    color: white;
    background-size: cover;
    background-position: center;
    transition: .3s;
}

.category-card:hover {
    transform: translateY(-5px);
}

.category-card::before {
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(0deg, rgba(20,15,17,.72), transparent);
}

.category-card div {
    position: relative;
    z-index: 1;
}

.category-card h3 {
    font-family: "Playfair Display", serif;
    font-size: 25px;
    font-weight: 500;
}

.category-card p {
    font-size: 12px;
    margin-top: 7px;
}

/* PRODUCTS */

.products {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 22px;
}

.product {
    background: white;
    border: 1px solid var(--border);
    border-radius: 12px;
    overflow: hidden;
    transition: .3s;
}

.product:hover {
    transform: translateY(-5px);
    box-shadow: 0 15px 35px rgba(55,30,40,.09);
}

.product-image {
    height: 270px;
    background: #eee7e5;
    overflow: hidden;
}

.product-image img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: .4s;
}

.product:hover .product-image img {
    transform: scale(1.04);
}

.product-info {
    padding: 19px;
}

.product-category {
    font-size: 10px;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--gold);
    font-weight: 700;
}

.product-info h3 {
    font-family: "Playfair Display", serif;
    font-size: 19px;
    font-weight: 500;
    margin: 9px 0;
    color: #3d3035;
}

.product-meta {
    color: var(--muted);
    font-size: 12px;
    margin: 5px 0;
}

.product-price {
    color: var(--wine);
    font-size: 17px;
    font-weight: 700;
    margin-top: 14px;
}

/* GENERAL PANELS */

.panel {
    background: white;
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 35px;
    box-shadow: 0 8px 30px rgba(50,30,35,.035);
    margin-bottom: 25px;
}

.panel h2 {
    font-family: "Playfair Display", serif;
    font-weight: 500;
    font-size: 30px;
    color: var(--wine);
    margin-bottom: 12px;
}

.panel-description {
    font-size: 14px;
    color: var(--muted);
    line-height: 1.7;
    margin-bottom: 28px;
}

/* FORMS */

.form-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 0 25px;
}

.field {
    margin-bottom: 18px;
}

.field label {
    display: block;
    font-size: 12px;
    font-weight: 700;
    color: #5e4a52;
    margin-bottom: 9px;
}

.field input,
.field select {
    width: 100%;
    border: 1px solid #e7dfe0;
    border-radius: 7px;
    background: #fdfbfb;
    color: var(--ink);
    padding: 14px;
    outline: none;
    transition: .2s;
}

.field input:focus,
.field select:focus {
    border-color: var(--wine-light);
    box-shadow: 0 0 0 3px #f3e8eb;
}

.action-button {
    border: 0;
    border-radius: 6px;
    padding: 14px 23px;
    background: var(--wine);
    color: white;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
    transition: .2s;
}

.action-button:hover {
    background: #51283a;
    transform: translateY(-2px);
}

/* LOGIN */

.login-layout {
    min-height: 620px;
    display: grid;
    grid-template-columns: 1fr 1fr;
    background: white;
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 15px 50px rgba(50,30,35,.08);
}

.login-photo {
    background:
        linear-gradient(0deg, rgba(30,20,25,.2), rgba(30,20,25,.05)),
        url("https://images.unsplash.com/photo-1539109136881-3be0616acf4b?auto=format&fit=crop&w=1100&q=85")
        center / cover;
}

.login-forms {
    padding: 45px;
}

.login-forms h1 {
    font-family: "Playfair Display", serif;
    color: var(--wine);
    font-size: 36px;
    font-weight: 500;
    margin-bottom: 10px;
}

.login-forms > p {
    color: var(--muted);
    font-size: 13px;
    margin-bottom: 30px;
}

.form-divider {
    border: 0;
    border-top: 1px solid var(--border);
    margin: 28px 0;
}

/* COMBINATION */

.combination-box {
    background: linear-gradient(120deg, #f1e5e7, #f8f3f0);
    padding: 30px;
    border-radius: 12px;
    margin-top: 20px;
}

.combination-box h3 {
    font-family: "Playfair Display", serif;
    color: var(--wine);
    font-size: 24px;
    margin-bottom: 10px;
}

/* COMBINATION LIST */

.combination-item {
    padding: 22px;
    border: 1px solid var(--border);
    border-radius: 10px;
    margin: 12px 0;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
}

.combination-item h3 {
    font-family: "Playfair Display", serif;
    font-size: 20px;
    color: var(--wine);
    margin-bottom: 7px;
}

.combination-item p {
    color: var(--muted);
    font-size: 13px;
}

/* FOOTER */

footer {
    background: #30272b;
    color: #e8dfe2;
    padding: 35px 6%;
    text-align: center;
    margin-top: 50px;
}

footer strong {
    font-family: "Playfair Display", serif;
    font-size: 23px;
    letter-spacing: 2px;
}

footer p {
    font-size: 12px;
    color: #c4b6bb;
    margin-top: 10px;
}

/* RESPONSIVE */

@media(max-width: 900px) {
    .products {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }

    .hero {
        min-height: 400px;
        padding: 40px;
    }

    .category-grid {
        grid-template-columns: 1fr 1fr;
    }
}

@media(max-width: 650px) {
    header {
        height: auto;
        padding: 18px;
        flex-direction: column;
        gap: 15px;
    }

    nav {
        flex-wrap: wrap;
        justify-content: center;
    }

    nav button {
        padding: 9px;
        font-size: 11px;
    }

    main {
        padding: 20px 14px 50px;
    }

    .hero {
        min-height: 390px;
        padding: 28px;
    }

    .hero h1 {
        font-size: 40px;
    }

    .products,
    .category-grid,
    .form-grid,
    .login-layout {
        grid-template-columns: 1fr;
    }

    .login-photo {
        min-height: 230px;
    }

    .login-forms {
        padding: 25px;
    }

    .panel {
        padding: 23px;
    }

    .product-image {
        height: 300px;
    }

    .combination-item {
        align-items: flex-start;
        flex-direction: column;
    }
}
</style>
</head>

<body>

<header>
    <div class="logo">MODA<span>VERSE</span></div>

    <nav id="menu" class="hidden">
        <button onclick="showPage('anasayfa')">Ana Sayfa</button>
        <button onclick="loadProducts()">Koleksiyon</button>
        <button onclick="loadPreferences()">Stil Tercihlerim</button>
        <button onclick="loadCombinations()">Kombinlerim</button>
        <button onclick="logout()">Çıkış</button>
    </nav>
</header>

<main>

<div id="mesaj" class="hidden"></div>

<!-- LOGIN -->

<section id="giris">
    <div class="login-layout">
        <div class="login-photo"></div>

        <div class="login-forms">
            <div class="eyebrow">WELCOME TO YOUR STYLE WORLD</div>
            <h1>ModaVerseAI</h1>
            <p>Kendi stilini keşfet. Tarzını yeniden tanımla.</p>

            <h3>Giriş Yap</h3>

            <div class="field">
                <label>E-POSTA ADRESİ</label>
                <input id="girisEmail" type="email" placeholder="ornek@email.com">
            </div>

            <button class="action-button" onclick="login()">GİRİŞ YAP</button>

            <hr class="form-divider">

            <h3>Yeni Hesap Oluştur</h3>

            <div class="field">
                <label>AD</label>
                <input id="kayitAd" placeholder="Adınız">
            </div>

            <div class="field">
                <label>SOYAD</label>
                <input id="kayitSoyad" placeholder="Soyadınız">
            </div>

            <div class="field">
                <label>E-POSTA</label>
                <input id="kayitEmail" type="email" placeholder="E-posta adresiniz">
            </div>

            <button class="action-button" onclick="register()">HESAP OLUŞTUR</button>
        </div>
    </div>
</section>

<!-- HOME -->

<section id="anasayfa" class="hidden">

    <div class="hero">
        <div class="hero-content">
            <div class="eyebrow">YOUR PERSONAL FASHION ASSISTANT</div>
            <h1>Discover Your Own Style.</h1>
            <p id="hosgeldin">
                Moda, kişiliğinin en güzel yansımasıdır.
            </p>
            <button class="primary-button" onclick="loadProducts()">
                KOLEKSİYONU KEŞFET
            </button>
        </div>
    </div>

    <div class="section-heading">
        <div>
            <h2>Explore The Collection</h2>
            <p>Tarzına ilham verecek parçaları keşfet.</p>
        </div>
    </div>

    <div class="category-grid">
        <div class="category-card"
             style="background-image:url('https://images.unsplash.com/photo-1483985988355-763728e1935b?auto=format&fit=crop&w=700&q=80')">
            <div>
                <h3>Daily Style</h3>
                <p>Günlük kombinler</p>
            </div>
        </div>

        <div class="category-card"
             style="background-image:url('https://images.unsplash.com/photo-1539109136881-3be0616acf4b?auto=format&fit=crop&w=700&q=80')">
            <div>
                <h3>Elegant Looks</h3>
                <p>Zarif ve klasik</p>
            </div>
        </div>

        <div class="category-card"
             style="background-image:url('https://images.unsplash.com/photo-1529139574466-a303027c1d8b?auto=format&fit=crop&w=700&q=80')">
            <div>
                <h3>New Trends</h3>
                <p>Yeni sezon stilleri</p>
            </div>
        </div>
    </div>

    <div class="section-heading">
        <div>
            <h2>Selected For You</h2>
            <p>ModaVerse koleksiyonundan seçilen parçalar.</p>
        </div>
    </div>

    <div id="anasayfaUrunler" class="products"></div>

    <div class="combination-box">
        <h3>Your Style, Your Combination.</h3>
        <p>Tercihlerine göre sana özel kombin oluştur.</p>
        <br>
        <button class="action-button" onclick="showPage('kombinOlustur')">
            KOMBİN OLUŞTUR
        </button>
    </div>

</section>

<!-- PRODUCTS -->

<section id="urunler" class="hidden">
    <div class="section-heading">
        <div>
            <h2>The Collection</h2>
            <p>ModaVerseAI ürün koleksiyonu.</p>
        </div>
    </div>
    <div id="urunListesi" class="products"></div>
</section>

<!-- PREFERENCES -->

<section id="tercihler" class="hidden">
    <div class="panel">
        <div class="eyebrow">PERSONAL STYLE PROFILE</div>
        <h2>Stil Tercihlerim</h2>
        <p class="panel-description">
            Kişisel tercihlerini belirle. Sana uygun kombinler oluşturalım.
        </p>

        <div class="form-grid">
            <div class="field">
                <label>GİYİM TARZI</label>
                <select id="tarz">
                    <option>Klasik</option>
                    <option>Spor</option>
                    <option>Günlük</option>
                    <option>Romantik</option>
                    <option>Sokak</option>
                </select>
            </div>

            <div class="field">
                <label>VÜCUT TİPİ</label>
                <select id="vucut">
                    <option>Belirtilmedi</option>
                    <option>Armut</option>
                    <option>Kum Saati</option>
                    <option>Dikdörtgen</option>
                    <option>Elma</option>
                    <option>Üçgen</option>
                </select>
            </div>

            <div class="field">
                <label>FAVORİ RENKLER</label>
                <input id="favori" placeholder="Siyah, Beyaz, Bej">
            </div>

            <div class="field">
                <label>KAÇINILAN RENKLER</label>
                <input id="kacinilan" placeholder="Sarı, Turuncu">
            </div>
        </div>

        <button class="action-button" onclick="savePreferences()">
            TERCİHLERİ KAYDET
        </button>
    </div>
</section>

<!-- COMBINATION CREATE -->

<section id="kombinOlustur" class="hidden">
    <div class="panel">
        <div class="eyebrow">AI STYLE ASSISTANT</div>
        <h2>Senin İçin Kombin Oluşturalım</h2>
        <p class="panel-description">
            Mevsimi seç. Stil tercihlerin ve ürünlerin doğrultusunda kombin oluştur.
        </p>

        <div class="field">
            <label>MEVSİM</label>
            <select id="mevsim">
                <option>İlkbahar</option>
                <option>Yaz</option>
                <option>Sonbahar</option>
                <option>Kış</option>
            </select>
        </div>

        <button class="action-button" onclick="createCombination()">
            KOMBİNİ OLUŞTUR
        </button>
    </div>
</section>

<!-- COMBINATIONS -->

<section id="kombinler" class="hidden">
    <div class="section-heading">
        <div>
            <h2>My Combinations</h2>
            <p>Kaydettiğin kombinler burada.</p>
        </div>
        <button class="action-button" onclick="showPage('kombinOlustur')">
            YENİ KOMBİN
        </button>
    </div>

    <div id="kombinListesi"></div>
</section>

<!-- COMBINATION DETAIL -->

<section id="detay" class="hidden">
    <div class="section-heading">
        <div>
            <h2>Combination Details</h2>
            <p>Kombininde bulunan ürünler.</p>
        </div>
    </div>

    <div id="detayListesi" class="products"></div>
    <br>
    <button class="action-button" onclick="loadCombinations()">
        KOMBİNLERİME DÖN
    </button>
</section>

</main>

<footer>
    <strong>MODAVERSEAI</strong>
    <p>Discover your style. Define yourself.</p>
    <p>© 2026 ModaVerseAI - Personal Fashion Assistant</p>
</footer>


<script>

let kullanici = null;

const pages = [
    "giris",
    "anasayfa",
    "urunler",
    "tercihler",
    "kombinOlustur",
    "kombinler",
    "detay"
];


function showMessage(message) {
    const box = document.getElementById("mesaj");
    box.textContent = message;
    box.classList.remove("hidden");
}


function showPage(page) {
    pages.forEach(id => {
        document.getElementById(id).classList.add("hidden");
    });

    document.getElementById(page).classList.remove("hidden");
    document.getElementById("mesaj").classList.add("hidden");

    document.querySelectorAll("nav button").forEach(button => {
        button.classList.remove("active");
    });
}


async function request(url, method = "GET", data = null) {
    const options = { method };

    if (data !== null) {
        options.headers = {"Content-Type": "application/json"};
        options.body = JSON.stringify(data);
    }

    const response = await fetch(url, options);
    const result = await response.json();

    if (!response.ok) {
        throw new Error(result.detail || "Bir hata oluştu.");
    }

    return result;
}


function safe(value) {
    return String(value ?? "").replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[char]);
}


function productCard(product) {
    const image = product.GorselURL &&
        /^https?:\/\//i.test(product.GorselURL)
        ? product.GorselURL
        : "https://images.unsplash.com/photo-1483985988355-763728e1935b?auto=format&fit=crop&w=700&q=80";

    return `
        <article class="product">
            <div class="product-image">
                <img src="${safe(image)}"
                     alt="${safe(product.UrunAdi)}"
                     loading="lazy"
                     onerror="this.src='https://images.unsplash.com/photo-1483985988355-763728e1935b?auto=format&fit=crop&w=700&q=80'">
            </div>

            <div class="product-info">
                <div class="product-category">
                    ${safe(product.KategoriAdi || "MODAVERSE COLLECTION")}
                </div>

                <h3>${safe(product.UrunAdi)}</h3>

                <p class="product-meta">
                    ${safe(product.Marka || "")}
                </p>

                <p class="product-meta">
                    ${safe(product.Renk || "")}
                </p>

                <div class="product-price">
                    ${Number(product.Fiyat || 0).toLocaleString("tr-TR")} TL
                </div>
            </div>
        </article>
    `;
}


// LOGIN

async function login() {
    try {
        const email = document.getElementById("girisEmail").value.trim();

        if (!email) {
            throw new Error("E-posta adresinizi giriniz.");
        }

        kullanici = await request("/api/login", "POST", {email});

        document.getElementById("hosgeldin").textContent =
            "Hoş geldin, " + kullanici.ad + " " + kullanici.soyad +
            ". Kendi stilini keşfetmeye hazır mısın?";

        document.getElementById("menu").classList.remove("hidden");

        showPage("anasayfa");
        await loadProducts(false);

    } catch (error) {
        showMessage(error.message);
    }
}


// REGISTER

async function register() {
    try {
        const data = {
            ad: document.getElementById("kayitAd").value.trim(),
            soyad: document.getElementById("kayitSoyad").value.trim(),
            email: document.getElementById("kayitEmail").value.trim()
        };

        if (!data.ad || !data.soyad || !data.email) {
            throw new Error("Bütün alanları doldurunuz.");
        }

        const result = await request("/api/register", "POST", data);

        document.getElementById("girisEmail").value = data.email;

        showMessage(result.mesaj + " Şimdi giriş yapabilirsiniz.");

    } catch (error) {
        showMessage(error.message);
    }
}


// PRODUCTS

async function loadProducts(openPage = true) {
    try {
        const products = await request("/api/products");

        document.getElementById("urunListesi").innerHTML =
            products.map(productCard).join("");

        document.getElementById("anasayfaUrunler").innerHTML =
            products.slice(0, 3).map(productCard).join("");

        if (openPage) {
            showPage("urunler");
        }

    } catch (error) {
        showMessage(error.message);
    }
}


// PREFERENCES

async function loadPreferences() {
    try {
        const result = await request(
            "/api/preferences/" + kullanici.kullanici_id
        );

        document.getElementById("tarz").value =
            result.GiyimTarzi || "Günlük";

        document.getElementById("vucut").value =
            result.VucutTipi || "Belirtilmedi";

        document.getElementById("favori").value =
            result.FavoriRenkler || "";

        document.getElementById("kacinilan").value =
            result.KacinilanRenkler || "";

        showPage("tercihler");

    } catch (error) {
        showMessage(error.message);
    }
}


async function savePreferences() {
    try {
        const data = {
            giyim_tarzi: document.getElementById("tarz").value,
            vucut_tipi: document.getElementById("vucut").value,
            favori_renkler: document.getElementById("favori").value,
            kacinilan_renkler: document.getElementById("kacinilan").value
        };

        const result = await request(
            "/api/preferences/" + kullanici.kullanici_id,
            "PUT",
            data
        );

        showMessage(result.mesaj);

    } catch (error) {
        showMessage(error.message);
    }
}


// CREATE COMBINATION

async function createCombination() {
    try {
        const result = await request(
            "/api/combinations",
            "POST",
            {
                kullanici_id: kullanici.kullanici_id,
                mevsim: document.getElementById("mevsim").value
            }
        );

        showMessage(result.mesaj);
        await loadCombinationDetail(result.kombin_id);

    } catch (error) {
        showMessage(error.message);
    }
}


// COMBINATIONS

async function loadCombinations() {
    try {
        const combinations = await request(
            "/api/combinations/" + kullanici.kullanici_id
        );

        const area = document.getElementById("kombinListesi");

        if (!combinations.length) {
            area.innerHTML = `
                <div class="panel">
                    Henüz kayıtlı kombin bulunmuyor.
                </div>
            `;
        } else {
            area.innerHTML = combinations.map(item => `
                <div class="combination-item">
                    <div>
                        <h3>${safe(item.KombinAdi)}</h3>
                        <p>${safe(item.Mevsim || "")}</p>
                    </div>

                    <button class="action-button"
                        onclick="loadCombinationDetail(${Number(item.KombinID)})">
                        DETAYLARI GÖR
                    </button>
                </div>
            `).join("");
        }

        showPage("kombinler");

    } catch (error) {
        showMessage(error.message);
    }
}


// COMBINATION DETAIL

async function loadCombinationDetail(id) {
    try {
        const products = await request(
            "/api/combinations/detail/" + id +
            "?kullanici_id=" + kullanici.kullanici_id
        );

        document.getElementById("detayListesi").innerHTML =
            products.map(productCard).join("");

        if (!products.length) {
            document.getElementById("detayListesi").innerHTML =
                "<p>Bu kombin için ürün bulunamadı.</p>";
        }

        showPage("detay");

    } catch (error) {
        showMessage(error.message);
    }
}


// LOGOUT

function logout() {
    kullanici = null;
    document.getElementById("menu").classList.add("hidden");
    document.getElementById("girisEmail").value = "";
    showPage("giris");
}


// INITIAL PAGE

showPage("giris");

</script>
</body>
</html>
"""


# =========================================================
# HOME ROUTE
# =========================================================

@app.get("/", response_class=HTMLResponse)
def home():
    return HTML


# =========================================================
# LOGIN
# =========================================================

@app.post("/api/login")
def login(data: LoginData):
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT KullaniciID, Ad, Soyad, Email
            FROM Kullanicilar
            WHERE LOWER(LTRIM(RTRIM(Email))) = ?
        """, data.email.strip().lower())

        row = cursor.fetchone()

        if not row:
            raise HTTPException(404, "Kullanıcı bulunamadı.")

        return {
            "kullanici_id": row[0],
            "ad": row[1],
            "soyad": row[2],
            "email": row[3]
        }

    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(500, str(error))
    finally:
        if connection:
            connection.close()


# =========================================================
# REGISTER
# =========================================================

@app.post("/api/register")
def register(data: RegisterData):
    connection = None

    try:
        ad = data.ad.strip()
        soyad = data.soyad.strip()
        email = data.email.strip().lower()

        if not ad or not soyad or "@" not in email:
            raise HTTPException(400, "Bilgileri kontrol ediniz.")

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT KullaniciID
            FROM Kullanicilar
            WHERE LOWER(LTRIM(RTRIM(Email))) = ?
        """, email)

        if cursor.fetchone():
            raise HTTPException(400, "Bu e-posta zaten kayıtlı.")

        cursor.execute("""
            INSERT INTO Kullanicilar
            (Ad, Soyad, Email, SifreHash)
            VALUES (?, ?, ?, ?)
        """, ad, soyad, email, "0" * 64)

        cursor.execute("SELECT CAST(SCOPE_IDENTITY() AS INT)")
        user_id = cursor.fetchone()[0]

        cursor.execute("""
            INSERT INTO StilTercihleri
            (
                KullaniciID,
                GiyimTarzi,
                VucutTipi,
                FavoriRenkler,
                KacinilanRenkler
            )
            VALUES (?, ?, ?, ?, ?)
        """, user_id, "Günlük", "Belirtilmedi", "Siyah", "")

        connection.commit()

        return {"mesaj": "Hesabınız oluşturuldu."}

    except HTTPException:
        if connection:
            connection.rollback()
        raise
    except Exception as error:
        if connection:
            connection.rollback()
        raise HTTPException(500, str(error))
    finally:
        if connection:
            connection.close()


# =========================================================
# PRODUCTS
# =========================================================

@app.get("/api/products")
def products():
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                Y.KiyafetID,
                Y.UrunAdi,
                Y.Renk,
                Y.Marka,
                Y.Fiyat,
                Y.Stil,
                Y.Mevsim,
                Y.GorselURL,
                C.KategoriAdi
            FROM Kiyafetler Y
            LEFT JOIN Kategoriler C
                ON Y.KategoriID = C.KategoriID
            ORDER BY Y.KiyafetID
        """)

        return rows_to_dict(cursor, cursor.fetchall())

    except Exception as error:
        raise HTTPException(500, str(error))
    finally:
        if connection:
            connection.close()


# =========================================================
# GET STYLE PREFERENCES
# =========================================================

@app.get("/api/preferences/{user_id}")
def get_preferences(user_id: int):
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                GiyimTarzi,
                VucutTipi,
                FavoriRenkler,
                KacinilanRenkler
            FROM StilTercihleri
            WHERE KullaniciID = ?
        """, user_id)

        row = cursor.fetchone()

        if not row:
            raise HTTPException(404, "Stil tercihleri bulunamadı.")

        return {
            "GiyimTarzi": row[0],
            "VucutTipi": row[1],
            "FavoriRenkler": row[2],
            "KacinilanRenkler": row[3]
        }

    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(500, str(error))
    finally:
        if connection:
            connection.close()


# =========================================================
# SAVE STYLE PREFERENCES
# =========================================================

@app.put("/api/preferences/{user_id}")
def save_preferences(user_id: int, data: StyleData):
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE StilTercihleri
            SET
                GiyimTarzi = ?,
                VucutTipi = ?,
                FavoriRenkler = ?,
                KacinilanRenkler = ?
            WHERE KullaniciID = ?
        """,
            data.giyim_tarzi,
            data.vucut_tipi,
            data.favori_renkler,
            data.kacinilan_renkler,
            user_id
        )

        if cursor.rowcount == 0:
            cursor.execute("""
                INSERT INTO StilTercihleri
                (
                    KullaniciID,
                    GiyimTarzi,
                    VucutTipi,
                    FavoriRenkler,
                    KacinilanRenkler
                )
                VALUES (?, ?, ?, ?, ?)
            """,
                user_id,
                data.giyim_tarzi,
                data.vucut_tipi,
                data.favori_renkler,
                data.kacinilan_renkler
            )

        connection.commit()
        return {"mesaj": "Stil tercihleriniz kaydedildi."}

    except Exception as error:
        if connection:
            connection.rollback()
        raise HTTPException(500, str(error))
    finally:
        if connection:
            connection.close()


# =========================================================
# CREATE COMBINATION
# =========================================================

@app.post("/api/combinations")
def create_combination(data: CombinationData):
    connection = None

    try:
        if data.mevsim not in ["İlkbahar", "Yaz", "Sonbahar", "Kış"]:
            raise HTTPException(400, "Geçersiz mevsim.")

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT GiyimTarzi, FavoriRenkler, KacinilanRenkler
            FROM StilTercihleri
            WHERE KullaniciID = ?
        """, data.kullanici_id)

        preference = cursor.fetchone()

        if not preference:
            raise HTTPException(404, "Stil tercihi bulunamadı.")

        style = str(preference[0] or "Günlük").strip().casefold()

        favorite_colors = [
            value.strip().casefold()
            for value in str(preference[1] or "").split(",")
            if value.strip()
        ]

        avoided_colors = [
            value.strip().casefold()
            for value in str(preference[2] or "").split(",")
            if value.strip()
        ]

        cursor.execute("""
            SELECT
                KiyafetID,
                UrunAdi,
                KategoriID,
                Renk,
                Marka,
                Fiyat,
                Stil
            FROM Kiyafetler
            WHERE Mevsim = ?
            ORDER BY Fiyat
        """, data.mevsim)

        available = cursor.fetchall()
        ranked = []

        for product in available:
            colors = [
                value.strip().casefold()
                for value in str(product[3] or "").split(",")
                if value.strip()
            ]

            if set(colors).intersection(avoided_colors):
                continue

            product_style = str(product[6] or "").strip().casefold()
            style_score = 0 if product_style == style else 1
            color_score = 0 if set(colors).intersection(favorite_colors) else 1

            ranked.append((
                style_score,
                color_score,
                float(product[5] or 0),
                product
            ))

        ranked.sort(key=lambda item: item[:3])

        selected = []
        categories = set()

        for _, _, _, product in ranked:
            if product[2] not in categories:
                selected.append(product)
                categories.add(product[2])

            if len(selected) == 3:
                break

        if len(selected) < 2:
            raise HTTPException(
                400,
                "Bu mevsim için yeterli uygun ürün bulunamadı."
            )

        combination_name = f"{style.title()} {data.mevsim} Kombini"

        cursor.execute("""
            SET NOCOUNT ON;

            DECLARE @NewCombination TABLE (KombinID INT);

            INSERT INTO Kombinler
            (
                KullaniciID,
                KombinAdi,
                KullanimAmaci,
                Mevsim
            )
            OUTPUT INSERTED.KombinID
            INTO @NewCombination (KombinID)
            VALUES (?, ?, ?, ?);

            SELECT KombinID FROM @NewCombination;
        """,
            data.kullanici_id,
            combination_name,
            "Günlük Kullanım",
            data.mevsim
        )

        while cursor.description is None:
            if not cursor.nextset():
                raise RuntimeError("Kombin numarası alınamadı.")

        result = cursor.fetchone()

        if not result:
            raise RuntimeError("Kombin oluşturulamadı.")

        combination_id = int(result[0])

        layer_names = {
            1: "Elbise",
            2: "Alt Giyim",
            3: "Üst Giyim",
            4: "Dış Giyim",
            5: "Alt Giyim",
            11: "Ayakkabı",
            12: "Çanta",
            13: "Aksesuar"
        }

        for product in selected:
            cursor.execute("""
                INSERT INTO KombinDetaylari
                (KombinID, KiyafetID, KatmanTipi)
                VALUES (?, ?, ?)
            """,
                combination_id,
                product[0],
                layer_names.get(product[2], "Diğer")
            )

        connection.commit()

        return {
            "mesaj": "Kombin başarıyla oluşturuldu.",
            "kombin_id": combination_id
        }

    except HTTPException:
        if connection:
            connection.rollback()
        raise
    except Exception as error:
        if connection:
            connection.rollback()
        raise HTTPException(500, str(error))
    finally:
        if connection:
            connection.close()


# =========================================================
# LIST COMBINATIONS
# =========================================================

@app.get("/api/combinations/{user_id}")
def get_combinations(user_id: int):
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                KombinID,
                KombinAdi,
                KullanimAmaci,
                Mevsim,
                OlusturmaTarihi
            FROM Kombinler
            WHERE KullaniciID = ?
            ORDER BY OlusturmaTarihi DESC
        """, user_id)

        return rows_to_dict(cursor, cursor.fetchall())

    except Exception as error:
        raise HTTPException(500, str(error))
    finally:
        if connection:
            connection.close()


# =========================================================
# COMBINATION DETAILS
# =========================================================

@app.get("/api/combinations/detail/{combination_id}")
def get_combination_detail(
    combination_id: int,
    kullanici_id: int
):
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                Y.KiyafetID,
                Y.UrunAdi,
                C.KategoriAdi,
                Y.Renk,
                Y.Marka,
                Y.Fiyat,
                Y.GorselURL,
                D.KatmanTipi
            FROM Kombinler K
            INNER JOIN KombinDetaylari D
                ON K.KombinID = D.KombinID
            INNER JOIN Kiyafetler Y
                ON D.KiyafetID = Y.KiyafetID
            LEFT JOIN Kategoriler C
                ON Y.KategoriID = C.KategoriID
            WHERE K.KombinID = ?
              AND K.KullaniciID = ?
        """, combination_id, kullanici_id)

        return rows_to_dict(cursor, cursor.fetchall())

    except Exception as error:
        raise HTTPException(500, str(error))
    finally:
        if connection:
            connection.close()


# =========================================================
# RUN APPLICATION
# =========================================================

if __name__ == "__main__":
    url = "http://127.0.0.1:8000"

    threading.Timer(
        1.5,
        lambda: webbrowser.open(url)
    ).start()

    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        reload=False
    )
