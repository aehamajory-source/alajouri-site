
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/sitemap.xml')
def sitemap():
    xml = '''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url>
<loc>https://alajouri-site.onrender.com/</loc>
<priority>1.0</priority>
</url>
</urlset>'''
    return xml, 200, {'Content-Type': 'application/xml'}

@app.route('/robots.txt')
def robots():
    return """User-agent: *
Allow: /

Sitemap: https://alajouri-site.onrender.com/sitemap.xml
""", 200, {'Content-Type': 'text/plain; charset=utf-8'}



html = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta name="google-site-verification" content="gaZhxXRjVT_Z1MK4-rZS6qLCzqZOqMzsSGxDrGYTx0I" />
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>مركز العجوري للصيانة</title>
<style>
* {box-sizing:border-box}
body {
 margin:0;
 font-family:Arial;
 background:#f1f5fa;
 color:#172b48;
}
header {
 background:#092b50;
 color:white;
 text-align:center;
 padding:25px 10px;
}
header h1 {margin:5px}
nav {
 background:#124b7e;
 padding:13px;
 text-align:center;
}
nav a {
 color:white;
 text-decoration:none;
 margin:10px;
}
.hero {
 background:linear-gradient(120deg,#092b50,#1677b9);
 color:white;
 text-align:center;
 padding:55px 15px;
}
.hero h2 {font-size:27px}
.btn {
 display:inline-block;
 background:#ffc928;
 color:#092b50;
 padding:13px 25px;
 border-radius:9px;
 text-decoration:none;
 font-weight:bold;
 margin:8px;
}
.container {
 max-width:1000px;
 margin:auto;
 padding:25px 15px;
}
h2 {text-align:center}
.services {
 display:grid;
 grid-template-columns:repeat(auto-fit,minmax(145px,1fr));
 gap:15px;
}
.card {
 background:white;
 padding:20px 10px;
 text-align:center;
 border-radius:14px;
 box-shadow:0 3px 12px #ccd5df;
}
.card .emoji {font-size:48px}
.card h3 {color:#124b7e}
.stars {
 color:#f5b400;
 font-size:30px;
 text-align:center;
 letter-spacing:4px;
}
.about {
 background:white;
 padding:25px;
 border-radius:14px;
 text-align:center;
 line-height:2;
}
.contact {
 background:#092b50;
 color:white;
 text-align:center;
 padding:30px 15px;
}
footer {
 background:#061c34;
 color:white;
 text-align:center;
 padding:17px;
}
</style>
</head>
<body>

<header>
<h1>مركز العجوري للتكييف والتبريد</h1>
<p>خبرة في صيانة الأجهزة المنزلية</p>
</header>

<nav>
<a href="#home">الرئيسية</a>
<a href="#services">خدماتنا</a>
<a href="#about">من نحن</a>
<a href="#contact">اتصل بنا</a>
</nav>

<section class="hero" id="home">
<h2>أهلاً وسهلاً بكم</h2>
<h3>صيانة احترافية لجميع الأجهزة المنزلية</h3>
<p>جودة عالية وسرعة في الخدمة</p>
<a class="btn" href="tel:0781990002">اتصل الآن</a>
<a class="btn" href="https://wa.me/962781990002">واتساب</a>
</section>

<div class="container" id="services">
<h2>خدماتنا</h2>
<div class="services">

<div class="card">
<div class="emoji">❄️</div>
<h3>صيانة المكيفات</h3>
<p>صيانة وفحص أجهزة التكييف</p>
</div>

<div class="card">
<div class="emoji">🧺</div>
<h3>صيانة الغسالات</h3>
<p>صيانة جميع أنواع الغسالات</p>
</div>

<div class="card">
<div class="emoji">🧊</div>
<h3>صيانة الثلاجات</h3>
<p>صيانة أجهزة التبريد</p>
</div>

<div class="card">
<div class="emoji">🍽️</div>
<h3>صيانة الجلايات</h3>
<p>صيانة غسالات الصحون</p>
</div>

<div class="card">
<div class="emoji">🔥</div>
<h3>صيانة الأفران</h3>
<p>صيانة الأفران المنزلية</p>
</div>

</div>
</div>

<div class="container" id="about">
<div class="about">
<h2>من نحن؟</h2>
<p>
مركز العجوري للتكييف والتبريد يقدم خدمات
صيانة الأجهزة المنزلية والتبريد والتكييف
بجودة واهتمام براحة العملاء.
</p>
</div>
</div>

<div class="container">
<h2>تقييم المركز</h2>
<div class="stars">★★★★★</div>
<p style="text-align:center">
نسعى دائماً لتقديم أفضل خدمة لعملائنا
</p>
</div>

<section class="contact" id="contact">
<h2>تواصل معنا</h2>
<p>للحجز والاستفسار</p>
<h2>0781990002</h2>
<a class="btn" href="tel:0781990002">اتصال مباشر</a>
<a class="btn" href="https://wa.me/962781990002">راسلنا واتساب</a>
</section>

<footer>
جميع الحقوق محفوظة © مركز العجوري
</footer>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
