# -*- coding: utf-8 -*-
"""
Andalous Pub — générateur du site vitrine bilingue (arabe / français)
Site 100 % statique, prêt pour GitHub Pages.

Utilisation :   python build_site.py
Résultat    :   dossier  site/  (index.html, style.css, script.js, data.js)
Images      :   site/images/   (hero.jpg + images des produits)
"""
import json
import os
import urllib.parse
from html import escape

# =============================== CONFIGURATION ===============================
BRAND_AR = "أندلس بوب"
BRAND_FR = "Andalous Pub"
OWNER_AR = "طاهر شابو"
OWNER_FR = "Taher Shabou"
YEAR = "2025"

WHATSAPP = "21655152428"            # +216 55 152 428 (format international sans +)
PHONE_DISPLAY = "+216 55 152 428"
ADDRESS_AR = "سليمان 8020، ولاية نابل، تونس"
ADDRESS_FR = "Soliman 8020, gouvernorat de Nabeul, Tunisie"
CITY_AR = "سليمان – نابل"
CITY_FR = "Soliman – Nabeul"
FACEBOOK = "https://facebook.com/"      # TODO : mettre le vrai lien
INSTAGRAM = "https://instagram.com/"    # TODO : mettre le vrai lien
MAP_EMBED = ("https://www.google.com/maps?q="
             + urllib.parse.quote("Soliman 8020 Nabeul Tunisia") + "&output=embed")
MAP_LINK = ("https://www.google.com/maps/search/?api=1&query="
            + urllib.parse.quote("Soliman 8020 Nabeul Tunisia"))

OUT = "site"
PAGE_SIZE = 6                        # produits par page

TAGLINE = ("نقوش فنية بلمسة تميّزك", "Des gravures artistiques qui font la différence")
SLOGAN = ("إتقان الخط ... جمال يخلّد", "La maîtrise du trait, une beauté qui dure")

# Types de produits (liste déroulante « الخدمات »)
CATEGORIES = [
    ("plates", "أرقام السيارات", "Plaques de voiture"),
    ("walls", "لوحات الخط العربي", "Tableaux de calligraphie"),
    ("names", "أسماء وشعارات", "Noms et logos"),
]

# (id, catégorie, titre AR, titre FR, description AR, description FR, image)
PRODUCTS = [
    ("p1", "plates", "لوحة ترقيم سيارة بخط عربي", "Plaque de voiture en calligraphie arabe",
     "ترقيم أنيق ودقيق يركّب على سيارتك بأعلى جودة.",
     "Une plaque élégante et précise, montée sur votre voiture avec soin.", "plate1.jpg"),
    ("p2", "plates", "لوحة ترقيم – نموذج «تونس»", "Plaque d'immatriculation – modèle « تونس »",
     "كتابة واضحة بالخط العربي وفق النموذج الرسمي.",
     "Écriture nette en arabe, conforme au modèle officiel.", "plate2.jpg"),
    ("p3", "plates", "لوحة ترقيم – نموذج «ن.ت»", "Plaque d'immatriculation – modèle « ن.ت »",
     "رقم سيارتك بتصميم متقن وألوان ثابتة.",
     "Le numéro de votre voiture avec un rendu soigné et durable.", "plate3.jpg"),
    ("p4", "walls", "لوحة «قل يا أيها الكافرون» – خط كوفي", "Tableau « Qul ya ayyuha al-kafirun » – style coufique",
     "تصميم عصري بخط كوفي مربّع لتزيين الجدران.",
     "Un design moderne en coufique carré pour décorer vos murs.", "wall1.jpg"),
    ("p5", "walls", "لوحة دائرية بالخط العربي", "Tableau circulaire en calligraphie arabe",
     "تركيبة دائرية فنية تضفي فخامة على المكان.",
     "Une composition circulaire artistique qui apporte du prestige.", "wall2.jpg"),
    ("p6", "walls", "لوحة أفقية بالخط العربي", "Tableau horizontal en calligraphie arabe",
     "خط ثلث متداخل بإتقان، مناسب للصالونات والمكاتب.",
     "Une calligraphie entrelacée avec maîtrise, idéale pour salons et bureaux.", "wall3.jpg"),
    ("p7", "walls", "لوحة دائرية مزخرفة – البسملة", "Tableau circulaire ornemental – Basmala",
     "لوحة زخرفية تتوسطها البسملة بتفاصيل دقيقة.",
     "Un tableau ornemental centré sur la Basmala, riche en détails.", "wall4.jpg"),
    ("p8", "names", "تصميم عبارات وشعارات بالخط العربي", "Création de phrases et logos en calligraphie",
     "عبارات وأسماء وشعارات مخصصة حسب طلبك.",
     "Phrases, noms et logos personnalisés selon votre demande.", "names1.jpg"),
]

# Textes de l'interface : clé -> (arabe, français)
T = {
    "nav_products": ("المنتجات", "Produits"),
    "nav_why": ("لماذا نحن", "Pourquoi nous"),
    "nav_location": ("الموقع", "Adresse"),
    "nav_contact": ("تواصل معنا", "Contact"),
    "hero_cta1": ("تصفّح المنتجات", "Voir les produits"),
    "hero_cta2": ("تواصل معنا الآن", "Contactez-nous maintenant"),
    "products": ("منتجاتنا", "Nos produits"),
    "services": ("الخدمات", "Services"),
    "all": ("جميع المنتجات", "Tous les produits"),
    "why": ("لماذا أندلس بوب؟", "Pourquoi Andalous Pub ?"),
    "w1t": ("جودة عالية", "Haute qualité"),
    "w1d": ("مواد ممتازة وإتقان في كل تفصيل.", "Matériaux soignés et finition irréprochable."),
    "w2t": ("أسعار مناسبة", "Prix abordables"),
    "w2d": ("جودة راقية بأسعار في المتناول.", "Un rendu haut de gamme à prix juste."),
    "w3t": ("تسليم في الوقت", "Livraison dans les délais"),
    "w3d": ("نحترم مواعيدك وطلباتك.", "Nous respectons vos délais et vos commandes."),
    "w4t": ("كتابة بالخط عربي – فرنسي", "Écriture arabe – française"),
    "w4d": ("أسماء وعبارات بالعربية والفرنسية.", "Noms et phrases en arabe et en français."),
    "location": ("الموقع", "Adresse"),
    "open_map": ("افتح في خرائط Google", "Ouvrir dans Google Maps"),
    "contact": ("تواصل معنا", "Contact"),
    "owner": ("المالك", "Propriétaire"),
    "phone": ("الهاتف", "Téléphone"),
    "address": ("العنوان", "Adresse"),
    "footer_desc": (
        "أندلس بوب ورشة للخط العربي لصاحبها طاهر شابو، تقدّم الكتابة على الرخام وأرقام السيارات واللوحات الفنية بجودة وإتقان.",
        "Andalous Pub est un atelier de calligraphie arabe de Taher Shabou : gravure sur marbre, plaques de voiture et tableaux d'art, avec qualité et précision."),
    "footer_services": ("خدماتنا", "Nos services"),
    "rights": ("جميع الحقوق محفوظة", "Tous droits réservés"),
    "no_results": ("لا توجد منتجات في هذا القسم.", "Aucun produit dans cette catégorie."),
    "count": ("منتج", "produit(s)"),
    "wa_btn": ("تواصل معنا الآن", "Contactez-nous maintenant"),
    "page": ("الصفحة", "Page"),
    "title": ("أندلس بوب | خطاط طاهر شابو – سليمان، نابل",
              "Andalous Pub | Calligraphe Taher Shabou – Soliman, Nabeul"),
}


def tr(key, tag="span", cls=""):
    ar, fr = T[key]
    c = f' class="{cls}"' if cls else ""
    return (f'<{tag}{c} data-ar="{escape(ar, True)}" data-fr="{escape(fr, True)}">'
            f'{escape(ar)}</{tag}>')


def attr(ar, fr, tag="span", cls="", extra=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<{tag}{c}{extra} data-ar="{escape(ar, True)}" data-fr="{escape(fr, True)}">'
            f'{escape(ar)}</{tag}>')


def wa_url(text):
    return f"https://wa.me/{WHATSAPP}?text={urllib.parse.quote(text)}"


# ------------------------------- Icônes SVG ---------------------------------
LOGO = ('<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.8" '
        'stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="30" height="30"/>'
        '<rect x="9" y="9" width="30" height="30" transform="rotate(45 24 24)"/>'
        '<circle cx="24" cy="24" r="6.5"/><circle cx="24" cy="24" r="2" fill="currentColor"/></svg>')
I_MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'
I_WA = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M21 11.5a8.5 8.5 0 01-12.6 7.4L3 20.5l1.6-5.2A8.5 8.5 0 1121 11.5z"/>'
        '<path d="M9 8.5c0 3.5 3 6.5 6.5 6.5l1-1.8-2-1-1 .8c-.8-.4-1.6-1.2-2-2l.8-1-1-2z"/></svg>')
I_FB = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M13.5 22v-8h2.7l.5-3.2h-3.2V8.7c0-.9.3-1.5 1.6-1.5h1.7V4.3C16.5 4.2 15.5 4 14.4 4 12 4 10.3 5.5 10.3 8.1v2.7H7.6V14h2.7v8z"/></svg>'
I_IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'
I_PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s7-6.2 7-11.5a7 7 0 10-14 0C5 14.800 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
I_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h4l2 5-2.500 1.500a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/></svg>'
I_USER = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/></svg>'
I_CHEV = '<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>'
W_ICONS = [
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l2.600 5.300 5.800.8-4.200 4.100 1 5.800L12 16.300 6.800 19l1-5.800L3.600 9.100l5.800-.8z"/></svg>',
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12l9-9h8v8l-9 9z"/><circle cx="16" cy="8" r="1.5"/></svg>',
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20l1-4L16 5l3 3L8 19z"/><path d="M14 7l3 3"/></svg>',
]

# ---------------------------------- CSS --------------------------------------
CSS = r"""
:root{
  --navy:#0b1429; --navy2:#14264b; --navy3:#1c3262;
  --gold:#c39a4f; --gold2:#e6c27d; --gold3:#9a742f;
  --cream:#f6efe1; --cream2:#ece1cb; --paper:#fffaf0; --ink:#17213a; --muted:#6a6f7d;
  --radius:18px; --shadow:0 10px 30px rgba(11,20,41,.12);
}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:'Tajawal','Segoe UI',system-ui,sans-serif;color:var(--ink);line-height:1.7;
  background:var(--cream);
  background-image:radial-gradient(circle at 15% 0%,rgba(195,154,79,.18),transparent 40%),
                   radial-gradient(circle at 100% 30%,rgba(20,38,75,.08),transparent 45%);}
html[lang=fr] body{font-family:'Poppins','Segoe UI',system-ui,sans-serif}
a{color:inherit;text-decoration:none}
img{max-width:100%;display:block}
button{font-family:inherit}
.container{width:100%;max-width:1150px;margin:0 auto;padding:0 16px}
section{scroll-margin-top:84px}

/* ---------- Header ---------- */
header{position:sticky;top:0;z-index:60;background:linear-gradient(180deg,var(--navy),var(--navy2));
  border-bottom:2px solid var(--gold);box-shadow:0 4px 18px rgba(0,0,0,.25)}
.bar{display:flex;align-items:center;justify-content:space-between;gap:12px;height:68px}
.logo{display:flex;align-items:center;gap:10px;color:var(--gold2)}
.logo svg{width:38px;height:38px;flex:none}
.logo b{display:block;font-family:'Reem Kufi','Tajawal',sans-serif;font-size:1.35rem;line-height:1.1;color:#fff}
.logo small{display:block;font-family:'Playfair Display',serif;letter-spacing:2px;font-size:.78rem;color:var(--gold2)}
nav.desk{display:none;gap:6px}
nav.desk a{color:#dfe5f3;padding:8px 14px;border-radius:999px;font-weight:500;font-size:.95rem;transition:.2s}
nav.desk a:hover{background:rgba(195,154,79,.18);color:var(--gold2)}
.ctrl{display:flex;align-items:center;gap:10px}
.lang{display:flex;direction:ltr;border:1.5px solid var(--gold);border-radius:999px;overflow:hidden;background:rgba(0,0,0,.35)}
.lang button{padding:6px 13px;font-weight:700;font-size:.85rem;letter-spacing:.5px;color:var(--gold2);background:none;border:0;cursor:pointer;transition:.2s}
.lang button.on{background:linear-gradient(135deg,var(--gold2),var(--gold));color:var(--navy)}
.burger{background:none;border:1.5px solid rgba(255,255,255,.25);color:#fff;width:42px;height:42px;border-radius:12px;display:grid;place-items:center;cursor:pointer}
.burger svg{width:22px;height:22px}
nav.mob{display:none;background:var(--navy2);border-top:1px solid rgba(255,255,255,.08)}
nav.mob.open{display:block}
nav.mob a{display:block;padding:14px 18px;color:#e8ecf7;border-bottom:1px solid rgba(255,255,255,.07)}
nav.mob a:hover{color:var(--gold2)}

/* ---------- Hero ---------- */
.hero{--hw:min(1320px,97vw);padding:12px 0 0;width:var(--hw);margin-left:calc(50% - var(--hw)/2);margin-right:calc(50% - var(--hw)/2)}
.hero-card{width:min(100%,max(640px,calc((100vh - 330px) * 2.47)));margin-inline:auto;border-radius:22px;overflow:hidden;border:2px solid var(--gold);box-shadow:var(--shadow),0 0 0 6px rgba(195,154,79,.15);background:var(--navy)}
.hero-card img{display:block;width:100%;height:auto}
.strip{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:4px 24px;padding:9px 14px;background:linear-gradient(90deg,var(--navy),var(--navy3),var(--navy));color:#e8ecf7;font-size:.9rem;border-top:2px solid var(--gold)}
.strip span{display:inline-flex;align-items:center;gap:7px}
.strip svg{width:17px;height:17px;color:var(--gold2)}
.strip b{color:var(--gold2);font-weight:700}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.cta{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin:14px 0 0}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:12px 22px;border-radius:999px;font-weight:700;font-size:.98rem;border:0;cursor:pointer;transition:.2s}
.btn svg{width:20px;height:20px}
.btn-gold{background:linear-gradient(135deg,var(--gold2),var(--gold));color:var(--navy);box-shadow:0 6px 16px rgba(195,154,79,.4)}
.btn-gold:hover{transform:translateY(-2px);filter:brightness(1.06)}
.btn-navy{background:var(--navy);color:var(--gold2);border:1.5px solid var(--gold)}
.btn-navy:hover{background:var(--navy3)}

/* ---------- Titres ---------- */
.sec-title{display:flex;align-items:center;gap:14px;margin:22px 0 14px}
.sec-title h2{font-family:'Reem Kufi','Tajawal',sans-serif;font-size:clamp(1.4rem,4vw,1.9rem);color:var(--navy);white-space:nowrap}
html[lang=fr] .sec-title h2{font-family:'Playfair Display',serif}
.sec-title::after{content:"";height:2px;flex:1;background:linear-gradient(90deg,var(--gold),transparent)}
html[dir=rtl] .sec-title::after{background:linear-gradient(270deg,var(--gold),transparent)}

/* ---------- Filtre ---------- */
.filter{display:flex;flex-wrap:wrap;align-items:center;gap:12px;background:var(--paper);border:1px solid var(--cream2);border-radius:var(--radius);padding:14px 16px;box-shadow:var(--shadow)}
.filter label{font-weight:700;color:var(--navy)}
.select-wrap{position:relative;flex:1;min-width:200px;max-width:420px}
.select-wrap select{width:100%;appearance:none;-webkit-appearance:none;padding:12px 16px;padding-inline-end:44px;border-radius:12px;border:1.5px solid var(--gold);background:#fff;color:var(--navy);font:inherit;font-weight:600;cursor:pointer}
.select-wrap select:focus{outline:3px solid rgba(195,154,79,.35)}
.select-wrap::after{content:"";position:absolute;top:50%;inset-inline-end:16px;width:9px;height:9px;border-inline-end:2.5px solid var(--gold3);border-bottom:2.5px solid var(--gold3);transform:translateY(-70%) rotate(45deg);pointer-events:none}
.count{color:var(--muted);font-size:.9rem;margin-inline-start:auto}

/* ---------- Produits ---------- */
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin-top:18px}
.card{background:var(--paper);border:1px solid var(--cream2);border-radius:var(--radius);overflow:hidden;display:flex;flex-direction:column;box-shadow:0 4px 14px rgba(11,20,41,.07);transition:.25s}
.card:hover{transform:translateY(-4px);border-color:var(--gold);box-shadow:var(--shadow)}
.card .img{aspect-ratio:1/1;background:#fff;display:grid;place-items:center;padding:10px;border-bottom:1px solid var(--cream2)}
.card .img img{width:100%;height:100%;object-fit:contain}
.card .img.dark{background:#000;padding:0}
.card .img.dark img{object-fit:cover}
.card .body{padding:12px 12px 14px;display:flex;flex-direction:column;gap:6px;flex:1}
.chip{align-self:flex-start;font-size:.72rem;font-weight:700;color:var(--gold3);background:rgba(195,154,79,.15);padding:2px 10px;border-radius:999px}
.card h3{font-size:.98rem;line-height:1.45;color:var(--navy)}
.card p{font-size:.84rem;color:var(--muted);flex:1}
.card .btn{width:100%;padding:10px 12px;font-size:.9rem}
.empty{text-align:center;color:var(--muted);padding:30px}

/* ---------- Pagination ---------- */
.pager{display:flex;justify-content:center;align-items:center;gap:8px;margin:26px 0 6px;flex-wrap:wrap}
.pager button{min-width:42px;height:42px;padding:0 12px;border-radius:12px;border:1.5px solid var(--cream2);background:var(--paper);color:var(--navy);font-weight:700;cursor:pointer;transition:.2s;display:grid;place-items:center}
.pager button:hover:not(:disabled){border-color:var(--gold);color:var(--gold3)}
.pager button.on{background:linear-gradient(135deg,var(--gold2),var(--gold));border-color:var(--gold);color:var(--navy)}
.pager button:disabled{opacity:.4;cursor:not-allowed}
.pager svg{width:18px;height:18px}
html[dir=rtl] .pager .prev .chev, html[dir=ltr] .pager .next .chev{transform:none}
html[dir=ltr] .pager .prev .chev, html[dir=rtl] .pager .next .chev{transform:scaleX(-1)}

/* ---------- Pourquoi nous ---------- */
.why{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
.why .it{background:linear-gradient(160deg,var(--navy),var(--navy2));color:#fff;border-radius:var(--radius);padding:18px 14px;text-align:center;border:1px solid rgba(195,154,79,.45)}
.why .ic{width:48px;height:48px;margin:0 auto 8px;border-radius:50%;display:grid;place-items:center;color:var(--gold2);border:1.5px solid var(--gold)}
.why .ic svg{width:24px;height:24px}
.why h4{font-size:1rem;color:var(--gold2)}
.why p{font-size:.84rem;color:#cdd5e8}

/* ---------- Adresse ---------- */
.loc{display:grid;gap:14px}
.map{border-radius:var(--radius);overflow:hidden;border:2px solid var(--gold);aspect-ratio:16/10;background:var(--navy);box-shadow:var(--shadow)}
.map iframe{width:100%;height:100%;border:0}
.loc-info{background:var(--paper);border:1px solid var(--cream2);border-radius:var(--radius);padding:18px;display:flex;flex-direction:column;gap:12px;justify-content:center}
.row{display:flex;gap:12px;align-items:flex-start}
.row svg{width:24px;height:24px;color:var(--gold3);flex:none;margin-top:2px}
.row b{display:block;color:var(--navy)}
.row span,.row a{color:var(--muted)}
.ltr{direction:ltr;unicode-bidi:isolate;display:inline-block}

/* ---------- Footer ---------- */
footer{margin-top:44px;background:linear-gradient(180deg,var(--navy2),var(--navy));color:#d7deef;border-top:3px solid var(--gold);padding:38px 0 18px}
.cols{display:grid;grid-template-columns:1fr;gap:30px;direction:ltr}
.col{direction:ltr;text-align:left}
html[dir=rtl] .col{direction:rtl;text-align:right}
footer h4{font-family:'Reem Kufi','Tajawal',sans-serif;font-size:1.25rem;color:#fff;margin-bottom:12px}
html[lang=fr] footer h4{font-family:'Playfair Display',serif}
footer ul{list-style:none}
footer li{padding:4px 0;color:#c4cde4}
footer li a:hover{color:var(--gold2)}
.brand-col{text-align:center!important;order:-1}
.brand-col .big{width:74px;height:74px;margin:0 auto 6px;color:var(--gold2)}
.brand-col .nm{font-family:'Reem Kufi','Tajawal',sans-serif;font-size:1.6rem;color:#fff;line-height:1.2}
.brand-col .nm2{font-family:'Playfair Display',serif;letter-spacing:3px;color:var(--gold2);margin-bottom:12px}
.brand-col p{max-width:360px;margin:0 auto;font-size:.95rem;color:#e3e8f6}
.social{display:flex;justify-content:center;gap:14px;margin-top:16px}
.social a{width:42px;height:42px;border-radius:50%;display:grid;place-items:center;border:1.5px solid var(--gold);color:var(--gold2);transition:.2s}
.social a:hover{background:var(--gold);color:var(--navy)}
.social svg{width:21px;height:21px}
.copy{display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;border-top:1px solid rgba(255,255,255,.12);margin-top:28px;padding-top:14px;font-size:.85rem;color:#9fabc9}

.wa-float{position:fixed;bottom:18px;left:18px;background:#25d366;color:#fff;width:56px;height:56px;border-radius:50%;display:grid;place-items:center;box-shadow:0 8px 22px rgba(0,0,0,.4);z-index:70}
.wa-float svg{width:30px;height:30px}

@media(max-width:699px){
  .hero{--hw:100vw}
  .hero-card{width:100%;border-radius:0;border-inline:0}
  .strip{font-size:.8rem;gap:2px 14px;padding:7px 10px}
  .cta .btn{flex:1;min-width:140px;padding:11px 10px;font-size:.9rem}
}
@media(min-width:700px){
  .grid{grid-template-columns:repeat(3,1fr);gap:18px}
  .why{grid-template-columns:repeat(4,1fr)}
  .loc{grid-template-columns:1.4fr 1fr}
  .map{aspect-ratio:auto;min-height:300px}
  .cols{grid-template-columns:1fr 1.2fr 1.2fr}
  .brand-col{order:0}
}
@media(min-width:960px){
  nav.desk{display:flex}
  .burger{display:none}
  nav.mob{display:none!important}
}
"""

# ---------------------------------- JS ---------------------------------------
JS = r"""
(function () {
  var S = window.SITE;
  var state = { lang: 'ar', cat: 'all', page: 1 };

  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }

  function loadLang() {
    try { var l = localStorage.getItem('lang'); if (l === 'fr' || l === 'ar') return l; } catch (e) {}
    return 'ar';
  }
  function saveLang(l) { try { localStorage.setItem('lang', l); } catch (e) {} }

  function waLink(title) {
    var msg = state.lang === 'ar'
      ? 'السلام عليكم، أريد الاستفسار عن: ' + title
      : 'Bonjour, je souhaite des informations sur : ' + title;
    return 'https://wa.me/' + S.whatsapp + '?text=' + encodeURIComponent(msg);
  }

  function applyStatic() {
    var l = state.lang;
    document.documentElement.lang = l;
    document.documentElement.dir = l === 'ar' ? 'rtl' : 'ltr';
    $$('[data-ar]').forEach(function (el) { el.textContent = el.getAttribute('data-' + l); });
    document.title = S.title[l];
    $$('.lang button').forEach(function (b) { b.classList.toggle('on', b.dataset.l === l); });
    $$('.wa-link').forEach(function (a) {
      a.href = waLink(l === 'ar' ? 'منتجاتكم' : 'vos produits');
    });
  }

  function buildSelect() {
    var sel = $('#cat');
    var cur = state.cat;
    sel.innerHTML = '';
    var o = document.createElement('option');
    o.value = 'all'; o.textContent = S.ui.all[state.lang]; sel.appendChild(o);
    S.categories.forEach(function (c) {
      var op = document.createElement('option');
      op.value = c.id; op.textContent = c[state.lang]; sel.appendChild(op);
    });
    sel.value = cur;
  }

  function catName(id) {
    for (var i = 0; i < S.categories.length; i++) if (S.categories[i].id === id) return S.categories[i][state.lang];
    return '';
  }

  function render() {
    var l = state.lang;
    var list = S.products.filter(function (p) { return state.cat === 'all' || p.cat === state.cat; });
    var pages = Math.max(1, Math.ceil(list.length / S.pageSize));
    if (state.page > pages) state.page = pages;
    var start = (state.page - 1) * S.pageSize;
    var slice = list.slice(start, start + S.pageSize);

    $('#count').textContent = list.length + ' ' + S.ui.count[l];

    var grid = $('#grid');
    grid.innerHTML = '';
    $('#empty').style.display = list.length ? 'none' : 'block';

    slice.forEach(function (p) {
      var card = document.createElement('article');
      card.className = 'card';
      var title = p.title[l];
      card.innerHTML =
        '<div class="img' + (p.dark ? ' dark' : '') + '"><img loading="lazy" alt="" src="images/' + p.img + '"></div>' +
        '<div class="body">' +
          '<span class="chip"></span><h3></h3><p></p>' +
          '<a class="btn btn-gold" target="_blank" rel="noopener"></a>' +
        '</div>';
      card.querySelector('img').alt = title;
      card.querySelector('.chip').textContent = catName(p.cat);
      card.querySelector('h3').textContent = title;
      card.querySelector('p').textContent = p.desc[l];
      var a = card.querySelector('a');
      a.textContent = S.ui.wa[l];
      a.href = waLink(title);
      grid.appendChild(card);
    });

    renderPager(pages);
  }

  function renderPager(pages) {
    var pg = $('#pager');
    pg.innerHTML = '';
    if (pages <= 1) return;
    var chev = '<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>';
    function mk(html, cls, dis, fn) {
      var b = document.createElement('button');
      b.type = 'button'; b.innerHTML = html; b.className = cls || '';
      b.disabled = !!dis; b.addEventListener('click', fn); pg.appendChild(b); return b;
    }
    function go(n) {
      state.page = n; render();
      $('#products').scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
    mk(chev, 'prev', state.page === 1, function () { go(state.page - 1); }).setAttribute('aria-label', 'prev');
    for (var i = 1; i <= pages; i++) (function (n) {
      mk(String(n), n === state.page ? 'on' : '', false, function () { go(n); });
    })(i);
    mk(chev, 'next', state.page === pages, function () { go(state.page + 1); }).setAttribute('aria-label', 'next');
  }

  function setLang(l) {
    state.lang = l; saveLang(l);
    applyStatic(); buildSelect(); render();
  }

  document.addEventListener('DOMContentLoaded', function () {
    state.lang = loadLang();
    $('#cat').addEventListener('change', function (e) { state.cat = e.target.value; state.page = 1; render(); });
    $$('.lang button').forEach(function (b) { b.addEventListener('click', function () { setLang(b.dataset.l); }); });
    var mob = $('#mob');
    $('#burger').addEventListener('click', function () { mob.classList.toggle('open'); });
    $$('#mob a').forEach(function (a) { a.addEventListener('click', function () { mob.classList.remove('open'); }); });
    setLang(state.lang);
  });
})();
"""


# --------------------------------- HTML --------------------------------------
def build_data_js():
    data = {
        "whatsapp": WHATSAPP,
        "pageSize": PAGE_SIZE,
        "title": {"ar": T["title"][0], "fr": T["title"][1]},
        "ui": {
            "all": {"ar": T["all"][0], "fr": T["all"][1]},
            "count": {"ar": T["count"][0], "fr": T["count"][1]},
            "wa": {"ar": T["wa_btn"][0], "fr": T["wa_btn"][1]},
        },
        "categories": [{"id": i, "ar": a, "fr": f} for i, a, f in CATEGORIES],
        "products": [
            {"id": pid, "cat": cat, "title": {"ar": ta, "fr": tf}, "desc": {"ar": da, "fr": df},
             "img": img, "dark": img.startswith("names")}
            for pid, cat, ta, tf, da, df, img in PRODUCTS
        ],
    }
    return "window.SITE = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n"


def build_html():
    hero_exists = os.path.exists(os.path.join(OUT, "images", "hero.jpg"))
    hero = ('<img src="images/hero.jpg" alt="Andalous Pub – خطاط طاهر شابو" width="1920" height="777">'
            if hero_exists else '<div style="aspect-ratio:16/9"></div>')

    nav = "".join(
        f'<a href="#{h}">{tr(k)}</a>'
        for h, k in (("products", "nav_products"), ("why", "nav_why"),
                     ("location", "nav_location"), ("contact", "nav_contact")))

    why_items = ""
    for i in range(1, 5):
        why_items += (f'<div class="it"><div class="ic">{W_ICONS[i-1]}</div>'
                      f'{tr(f"w{i}t", "h4")}{tr(f"w{i}d", "p")}</div>')

    footer_services = "".join(
        f"<li>{attr(a, f, 'span')}</li>" for _, a, f in CATEGORIES)

    wa_hello = wa_url("السلام عليكم")

    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(T['title'][0])}</title>
<meta name="description" content="Andalous Pub – Taher Shabou – الخط العربي، أرقام السيارات، لوحات فنية – Soliman, Nabeul, Tunisie">
<meta property="og:title" content="Andalous Pub | Taher Shabou">
<meta property="og:image" content="images/hero.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700&family=Reem+Kufi:wght@500;700&family=Poppins:wght@400;500;600&family=Playfair+Display:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>

<header>
  <div class="container bar">
    <a class="logo" href="#top" aria-label="{escape(BRAND_FR)}">
      {LOGO}
      <span>{attr(BRAND_AR, BRAND_AR, 'b')}<small>{escape(BRAND_FR.upper())}</small></span>
    </a>
    <nav class="desk">{nav}</nav>
    <div class="ctrl">
      <div class="lang" role="group" aria-label="Language">
        <button type="button" data-l="ar">AR</button>
        <button type="button" data-l="fr">FR</button>
      </div>
      <button class="burger" id="burger" type="button" aria-label="Menu">{I_MENU}</button>
    </div>
  </div>
  <nav class="mob" id="mob">{nav}</nav>
</header>

<main id="top" class="container">

  <section class="hero">
    <div class="hero-card">
      {hero}
    </div>
    {attr(TAGLINE[0], TAGLINE[1], 'h1', 'sr')}
    <div class="cta">
      <a class="btn btn-navy" href="#products">{tr('hero_cta1')}</a>
      <a class="btn btn-gold wa-link" href="{wa_hello}" target="_blank" rel="noopener">{I_WA}{tr('hero_cta2')}</a>
    </div>
  </section>

  <section id="products">
    <div class="sec-title">{tr('products', 'h2')}</div>
    <div class="filter">
      <label for="cat">{tr('services')}</label>
      <div class="select-wrap"><select id="cat" aria-label="services"></select></div>
      <span class="count" id="count"></span>
    </div>
    <div class="grid" id="grid"></div>
    <p class="empty" id="empty" style="display:none">{tr('no_results')}</p>
    <div class="pager" id="pager"></div>
  </section>

  <section id="why">
    <div class="sec-title">{tr('why', 'h2')}</div>
    <div class="why">{why_items}</div>
  </section>

  <section id="location">
    <div class="sec-title">{tr('location', 'h2')}</div>
    <div class="loc">
      <div class="map"><iframe src="{escape(MAP_EMBED, True)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Map"></iframe></div>
      <div class="loc-info">
        <div class="row">{I_PIN}<div><b>{tr('address')}</b>{attr(ADDRESS_AR, ADDRESS_FR, 'span')}</div></div>
        <div class="row">{I_PHONE}<div><b>{tr('phone')}</b><a class="ltr" href="tel:+{WHATSAPP}">{escape(PHONE_DISPLAY)}</a></div></div>
        <div class="row">{I_USER}<div><b>{tr('owner')}</b>{attr(OWNER_AR, OWNER_FR, 'span')}</div></div>
        <a class="btn btn-navy" href="{escape(MAP_LINK, True)}" target="_blank" rel="noopener">{tr('open_map')}</a>
      </div>
    </div>
  </section>

</main>

<footer id="contact">
  <div class="container">
    <div class="cols">
      <div class="col">
        <h4>{tr('footer_services')}</h4>
        <ul>{footer_services}</ul>
      </div>
      <div class="col">
        <h4>{tr('contact')}</h4>
        <ul>
          <li>{attr(ADDRESS_AR, ADDRESS_FR, 'span')}</li>
          <li><a class="ltr" href="tel:+{WHATSAPP}">{escape(PHONE_DISPLAY)}</a></li>
          <li>{tr('owner')} : {attr(OWNER_AR, OWNER_FR, 'span')}</li>
        </ul>
      </div>
      <div class="col brand-col">
        <div class="big">{LOGO}</div>
        <div class="nm">{escape(BRAND_AR)}</div>
        <div class="nm2">{escape(BRAND_FR.upper())}</div>
        {tr('footer_desc', 'p')}
        <div class="social">
          <a href="{escape(FACEBOOK, True)}" target="_blank" rel="noopener" aria-label="Facebook">{I_FB}</a>
          <a href="{escape(INSTAGRAM, True)}" target="_blank" rel="noopener" aria-label="Instagram">{I_IG}</a>
          <a class="wa-link" href="{wa_hello}" target="_blank" rel="noopener" aria-label="WhatsApp">{I_WA}</a>
        </div>
      </div>
    </div>
    <div class="copy">
      <span>© {YEAR} {escape(BRAND_FR)} – {tr('rights')}</span>
      <span>{tr('owner')} : {attr(OWNER_AR, OWNER_FR, 'span')}</span>
    </div>
  </div>
</footer>

<a class="wa-float wa-link" href="{wa_hello}" target="_blank" rel="noopener" aria-label="WhatsApp">{I_WA}</a>

<script src="data.js"></script>
<script src="script.js"></script>
</body>
</html>
"""


def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)


def main():
    os.makedirs(os.path.join(OUT, "images"), exist_ok=True)
    write("style.css", CSS)
    write("script.js", JS)
    write("data.js", build_data_js())
    write("index.html", build_html())
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    print("OK - site genere dans :", os.path.abspath(OUT))


if __name__ == "__main__":
    main()
