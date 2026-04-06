from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
<title>Alam Tools | Hammer Manufacturer</title>

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
body {margin:0; font-family:Arial; background:#f4f4f4;}

/* NAVBAR */
nav {
    background:#1b263b;
    color:white;
    padding:15px;
    display:flex;
    justify-content:space-between;
    align-items:center;
}

nav a {
    color:white;
    margin:10px;
    text-decoration:none;
}

/* HERO SLIDER */
.hero {
    position:relative;
    height:400px;
    overflow:hidden;
}

.slide {
    position:absolute;
    width:100%;
    height:100%;
    background-size:cover;
    background-position:center;
    opacity:0;
    animation:slideShow 12s infinite;
}

.slide:nth-child(1){background-image:url('/static/images/hammer1.jpg'); animation-delay:0s;}
.slide:nth-child(2){background-image:url('/static/images/hammer2.jpg'); animation-delay:4s;}
.slide:nth-child(3){background-image:url('/static/images/hammer3.jpg'); animation-delay:8s;}

@keyframes slideShow {
    0%{opacity:0;}
    10%{opacity:1;}
    30%{opacity:1;}
    40%{opacity:0;}
    100%{opacity:0;}
}

.overlay {
    position:absolute;
    width:100%;
    height:100%;
    background:rgba(0,0,0,0.5);
}

.hero-text {
    position:absolute;
    top:50%;
    left:10%;
    transform:translateY(-50%);
    color:white;
    z-index:2;
}

/* CONTENT */
.container {padding:40px;}

/* PROCESS */
.process {
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(200px,1fr));
    gap:20px;
}

.step {
    background:white;
    padding:20px;
    border-radius:10px;
    text-align:center;
    box-shadow:0 2px 10px rgba(0,0,0,0.1);
}

/* PRODUCTS */
.grid {
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(250px,1fr));
    gap:25px;
}

.card {
    background:white;
    padding:15px;
    border-radius:10px;
    text-align:center;
    box-shadow:0 3px 15px rgba(0,0,0,0.15);
    transition:0.3s;
}

.card:hover {
    transform:translateY(-5px);
}

.card img {
    width:100%;
    height:180px;
    object-fit:contain;
}

h2 {
    margin-top:40px;
    text-align:center;
}

/* CONTACT CARDS */
.contact-grid {
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(220px,1fr));
    gap:20px;
    margin-top:20px;
}

.contact-card {
    background:white;
    padding:20px;
    border-radius:12px;
    text-align:center;
    box-shadow:0 4px 15px rgba(0,0,0,0.1);
}

/* WHATSAPP */
.whatsapp {
    position:fixed;
    bottom:20px;
    right:20px;
    background:#25D366;
    color:white;
    padding:15px;
    border-radius:50%;
    text-decoration:none;
}

/* FOOTER */
footer {
    background:#1b263b;
    color:white;
    text-align:center;
    padding:15px;
}
</style>

</head>

<body>

<!-- NAVBAR -->
<nav>
    <div>
        <h2 style="margin:0;">⚒️ Alam Tools</h2>
        <small style="color:#ccc;">Industrial Hammer Manufacturer</small>
    </div>

    <div>
        <a href="#">Home</a>
        <a href="#">Products</a>
        <a href="#">Contact</a>
    </div>
</nav>

<!-- HERO -->
<div class="hero">

<div class="slide"></div>
<div class="slide"></div>
<div class="slide"></div>

<div class="overlay"></div>

<div class="hero-text">
    <h1>Premium Hammer Tools</h1>
    <p>Strong | Durable | Industrial Grade</p>
</div>

</div>

<div class="container">

<h2>About Our Company</h2>

<p>
Alam Tools is a proprietorship manufacturing unit owned by <b>Mr. Irhsaad Ali</b>, located in Jalandhar, Punjab — a well-known hub for industrial tool manufacturing.
</p>

<p>
We specialize in manufacturing high-quality hammers used in fabrication, welding, construction, and workshop applications. Our products are designed with durability, strength, grip, and precision.
</p>

<p>
Our manufacturing process includes forging, finishing, coating, and quality testing to ensure long-lasting performance.
</p>

<h2>Manufacturing Process</h2>

<div class="process">
<div class="step">🔩 Raw Material</div>
<div class="step">🔥 Forging</div>
<div class="step">⚙ Finishing</div>
<div class="step">🎨 Coating</div>
<div class="step">📦 Packing</div>
</div>

<h2>Our Hammer Range</h2>

<div class="grid">

<div class="card">
<img src="/static/images/hammer1.jpg">
<h3>Brass Hammer</h3>
<p>Strong brass head with fiberglass handle.</p>
</div>

<div class="card">
<img src="/static/images/hammer2.jpg">
<h3>Claw Hammer</h3>
<p>Perfect for carpentry and general work.</p>
</div>

<div class="card">
<img src="/static/images/hammer3.jpg">
<h3>Chipping Hammer</h3>
<p>Used for welding slag removal.</p>
</div>

<div class="card">
<img src="/static/images/hammer4.jpg">
<h3>Club Hammer</h3>
<p>Heavy-duty hammer for workshop use.</p>
</div>

</div>

<h2>Contact Information</h2>

<div class="contact-grid">

<div class="contact-card">
<h3>👤 Proprietor</h3>
<p><b>Mr. Irhsaad Ali</b></p>
</div>

<div class="contact-card">
<h3>📞 Phone</h3>
<p><b>+91 9915402923</b></p>
<a href="tel:919915402923">Call Now</a>
</div>

<div class="contact-card">
<h3>📍 Address</h3>
<p>
New Rasila Nagar,<br>
Danishmanda,<br>
Jalandhar, Punjab
</p>
</div>

<div class="contact-card">
<h3>🏭 Business</h3>
<p>Proprietorship</p>
<p>Hammer Manufacturing</p>
</div>

</div>

<h2>Our Location</h2>

<div style="margin-top:20px;">
<iframe 
src="https://maps.google.com/maps?q=New Rasila Nagar Danishmanda Jalandhar Punjab&t=&z=15&ie=UTF8&iwloc=&output=embed"
width="100%" height="300" style="border:0; border-radius:10px;">
</iframe>
</div>

</div>

<a class="whatsapp" href="https://wa.me/919915402923">💬</a>

<footer>
© 2026 Alam Tools | All Rights Reserved
</footer>

</body>
</html>
""")

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)