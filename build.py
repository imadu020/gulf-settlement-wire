#!/usr/bin/env python3
"""Gulf Settlement Wire — static blog generator. Run: python3 build.py
Colour: hard deep brown #795548 on pure white — the Wire desk's ink.
Host (planned): gulf-settlement-wire.pages.dev
PLAIN RULES: worker-side, plain English. Every page carries "Information, not
legal advice". Every post cites the article of law it rests on and an official
source box. Worked examples use clearly-labelled illustrative wages only —
never a real person's case."""
import json, os, html as _html

BASE = "https://gulf-settlement-wire.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "19 December 2026"
DATE = "2026-12-05"
INDEXNOW_KEY = "cd28c708ed2e01fb2404d06555c00c87"
ACCENT = "#795548"
SITE = "Gulf Settlement Wire"

LOGO = ('<img class="logo-img" src="/logo.svg" alt="" width="38" height="38">')

NAV = [("/", "Home"), ("/calculators/", "Calculators"), ("/category/saudi-arabia/", "Saudi Arabia"),
       ("/category/uae/", "UAE"), ("/category/leaving-the-gulf/", "Leaving the Gulf"),
       ("/about/", "About"), ("/saved/", "Saved")]

CATEGORIES = {
    "saudi-arabia": ("Saudi Arabia", "End-of-service awards, resignation fractions and worker rights under the Saudi Labour Law — the articles, the maths and the worked examples."),
    "uae": ("UAE", "Gratuity and final settlement under UAE Federal Decree-Law No. 33 of 2021 — basic salary rules, the 14-day payment deadline and what to do when money is late."),
    "leaving-the-gulf": ("Leaving the Gulf", "Final exit, done properly: the checklists and documents that get you home with every riyal and dirham you are owed."),
}

CSS = """
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;color:#1a1a1a;background:#fff;line-height:1.65}
.wrap{max-width:1060px;margin:0 auto;padding:0 20px}
a{color:#795548}
.site-header{background:#795548;color:#fff}
.header-in{display:flex;align-items:center;gap:28px;flex-wrap:wrap;padding:14px 20px}
.logo{color:#fff;text-decoration:none;font-weight:800;font-size:1.25rem;display:flex;align-items:center;gap:10px}
.logo-img{border-radius:8px;display:block;flex:none}
.main-nav{display:flex;gap:18px;flex-wrap:wrap}
.main-nav a{color:#fff;text-decoration:none;font-weight:600;font-size:.95rem}
.main-nav a[aria-current="page"]{text-decoration:underline;text-underline-offset:4px}
.hero{padding:44px 0 8px}
.hero h1{font-size:2.1rem;line-height:1.2;margin:0 0 12px}
.hero p.lede{font-size:1.12rem;max-width:720px;margin:0 0 18px}
.kicker{color:#795548;font-weight:800;text-transform:uppercase;letter-spacing:.08em;font-size:.8rem}
.search-box{display:flex;gap:10px;max-width:560px;margin:18px 0 6px}
.search-box input{flex:1;padding:12px 14px;border:2px solid #795548;border-radius:8px;font-size:1rem}
.search-results{max-width:560px;margin:0 0 10px}
.search-results a{display:block;padding:10px 12px;border:1px solid #e3d9d4;border-top:none;text-decoration:none;color:#1a1a1a;background:#fff}
.search-results a:first-child{border-top:1px solid #e3d9d4}
.search-results a strong{color:#795548}
.quick-links{display:flex;gap:12px;flex-wrap:wrap;margin:22px 0 8px}
.quick-links a{background:#795548;color:#fff;text-decoration:none;font-weight:700;padding:12px 18px;border-radius:8px}
.quick-links a.alt{background:#fff;color:#795548;border:2px solid #795548}
h2.sec{font-size:1.45rem;margin:34px 0 14px}
.post-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin-bottom:10px}
.post-card{border:1px solid #e3d9d4;border-radius:10px;padding:18px;text-decoration:none;color:#1a1a1a;display:block;background:#fff}
.post-card:hover{border-color:#795548}
.post-card .cat{color:#795548;font-weight:800;font-size:.78rem;text-transform:uppercase;letter-spacing:.06em}
.post-card h3{margin:8px 0;font-size:1.12rem;line-height:1.35}
.post-card p{margin:0 0 10px;font-size:.95rem}
.post-card .meta{font-size:.82rem;color:#666}
.post-card a.card-link{text-decoration:none;color:#1a1a1a;display:block}
.save-btn{margin-top:12px;background:#fff;color:#795548;border:2px solid #795548;border-radius:8px;padding:7px 14px;font-weight:700;font-size:.88rem;cursor:pointer}
.save-btn:hover{background:#faf6f3}
.save-btn.is-saved{background:#795548;color:#fff}
.save-btn-article{margin:4px 0 10px}
.hero p.free-line{font-weight:700;color:#795548;margin:0 0 14px}
.saved-list{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin-bottom:10px}
.saved-empty{max-width:720px;font-size:1.05rem}
article.post{max-width:760px}
article.post h1{font-size:1.9rem;line-height:1.25;margin:10px 0}
article.post h2{font-size:1.3rem;margin:28px 0 10px}
article.post .meta{color:#666;font-size:.9rem;margin-bottom:6px}
article.post table{border-collapse:collapse;width:100%;margin:14px 0}
article.post th,article.post td{border:1px solid #d8cbc4;padding:8px 10px;text-align:left;font-size:.95rem}
article.post th{background:#795548;color:#fff}
.notice{border:2px solid #795548;border-radius:8px;padding:12px 16px;margin:18px 0;background:#fff}
.notice strong{color:#795548}
.example{border:1px solid #d8cbc4;border-left:6px solid #795548;border-radius:6px;padding:12px 16px;margin:16px 0}
.example p:first-child{margin-top:0}.example p:last-child{margin-bottom:0}
.source-box{border:1px solid #d8cbc4;border-radius:8px;padding:14px 18px;margin:26px 0;background:#fff}
.source-box h2{font-size:1.05rem;margin:0 0 8px;color:#795548}
.source-box ul{margin:0;padding-left:20px}
.related{margin:30px 0}
.cat-head{padding:34px 0 4px}
.cat-head h1{font-size:1.9rem;margin:6px 0 10px}
.plain{max-width:760px}
.plain h1{font-size:1.9rem}
.related-sites{margin-top:10px}
.related-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:14px;margin:14px 0 4px}
.related-card{display:flex;flex-direction:column;gap:5px;border:1px solid #e3d9d4;border-top:5px solid #795548;border-radius:10px;padding:15px 17px;text-decoration:none;color:#1a1a1a;background:#fff}
.related-card:hover{border-color:#795548}
.related-name{font-weight:800;font-size:1.05rem;color:#795548}
.related-desc{font-size:.92rem;color:#444}
.fleet-directory{margin-top:44px}
.dir-intro{color:#555;font-size:.92rem}
.dir-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:4px 24px}
.dir-group h3{font-size:.95rem;color:#795548;margin:14px 0 4px}
.dir-list{list-style:none;margin:0;padding:0}
.dir-list li{font-size:.9rem;margin:.32em 0;color:#555}
.dir-list a{font-weight:700;color:#795548;text-decoration:none}
.dir-list a:hover{text-decoration:underline}
.site-footer{border-top:3px solid #795548;margin-top:44px;padding:26px 0 34px}
.site-footer p{max-width:820px}
.foot-links a{margin-right:4px}
.foot-note{font-size:.88rem;color:#555}
.notfound{padding:60px 0}
.calc{border:2px solid #795548;border-radius:10px;padding:20px 22px;margin:22px 0;max-width:760px}
.calc h2{margin-top:0}
.calc label{display:block;font-weight:700;margin:14px 0 4px}
.calc input,.calc select{width:100%;max-width:340px;padding:10px 12px;border:2px solid #795548;border-radius:8px;font-size:1rem}
.calc .row{display:flex;gap:16px;flex-wrap:wrap}
.calc .row>div{flex:1;min-width:150px}
.calc .result{margin-top:18px;border-left:6px solid #795548;background:#faf6f3;padding:12px 16px;border-radius:6px}
.calc .result .big{font-size:1.5rem;font-weight:800;color:#795548}
.calc .result p{margin:6px 0}
.faq{max-width:760px}
.faq details{border:1px solid #e3d9d4;border-radius:8px;padding:12px 16px;margin:10px 0}
.faq summary{font-weight:700;cursor:pointer;color:#795548}
.faq p{margin:8px 0 2px}
@media (max-width:640px){.hero h1{font-size:1.6rem}article.post h1{font-size:1.5rem}.header-in{gap:14px}}

.ad-slot{margin:22px auto;text-align:center}
.ad-label{display:none;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#666;text-align:center;margin-bottom:6px}
.ad-slot.filled .ad-label{display:block}
@media (max-width:760px){.ad-slot.leader-slot{display:none}}

/* === Design Elevation (kit) — #795548 as field; identity hex unchanged === */
:root{--brand:#795548;--brand-deep:#3E2723;--brand-ink:#5D4037;--tint-1:color-mix(in srgb,var(--brand) 7%,#fff);--tint-2:color-mix(in srgb,var(--brand) 14%,#fff);--line-c:color-mix(in srgb,var(--brand) 18%,#fff);--sh-1:0 1px 2px rgba(62,39,35,.06),0 10px 30px -12px rgba(62,39,35,.18);--sh-2:0 2px 4px rgba(62,39,35,.08),0 24px 48px -16px rgba(62,39,35,.28);--r-s:10px;--r-m:14px;--r-l:20px;--r-pill:999px}
body{font-family:'Inter',-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;font-size:16.5px}
.wrap{max-width:1180px;padding:0 24px}
h2.sec{font-size:clamp(1.7rem,3.2vw,2.4rem);letter-spacing:-.02em;line-height:1.15;margin:clamp(40px,6vw,64px) 0 14px}
.eyebrow{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.14em;color:var(--brand-ink);margin:0 0 10px}
.eyebrow.on-deep{color:#D7CCC8}
.hero{background:linear-gradient(168deg,#5D4037,var(--brand-deep) 62%,#261512);color:#fff;padding:clamp(56px,8vw,88px) 0 clamp(48px,6vw,64px)}
.hero h1{color:#fff;font-size:clamp(2.5rem,5.2vw,3.9rem);line-height:1.05;letter-spacing:-.025em;max-width:900px}
.hero .kicker{color:#D7CCC8;font-size:12px;letter-spacing:.14em}
.hero p.lede{color:#EFE7E3;font-size:1.2rem;line-height:1.55}
.hero p.free-line{color:#D7CCC8}
.hero .search-box input{border:none;border-radius:var(--r-s);box-shadow:var(--sh-2)}
.hero .quick-links a{background:#fff;color:var(--brand-deep);border-radius:var(--r-pill);box-shadow:var(--sh-1)}
.hero .quick-links a.alt{background:transparent;color:#fff;border:2px solid #fff}
.post-card{border:1px solid var(--line-c);border-radius:var(--r-m);padding:24px;box-shadow:var(--sh-1)}
.post-card:hover{border-color:var(--brand);box-shadow:var(--sh-2)}
.related-card{border:1px solid var(--line-c);border-top:none;border-radius:var(--r-m);padding:20px;box-shadow:var(--sh-1)}
.related-card:hover{border-color:var(--brand);box-shadow:var(--sh-2)}
.save-btn{border-radius:var(--r-pill);padding:8px 16px;transition:all .18s}
.save-btn:hover{transform:translateY(-1px)}
.rules-band{background:var(--tint-1);border-radius:var(--r-l);padding:28px 32px;margin-top:clamp(40px,6vw,64px)}
.rules-band h2.sec{margin-top:0}
.cat-head{background:var(--tint-1);border-radius:var(--r-l);padding:28px 32px;margin-top:24px}
.cat-head h1{font-size:clamp(1.9rem,3.4vw,2.4rem);letter-spacing:-.02em}
article.post h1{font-size:clamp(1.9rem,3.4vw,2.4rem);letter-spacing:-.02em;line-height:1.15}
.notice,.example,.source-box,.calc{border-radius:var(--r-m)}
.calc{box-shadow:var(--sh-1)}
.faq details{border-radius:var(--r-m)}
.closing-band{background:linear-gradient(168deg,#5D4037,var(--brand-deep) 65%,#261512);color:#fff;padding:clamp(56px,9vw,88px) 0;margin-top:56px}
.closing-band h2{color:#fff;font-size:clamp(1.7rem,3.2vw,2.4rem);letter-spacing:-.02em;line-height:1.15;margin:.1em 0 .35em}
.closing-band p{color:#EFE7E3;max-width:760px}
.closing-band .fine{color:#D7CCC8;font-size:.9rem}
.closing-cta{display:inline-block;background:#fff;color:var(--brand-deep);font-weight:700;text-decoration:none;padding:13px 26px;border-radius:var(--r-pill);box-shadow:var(--sh-1);margin-top:10px}
.closing-cta:hover{transform:translateY(-1px)}
.site-footer{border-top:none;margin-top:0}

/* === Pass 2 refinement (8 Dec) — focus/selection/motion, form font, card motion === */
::selection{background:var(--tint-2);color:var(--brand-ink)}
:focus-visible{outline:3px solid var(--brand-ink);outline-offset:2px;border-radius:4px}
.site-header :focus-visible,.hero :focus-visible,.closing-band :focus-visible{outline-color:#fff}
button,input,select,textarea{font:inherit}
h1,h2.sec,.closing-band h2{text-wrap:balance}
.post-card,.related-card{transition:box-shadow .18s ease,border-color .18s ease,transform .18s ease}
.post-card:hover,.related-card:hover{transform:translateY(-1px)}
.calc .result .big,.post-card .meta,article.post .meta{font-variant-numeric:tabular-nums}
@media (max-width:640px){article.post table{display:block;overflow-x:auto}article.post th,article.post td{padding:7px 8px;font-size:.9rem}.calc{padding:18px}.rules-band,.cat-head{padding:22px 20px}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}.post-card:hover,.related-card:hover,.save-btn:hover,.closing-cta:hover{transform:none}}

/* === Rebuild 16 Dec batch7a — subject-first, white canvas, hard colour #795548, 'IBM Plex Sans' === */
:root{--rb-brand:#795548;--rb-deep:#3E2723;--rb-ink:#241A16;--rb-soft:#EFEBE9}
body{font-family:'IBM Plex Sans',system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;background:#fff;color:var(--rb-ink)}
h1,h2,h3,.logo{font-family:'IBM Plex Sans',system-ui,sans-serif;letter-spacing:-.015em}
.site-header{background:#fff;color:var(--rb-ink);border-bottom:3px solid var(--rb-brand);box-shadow:none}
.site-header .logo{color:var(--rb-ink)}
.main-nav a{color:var(--rb-ink);font-weight:600;border-radius:8px}
.main-nav a:hover{background:var(--rb-soft)}
.main-nav a[aria-current="page"]{background:var(--rb-brand);color:#fff;text-decoration:none}
.hero,.hero-band{background-color:#fff;background-image:repeating-linear-gradient(transparent,transparent 31px,#79554822 32px);color:var(--rb-ink);padding:clamp(26px,4.5vw,48px) 0 clamp(22px,4vw,40px);border-bottom:3px solid var(--rb-brand)}
.hero-band{padding-left:max(24px,calc(50vw - 566px));padding-right:max(24px,calc(50vw - 566px))}
.hero h1,.hero-band h1{color:var(--rb-ink);font-size:clamp(2.05rem,4.6vw,3.35rem);line-height:1.07;font-weight:800;max-width:19em;margin:.15em 0 .35em}
.hero h1 .hl,.hero-band h1 .hl,.hero-band h1 .h1-accent{color:var(--rb-brand);background:none;padding:0}
.hero .lede,.hero-band .lede,.hero p.lede{color:#3d4652;font-size:1.13rem;line-height:1.55;max-width:46em}
.hero-kicker,.kicker,.eyebrow,.eyebrow.on-deep,.eyebrow-on-deep{text-transform:none;letter-spacing:0;font-size:.98rem;font-weight:700;color:var(--rb-brand);margin:0 0 8px}
.hero-kicker::before,.kicker::before,.eyebrow::before{content:"";display:inline-block;width:11px;height:11px;background:var(--rb-brand);margin-right:9px;border-radius:2px}
.hero-free,.hero-band .hero-free,.hero p.free-line,.free-line{color:var(--rb-brand);font-weight:700}
.hero-note{color:#5a6470}
.band,.band-section{padding:clamp(34px,5vw,56px) 0}
.band-tint{background:var(--rb-soft);padding:clamp(34px,5vw,56px) 0;margin-top:clamp(28px,4vw,44px)}
.post-card,.related-card,.sister-card,.card{border:2px solid var(--rb-ink);border-radius:10px;box-shadow:4px 4px 0 var(--rb-soft);background:#fff;transition:transform .16s ease,box-shadow .16s ease}
.post-card:hover,.related-card:hover,.sister-card:hover,.card:hover{border-color:var(--rb-ink);transform:translate(-1px,-1px);box-shadow:6px 6px 0 var(--rb-brand)}
.step,.faq-item{border:2px solid var(--rb-ink);border-radius:10px;box-shadow:4px 4px 0 var(--rb-soft);background:#fff}
.closing-band{background:var(--rb-deep);background-image:none;color:#fff;padding:clamp(38px,6vw,60px) 0;margin-top:44px}
.closing-cta,.btn,.btn-primary{border-radius:8px;font-weight:700}
.closing-cta{background:#fff;color:var(--rb-deep);box-shadow:4px 4px 0 rgba(0,0,0,.35)}
.save-btn{border:2px solid var(--rb-brand);color:var(--rb-brand);border-radius:8px;background:#fff}
.save-btn.is-saved{background:var(--rb-brand);color:#fff}
input,select,textarea{font:inherit}
input:focus,select:focus,textarea:focus{outline:3px solid var(--rb-soft);border-color:var(--rb-brand)}
.site-footer{border-top:3px solid var(--rb-brand);background:#fff}
.ad-slot{margin:26px auto;text-align:center;max-width:1100px}
.ad-label{display:none;font-size:11px;color:#666;text-align:center;margin-bottom:6px}
.ad-slot.filled .ad-label{display:block}
@media (max-width:760px){.ad-slot.leader-slot{display:none}}
@media (max-width:700px){
  .header-in{flex-wrap:nowrap;gap:10px;padding-top:10px;padding-bottom:10px}
  .logo{font-size:1.02rem;white-space:nowrap}
  .main-nav{flex-wrap:nowrap;overflow-x:auto;margin-left:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch}
  .main-nav::-webkit-scrollbar{display:none}
  .main-nav a{white-space:nowrap;padding:7px 9px;font-size:.92rem}
  .hero h1,.hero-band h1{font-size:2rem}
}
@keyframes rb-rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.hero .wrap>*,.hero-band>*{animation:rb-rise .55s ease both}
.hero .wrap>*:nth-child(2),.hero-band>*:nth-child(2){animation-delay:.07s}
.hero .wrap>*:nth-child(3),.hero-band>*:nth-child(3){animation-delay:.14s}
.hero .wrap>*:nth-child(4),.hero-band>*:nth-child(4){animation-delay:.21s}
@media (prefers-reduced-motion:reduce){.hero .wrap>*,.hero-band>*{animation:none}.post-card:hover,.related-card:hover{transform:none}}

.hero .search-box input{border:2px solid var(--rb-ink);border-radius:8px;box-shadow:none}
.hero .quick-links a{background:#fff;color:var(--rb-ink);border:2px solid var(--rb-ink);border-radius:8px;box-shadow:3px 3px 0 var(--rb-soft);font-weight:700}
.hero .quick-links a.alt{background:var(--rb-brand);color:#fff;border-color:var(--rb-brand)}
.rules-band{background:#fff;border:2px solid var(--rb-ink);border-left:8px solid var(--rb-brand);border-radius:10px;box-shadow:6px 6px 0 var(--rb-soft)}
.calc,.result{font-variant-numeric:tabular-nums}
.cat{text-transform:none;letter-spacing:0}


/* batch7a polish: on-white contrast for former on-deep text */
.hero .kicker,.hero-band .kicker,.hero .hero-kicker{color:var(--rb-brand)}
.hero-band .free-line,.hero-band .hero-free,.free-line strong{color:var(--rb-ink)}
.hero-band .hero-free strong{color:var(--rb-brand)}
.stat .lab,.proof-note,.hero-band .proof-note{color:#4a4238}
@media (max-width:700px){.header-in{flex-direction:row;align-items:center}}
.qa10{max-width:860px;margin:2.5rem 0;padding:1.4rem 1.2rem;border:2px solid var(--rb-ink);border-radius:12px;background:#fff;box-shadow:5px 5px 0 var(--rb-soft)}
.qa10 h2{margin-top:0}.qa10 h3{margin:1.1rem 0 .3rem}.qa10 p{line-height:1.65}
.qa10 .links{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem}
.qa10 .links a{border:2px solid var(--rb-brand);color:var(--rb-brand);border-radius:999px;padding:.35rem .8rem;text-decoration:none;font-weight:700}
.trust-strip{font-weight:700;color:var(--rb-brand);margin:14px 0}
.picker{border:2px solid var(--rb-ink);border-radius:12px;padding:20px 22px;margin:22px 0;box-shadow:5px 5px 0 var(--rb-soft);max-width:760px}
.picker label{display:block;font-weight:700;margin:14px 0 4px}
.picker select,.picker input{width:100%;max-width:420px;padding:10px 12px;border:2px solid var(--rb-brand);border-radius:8px;font-size:1rem;background:#fff}
.picker .verdict{margin-top:18px;border-left:6px solid var(--rb-brand);background:#faf6f3;padding:12px 16px;border-radius:6px}
.picker .verdict .big{font-size:1.35rem;font-weight:800;color:var(--rb-brand)}
.copy-btn{margin-top:12px;background:#fff;color:var(--rb-brand);border:2px solid var(--rb-brand);border-radius:8px;padding:8px 16px;font-weight:700;cursor:pointer}
.copy-btn:hover{background:#faf6f3}
.tbl-wrap{overflow-x:auto}
[lang="ur"]{font-family:"Noto Nastaliq Urdu","Urdu Typesetting",system-ui,sans-serif;line-height:2}
"""

# ---------------------------------------------------------------- posts
# body is HTML. Every post: headings, a checked-on line, a source box.
POSTS = [
 dict(
  slug="saudi-end-of-service-award-worked-example",
  title="Saudi end-of-service award: half a month, then a full month — a worked example",
  desc="Saudi Labour Law Article 84: half a month's wage for each of the first five years, a full month for every year after. A worked example on an illustrative SAR 2,000 wage, step by step.",
  category="saudi-arabia",
  law="Saudi Labour Law, Article 84",
  read="6 min read",
  body="""
<p>When a job in Saudi Arabia ends, the single biggest payment most workers are owed is the end-of-service award. It is not a gift and it is not a bonus for good behaviour. It is a legal entitlement written into Article 84 of the Saudi Labour Law, and it builds up quietly with every year you work. This post explains the rule in plain English and then works a full example, riyal by riyal, so you can check your own settlement sheet against it.</p>
<h2>The Article 84 rule</h2>
<p>Article 84 says that when the work relationship ends, the employer must pay the worker an end-of-service award calculated like this:</p>
<ul>
<li><strong>Half a month's wage</strong> for each of the first five years of service.</li>
<li><strong>One full month's wage</strong> for each year after the fifth.</li>
<li>The award is calculated on the worker's <strong>last wage</strong>.</li>
<li><strong>Part of a year counts in proportion</strong> — seven months of a year earns seven-twelfths of that year's share.</li>
</ul>
<p>Two points catch people out. First, the higher rate does not rewrite the early years: the first five years always earn half a month each, even if you stay twenty years. Second, "wage" in the Saudi Labour Law means the actual wage — your basic pay plus the fixed allowances that are part of your wage — not the basic salary alone. That is the opposite of the UAE system, which we cover in our post on <a href="/posts/uae-gratuity-basic-salary-only/">UAE gratuity on basic salary only</a>. If your Saudi settlement sheet uses basic salary only, ask — in writing — which wage figure was used and why.</p>
<h2>A worked example</h2>
<div class="example">
<p><strong>Illustrative example only — not a real person's case.</strong> Say your last wage is SAR 2,000 a month and you worked for the same employer for 8 years, and the employer ends the contract (so no resignation reduction applies).</p>
<p>First five years: 5 × half a month = 5 × SAR 1,000 = <strong>SAR 5,000</strong>.</p>
<p>Years six, seven and eight: 3 × one month = 3 × SAR 2,000 = <strong>SAR 6,000</strong>.</p>
<p>Total end-of-service award: SAR 5,000 + SAR 6,000 = <strong>SAR 11,000</strong>.</p>
</div>
<p>Notice what the award is in "months of wage": two and a half months for the first five years, plus three months for the next three years — five and a half months of wage in total. If your own years and wage are different, the same two lines of arithmetic work for you: multiply your years up to five by half your monthly wage, then add one full monthly wage for every year beyond five.</p>
<h2>Part-years count too</h2>
<p>Article 84 also says the worker is entitled to the award "for the portions of the year in proportion to the time spent on the job". So if, on the same illustrative SAR 2,000 wage, you worked 3 years and 6 months, your award is 3.5 × SAR 1,000 = <strong>SAR 3,500</strong> — the half-year is not rounded away. When you check a settlement, count your service from your actual start date to your actual last day, including the fractions.</p>
<h2>When the full award is not paid</h2>
<p>The full Article 84 figure is what you receive when the employer ends the contract or a fixed-term contract simply expires. If <em>you</em> resign, Article 85 cuts the award down by fractions that depend on your length of service — nothing at all under two years, one-third, two-thirds, or the full award at ten years. That is a large amount of money riding on timing, and we work those numbers in full in <a href="/posts/resigning-in-saudi-arabia-article-85-fractions/">Resigning in Saudi at 2, 5 and 10 years</a>. There are also cases where the award is lost entirely — for example dismissal for the serious misconduct listed in Article 80 — and special cases under Article 87 where a resigning worker still receives the full award. Those are fact-specific; if either is being used against you, get advice before you sign anything.</p>
<h2>Checking your settlement sheet</h2>
<ul>
<li>Confirm the <strong>last wage</strong> figure used, and whether allowances were included.</li>
<li>Confirm your <strong>start date and last working day</strong> — a few weeks either way changes the part-year share.</li>
<li>Re-run the two-line calculation yourself. It takes two minutes.</li>
<li>Ask for any difference to be explained <strong>in writing</strong>, line by line.</li>
<li>Keep your contract, payslips and the settlement sheet together. They are your evidence if there is a dispute later.</li>
</ul>
<p>Before you travel home, run through our <a href="/posts/gulf-final-exit-master-checklist/">Gulf final-exit master checklist</a> so the award is settled alongside your documents, your ticket and your exit paperwork — not left behind.</p>
""",
  sources=[
    "Saudi Labour Law (Royal Decree No. M/51), Article 84 — official English text published by the Ministry of Human Resources and Social Development (HRSD), hrsd.gov.sa.",
    "Ministry of Human Resources and Social Development (HRSD), Saudi Arabia — hrsd.gov.sa; call centre 19911.",
  ]),

 dict(
  slug="resigning-in-saudi-arabia-article-85-fractions",
  title="Resigning in Saudi at 2, 5 and 10 years: nothing, a third, two-thirds, or all of it",
  desc="Saudi Labour Law Article 85 cuts the end-of-service award when you resign: nothing under 2 years, one-third from 2 to 5, two-thirds after 5, the full award at 10. Worked examples and the 5-year boundary trap.",
  category="saudi-arabia",
  law="Saudi Labour Law, Article 85",
  read="6 min read",
  body="""
<p>Resigning feels like a personal decision. In Saudi Arabia it is also a financial one, because the date you hand in your resignation decides what fraction of your end-of-service award you keep. Article 85 of the Saudi Labour Law sets the fractions, and the steps between them are steep: resign a few weeks too early and you can lose a third of everything you built up. This post sets out the bands, works the numbers, and flags the boundary that catches the most people.</p>
<h2>The Article 85 fractions</h2>
<p>First, work out your full award under Article 84 — half a month's last wage for each of the first five years, one month's wage for each year after (see our <a href="/posts/saudi-end-of-service-award-worked-example/">worked example of the Article 84 award</a>). Then, if the job ends because you resigned, Article 85 applies this fraction to it:</p>
<table>
<tr><th>Continuous service when you resign</th><th>You receive</th></tr>
<tr><td>Less than 2 years</td><td>Nothing</td></tr>
<tr><td>2 years up to and including 5 years</td><td>One-third of the award</td></tr>
<tr><td>More than 5 years, less than 10 years</td><td>Two-thirds of the award</td></tr>
<tr><td>10 years or more</td><td>The full award</td></tr>
</table>
<h2>The 5-year boundary trap</h2>
<p>Read the second and third rows again. The law gives one-third after "not less than two consecutive years and not more than five years", and two-thirds only when service is "in excess of five years". That means at <strong>exactly five years</strong> you are still in the one-third band. The two-thirds band starts the day <em>after</em> your fifth anniversary. Workers regularly assume five years means two-thirds; on a long-service award that misunderstanding is worth a great deal of money. The same care applies at the bottom: at exactly two years you qualify for one-third — at one year and eleven months, you qualify for nothing.</p>
<h2>Worked examples</h2>
<div class="example">
<p><strong>Illustrative examples only — not real cases.</strong> Say your last wage is SAR 3,000 a month.</p>
<p><strong>Resigning after 18 months:</strong> your full Article 84 award would be 1.5 × SAR 1,500 = SAR 2,250 — but under two years, Article 85 pays <strong>nothing</strong>. You receive SAR 0.</p>
<p><strong>Resigning after 3 years:</strong> full award = 3 × SAR 1,500 = SAR 4,500. One-third = <strong>SAR 1,500</strong>.</p>
<p><strong>Resigning after 7 years:</strong> full award = (5 × SAR 1,500) + (2 × SAR 3,000) = SAR 7,500 + SAR 6,000 = SAR 13,500. Two-thirds = <strong>SAR 9,000</strong>.</p>
<p><strong>Resigning after 10 years:</strong> full award = (5 × SAR 1,500) + (5 × SAR 3,000) = SAR 7,500 + SAR 15,000 = SAR 22,500. At ten years Article 85 pays the <strong>full SAR 22,500</strong>.</p>
</div>
<p>Look at the jump between the 7-year and 10-year lines, and between resigning at 18 months and at 2 years. The lesson is not "never resign" — sometimes you must — but "resign on the right side of an anniversary when you possibly can". A resignation dated a month before your second, fifth or tenth anniversary can cost you thousands of riyals that one more month would have kept.</p>
<h2>Resignation is not the only way a job ends</h2>
<p>The Article 85 fractions apply when the relationship ends <em>because of your resignation</em>. If the employer ends the contract, or a fixed-term contract reaches its end and simply expires, the full Article 84 award is the starting point instead. How your leaving is recorded — resignation, termination, expiry — is therefore worth checking on your paperwork, and worth querying in writing if the record does not match what actually happened. Article 87 also restores the full award in a small number of special cases even where the worker resigns; if you left because circumstances forced your hand, ask whether Article 87 is being considered before you accept a reduced figure.</p>
<h2>Before you hand in the letter</h2>
<ul>
<li>Count your service from your contract start date — which anniversary are you near?</li>
<li>Work out your full Article 84 award, then apply the Article 85 fraction. Know your number before the meeting.</li>
<li>Serve the notice your contract and the law require, and keep a copy of your resignation letter with its date.</li>
<li>Ask for the final settlement calculation in writing, and check which article the employer says applies.</li>
<li>If the fraction looks wrong, query it in writing first — many errors are arithmetic, not intent.</li>
</ul>
<p>Resigning is one step in a longer exit. Our <a href="/posts/gulf-final-exit-master-checklist/">Gulf final-exit master checklist</a> puts it in sequence with your documents, your dues and your flight home.</p>
""",
  sources=[
    "Saudi Labour Law (Royal Decree No. M/51), Articles 84, 85 and 87 — official English text published by the Ministry of Human Resources and Social Development (HRSD), hrsd.gov.sa.",
    "Ministry of Human Resources and Social Development (HRSD), Saudi Arabia — hrsd.gov.sa; call centre 19911.",
  ]),

 dict(
  slug="uae-gratuity-basic-salary-only",
  title="UAE gratuity is on basic salary only: why total-salary maths is wrong",
  desc="UAE Federal Decree-Law 33/2021 Article 51: gratuity is 21 days of BASIC salary per year for the first five years and 30 days after — allowances never count. Worked example showing why total-salary maths doubles the answer.",
  category="uae",
  law="UAE Federal Decree-Law No. 33 of 2021, Article 51",
  read="6 min read",
  body="""
<p>Almost every argument about UAE gratuity starts with the same mistake. A worker adds up the full monthly package — basic salary plus housing, transport and other allowances — and calculates the end-of-service gratuity on that total. The employer calculates it on the basic salary alone. The two answers can differ by half, and the employer is the one following the law. Article 51 of Federal Decree-Law No. 33 of 2021 is clear: gratuity runs on the <strong>basic wage</strong>, and allowances are not part of it.</p>
<h2>The Article 51 rule</h2>
<p>A foreign worker in the UAE private sector who has completed at least one year of continuous service is entitled to end-of-service gratuity calculated on the last basic wage:</p>
<ul>
<li><strong>21 days of basic salary</strong> for each of the first five years of service.</li>
<li><strong>30 days of basic salary</strong> for each year after the fifth.</li>
<li>Part of a year is paid <strong>in proportion</strong>, once the first full year is complete.</li>
<li>The total gratuity is <strong>capped at two years' wage</strong>.</li>
</ul>
<p>The law defines the basic wage as the wage stated in the contract <em>without</em> allowances — housing, transport, utilities, schooling and benefits in kind are all outside it. The daily rate is worked from a 30-day month: monthly basic salary divided by 30. And one change in the current law surprises workers who remember the old system: since Federal Decree-Law No. 33 of 2021 took effect on 2 February 2022, resigning no longer reduces your gratuity. The old resignation fractions were abolished — the entitlement depends on length of service and basic salary, not on who ended the contract.</p>
<h2>A worked example — and the wrong one next to it</h2>
<div class="example">
<p><strong>Illustrative example only — not a real person's case.</strong> Say your total salary is AED 4,000 a month, made up of a basic salary of AED 2,000 plus AED 2,000 of allowances, and you have completed 6 years of service.</p>
<p>Daily basic rate: AED 2,000 ÷ 30 = AED 66.67.</p>
<p>First five years: 5 × 21 days = 105 days × AED 66.67 = <strong>AED 7,000</strong>.</p>
<p>Sixth year: 30 days × AED 66.67 = <strong>AED 2,000</strong>.</p>
<p><strong>Correct gratuity: AED 9,000.</strong></p>
<p>The total-salary mistake: daily rate AED 4,000 ÷ 30 = AED 133.33; 105 days = AED 14,000, plus 30 days = AED 4,000 — a wrong answer of AED 18,000, exactly double.</p>
</div>
<p>Neither figure is a trick. The law simply answers a narrower question than most workers ask: not "what was I paid each month?" but "what was my basic wage?" If your contract splits your pay 50/50 between basic and allowances — a very common structure — your gratuity will always look roughly half of what total-salary maths suggests.</p>
<h2>Why the basic figure on your contract matters so much</h2>
<p>Because gratuity, and several other entitlements, key off the basic wage, the split written into your contract on day one decides money you will not see for years. Two jobs offering the same AED 4,000 total are not equal if one is AED 2,400 basic and the other is AED 1,600 basic. When you are offered a contract or a renewal, read the basic salary line before the total line — and if a pay rise is given entirely as "allowances", understand that your gratuity has not moved at all. Equally, a promotion in your final year revalues the whole accrual, because the calculation uses your <em>last</em> basic wage for every year.</p>
<h2>One exception to know: DIFC and ADGM</h2>
<p>The Article 51 system described here is the federal private-sector system. The financial free zones run their own employment regimes: in the DIFC, gratuity was replaced by the DEWS workplace savings scheme, and ADGM has its own rules. If your employer is based in one of those zones, do not apply this post's maths to your contract — check the zone's own regime first.</p>
<h2>Checking your own figure</h2>
<ul>
<li>Find the <strong>basic salary</strong> on your contract or latest payslip — not the total.</li>
<li>Divide by 30 for the daily rate.</li>
<li>Multiply by 21 for each of the first five years, and by 30 for each year after.</li>
<li>Add the part-year in proportion, and check the two-years'-wage cap.</li>
<li>Compare with the settlement sheet, and query any difference in writing.</li>
</ul>
<p>Gratuity is only one line of your final dues, and all of it must be paid within 14 days of your contract ending. If that deadline is slipping, read <a href="/posts/uae-final-dues-14-days-late/">Final dues within 14 days (UAE): what to do when they are late</a>. And if you are planning the whole exit, start with the <a href="/posts/gulf-final-exit-master-checklist/">Gulf final-exit master checklist</a>.</p>
""",
  sources=[
    "UAE Federal Decree-Law No. 33 of 2021 on the Regulation of Labour Relations, Article 51 — official text via the UAE Legislation portal and u.ae.",
    "The Official Portal of the UAE Government (u.ae) — 'End of service benefits for workers in the private sector'.",
    "Ministry of Human Resources and Emiratisation (MOHRE) — mohre.gov.ae.",
  ]),

 dict(
  slug="uae-final-dues-14-days-late",
  title="Final dues within 14 days (UAE): what to do when they are late",
  desc="UAE Federal Decree-Law 33/2021 Article 53: your employer must pay all wages and end-of-service entitlements within 14 days of the contract ending. What counts as final dues, and the steps to take when day 14 passes.",
  category="uae",
  law="UAE Federal Decree-Law No. 33 of 2021, Article 53",
  read="6 min read",
  body="""
<p>Your contract has ended. Your visa is being cancelled, your room is packed, and the money — your last salary, your gratuity, the value of the leave you never took — is "being processed". In the UAE there is a legal clock on that processing, and it is short. Article 53 of Federal Decree-Law No. 33 of 2021 requires the employer to pay the worker's wages and <em>all</em> entitlements within <strong>14 days of the contract's expiry</strong>. This post explains what the deadline covers and the order of steps to take when it is missed.</p>
<h2>What "final dues" includes</h2>
<p>The 14-day duty is not limited to gratuity. It covers everything the employment relationship still owes you, which typically means:</p>
<ul>
<li>Salary up to your last working day.</li>
<li>End-of-service gratuity under Article 51 — calculated on basic salary only, as we explain in <a href="/posts/uae-gratuity-basic-salary-only/">UAE gratuity is on basic salary only</a>.</li>
<li>Payment for accrued but untaken annual leave.</li>
<li>Any agreed repatriation cost or ticket entitlement under your contract and the law.</li>
<li>Less any lawful deductions — which should be itemised, not bundled into a single unexplained figure.</li>
</ul>
<p>Before the clock even starts, do the arithmetic yourself. A worker who arrives at the settlement meeting already knowing their gratuity figure, their leave balance and their last pay date is in a far stronger position than one seeing the numbers for the first time on the employer's sheet.</p>
<h2>Day 1 to day 14: the paper trail</h2>
<p>Most late settlements are not refused — they drift. Your job in the first two weeks is to make the drift visible and documented. Put your request for the final settlement calculation <strong>in writing</strong> (email is fine) on or before your last day: the amount you believe is due, line by line, and the date the contract ends. Keep copies of your contract, your last payslips, and any reply. If you are handed a settlement statement, check each line against your own calculation before signing, and if a line is wrong, write the disagreement on the document or in a reply email rather than arguing it verbally and signing anyway. A signature on a "full and final settlement" you did not agree with is much harder to undo than a signature withheld for a day while figures are corrected.</p>
<h2>When day 14 passes</h2>
<p>If the deadline passes without payment, escalate in order:</p>
<ul>
<li><strong>Step 1 — a dated written reminder.</strong> Refer to your earlier message, state the amount outstanding and the date the 14 days expired, and ask for payment or a written explanation. Keep it factual; you are building a record, not winning an argument.</li>
<li><strong>Step 2 — a complaint to MOHRE.</strong> The Ministry of Human Resources and Emiratisation handles labour claims, including unpaid end-of-service dues. You can reach MOHRE through mohre.gov.ae and its official channels. Have your contract, passport and Emirates ID details, and your written trail ready — a documented claim moves faster than a story.</li>
<li><strong>Step 3 — do not let your own status expire while you wait.</strong> Once your residence is cancelled you have a limited grace period to leave or change status, and overstaying accrues daily fines. Check your own position early — our sister site, the <a href="https://uae-fines-hub.pages.dev">UAE Status &amp; Fines Hub</a>, explains overstay fines and how to check your status.</li>
</ul>
<h2>Deductions: itemised, or it did not happen</h2>
<p>Employers may lawfully deduct certain amounts from final dues — a genuine loan balance, for example, or damage the law allows them to charge. What they may not do is present a single reduced total with no breakdown. Every deduction on your settlement sheet should name what it is and the amount. If a deduction appears that you never agreed to and cannot identify, query that line specifically, in writing, before you sign — a vague "miscellaneous" line is where errors and worse like to hide, and it is far easier to challenge before the settlement is closed than months later from another country.</p>
<h2>Two warnings from the Wire desk</h2>
<p>First, do not hand over a signed blank or undated document, and do not sign a receipt saying you received money you have not received. "Sign now, we will transfer today" is the oldest sentence in final settlement. If the transfer is real, it can precede the signature by an hour. Second, keep your claim and your departure planning separate: a genuine dispute about dues does not pause the immigration clock, so if you must leave while a claim is live, make sure your complaint is properly registered and your contact details on it are ones that will still reach you at home.</p>
<p>Late dues are stressful precisely because they collide with everything else in a final exit. The <a href="/posts/gulf-final-exit-master-checklist/">Gulf final-exit master checklist</a> sequences the money, the documents and the departure so each deadline gets met in the right order.</p>
""",
  sources=[
    "UAE Federal Decree-Law No. 33 of 2021 on the Regulation of Labour Relations, Articles 51 and 53 — official text via the UAE Legislation portal and u.ae.",
    "Ministry of Human Resources and Emiratisation (MOHRE) guidance on end-of-service entitlements and the 14-day payment deadline — mohre.gov.ae.",
    "The Official Portal of the UAE Government (u.ae) — 'End of service benefits for workers in the private sector'.",
  ]),

 dict(
  slug="saudi-employer-keeping-passport-fine",
  title="Employer keeping your passport in Saudi: the SAR 5,000 fine rule",
  desc="In Saudi Arabia an employer may not keep your passport, iqama or medical insurance card — the violations table sets a fine of SAR 5,000 per worker. What the rule says, why 'company policy' and consent letters do not change it, and how to get your documents back.",
  category="saudi-arabia",
  law="Saudi Labour Law Implementing Regulations — Table of Violations (Ministerial Decision No. 178743)",
  read="6 min read",
  body="""
<p>"We keep all passports in the office safe. It is company policy." Generations of workers in Saudi Arabia have heard some version of that sentence on their first day. It sounds administrative. It is not: holding a worker's passport is a punishable violation of Saudi labour rules, and the penalty is written down in the government's own table of violations. This post explains the rule, the fine, and the practical steps to get your passport back in your own hands — where it legally belongs.</p>
<h2>The rule</h2>
<p>Saudi rules prohibit the employer from retaining the passport, residence permit (iqama) or medical insurance card of a non-Saudi worker. The prohibition sits in the framework regulating relations between migrant workers and their employers (Council of Ministers Decision No. 166) and in the Implementing Regulations of the Labour Law. The table of violations and penalties approved by Ministerial Decision No. 178743 sets the fine for an employer who retains a worker's passport, iqama or health insurance card at <strong>SAR 5,000 for each worker concerned</strong> — per worker, not per company, so an employer holding fifty passports is not risking one small fine.</p>
<h2>"But I signed a paper agreeing"</h2>
<p>Some employers ask workers to sign a letter consenting to the passport being kept "for safekeeping". In Saudi Arabia that letter does not make the practice lawful: the prohibition is on the employer, and the worker's signature does not convert a violation into a policy. Your passport is your home country's document, issued to you; the iqama is your Saudi residence document. Neither becomes company property because an office safe exists. If you are told the passport is needed for a process — a renewal, a visa step — the document should be returned when that process is done, and you are entitled to ask when that will be, in writing.</p>
<h2>Why it matters beyond principle</h2>
<p>A worker without documents is a worker who cannot easily prove identity, open or operate accounts, travel in an emergency, or leave. Passport retention is also, in practice, the first step in many worse situations: it appears again and again in cases of unpaid wages and forced labour, because a worker who cannot move cannot walk away. That is why the rule is enforced with a fine rather than left as guidance, and why getting your documents back early — before any dispute exists — is the single most protective step in this whole post.</p>
<h2>How to get your passport back</h2>
<ul>
<li><strong>Ask in writing.</strong> A short, polite message: you are requesting the return of your passport (and iqama, if held) and a date for collection. Writing creates the record; a corridor conversation does not.</li>
<li><strong>Escalate inside the company once.</strong> If the direct supervisor refuses, send the same request to HR, again in writing, and mention — factually — that retaining worker documents is a violation under the Labour Law's Implementing Regulations.</li>
<li><strong>Complain to HRSD.</strong> The Ministry of Human Resources and Social Development runs the Qiwa platform for labour services and a call centre on <strong>19911</strong>. A complaint about retained documents is a recognised labour complaint; keep your contract and your written requests ready.</li>
<li><strong>In an emergency, your embassy.</strong> If you need to travel urgently — a death or serious illness at home — your country's embassy or consulate can advise on emergency travel documents. For Pakistani workers, the embassy's community welfare attaché exists for exactly these cases.</li>
</ul>
<h2>A note on the fine figure</h2>
<p>Penalty tables in Saudi Arabia are revised by ministerial decision from time to time, and amounts can be adjusted. The SAR 5,000 per-worker figure is the fine recorded in the violations table approved by Ministerial Decision No. 178743, as summarised by the International Labour Organization. Before relying on the exact amount in a formal dispute, check the current table on hrsd.gov.sa — but do not let uncertainty about the riyal figure blur the clear part: the retention itself is prohibited, full stop.</p>
<p>Documents in hand are step one of any clean departure. The <a href="/posts/gulf-final-exit-master-checklist/">Gulf final-exit master checklist</a> builds the rest of the exit — money, clearances and the journey home — on top of it. And if you are still deciding where to work next, our sister site <a href="https://work-abroad-finder.pages.dev">Work-Abroad Finder</a> lists the official schemes open to your passport.</p>
""",
  sources=[
    "Table of Violations and Penalties to the Implementing Regulations of the Saudi Labour Law, approved by Ministerial Decision No. 178743 (2019) — retention of a worker's passport, iqama or medical insurance card: fine of SAR 5,000 per worker.",
    "International Labour Organization (ILO) — regulatory framework summary on governing migrant workers in Saudi Arabia, ilo.org.",
    "Ministry of Human Resources and Social Development (HRSD), Saudi Arabia — hrsd.gov.sa; call centre 19911; Qiwa platform, qiwa.sa.",
  ]),

 dict(
  slug="saudi-final-settlement-deadline-article-88",
  title="Saudi final settlement deadline: one week, or two if you resigned (Article 88)",
  desc="Saudi Labour Law Article 88: your employer must pay your wage and settle all entitlements within one week of the contract ending — two weeks if you ended the contract. What the deadline covers, when the clock starts, and what to do when it passes.",
  category="saudi-arabia",
  law="Saudi Labour Law, Article 88",
  read="6 min read",
  body="""
<p>UAE workers have a famous deadline: 14 days for final dues, under Article 53. Saudi Arabia has one too — and it is shorter. Article 88 of the Saudi Labour Law gives your employer <strong>one week</strong> from the end of the contract to pay your wage and settle all your entitlements, extended to <strong>two weeks</strong> only when you are the one who ended the contract. Many workers do not know this clock exists, so settlements drift for months while "the paperwork" moves. This post explains the rule, what it covers, and the order of steps when the week runs out.</p>
<h2>The Article 88 rule</h2>
<p>Article 88 says that when a worker's service ends, the employer must pay the wage and settle the worker's entitlements <strong>within a maximum of one week</strong> from the date the contractual relationship ends. Where the worker is the one who ended the contract, the entitlements must be settled in full <strong>within no more than two weeks</strong>. Two details matter. First, one week is the general rule for <em>every</em> ending — employer termination, a fixed-term contract expiring, or an ending by mutual agreement. The two-week period is a single exception, and it applies only when the ending came from you. Second, the clock runs from the end of the contract — not from the day you sign the settlement, not from when an internal clearance finishes. A slow signature does not buy the employer more time.</p>
<h2>What must be settled inside the deadline</h2>
<p>"Entitlements" means everything the job still owes you, not just the headline award:</p>
<ul>
<li>Wages up to your last working day, including any unpaid overtime or allowances due.</li>
<li>The end-of-service award under Articles 84 and 85 — see our <a href="/posts/saudi-end-of-service-award-worked-example/">worked example</a> and the <a href="/posts/resigning-in-saudi-arabia-article-85-fractions/">resignation fractions</a>, or run your own figures in our <a href="/calculators/">Saudi end-of-service calculator</a>.</li>
<li>Pay for annual leave you earned but did not take, under Article 111 — a separate line, explained in <a href="/posts/unused-leave-pay-final-settlement/">Unused leave pay in your final settlement</a>.</li>
<li>Any notice pay owed under Article 76, and any ticket or repatriation entitlement in your contract.</li>
</ul>
<p>Article 88 also allows the employer to deduct from your dues any debt you owe that arose from the work — a genuine loan balance, for example. As in the UAE, a deduction should be a named line with an amount, not a silent reduction of the total. If a line appears that you cannot identify, query that line in writing before you sign.</p>
<h2>When the week passes</h2>
<ul>
<li><strong>Step 1 — a dated written reminder.</strong> State the contract end date, the Article 88 deadline that has passed, and the amount you believe is outstanding, line by line. Keep it factual; you are building the record your next step stands on.</li>
<li><strong>Step 2 — HRSD amicable settlement.</strong> The Ministry of Human Resources and Social Development runs an amicable-settlement route for labour disputes, reachable through its labour e-services and the call centre on <strong>19911</strong>. Most disputes that settle, settle here — an official summons concentrates minds in a way a worker's email cannot.</li>
<li><strong>Step 3 — the labour court.</strong> If amicable settlement fails, the claim goes to the labour court. Do not let this drift: under Article 234 of the Labour Law, a claim for a right under the law is generally not accepted more than <strong>12 months</strong> after the employment relationship ended, unless the court accepts an excuse or the other side acknowledges the right.</li>
</ul>
<h2>The trap: signing the release too early</h2>
<p>Workers are often handed a "full and final settlement" release to sign before the money arrives, on the promise that payment follows. Two protections exist. The Article 88 deadline runs from the end of the contract regardless of when — or whether — you sign, so a signature cannot lawfully push your payment date later. And under Article 8 of the Labour Law, a release or settlement of your legal rights given <em>while the contract is still running</em> is void unless it is more favourable to you. Neither protection is a reason to sign carelessly: never sign a receipt for money you have not received, and never sign a blank or undated document. If the transfer is real, it can arrive before the signature.</p>
<h2>Saudi and UAE deadlines, side by side</h2>
<table>
<tr><th></th><th>Saudi Arabia</th><th>UAE</th></tr>
<tr><td>Payment deadline</td><td>1 week; 2 weeks if the worker ended the contract (Art. 88)</td><td>14 days from the contract's end (Art. 53)</td></tr>
<tr><td>Covers</td><td>Wage and all entitlements</td><td>Wages and all entitlements</td></tr>
<tr><td>First escalation</td><td>HRSD amicable settlement / 19911</td><td>MOHRE complaint</td></tr>
</table>
<p>The Saudi deadline is the tightest in this table, which makes it the easiest to miss — workers often assume they have a month. You do not. Put the date in your diary on your last day, and work the rest of your departure around it with the <a href="/posts/gulf-final-exit-master-checklist/">Gulf final-exit master checklist</a>.</p>
""",
  sources=[
    "Saudi Labour Law (Royal Decree No. M/51), Articles 8, 84, 85, 88, 111 and 234 — official English text published by the Ministry of Human Resources and Social Development (HRSD), hrsd.gov.sa.",
    "Ministry of Human Resources and Social Development (HRSD), Saudi Arabia — hrsd.gov.sa; amicable settlement of labour disputes via HRSD labour e-services; call centre 19911.",
  ]),

 dict(
  slug="notice-period-pay-saudi-uae-who-owes-whom",
  title="Notice pay: 30, 60 or 90 days — who owes whom in Saudi Arabia and the UAE",
  desc="Notice periods decide real money at the end of a Gulf job. Saudi Arabia: 30 days if you resign, 60 if the employer ends an open-ended contract (Article 75). UAE: 30 to 90 days as your contract says (Article 43). Whoever skips notice pays the wage for it.",
  category="leaving-the-gulf",
  law="Saudi Labour Law Arts 75–76 · UAE Federal Decree-Law No. 33 of 2021, Article 43",
  read="7 min read",
  body="""
<p>Notice is the part of leaving a job that workers treat as a formality and employers treat as a line item. Both are half right. The notice period is a legal obligation with a price tag attached: the side that fails to give it pays the other side the wage for the period that was skipped. The rules differ sharply between Saudi Arabia and the UAE, and since the Saudi amendments that took effect on 19 February 2025, they differ between the two sides of the same contract too. This post sets out both systems, in plain English, with the article for each rule.</p>
<h2>Saudi Arabia: 30 days from you, 60 from the employer</h2>
<p>Under Article 75 of the Saudi Labour Law, as amended in 2025, an open-ended (indefinite-term) contract can be ended by either party for a legitimate reason, with written notice:</p>
<table>
<tr><th>Who ends the contract</th><th>Minimum notice — monthly-paid worker</th></tr>
<tr><td>The worker</td><td>30 days</td></tr>
<tr><td>The employer</td><td>60 days</td></tr>
<tr><td>Workers not paid monthly</td><td>30 days, either side</td></tr>
</table>
<p>A fixed-term contract is different: it ends when its term expires, so there is no notice period to serve — ending it early without a legitimate reason is a compensation question, not a notice question. Notice must be in writing. A resignation is treated as accepted once 30 days pass without a response, and the employer may defer its acceptance by up to 60 days for work reasons, stated in writing.</p>
<h2>The price of skipping notice — Article 76</h2>
<p>Article 76 is the part to memorise: whichever party fails to observe the notice period must pay the other party <strong>an amount equal to the worker's wage for the notice period</strong>, unless the two sides have agreed otherwise. Run the numbers on an illustrative wage of SAR 3,000 a month. If you resign from an open-ended contract and walk out the same day, you owe the employer one month's wage — SAR 3,000 — which will normally be deducted from your final settlement. If the employer ends your contract and tells you to leave immediately, the employer owes <em>you</em> two months' wage — SAR 6,000 — on top of your end-of-service award. Same article, opposite directions. This is why "just leave tonight" and "clear your desk today" are both expensive sentences.</p>
<p>One more Saudi rule softens employer notice: while you are serving notice given by the employer, you are entitled to one full day a week, or eight hours a week, on full pay to look for another job, provided you tell the employer a day in advance.</p>
<h2>The UAE: your contract picks a number between 30 and 90</h2>
<p>Article 43 of Federal Decree-Law No. 33 of 2021 works differently. Either party may end the contract for a legitimate reason by written notice, and the notice period is the one agreed in your contract — but the law fences it: <strong>not less than 30 days and not more than 90 days</strong>. So a UAE contract can lawfully set 30, 60 or 90 days, and the period must be the same for both parties unless a difference favours the worker. During notice, the contract stays in force, you work if the employer asks, and you are entitled to your <strong>full wage</strong> based on your last wage.</p>
<p>The UAE version of pay in lieu is just as strict. The party that fails to serve the notice period must pay the other a notice-period allowance <strong>equal to the worker's wage for the whole notice period, or the part not served</strong> — and this is due <em>even if no harm was caused</em> by the lack of notice. On an illustrative wage of AED 4,000 with a 60-day notice period in your contract, leaving after 30 days leaves a 30-day shortfall: AED 4,000 owed to the employer, normally netted against your final dues. If the employer ends the contract and waives your notice without your agreement, the same AED 4,000 logic runs in your favour for the unserved part. The two sides can agree to shorten or skip notice — but that agreement should be written, and it cannot be used to strip rights the law gives you.</p>
<h2>Side by side</h2>
<table>
<tr><th></th><th>Saudi Arabia (Arts 75–76)</th><th>UAE (Art. 43)</th></tr>
<tr><td>Worker's notice</td><td>30 days (open-ended)</td><td>As in contract, 30–90 days</td></tr>
<tr><td>Employer's notice</td><td>60 days (monthly-paid, open-ended)</td><td>Same as worker's, unless a difference favours the worker</td></tr>
<tr><td>Skipping notice costs</td><td>The worker's wage for the notice period</td><td>The worker's wage for the period not served — even if no harm resulted</td></tr>
<tr><td>Fixed-term contracts</td><td>End on expiry; no notice period</td><td>Notice rules apply as written in the contract, within the 30–90 day fence</td></tr>
</table>
<h2>Before you count your settlement</h2>
<ul>
<li>Find the notice clause in your actual contract — in the UAE it decides the number; in Saudi Arabia check whether your contract is open-ended or fixed-term.</li>
<li>Give notice in writing, dated, and keep a copy. A verbal resignation starts arguments, not clocks.</li>
<li>If either side wants a shorter notice, get the agreement in writing before the last day, not after.</li>
<li>Check your settlement sheet for a notice-pay line — in either direction — and ask for the calculation in writing if the figure surprises you.</li>
</ul>
<p>Notice pay is one line of the final settlement, alongside the award or gratuity and your <a href="/posts/unused-leave-pay-final-settlement/">unused leave pay</a>. The <a href="/posts/gulf-final-exit-master-checklist/">Gulf final-exit master checklist</a> puts all of them in the order to check them.</p>
""",
  sources=[
    "Saudi Labour Law (Royal Decree No. M/51), Articles 75, 76 and 78, as amended with effect from 19 February 2025 — official English text published by the Ministry of Human Resources and Social Development (HRSD), hrsd.gov.sa.",
    "UAE Federal Decree-Law No. 33 of 2021 on the Regulation of Labour Relations, Article 43 — official text via the UAE Legislation portal and u.ae.",
    "The Official Portal of the UAE Government (u.ae) — 'Terminating employment contracts and arbitrary dismissal' (notice period of 30 to 90 days; notice-period allowance).",
  ]),

 dict(
  slug="unused-leave-pay-final-settlement",
  title="Unused leave pay in your final settlement: Saudi Article 111 and UAE Article 29",
  desc="Leave you earned but never took is cash in your final settlement. Saudi Arabia: Article 111 pays for untaken days plus a part-year share, on your actual wage. UAE: Article 29 pays for unused days on your basic wage. Worked examples for both.",
  category="leaving-the-gulf",
  law="Saudi Labour Law Arts 109 & 111 · UAE Federal Decree-Law No. 33 of 2021, Article 29",
  read="7 min read",
  body="""
<p>Ask a room of Gulf workers what their final settlement contains and most will name the end-of-service award or the gratuity — then stop. The line they forget is the leave balance: days of annual leave earned, never taken, and converted into cash when the job ends. On a long service record it is routinely worth a month of pay or more, and it is the line most often calculated wrong, because the part-year share gets left out. Both Saudi Arabia and the UAE require it to be paid. The articles, the wage each country uses, and the arithmetic are different — here they are side by side.</p>
<h2>Saudi Arabia: Article 111 pays for every untaken day</h2>
<p>The entitlement itself sits in Article 109 of the Saudi Labour Law: at least <strong>21 days</strong> of paid annual leave a year, rising to at least <strong>30 days</strong> once you complete five consecutive years with the same employer. During the job, that leave cannot be waived or swapped for cash — it is rest the law insists you actually get the chance to take. Article 111 is what happens at the end: a worker who leaves before using leave days is entitled to <strong>a wage for the leave days not taken</strong>, and — the part that gets missed — to <strong>leave pay for the portion of the year in proportion to the time spent in it</strong>. Leave mid-year and you are still owed the fraction of that year's leave you had already earned.</p>
<div class="example">
<p><strong>Illustrative example only — not a real person's case.</strong> Your last wage is SAR 6,000 a month, you have 4 years of service (21 leave days a year), 12 unused days carried in your balance, and you leave exactly halfway through your final leave year.</p>
<p>Daily wage: SAR 6,000 ÷ 30 = SAR 200.</p>
<p>Part-year share: 21 days × 6/12 = 10.5 days.</p>
<p>Total days owed: 12 + 10.5 = 22.5 days.</p>
<p>Unused leave pay: 22.5 × SAR 200 = <strong>SAR 4,500</strong> — paid on top of your end-of-service award.</p>
</div>
<p>Two Saudi points to hold on to. The wage used is your actual wage — basic plus the fixed allowances that form part of your wage — not basic alone. And a resignation does not reduce leave pay: Article 85 cuts the end-of-service award, but Article 111 leave pay is owed in full however the job ended. If your settlement shows a reduced leave line "because you resigned", that is an error worth querying in writing.</p>
<h2>The UAE: Article 29 pays on the basic wage</h2>
<p>Article 29 of Federal Decree-Law No. 33 of 2021 sets UAE annual leave at <strong>30 days</strong> a year after one year of service, and two days for each month of service once you pass six months but have not yet completed a year. Article 29(9) covers the exit: a worker who leaves before taking accrued leave is entitled to the wage for those days, with part-year leave paid in proportion — and here is the UAE twist — <strong>calculated according to the basic wage</strong>. The same basic-only rule that governs gratuity under Article 51 governs leave pay on the way out.</p>
<div class="example">
<p><strong>Illustrative example only — not a real person's case.</strong> Your basic salary is AED 2,000 a month (total package AED 4,000 with allowances), and you leave with 15 unused leave days.</p>
<p>Daily rate on basic: AED 2,000 ÷ 30 = AED 66.67.</p>
<p>Unused leave pay: 15 × AED 66.67 = <strong>AED 1,000</strong>.</p>
<p>The total-salary mistake would give AED 2,000 — double, and wrong, for exactly the reason set out in <a href="/posts/uae-gratuity-basic-salary-only/">UAE gratuity is on basic salary only</a>.</p>
</div>
<p>Your employer may not simply freeze your leave forever, either: Article 29 also provides that an employer may not prevent a worker from using accrued annual leave for more than two years. And like every other line of the UAE settlement, leave pay falls under Article 53 — it must be paid within 14 days of the contract ending, as we set out in <a href="/posts/uae-final-dues-14-days-late/">Final dues within 14 days (UAE)</a>.</p>
<h2>Checking the leave line on your settlement sheet</h2>
<ul>
<li><strong>Get your leave balance in writing before your last day</strong> — days earned, days taken, days remaining. Rebuilding it afterwards from memory is where disputes are born.</li>
<li><strong>Add the part-year share yourself.</strong> Entitlement days × months worked in the final year ÷ 12. This is the figure most often missing.</li>
<li><strong>Check the wage basis.</strong> Saudi Arabia: actual wage. UAE: basic wage only. A settlement using the wrong basis is wrong in a predictable direction — check which way yours leans.</li>
<li><strong>Leave pay is separate from the award.</strong> It is not inside your gratuity or end-of-service figure; it should appear as its own line.</li>
<li><strong>Match the days.</strong> Leave taken years ago but never recorded is a common cause of a shrunken balance — payslips and approved leave forms are your evidence.</li>
</ul>
<p>Leave pay rarely makes headlines, but it is real money earned day by day across your whole service. Count it before the settlement meeting, and run the full sequence — award, leave, notice, deadlines — with the <a href="/posts/gulf-final-exit-master-checklist/">Gulf final-exit master checklist</a>.</p>
""",
  sources=[
    "Saudi Labour Law (Royal Decree No. M/51), Articles 109 and 111 — official English text published by the Ministry of Human Resources and Social Development (HRSD), hrsd.gov.sa.",
    "UAE Federal Decree-Law No. 33 of 2021 on the Regulation of Labour Relations, Article 29 (including paragraph 9: payment for untaken leave calculated according to the basic wage) — official text via the UAE Legislation portal and u.ae.",
    "Ministry of Human Resources and Emiratisation (MOHRE) — mohre.gov.ae.",
  ]),

 dict(
  slug="gulf-final-exit-master-checklist",
  title="The Gulf final-exit master checklist",
  desc="Leaving Saudi Arabia or the UAE for good: the full sequence — calculating your end-of-service money, getting your passport back, clearing your dues inside the legal deadlines, and protecting your record for the next job. The Wire desk's pillar checklist.",
  category="leaving-the-gulf",
  law="Saudi Labour Law Arts 84–85 · UAE Federal Decree-Law No. 33 of 2021, Arts 51 & 53",
  read="8 min read",
  body="""
<p>Every year, hundreds of thousands of workers finish a Gulf chapter and fly home. Pakistan's Bureau of Emigration and Overseas Employment (BEOE) registered 762,499 Pakistanis for overseas work in 2025 alone, around 70% of them — 530,256 people — bound for Saudi Arabia. Almost every one of those contracts will one day end, and how it ends decides whether a worker goes home with everything he or she earned, or leaves money, documents and rights scattered across two countries. This checklist is the Wire desk's master sequence for a clean final exit from Saudi Arabia or the UAE. Work it in order.</p>
<h2>Stage 1 — Know your number (start 2–3 months out)</h2>
<ul>
<li><strong>Saudi Arabia:</strong> calculate your end-of-service award under Article 84 — half a month's last wage per year for the first five years, a full month per year after. Our <a href="/posts/saudi-end-of-service-award-worked-example/">worked example</a> shows the arithmetic.</li>
<li><strong>Resigning in Saudi?</strong> Apply the Article 85 fractions before you choose your date — nothing under 2 years, one-third to 5 years, two-thirds after 5, full at 10. Timing your resignation around an anniversary can be worth thousands of riyals; see <a href="/posts/resigning-in-saudi-arabia-article-85-fractions/">the fractions worked in full</a>.</li>
<li><strong>UAE:</strong> calculate gratuity under Article 51 on <strong>basic salary only</strong> — 21 days per year for the first five years, 30 days per year after. If you have been doing the maths on total salary, read <a href="/posts/uae-gratuity-basic-salary-only/">why that doubles the answer</a> before the settlement meeting, not after.</li>
<li>Add the other lines: salary to your last day, untaken leave, any ticket or repatriation entitlement in your contract. Write your expected total down, line by line.</li>
</ul>
<h2>Stage 2 — Documents in your hands</h2>
<ul>
<li><strong>Your passport should be with you, not your employer.</strong> In Saudi Arabia, an employer keeping it faces a fine of SAR 5,000 per worker — see <a href="/posts/saudi-employer-keeping-passport-fine/">the passport fine rule</a>. Ask for it back in writing, early, while relations are good.</li>
<li>Collect copies of everything: contract, payslips, your iqama or Emirates ID, bank details, and any settlement papers. Photograph them and keep a set with family at home.</li>
<li>Check your passport's validity for your travel date, and keep your Protector and BEOE record details from when you were deployed — they matter for your record and for any future overseas job.</li>
</ul>
<h2>Stage 3 — The formal exit</h2>
<ul>
<li><strong>Notice and resignation:</strong> put your resignation or non-renewal in writing, dated, and keep a copy. How your leaving is recorded — resignation, termination, contract expiry — changes the Saudi calculation, so check the record matches the reality.</li>
<li><strong>Saudi Arabia:</strong> a final exit visa is issued through your employer; your contract status and dues should be settled as part of that process. Confirm the exit is final-exit (not exit/re-entry) if you are leaving for good, and confirm the date — you must travel within its validity.</li>
<li><strong>UAE:</strong> your residence visa is cancelled by your sponsor/employer as the job ends. From cancellation, your grace period to leave or change status starts — and overstaying beyond it accrues daily fines. The <a href="https://uae-fines-hub.pages.dev">UAE Status &amp; Fines Hub</a> explains the fine and how to check your own status.</li>
<li>Clear the practical debts: return company property against a signed receipt, close or settle housing, utilities and any loans or cards in your name, and get clearances in writing where an employer or landlord provides them.</li>
</ul>
<h2>Stage 4 — The money, inside the legal deadlines</h2>
<ul>
<li><strong>UAE:</strong> Article 53 gives your employer <strong>14 days from the contract's end</strong> to pay all wages and entitlements. If day 14 passes, follow the escalation in <a href="/posts/uae-final-dues-14-days-late/">Final dues within 14 days: what to do when they are late</a> — written reminder first, then a MOHRE complaint.</li>
<li><strong>Saudi Arabia:</strong> agree the settlement figure against your Stage 1 calculation, and query any difference in writing, line by line.</li>
<li>Never sign a receipt for money not yet received, and never sign a blank or undated settlement. If a transfer is promised "today", it can arrive before the signature.</li>
<li>Decide how the money travels: bank transfer to your home account is traceable; large cash is not. Keep the transfer proof with your Stage 2 documents.</li>
</ul>
<h2>Stage 5 — Home, and the next chapter</h2>
<ul>
<li>Keep your Gulf paperwork for years, not weeks: contracts, settlement sheets and transfer proofs are your evidence for any late dispute and your service record for the next employer.</li>
<li>If you plan to work abroad again, start from official schemes only. Our sister site <a href="https://work-abroad-finder.pages.dev">Work-Abroad Finder</a> maps working-holiday and work schemes by passport, from official sources.</li>
<li>If anything on this checklist went wrong — unpaid dues, a kept passport, a forced signature — write down dates and names while they are fresh, and keep every message. Facts recorded now are what any future complaint stands on.</li>
</ul>
<p>A final exit done well is unglamorous: a number you calculated yourself, documents in your own bag, deadlines met on both sides, and a paper trail that would survive an argument. Do those four things and the Gulf chapter closes the way it should — with everything you earned, earned and in hand.</p>
""",
  sources=[
    "Saudi Labour Law (Royal Decree No. M/51), Articles 84 and 85 — official English text published by HRSD, hrsd.gov.sa.",
    "UAE Federal Decree-Law No. 33 of 2021, Articles 51 and 53 — official text via the UAE Legislation portal and u.ae.",
    "Bureau of Emigration and Overseas Employment (BEOE), Government of Pakistan — overseas employment registration statistics for 2025 (762,499 registered; 530,256 to Saudi Arabia), beoe.gov.pk.",
  ]),
 dict(
  slug="dismissed-or-probation-gratuity-saudi-uae",
  title="Dismissed or still on probation: do you still get gratuity in Saudi Arabia and the UAE?",
  desc="Saudi Article 80 dismissal and probation can mean no end-of-service award at all. In the UAE, dismissal without notice under Article 44 does not remove gratuity. Check your case in the picker.",
  category="leaving-the-gulf",
  law="Saudi Labour Law Arts 80, 84-85, 87 \u00b7 UAE Federal Decree-Law No. 33 of 2021, Arts 44, 45, 51",
  read="7 min read",
  body="""
<p>Most gratuity guides assume a clean ending: the contract expired, or you resigned with notice. Real endings are messier. You were dismissed. You are still on probation. You walked out. This post answers the question those guides skip \u2014 <strong>does the way the job ended kill your gratuity?</strong> In Saudi Arabia it can. In the UAE, under the current law, it usually cannot. Pick your case below, then read the rule behind the verdict.</p>
<div class="picker" id="verdict-picker">
<h2>Check your case in 10 seconds</h2>
<label for="vp-country">Country</label>
<select id="vp-country"><option value="saudi">Saudi Arabia</option><option value="uae">UAE</option></select>
<label for="vp-ending">How did the job end (or how will it end)?</label>
<select id="vp-ending">
<option value="employer">Employer ended it / contract expired</option>
<option value="resign">I resigned (with notice)</option>
<option value="dismissed">Dismissed for serious misconduct</option>
<option value="probation">Ended during probation</option>
<option value="walkout">I left without serving notice</option>
</select>
<label for="vp-years">Years of service (whole years is fine)</label>
<input type="number" id="vp-years" value="3" min="0" step="any">
<div class="verdict" id="vp-out" aria-live="polite"></div>
<button type="button" class="copy-btn" id="vp-copy">Copy this verdict</button>
<p class="trust-strip">Free \u00b7 No sign-up \u00b7 Runs on your device \u00b7 Information, not legal advice</p>
</div>
<h2>Saudi Arabia: dismissal and probation can mean nothing</h2>
<p>Article 80 of the Saudi Labour Law is the hard edge. An employer may terminate <strong>without the end-of-service award, without notice and without compensation</strong> \u2014 but only in the nine cases the article lists, and only after giving you the chance to state your reasons for objecting. The listed cases include assaulting the employer or a superior at work, deliberately failing core duties, disclosing work secrets, forgery to get the job, being on probation, and long unexcused absence (more than 30 days in a year or 15 days in a row, after written warnings).</p>
<p>Two protections matter. First, the list is closed: a dismissal for a reason outside Article 80 is not an Article 80 dismissal, whatever the letter says. Second, the chance to object is part of the rule \u2014 no chance to object, and the dismissal can be challenged. Even when Article 80 is validly used, it removes only the award, notice pay and compensation. <strong>Wages for days worked and pay for unused leave (Article 111) are still yours.</strong></p>
<p>Probation is its own case in the list: if the contract ends during a written probation period, no award is due. And ordinary resignation follows Article 85 \u2014 nothing under two years, one-third from two to five years, two-thirds after five, the full award at ten \u2014 except the Article 87 cases (force majeure, or a woman ending her contract within six months of marriage or three months of childbirth), which pay the full award. Run the figures in our <a href="/calculators/">Saudi calculator</a>, which now includes the Article 87 case.</p>
<h2>UAE: dismissal without notice does not remove gratuity</h2>
<p>The UAE rule surprises most workers. Article 44 of Federal Decree-Law No. 33 of 2021 lets an employer dismiss without notice for serious cases \u2014 forged documents, assault at work, disclosing secrets, long unexcused absence and similar \u2014 after a written investigation. But Article 51 gives the gratuity to a full-time foreign worker with <strong>one or more years of continuous service</strong> at the end of service, and it does not cut the amount because you resigned or were dismissed. The old resignation reductions were abolished when the 2021 law took effect on 2 February 2022.</p>
<p>So in the UAE the questions are simpler: have you completed one year, what is your last <strong>basic</strong> salary, and how long did you serve? 21 days of basic salary per year for the first five years, 30 days per year after, capped at two years' wage \u2014 see our <a href="/posts/uae-gratuity-basic-salary-only/">basic-salary explainer</a>. Probation (maximum six months) simply means you have not reached the one-year line yet; if you stay on, probation time counts toward your service. Leaving without notice does not erase the gratuity either, but you owe a notice allowance for the unserved period, which can be set against your final settlement \u2014 unless you left under one of the Article 45 cases (for example the employer breached the contract and did not fix it after notice through MOHRE), where you keep your end-of-service rights.</p>
<h2>Every ending, side by side</h2>
<div class="tbl-wrap"><table>
<tr><th>How it ended</th><th>Saudi Arabia</th><th>UAE</th></tr>
<tr><td>Employer ended it / contract expired</td><td>Full award (Article 84)</td><td>Full gratuity after 1 year (Article 51)</td></tr>
<tr><td>You resigned with notice</td><td>Article 85 fractions: 0 / \u2153 / \u2154 / full at 10 years</td><td>Full gratuity after 1 year \u2014 no reduction</td></tr>
<tr><td>Dismissed for serious misconduct</td><td>No award if a listed Article 80 case + chance to object</td><td>Gratuity kept after 1 year; dismissal is without notice (Article 44)</td></tr>
<tr><td>Ended during probation</td><td>No award (Article 80)</td><td>No gratuity yet \u2014 under the 1-year line; probation counts if you stay</td></tr>
<tr><td>You left without notice</td><td>Resignation fractions, plus notice pay can be claimed from you</td><td>Gratuity kept after 1 year, minus notice allowance owed (Article 45 cases excepted)</td></tr>
</table></div>
<p>Whichever country: unpaid wages and unused-leave pay are separate lines in the settlement and do not disappear with the gratuity. Check the whole sheet against our <a href="/what-is-included-in-final-settlement/">final settlement checklist</a> before you sign, and remember the payment deadlines \u2014 <a href="/posts/uae-final-dues-14-days-late/">14 days in the UAE</a>, <a href="/posts/saudi-final-settlement-deadline-article-88/">one to two weeks in Saudi Arabia</a>.</p>
<h2>Questions, answered</h2>
<h3>Do I get gratuity if I am dismissed in Saudi Arabia?</h3>
<p>Only if the dismissal is outside Article 80. A valid Article 80 dismissal \u2014 one of the nine listed cases, with a chance for you to object \u2014 pays no end-of-service award, no notice and no compensation. Wages worked and unused-leave pay are still due.</p>
<h3>Do I get gratuity if I am dismissed in the UAE?</h3>
<p>Yes, if you have completed one year of continuous service. Article 44 dismissal is without notice, but Article 51 gratuity is not removed by dismissal or resignation under the current law.</p>
<h3>Is gratuity paid during probation?</h3>
<p>No in either country: Saudi Arabia lists probation in Article 80 (no award), and UAE probation is under the one-year minimum for gratuity. In the UAE, probation time counts toward service once you continue past one year.</p>
<script>
function vpVerdict(){
  var c=document.getElementById('vp-country').value, e=document.getElementById('vp-ending').value;
  var y=Math.max(parseFloat(document.getElementById('vp-years').value)||0,0);
  var big='', why='';
  if(c==='saudi'){
    if(e==='employer'){big='Full award';why='Article 84: half a month\u2019s last wage per year for the first five years, a full month per year after.';}
    else if(e==='resign'||e==='walkout'){
      if(y<2){big='No award on resignation';why='Article 85 pays nothing under two years (Article 87 exceptions aside).';}
      else if(y<=5){big='One-third of the award';why='Article 85: two years up to and including five pays one-third.';}
      else if(y<10){big='Two-thirds of the award';why='Article 85: more than five and under ten years pays two-thirds.';}
      else{big='Full award';why='Article 85: ten years or more pays the full award even on resignation.';}
      if(e==='walkout') why+=' Leaving without notice can also make you owe notice pay.';
    }
    else if(e==='dismissed'){big='No award \u2014 if Article 80 truly applies';why='Only the nine listed cases, and only after you were given the chance to object. Wages worked and unused-leave pay are still due.';}
    else{big='No award in probation';why='Probation is an Article 80 case in Saudi Arabia. Wages worked and unused-leave pay are still due.';}
  } else {
    if(y<1){big='No gratuity yet';why='UAE gratuity needs one or more years of continuous service (Article 51). Probation time counts once you pass one year.';}
    else if(e==='dismissed'){big='Full gratuity kept';why='Article 44 dismissal is without notice, but Article 51 gratuity is not removed by dismissal under the current law.';}
    else if(e==='walkout'){big='Full gratuity, minus notice owed';why='Gratuity still accrues after one year, but the notice allowance for unserved notice can be set against your settlement (Article 45 cases keep full rights).';}
    else if(e==='probation'){big='Check your dates';why='UAE probation is at most six months, so a year or more of service means you are past probation \u2014 gratuity follows Article 51.';}
    else{big='Full gratuity';why='Article 51: 21 days of basic salary per year for the first five years, 30 days after, capped at two years\u2019 wage. Resigning does not reduce it.';}
  }
  document.getElementById('vp-out').innerHTML='<p class="big">'+big+'</p><p>'+why+'</p>';
  return big+' \u2014 '+why;
}
['vp-country','vp-ending','vp-years'].forEach(function(id){var el=document.getElementById(id);el.addEventListener('input',vpVerdict);el.addEventListener('change',vpVerdict);});
vpVerdict();
document.getElementById('vp-copy').addEventListener('click',function(){
  var t='Gulf Settlement Wire verdict: '+vpVerdict()+' Information, not legal advice. https://gulf-settlement-wire.pages.dev/posts/dismissed-or-probation-gratuity-saudi-uae/';
  if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t);this.textContent='Copied';}
});
</script>
""",
  sources=[
   "Saudi Labour Law (Royal Decree No. M/51), Articles 80, 84, 85, 87 and 111 \u2014 official English text published by HRSD, hrsd.gov.sa.",
   "UAE Federal Decree-Law No. 33 of 2021, Articles 44, 45 and 51 \u2014 official text via the UAE Legislation portal; termination and gratuity guidance on u.ae.",
  ]),
]

POST = {p["slug"]: p for p in POSTS}

# ---------------------------------------------------------------- templates
# --- 11 Dec 2026 review: SEO titles (<=60) + description range guard ---
SEO_TITLES_11DEC = {'/': 'Gulf Settlement Wire — Gratuity & Exit Rights', '/calculators/': 'Saudi & UAE Gratuity Calculators — Gulf Wire', '/posts/gulf-final-exit-master-checklist/': 'Gulf Final-Exit Master Checklist', '/posts/notice-period-pay-saudi-uae-who-owes-whom/': 'Notice Pay in Saudi & UAE: Who Owes Whom', '/posts/resigning-in-saudi-arabia-article-85-fractions/': 'Resigning in Saudi: Article 85 Fractions', '/posts/saudi-employer-keeping-passport-fine/': 'Saudi Employer Keeping Passport: SAR 5,000 Fine', '/posts/saudi-end-of-service-award-worked-example/': 'Saudi End-of-Service Award: Worked Example', '/posts/saudi-final-settlement-deadline-article-88/': 'Saudi Final Settlement Deadline: Article 88', '/posts/uae-final-dues-14-days-late/': 'UAE Final Dues in 14 Days: If They Are Late', '/posts/uae-gratuity-basic-salary-only/': 'UAE Gratuity on Basic Salary Only, Explained', '/posts/unused-leave-pay-final-settlement/': 'Unused Leave Pay: Saudi & UAE Final Settlement', '/posts/dismissed-or-probation-gratuity-saudi-uae/': 'Dismissed or on Probation: Gratuity in Saudi & UAE', '/what-is-included-in-final-settlement/': 'What Is Included in Final Settlement?'}
SEO_DESCS_11DEC = {}
SEO_PAD_11DEC = ' The governing article of law and a worked example are printed in every post.'
def _seo_fix_11dec(title, desc, path):
    title = SEO_TITLES_11DEC.get(path, title)
    desc = SEO_DESCS_11DEC.get(path, desc)
    desc = desc.strip()
    if desc.endswith("..."):  # pre-truncated excerpt: drop partial last word, pad loop completes it
        desc = desc[:-3].rsplit(" ", 1)[0].rstrip(" ,;:\u2014-") + "."
    desc = desc.replace("...", ".")
    _dangle = {"a","an","the","and","or","to","of","for","with","from","in","on","at","by","is","was","are","were","be","it","its","your","you"}
    while desc.rstrip(".").rsplit(" ",1)[-1].lower() in _dangle or desc.rstrip(".").endswith(("’s","'s")):
        desc = desc.rstrip(".").rsplit(" ",1)[0].rstrip(" ,;:\u2014-") + "."
    if len(desc) > 160:
        cut = desc[:158]
        desc = cut[:cut.rfind(" ")].rstrip(" ,;:") + "."
    desc = desc.rstrip(".") + "."
    for _extra in (SEO_PAD_11DEC, " Checked and dated on the page.",
                   " Sources are linked on the page.", " Updated by the Wire desk.",
                   " Dated and sourced.", " Dated."):
        if len(desc) >= 140:
            break
        if len(desc) + len(_extra) <= 160:  # never truncate a pad mid-sentence
            desc = desc + _extra
    return title, desc

# --- 11 Dec 2026 SEO/query pass: BreadcrumbList schema (matches visible Home crumb) ---
def _crumb_schema(path, title):
    if path == "/":
        return ""
    name = title.split(" | ")[0].split(" \u2014 ")[0].strip()
    if path.startswith("/category/"):
        slug = path.strip("/").split("/")[-1]
        name = {"uae": "UAE"}.get(slug, slug.replace("-", " ").title())
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": name, "item": BASE + path}]}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>\n'

def head(title, desc, path, extra="", noindex=False):
    title, desc = _seo_fix_11dec(title, desc, path)
    if path == "/saved/": noindex = True  # personal list, no search value
    robots = "noindex, follow" if noindex else "index, follow"
    canon = "" if noindex else f'<link rel="canonical" href="{BASE}{path}">'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<meta name="msvalidate.01" content="1E87C6B7FD19545AFC1FB12AB9DDC39A">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-TK7PWKHGN0"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', 'G-TK7PWKHGN0');
</script>
{canon}
<meta property="og:site_name" content="{SITE}">
<meta property="og:type" content="{'article' if path.startswith('/posts/') else 'website'}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Gulf Settlement Wire">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}/assets/og.png">
<meta name="theme-color" content="{ACCENT}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&family=Nunito:wght@700;800;900&family=Noto+Nastaliq+Urdu:wght@400;700&display=swap" rel="stylesheet">
<style>{CSS}
/* Human rounded type - 18 Dec batch 3: Nunito ExtraBold headings/logo,
   plain copy, sentence-case eyebrows, no coloured headline word. Ads untouched. */
h1,h2,h3,h4,.logo,.brand,.site-title{{font-family:"Nunito","Hiragino Kaku Gothic ProN","Yu Gothic","Noto Sans",system-ui,-apple-system,"Segoe UI",sans-serif!important;font-weight:800!important;letter-spacing:-.01em!important;line-height:1.12}}
.logo,.brand{{font-weight:900!important}}
h1 span,h1 em,h1 strong{{color:inherit!important;font-style:normal}}
.eyebrow,.kicker,.section-eyebrow,.hero-eyebrow,.eyebrow-label{{text-transform:none!important;letter-spacing:0!important;font-family:"Nunito",system-ui,-apple-system,"Segoe UI",sans-serif!important;font-weight:700!important;font-style:normal!important}}
</style>
{_crumb_schema(path, title) if not noindex else ""}{extra}</head>
"""

def header(current=""):
    links = "".join(
        f'<a href="{u}"{" aria-current=\"page\"" if u == current else ""}>{t}</a>' for u, t in NAV)
    return f"""<body>
<header class="site-header">
  <div class="wrap header-in">
    <a class="logo" href="/">{LOGO}{SITE}</a>
    <nav class="main-nav" aria-label="Main">{links}</nav>
  </div>
</header>
"""

RELATED_SITES = [
    ("Work-Abroad Finder", "https://work-abroad-finder.pages.dev", "Official work-abroad schemes matched to your passport and age"),
    ("UAE Fines Hub", "https://uae-fines-hub.pages.dev", "UAE visa status, overstay fines and exit rules in plain words"),
    ("PakCalc", "https://pakcalc.pages.dev", "Pakistan income tax and salary calculators for 2026-27"),
]

def related_sites():
    cards = "".join(
        f'<a class="related-card" href="{u}"><span class="related-name">{n}</span>'
        f'<span class="related-desc">{d}</span></a>' for n, u, d in RELATED_SITES)
    return f"""<section class="related-sites wrap">
    <h2 class="sec">Related sites</h2>
    <div class="related-grid">{cards}</div>
  </section>
"""

# ---------------------------------------------------------------- fleet directory
# "All our websites" — the complete live fleet (WebMint hub list, 5 Dec 2026).
# The site itself is excluded from its own directory (matched on BASE).
DIRECTORY = [
    ("Study & Scholarships", [
        ("ScholarPath", "https://web.scholarpath.workers.dev", "Scholarships for Pakistani students"),
        ("Scholarship Deadline Wire", "https://scholarship-deadline-wire.pages.dev", "Verified scholarship deadlines, dated"),
        ("Meritwala", "https://meritwala.pages.dev", "MDCAT merit calculator"),
        ("GradeHisab", "https://gradehisab.pages.dev", "GPA & CGPA calculator"),
        ("Typing Test Hub", "https://typingtesthub.pages.dev", "Typing speed test & courses"),
        ("FundsProof", "https://fundsproof.pages.dev", "Proof-of-funds calculator for visas"),
    ]),
    ("Travel & Visas", [
        ("ETA Atlas", "https://eta-atlas.pages.dev", "ETA, ESTA & ETIAS checker"),
        ("Arrival Atlas", "https://arrival-atlas.pages.dev", "Digital arrival forms guide"),
        ("Travel Rules Wire", "https://travel-rules-wire.pages.dev", "Travel rules, dated changes"),
        ("Descent Atlas", "https://citizenship-atlas.pages.dev", "Citizenship by descent checker"),
        ("Work-Abroad Finder", "https://work-abroad-finder.pages.dev", "Work abroad by passport & age"),
        ("UAE Fines Hub", "https://uae-fines-hub.pages.dev", "UAE fines & overstay costs"),
        ("Gulf Settlement Wire", "https://gulf-settlement-wire.pages.dev", "Gulf gratuity & settlement rights"),
        ("PaperChain", "https://paperchain.pages.dev", "Apostille & attestation chain builder"),
        ("CanIPackIt", "https://canipackit.pages.dev", "Food & customs packing checker"),
        ("Family Rights Atlas", "https://family-rights-atlas.pages.dev", "Spouse & dependant rights abroad"),
        ("CertRoute", "https://certroute.pages.dev", "Vaccine certificate checker"),
    ]),
    ("Creator Tools", [
        ("CreatorFlow", "https://creatorsflow-ai.pages.dev", "Free tools for YouTubers"),
        ("SubtitleFlow", "https://subtitleflow-ai.pages.dev", "Subtitle tools & converters"),
        ("Creator Money Wire", "https://creator-money-wire.pages.dev", "YouTube pay & policy news"),
        ("YT Earnings", "https://yt-earnings.pages.dev", "YouTube money calculator"),
        ("PriceMyDeal", "https://pricemydeal.pages.dev", "Brand-deal price calculator"),
        ("CutMint", "https://cutmint.pages.dev", "Auto video editor in your browser"),
        ("SoundMint", "https://soundmint-b7t.pages.dev", "Beat maker & voice studio"),
        ("ToonMint", "https://toonmint.pages.dev", "Cartoon & animation maker"),
        ("PhotoMint", "https://photomint.pages.dev", "Photo editor & ID photos"),
        ("GuestMint", "https://guestmint.pages.dev", "Record podcast guests remotely"),
        ("ClipMint", "https://clipmint-580.pages.dev", "Shorts clipping & captions service"),
    ]),
    ("Money & Pakistan Tools", [
        ("PakCalc", "https://pakcalc.pages.dev", "Pakistan income tax calculator"),
        ("BijliHisab", "https://bijlihisab.pages.dev", "Electricity bill calculator"),
        ("PhoneHisab", "https://phonehisab.pages.dev", "Mobile PTA tax calculator"),
    ]),
    ("Everyday Tools", [
        ("Data File Workbench", "https://datafileworkbench.pages.dev", "Convert & clean data files"),
        ("PDF Tools Hub", "https://pdftoolshub.pages.dev", "PDF tools in your browser"),
        ("Image Tools Hub", "https://imagetoolshub-38j.pages.dev", "Image tools in your browser"),
        ("Text Tools Hub", "https://texttoolshub.pages.dev", "Word counter & text tools"),
        ("DraftMint", "https://draftmint.pages.dev", "Writing tools & word finder"),
        ("Datemint", "https://datemint.pages.dev", "Age & date calculators"),
        ("Qraftly", "https://qraftly.pages.dev", "QR code maker"),
        ("PehchanPhoto", "https://pehchanphoto.pages.dev", "ID photo maker"),
    ]),
    ("Fun & Entertainment", [
        ("Playpocket", "https://playpocket.pages.dev", "200 free browser games"),
        ("Dreamland", "https://dreamlandhd.pages.dev", "Free legal movies & anime"),
        ("Dreamland Audio", "https://dreamland-audio.pages.dev", "Free audiobooks read aloud"),
        ("AniMint", "https://animint.pages.dev", "Anime charts, seasons & manga"),
        ("Anime Watch-Order Wire", "https://anime-watch-order-wire.pages.dev", "Anime watch orders & filler skips"),
        ("Whirlpop", "https://whirlpop.pages.dev", "Spin wheel & name picker"),
        ("PartyMint", "https://partymint.pages.dev", "Multiplayer party games on phones"),
    ]),
    ("Hub", [
        ("WebMint", "https://webmintpk.pages.dev", "All our sites in one hub"),
    ]),
]

def directory_section():
    groups = ""
    for cluster, sites in DIRECTORY:
        items = "".join(
            f'<li><a href="{u}">{n}</a> \u2014 {d}</li>'
            for n, u, d in sites if u != BASE)
        if items:
            groups += f'<div class="dir-group"><h3>{cluster}</h3><ul class="dir-list">{items}</ul></div>'
    return f"""<section class="fleet-directory wrap" id="all-our-websites">
  <h2>All our websites</h2>
  <p class="dir-intro">One small fleet of free sites \u2014 study, travel, creator and everyday tools, plus games and legal entertainment. Every site is free to use.</p>
  <div class="dir-grid">{groups}</div>
</section>
"""


CLOSING_BAND = """<section class="closing-band"><div class="wrap">
  <p class="eyebrow on-deep">Gulf Settlement Wire</p>
  <h2>Leaving a Gulf job? Get every riyal and dirham you are owed.</h2>
  <p>Final settlement, end-of-service gratuity, resignation fractions and exit checklists for workers in Saudi Arabia and the UAE \u2014 with the article of law, the maths, and a worked example in every post.</p>
  <a class="closing-cta" href="/calculators/">Open the gratuity calculators</a>
  <p class="fine">Information, not legal advice. Everything here is general information about the law as published by official sources \u2014 for a dispute, confirm your position with the labour ministry (HRSD in Saudi Arabia, MOHRE in the UAE) or a qualified lawyer.</p>
</div></section>
"""

def footer():
    return '<div class="ad-slot" data-slot="native"></div>\n<div class="ad-slot" data-slot="page-bottom"></div>\n' + related_sites() + '<div class="ad-slot leader-slot" data-slot="page-top"></div>\n' + CLOSING_BAND + f"""<footer class="site-footer">
  <div class="wrap">
    <p><strong>{SITE}</strong> — final settlement, gratuity and exit rights for Pakistani, Indian and Bangladeshi workers in Saudi Arabia, the UAE and the wider Gulf, explained in plain English by the Wire desk. An independent blog, not a government website and not a law firm.</p>
    <p class="foot-links"><a href="/">Home</a> · <a href="/calculators/">Calculators</a> · <a href="/category/saudi-arabia/">Saudi Arabia</a> · <a href="/category/uae/">UAE</a> · <a href="/category/leaving-the-gulf/">Leaving the Gulf</a> · <a href="/about/">About</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a></p>
    <p class="foot-note"><strong>Information, not legal advice.</strong> Everything on this site is general information about the law as published by official sources, checked on {CHECKED}. It is not legal advice for your situation. For a dispute or a large amount of money, confirm your position with the labour ministry (HRSD in Saudi Arabia, MOHRE in the UAE) or a qualified lawyer.</p>
  </div>
</footer>
<script src="/assets/js/ads.js?v=20261216b7" defer></script>
<script src="/assets/js/saved.js" defer></script>
</body>
</html>
"""

NOTICE = ('<div class="notice"><strong>Information, not legal advice.</strong> '
          'This post explains the published law in plain English. Your contract and your facts decide your case — '
          'for a dispute, use the official channels named in the source box below.</div>')

def blog_schema():
    data = {"@context": "https://schema.org", "@type": "Blog", "name": SITE,
            "description": "Final settlement, end-of-service gratuity, resignation fractions and exit checklists for Gulf workers, in plain English.",
            "url": BASE + "/",
            "inLanguage": "en"}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def website_schema():
    data = {"@context": "https://schema.org", "@type": "WebSite", "name": SITE,
            "description": "Final settlement, end-of-service gratuity, resignation fractions and exit checklists for Gulf workers, in plain English.",
            "url": BASE + "/",
            "inLanguage": "en"}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def article_schema(p):
    data = {"@context": "https://schema.org", "@type": "Article", "image": BASE + "/assets/og.png", "inLanguage": "en",
            "headline": p["title"], "description": p["desc"],
            "url": f'{BASE}/posts/{p["slug"]}/',
            "datePublished": DATE, "dateModified": DATE,
            "author": {"@type": "Organization", "name": "The Wire desk — " + SITE},
            "publisher": {"@type": "Organization", "name": SITE},
            "articleSection": CATEGORIES[p["category"]][0],
            "isPartOf": {"@type": "Blog", "name": SITE, "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def web_schema(name, desc, path):
    data = {"@context": "https://schema.org", "@type": "WebPage", "name": name,
            "description": desc, "url": BASE + path,
            "isPartOf": {"@type": "WebSite", "name": SITE, "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def save_button(p, extra_class=""):
    slug = _html.escape(p["slug"], quote=True)
    title = _html.escape(p["title"], quote=True)
    cat = _html.escape(CATEGORIES[p["category"]][0], quote=True)
    cls = ("save-btn " + extra_class).strip()
    return (f'<button type="button" class="{cls}" data-save-btn '
            f'data-slug="{slug}" data-title="{title}" '
            f'data-url="/posts/{p["slug"]}/" data-category="{cat}" '
            f'aria-pressed="false">Save</button>')

def post_card(p):
    return (f'<div class="post-card">'
            f'<a class="card-link" href="/posts/{p["slug"]}/">'
            f'<span class="cat">{CATEGORIES[p["category"]][0]}</span>'
            f'<h3>{p["title"]}</h3><p>{p["desc"]}</p>'
            f'<span class="meta">{p["law"]} · {p["read"]}</span></a>'
            f'{save_button(p)}</div>')

IN_CONTENT_AD = '<div class="ad-slot" data-slot="in-content"></div>'

def post_grid_with_ad(posts):
    """Listing grid with the in-content ad placed after the first 3 cards."""
    first = "".join(post_card(p) for p in posts[:3])
    rest = "".join(post_card(p) for p in posts[3:])
    out = f'<div class="post-grid">{first}</div>\n  {IN_CONTENT_AD}'
    if rest:
        out += f'\n  <div class="post-grid">{rest}</div>'
    return out

def insert_in_content(body):
    """Insert the in-content ad after roughly the 2nd content block (2nd </p>)."""
    idx = -1
    pos = 0
    for _ in range(2):
        nxt = body.find("</p>", pos)
        if nxt == -1:
            break
        idx = nxt + len("</p>")
        pos = idx
    if idx == -1:
        return body + "\n" + IN_CONTENT_AD + "\n"
    return body[:idx] + "\n" + IN_CONTENT_AD + "\n" + body[idx:]

# ---------------------------------------------------------------- pages
def page_home():
    cards = post_grid_with_ad(POSTS)
    _home_faqs = [("How is end-of-service gratuity calculated in Saudi Arabia?", "Article 84: half a month\u2019s wage for each of the first five years, a full month for every year after. Resigning reduces it under Article 85 until 10 years."),
     ("How is UAE gratuity calculated \u2014 basic or total salary?", "Basic salary only: 21 days per year for the first five years, 30 days after. Allowances never count."),
     ("Do I still get gratuity if I am dismissed or on probation?", "Saudi Arabia: a valid Article 80 dismissal or ending in probation means no award. UAE: dismissal without notice does not remove gratuity after one year."),
     ("How long does the employer have to pay final settlement?", "UAE: 14 days from contract end. Saudi: one week, or two weeks if you resigned.")]
    extra = blog_schema() + website_schema() + '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _home_faqs]}) + '</script>\n' 
    body = f"""{header("/")}
<section class="hero"><div class="wrap">
    <p class="kicker">The Wire desk · Worker-side, in plain English</p>
    <h1>Leaving a Gulf job? Get every riyal and dirham you are owed.</h1>
    <p class="lede">Gulf Settlement Wire explains final settlement, end-of-service gratuity, resignation fractions and exit checklists for Pakistani, Indian and Bangladeshi workers in Saudi Arabia and the UAE — with the article of law, the maths, and a worked example in every post.</p>
    <p class="free-line">{len(POSTS)} in-depth posts · free to read · no sign-up</p>
    <div class="search-box">
      <input type="search" id="q" placeholder="Search the Wire — try &quot;resigning&quot;, &quot;basic salary&quot;, &quot;passport&quot;…" aria-label="Search posts">
    </div>
    <div class="search-results" id="results"></div>
    <div class="quick-links">
      <a href="/calculators/">Gratuity calculators →</a>
      <a href="/category/saudi-arabia/">Saudi Arabia →</a>
      <a href="/category/uae/">UAE →</a>
      <a href="/category/leaving-the-gulf/">Leaving the Gulf →</a>
      <a class="alt" href="/posts/gulf-final-exit-master-checklist/">Start with the master checklist</a>
    </div>
</div></section>
<main class="wrap">
  <p class="eyebrow">Latest posts</p>
  <h2 class="sec">Latest from the Wire</h2>
  {cards}
  <div class="rules-band"><p class="eyebrow">Worth memorising</p><h2 class="sec">The two rules worth memorising</h2>
  <div class="plain">
    <p><strong>Saudi Arabia (Article 84):</strong> half a month's wage for each of the first five years, one month's wage for each year after — on your last wage. Resign, and Article 85 pays only a fraction of it until you reach ten years.</p>
    <p><strong>UAE (Article 51):</strong> 21 days of <em>basic</em> salary per year for the first five years, 30 days per year after — and Article 53 gives your employer 14 days from the end of your contract to pay everything. Allowances never count toward UAE gratuity.</p>
    <p>Every post on this site carries its sources and a checked-on date. <strong>Information, not legal advice</strong> — for a live dispute, the labour ministries (HRSD and MOHRE) are the official route.</p>
    <p>This Wire covers the Gulf settlement and gratuity topics it has verified — it does not cover all labour law.</p>
  </div></div>
  <section class="qa10" aria-label="Answer in 10 seconds"><h2>Answer in 10 seconds</h2>
  <h3>How is end-of-service gratuity calculated in Saudi Arabia?</h3><p>Article 84: half a month\u2019s wage for each of the first five years, a full month for every year after. Resigning reduces it under Article 85 until 10 years.</p>
  <h3>How is UAE gratuity calculated \u2014 basic or total salary?</h3><p>Basic salary only: 21 days per year for the first five years, 30 days after. Allowances never count.</p>
  <h3>Do I still get gratuity if I am dismissed or on probation?</h3><p>Saudi Arabia: a valid Article 80 dismissal or ending in probation means no award. UAE: dismissal without notice does not remove gratuity after one year. <a href="/posts/dismissed-or-probation-gratuity-saudi-uae/">Check your case</a>.</p>
  <h3>How long does the employer have to pay final settlement?</h3><p>UAE: 14 days from contract end. Saudi: one week, or two weeks if you resigned.</p>
  <div lang="ur" dir="rtl"><h3>\u0627\u0631\u062f\u0648 \u0645\u06cc\u06ba \u062e\u0644\u0627\u0635\u06c1</h3><p>\u0622\u062e\u0631\u06cc \u062a\u0635\u0641\u06cc\u06d2 \u0645\u06cc\u06ba \u0635\u0631\u0641 \u06af\u0631\u06cc\u062c\u0648\u06cc\u0679\u06cc \u0646\u06c1\u06cc\u06ba \u06c1\u0648\u062a\u06cc: \u063a\u06cc\u0631 \u0627\u0633\u062a\u0639\u0645\u0627\u0644 \u0634\u062f\u06c1 \u0686\u06be\u0679\u06cc\u0648\u06ba \u06a9\u06cc \u0631\u0642\u0645\u060c \u0646\u0648\u0679\u0633 \u06a9\u06cc \u0631\u0642\u0645 \u0627\u0648\u0631 \u0628\u0642\u0627\u06cc\u0627 \u062a\u0646\u062e\u0648\u0627\u06c1 \u0628\u06be\u06cc \u0634\u0627\u0645\u0644 \u06c1\u0648 \u0633\u06a9\u062a\u06cc \u06c1\u06d2\u06d4 \u0645\u062a\u062d\u062f\u06c1 \u0639\u0631\u0628 \u0627\u0645\u0627\u0631\u0627\u062a \u0645\u06cc\u06ba \u0627\u062f\u0627\u0626\u06cc\u06af\u06cc 14 \u062f\u0646 \u06a9\u06d2 \u0627\u0646\u062f\u0631 \u0627\u0648\u0631 \u0633\u0639\u0648\u062f\u06cc \u0639\u0631\u0628 \u0645\u06cc\u06ba \u0627\u06cc\u06a9 \u0633\u06d2 \u062f\u0648 \u06c1\u0641\u062a\u0648\u06ba \u06a9\u06d2 \u0627\u0646\u062f\u0631 \u06c1\u0648\u0646\u06cc \u0686\u0627\u06c1\u06cc\u06d2\u06d4</p></div>
  <div class="links"><a href="/what-is-included-in-final-settlement/">Final settlement checklist</a><a href="/posts/dismissed-or-probation-gratuity-saudi-uae/">Dismissed or probation?</a><a href="/calculators/">Gratuity calculators</a><a href="/category/leaving-the-gulf/">Leaving the Gulf guides</a></div></section>
</main>
<script>
fetch('/posts.json').then(r=>r.json()).then(posts=>{{
  const q=document.getElementById('q'), box=document.getElementById('results');
  q.addEventListener('input',()=>{{
    const s=q.value.trim().toLowerCase();
    if(s.length<2){{box.innerHTML='';return;}}
    const hits=posts.filter(p=>(p.title+' '+p.desc+' '+p.category+' '+p.law).toLowerCase().includes(s)).slice(0,6);
    box.innerHTML=hits.length?hits.map(p=>'<a href="'+(p.url||('/posts/'+p.slug+'/'))+'"><strong>'+p.title+'</strong><br><span>'+p.law+'</span></a>').join(''):'<a href="#">No posts match — try a shorter word.</a>';
  }});
}});
</script>
"""
    return head(f"{SITE} — Gulf final settlement, gratuity & exit rights, in plain English",
                "Final settlement, end-of-service gratuity, resignation fractions and exit checklists for Pakistani, Indian and Bangladeshi workers in Saudi Arabia and the UAE — the article of law and a worked example in every post.",
                "/", extra) + body + directory_section() + footer()

FAQS = [
 ("How is the Saudi end-of-service award calculated?",
  "Under Article 84 of the Saudi Labour Law: half a month's last wage for each of the first five years of service, one full month's wage for each year after that, with part of a year paid in proportion. 'Wage' means the actual wage — basic pay plus fixed allowances — not basic salary alone."),
 ("How much do I get if I resign in Saudi Arabia?",
  "Article 85 applies a fraction to your Article 84 award: nothing under 2 years of service, one-third from 2 years up to and including 5 years, two-thirds after 5 years and under 10 years, and the full award at 10 years or more."),
 ("How is UAE gratuity calculated?",
  "Under Article 51 of Federal Decree-Law No. 33 of 2021: 21 days of BASIC salary for each of the first five years and 30 days of basic salary for each year after, using a daily rate of monthly basic salary divided by 30. Allowances never count, you must complete one year of service, and the total is capped at two years' wage."),
 ("Does resigning reduce my UAE gratuity?",
  "No. Since Federal Decree-Law No. 33 of 2021 took effect on 2 February 2022, resigning no longer reduces UAE gratuity. The old resignation fractions were abolished; the amount depends on your basic salary and length of service only."),
 ("How long does my employer have to pay my final settlement?",
  "In the UAE, Article 53 gives the employer 14 days from the end of the contract to pay all wages and entitlements. In Saudi Arabia, Article 88 allows one week from the end of the contract — two weeks if you were the one who ended the contract."),
 ("What notice period applies when I leave a Gulf job?",
  "In Saudi Arabia, on an open-ended contract, the worker gives at least 30 days' written notice and the employer at least 60 days (monthly-paid workers), under Article 75. In the UAE, Article 43 sets the notice period in your contract at between 30 and 90 days. In both countries, the side that skips notice pays the other the wage for the period not served."),
 ("Do I get gratuity if I am dismissed or on probation?",
  "Saudi Arabia: a valid Article 80 dismissal, or the contract ending during probation, pays no end-of-service award \u2014 but wages worked and unused-leave pay are still due. UAE: dismissal without notice under Article 44 does not remove gratuity once you have one year of service; probation is simply under that one-year line."),
 ("Is unused annual leave paid in my final settlement?",
  "Yes. In Saudi Arabia, Article 111 pays for leave days earned but not taken, plus a proportional share for part of a year, on your actual wage. In the UAE, Article 29 pays for untaken accrued leave in proportion, calculated on your basic wage."),
]

def faq_schema():
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

CALC_JS = """
<script>
function fmt(n, cur){ return cur + ' ' + n.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2}); }
function saudiCalc(){
  var wage = Math.max(parseFloat(document.getElementById('sa-wage').value) || 0, 0);
  var yrs = Math.max(parseFloat(document.getElementById('sa-years').value) || 0, 0) + Math.min(Math.max(parseFloat(document.getElementById('sa-months').value) || 0, 0), 11) / 12;
  var mode = document.getElementById('sa-mode').value;
  var first = Math.min(yrs, 5), rest = Math.max(yrs - 5, 0);
  var full = wage * 0.5 * first + wage * rest;
  var frac = 1, label = 'Full award (employer ended the contract, or it expired)';
  if (mode === 'art87'){ frac = 1; label = 'Full award \u2014 Article 87 exception to the resignation fractions'; }
  else if (mode === 'art80'){ frac = 0; label = 'No award \u2014 Article 80 dismissal or probation (wages and unused leave still due)'; }
  else if (mode === 'resign'){
    if (yrs < 2){ frac = 0; label = 'Nothing — under 2 years of service (Article 85)'; }
    else if (yrs <= 5){ frac = 1/3; label = 'One-third of the award (Article 85)'; }
    else if (yrs < 10){ frac = 2/3; label = 'Two-thirds of the award (Article 85)'; }
    else { frac = 1; label = 'Full award — 10 years or more (Article 85)'; }
  }
  document.getElementById('sa-out').innerHTML =
    '<p>First five years: ' + first.toFixed(2) + ' yrs \\u00d7 half a month \\u00d7 ' + fmt(wage, 'SAR') + ' = <strong>' + fmt(wage * 0.5 * first, 'SAR') + '</strong></p>' +
    '<p>Years after the fifth: ' + rest.toFixed(2) + ' yrs \\u00d7 one month \\u00d7 ' + fmt(wage, 'SAR') + ' = <strong>' + fmt(wage * rest, 'SAR') + '</strong></p>' +
    '<p>Full Article 84 award: <strong>' + fmt(full, 'SAR') + '</strong></p>' +
    '<p>' + label + '</p>' +
    '<p class="big">Your award: ' + fmt(full * frac, 'SAR') + '</p>';
}
function uaeCalc(){
  var basic = Math.max(parseFloat(document.getElementById('ua-basic').value) || 0, 0);
  var yrs = Math.max(parseFloat(document.getElementById('ua-years').value) || 0, 0) + Math.min(Math.max(parseFloat(document.getElementById('ua-months').value) || 0, 0), 11) / 12;
  var out = document.getElementById('ua-out');
  if (yrs < 1){
    out.innerHTML = '<p>Under one year of continuous service, no gratuity is due yet under Article 51.</p><p class="big">Your gratuity: ' + fmt(0, 'AED') + '</p>';
    return;
  }
  var days = 21 * Math.min(yrs, 5) + 30 * Math.max(yrs - 5, 0);
  var amt = basic / 30 * days;
  var cap = basic * 24, capped = amt > cap;
  if (capped) amt = cap;
  out.innerHTML =
    '<p>Daily basic rate: ' + fmt(basic, 'AED') + ' \\u00f7 30 = <strong>' + fmt(basic / 30, 'AED') + '</strong></p>' +
    '<p>Gratuity days earned: <strong>' + days.toFixed(1) + ' days</strong> (21 per year for the first five years, 30 per year after)</p>' +
    (capped ? '<p>The two-years\\u2019-wage cap under Article 51 applies, so the amount is capped at ' + fmt(cap, 'AED') + '.</p>' : '') +
    '<p class="big">Your gratuity: ' + fmt(amt, 'AED') + '</p>';
}
['sa-wage','sa-years','sa-months','sa-mode'].forEach(function(id){ document.getElementById(id).addEventListener('input', saudiCalc); document.getElementById(id).addEventListener('change', saudiCalc); });
['ua-basic','ua-years','ua-months'].forEach(function(id){ document.getElementById(id).addEventListener('input', uaeCalc); });
saudiCalc(); uaeCalc();
document.querySelectorAll('[data-copy]').forEach(function(b){b.addEventListener('click',function(){
  var el=document.getElementById(b.getAttribute('data-copy'));
  var t=el.innerText.replace(/\\n+/g,' | ')+' \u2014 Gulf Settlement Wire calculators, information not legal advice.';
  if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t);b.textContent='Copied';}
});});
</script>
"""

def page_calculators():
    desc = ("Free in-browser gratuity calculators: Saudi end-of-service award under Articles 84–85 "
            "(with the resignation fractions) and UAE gratuity under Article 51 on basic salary only. "
            "No sign-up, nothing you type leaves your browser.")
    faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQS)
    body = f"""{header("/calculators/")}
<main class="wrap">
  <section class="cat-head">
    <p class="kicker">Calculators · Run in your browser</p>
    <h1>Gratuity calculators: Saudi Arabia &amp; UAE</h1>
    <p class="lede" style="max-width:720px">The same formulas as our verified posts, on your own figures. Nothing you type is sent anywhere — the maths runs on this page, in your browser. Defaults are the worked examples from our posts, so you can check the calculators against them.</p>
  </section>
  {NOTICE}
  <div class="calc">
    <h2>Saudi Arabia — end-of-service award (Articles 84 &amp; 85)</h2>
    <p>Half a month's last wage for each of the first five years, a full month for every year after. On resignation, Article 85 pays a fraction of that award. Use your <strong>last wage</strong> — basic pay plus fixed allowances. The worked example from our <a href="/posts/saudi-end-of-service-award-worked-example/">Article 84 post</a>: SAR 2,000 for 8 years, employer ended the contract = SAR 11,000.</p>
    <label for="sa-wage">Last monthly wage (SAR)</label>
    <input type="number" id="sa-wage" value="2000" min="0" step="any">
    <div class="row">
      <div><label for="sa-years">Years of service</label><input type="number" id="sa-years" value="8" min="0" step="any"></div>
      <div><label for="sa-months">Extra months</label><input type="number" id="sa-months" value="0" min="0" max="11" step="any"></div>
    </div>
    <label for="sa-mode">How did the job end?</label>
    <select id="sa-mode">
      <option value="end">Employer ended it / contract expired</option>
      <option value="resign">I resigned</option>
      <option value="art87">I resigned \u2014 Article 87 case (force majeure / marriage / childbirth)</option>
      <option value="art80">Dismissed under Article 80 / ended in probation</option>
    </select>
    <div class="result" id="sa-out"></div>
    <button type="button" class="copy-btn" data-copy="sa-out">Copy Saudi result</button>
  </div>
  <div class="calc">
    <h2>UAE — end-of-service gratuity (Article 51)</h2>
    <p>21 days of <strong>basic salary</strong> per year for the first five years, 30 days per year after — basic only, allowances never count. Resigning does not reduce it. The worked example from our <a href="/posts/uae-gratuity-basic-salary-only/">Article 51 post</a>: AED 2,000 basic for 6 years = AED 9,000.</p>
    <label for="ua-basic">Monthly basic salary (AED)</label>
    <input type="number" id="ua-basic" value="2000" min="0" step="any">
    <div class="row">
      <div><label for="ua-years">Years of service</label><input type="number" id="ua-years" value="6" min="0" step="any"></div>
      <div><label for="ua-months">Extra months</label><input type="number" id="ua-months" value="0" min="0" max="11" step="any"></div>
    </div>
    <div class="result" id="ua-out"></div>
    <button type="button" class="copy-btn" data-copy="ua-out">Copy UAE result</button>
  </div>
  <p class="trust-strip">Free \u00b7 No sign-up \u00b7 Runs on your device \u00b7 Nothing you type is sent anywhere</p>
  <h2 class="sec">Saudi Arabia vs UAE, honestly compared</h2>
  <div class="tbl-wrap"><table style="border-collapse:collapse;width:100%">
  <tr><th style="border:1px solid #d8cbc4;padding:8px 10px;text-align:left;background:#795548;color:#fff">Rule</th><th style="border:1px solid #d8cbc4;padding:8px 10px;text-align:left;background:#795548;color:#fff">Saudi Arabia</th><th style="border:1px solid #d8cbc4;padding:8px 10px;text-align:left;background:#795548;color:#fff">UAE</th></tr>
  <tr><td style="border:1px solid #d8cbc4;padding:8px 10px">Wage used</td><td style="border:1px solid #d8cbc4;padding:8px 10px">Last actual wage (basic + fixed allowances)</td><td style="border:1px solid #d8cbc4;padding:8px 10px">Last basic salary only</td></tr>
  <tr><td style="border:1px solid #d8cbc4;padding:8px 10px">Rate</td><td style="border:1px solid #d8cbc4;padding:8px 10px">Half a month/yr (first 5), then 1 month/yr</td><td style="border:1px solid #d8cbc4;padding:8px 10px">21 days/yr (first 5), then 30 days/yr</td></tr>
  <tr><td style="border:1px solid #d8cbc4;padding:8px 10px">If you resign</td><td style="border:1px solid #d8cbc4;padding:8px 10px">Fractions until 10 years (Article 85)</td><td style="border:1px solid #d8cbc4;padding:8px 10px">No reduction after 1 year</td></tr>
  <tr><td style="border:1px solid #d8cbc4;padding:8px 10px">Dismissed / probation</td><td style="border:1px solid #d8cbc4;padding:8px 10px">No award under Article 80</td><td style="border:1px solid #d8cbc4;padding:8px 10px">Gratuity kept after 1 year</td></tr>
  <tr><td style="border:1px solid #d8cbc4;padding:8px 10px">Payment deadline</td><td style="border:1px solid #d8cbc4;padding:8px 10px">1 week (2 if you resigned)</td><td style="border:1px solid #d8cbc4;padding:8px 10px">14 days</td></tr>
  </table></div>
  <p>Dismissed or still on probation? <a href="/posts/dismissed-or-probation-gratuity-saudi-uae/">Check your case in the verdict picker</a>. What else belongs in the settlement? <a href="/what-is-included-in-final-settlement/">The final settlement checklist</a>.</p>
  <h2 class="sec">Questions workers ask us</h2>
  <div class="faq">{faq_html}</div>
  <div class="source-box">
    <h2>Sources — checked on {CHECKED}</h2>
    <ul>
      <li>Saudi Labour Law (Royal Decree No. M/51), Articles 75, 84, 85, 88 and 111 — official English text published by HRSD, hrsd.gov.sa.</li>
      <li>UAE Federal Decree-Law No. 33 of 2021, Articles 29, 43, 51 and 53 — official text via the UAE Legislation portal and u.ae.</li>
    </ul>
  </div>
</main>
{CALC_JS}"""
    extra = web_schema("Gratuity calculators — " + SITE, desc, "/calculators/") + faq_schema()
    return head(f"Gratuity calculators: Saudi Arabia & UAE — {SITE}", desc, "/calculators/", extra) + body + footer()


def page_what_included():
    desc = ("Final settlement checklist for Saudi Arabia and UAE: gratuity, unused leave pay, "
            "notice pay, unpaid wages and the payment deadlines \u2014 and what to check in your contract before you sign.")
    faqs = [("How is end-of-service gratuity calculated in Saudi Arabia?",
             "Article 84: half a month\u2019s wage for each of the first five years, a full month for every year after. Resigning reduces it under Article 85 until 10 years."),
            ("How is UAE gratuity calculated \u2014 basic or total salary?",
             "Basic salary only: 21 days per year for the first five years, 30 days after. Allowances never count."),
            ("How long does the employer have to pay final settlement?",
             "UAE: 14 days from contract end. Saudi: one week, or two weeks if you resigned."),
            ("Do I get gratuity if I resign in the UAE?",
             "Yes \u2014 after one year of service, the old resignation reduction was abolished under the current law.")]
    faq_ld = '<script type="application/ld+json">' + json.dumps(
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}) + '</script>\n'
    body = f"""{header()}
<main class="wrap">
  <article class="post">
    <p class="kicker">Leaving the Gulf \u00b7 Final settlement</p>
    <h1>What else is in final settlement besides gratuity?</h1>
    <p class="meta">By the Wire desk \u00b7 Checked on {CHECKED}</p>
    {NOTICE}
    <p>Gratuity is only one line. A complete final settlement can include unused leave pay, notice pay and unpaid wages \u2014 and each country sets a deadline for payment. Work through the checklist before you sign anything.</p>
    <h2>The checklist</h2>
    <ul>
      <li><strong>End-of-service gratuity</strong> \u2014 Saudi Article 84: half a month\u2019s wage per year for the first five years, a full month after. UAE Article 51: 21 days of basic salary per year for the first five years, 30 days after. Resignation fractions apply in Saudi (Article 85); UAE gratuity is on basic salary only. Dismissed or on probation? <a href="/posts/dismissed-or-probation-gratuity-saudi-uae/">Check whether the award survives</a>.</li>
      <li><strong>Unused leave pay</strong> \u2014 leave earned but not taken is cash in your settlement (Saudi Article 111, UAE Article 29). <a href="/posts/unused-leave-pay-final-settlement/">How it is worked out</a>.</li>
      <li><strong>Notice pay</strong> \u2014 whoever skips the notice period pays the wage for it (Saudi Articles 75\u201376; UAE Article 43, 30\u201390 days as contracted). <a href="/posts/notice-period-pay-saudi-uae-who-owes-whom/">Who owes whom</a>.</li>
      <li><strong>Unpaid wages and overtime</strong> up to your last working day.</li>
      <li><strong>Air ticket</strong> \u2014 only if your contract or the applicable rules provide it; check your contract wording rather than assuming.</li>
    </ul>
    <h2>Payment deadlines</h2>
    <p>UAE: all wages and end-of-service entitlements within <strong>14 days</strong> of the contract ending (Article 53). Saudi: within <strong>one week</strong>, or <strong>two weeks</strong> if you ended the contract (Article 88). If the deadline passes, complain through MOHRE (UAE) or HRSD (Saudi) with your contract and payslips ready.</p>
    <h2>Run your numbers</h2>
    <p>Use the <a href="/calculators/">gratuity calculators</a> for your country and years of service, then compare line by line with the employer\u2019s settlement sheet. Do not sign a full-and-final receipt for an amount you have not verified.</p>
    <div class="qa10"><h2>Answer in 10 seconds</h2>
    {''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in faqs)}
    <p class="trust-strip">Free \u00b7 No sign-up \u00b7 Information, not legal advice</p>
    <div class="links"><a href="/calculators/">Gratuity calculators</a><a href="/posts/dismissed-or-probation-gratuity-saudi-uae/">Dismissed or probation?</a><a href="/category/leaving-the-gulf/">Leaving the Gulf guides</a></div></div>
    <div class="source-box"><h2>Sources \u2014 checked on {CHECKED}</h2><ul>
      <li>Saudi Labour Law (Royal Decree No. M/51), Articles 75\u201376, 84, 85, 88 and 111 \u2014 official English text published by HRSD, hrsd.gov.sa.</li>
      <li>UAE Federal Decree-Law No. 33 of 2021, Articles 29, 43, 51 and 53 \u2014 official text via the UAE Legislation portal and u.ae.</li>
    </ul></div>
  </article>
</main>
"""
    return head("What Is Included in Final Settlement? Gratuity, Leave, Notice, Ticket",
                desc, "/what-is-included-in-final-settlement/",
                web_schema("What is included in final settlement", desc,
                           "/what-is-included-in-final-settlement/") + faq_ld) + body + footer()

def page_post(p):
    import re as _re
    def _lk(s):
        return _re.sub(r"\b(hrsd\.gov\.sa|mohre\.gov\.ae|u\.ae|ilo\.org|qiwa\.sa|beoe\.gov\.pk)\b",
                       r'<a href="https://\1" target="_blank" rel="noopener">\1</a>', s)
    srcs = "".join(f"<li>{_lk(s)}</li>" for s in p["sources"])
    _same = [x for x in POSTS if x["slug"] != p["slug"] and x["category"] == p["category"]]
    _rest = [x for x in POSTS if x["slug"] != p["slug"] and x["category"] != p["category"]]
    _i = [x["slug"] for x in POSTS].index(p["slug"])
    others = (_same + _rest[_i % len(_rest):] + _rest)[:3] if _rest else _same[:3]
    rel = "".join(post_card(x) for x in others)
    article_body = insert_in_content(p["body"])
    body = f"""{header()}
<main class="wrap">
  <article class="post">
    <p class="kicker">{CATEGORIES[p['category']][0]} · {p['law']}</p>
    <h1>{p['title']}</h1>
    <p class="meta">By the Wire desk · Checked on {CHECKED} · {p['read']}</p>
    {save_button(p, "save-btn-article")}
    {NOTICE}
    {article_body}
    <div class="source-box">
      <h2>Sources — checked on {CHECKED}</h2>
      <ul>{srcs}</ul>
    </div>
  </article>
  <section class="related">
    <h2 class="sec">More from the Wire</h2>
    <div class="post-grid">{rel}</div>
  </section>
</main>
"""
    return head(f"{p['title']} — {SITE}", p["desc"], f"/posts/{p['slug']}/",
                article_schema(p)) + body + footer()

def page_category(slug):
    name, blurb = CATEGORIES[slug]
    posts = [p for p in POSTS if p["category"] == slug]
    cards = post_grid_with_ad(posts)
    desc = f"{name} on {SITE}: {blurb}"
    body = f"""{header(f'/category/{slug}/')}
<main class="wrap">
  <section class="cat-head">
    <p class="kicker">Category</p>
    <h1>{name}</h1>
    <p class="lede" style="max-width:720px">{blurb}</p>
  </section>
  {cards}
  <div class="plain"><p><strong>Information, not legal advice.</strong> Posts in this category cite the governing article of law and official sources, checked on {CHECKED}.</p></div>
</main>
"""
    return head(f"{name} — {SITE}", desc, f"/category/{slug}/",
                web_schema(f"{name} — {SITE}", desc, f"/category/{slug}/")) + body + footer()

def page_saved():
    desc = f"Your saved articles on {SITE} — posts you bookmarked on this device, kept in your browser only."
    body = f"""{header("/saved/")}
<main class="wrap">
  <section class="cat-head">
    <p class="kicker">Your reading list</p>
    <h1>Saved articles</h1>
    <p class="lede" style="max-width:720px">Articles you save are stored only on this device, in your browser — no account, nothing sent anywhere.</p>
  </section>
  <div id="saved-list"><p class="saved-empty">You haven't saved anything yet — tap Save on any post.</p></div>
</main>
"""
    return head(f"Saved articles — {SITE}", desc, "/saved/",
                web_schema(f"Saved articles — {SITE}", desc, "/saved/")) + body + footer()

def page_about():
    desc = f"About {SITE}: a worker-side blog explaining Gulf final settlement and gratuity law in plain English, with the article of law cited in every post."
    body = f"""{header("/about/")}
<main class="wrap">
  <div class="plain">
    <h1>About Gulf Settlement Wire</h1>
    <p>Gulf Settlement Wire is written by "the Wire desk" for one reader: the Pakistani, Indian or Bangladeshi worker in Saudi Arabia, the UAE or the wider Gulf whose contract is ending — or who is thinking of ending it — and who wants to know, in plain English, what the law says they are owed.</p>
    <h2>What we do</h2>
    <p>We explain final settlement: end-of-service awards and gratuity, the fractions that apply when you resign, the deadlines employers must pay by, and the documents and clearances a clean final exit needs. Every post cites the article of law it rests on — Saudi Labour Law Articles 84 and 85, UAE Federal Decree-Law No. 33 of 2021 Articles 51 and 53, and their companions — and carries a source box naming the official source and the date we checked it.</p>
    <h2>How we work</h2>
    <ul>
      <li>Official sources first: the labour ministries (HRSD in Saudi Arabia, MOHRE in the UAE), the government portals (u.ae), and Pakistan's Bureau of Emigration and Overseas Employment.</li>
      <li>Worked examples use clearly-labelled illustrative wages. The arithmetic is real; the worker is not — we never present an example as a real person's case.</li>
      <li>If we cannot verify a figure, we leave it out rather than guess.</li>
    </ul>
    <h2>What we are not</h2>
    <p>We are not a government website, a law firm, a recruitment agent or a consultancy. We cannot take your case, file your complaint or calculate a binding figure for your contract. <strong>Information, not legal advice</strong> — for your own situation, the official routes are HRSD (Saudi Arabia, call centre 19911, Qiwa platform) and MOHRE (UAE), or a qualified lawyer.</p>
    <h2>Sister sites</h2>
    <p>For UAE overstay fines and status checks, see the <a href="https://uae-fines-hub.pages.dev">UAE Status &amp; Fines Hub</a>. For official work schemes open to your passport, see <a href="https://work-abroad-finder.pages.dev">Work-Abroad Finder</a>.</p>
  </div>
</main>
"""
    return head(f"About — {SITE}", desc, "/about/", web_schema(f"About — {SITE}", desc, "/about/")) + body + footer()

def page_privacy():
    desc = f"Privacy policy for {SITE}: no accounts, no personal-data collection, no forms — what the site does and does not do with your visit."
    body = f"""{header("/privacy/")}
<main class="wrap">
  <div class="plain">
    <h1>Privacy</h1>
    <p><em>Last updated {CHECKED}.</em></p>
    <p>Gulf Settlement Wire is a static information site. It has no accounts, no comments and no contact forms. Its calculators run entirely in your browser — the figures you type are never sent to us or stored anywhere. We never ask for — and you should never send us — your passport number, iqama or Emirates ID number, bank details or any other personal document.</p>
    <h2>What is collected</h2>
    <ul>
      <li>The site is served as static files. Standard hosting logs (such as IP address, browser type and pages visited) may be kept by the hosting provider for security and reliability, as on most websites.</li>
      <li>The search box on the home page runs entirely in your browser against a public index of our own posts. Nothing you type into it is sent anywhere.</li>
      <li>This site sets no advertising or analytics cookies of its own. Ads are served by Adsterra; ad partners may use cookies to show and measure ads.</li>
    </ul>
    <h2>Links out</h2>
    <p>Posts link to official sources and to sister sites. Those sites have their own privacy policies, which govern your visit once you leave this one.</p>
    <h2>The standing warning</h2>
    <p>Your final settlement is between you, your employer and — if needed — the labour ministry. No genuine government service will ask for your documents through a blog. <strong>Information, not legal advice</strong>, and never a channel for your personal data.</p>
  </div>
</main>
"""
    return head(f"Privacy — {SITE}", desc, "/privacy/", web_schema(f"Privacy — {SITE}", desc, "/privacy/")) + body + footer()

def page_404():
    title = f"Page not found — {SITE}"
    desc = "That page is not on the Wire. Head back to the latest posts on Gulf final settlement and gratuity."
    body = f"""{header()}
<main class="wrap">
  <div class="notfound plain">
    <p class="kicker">404</p>
    <h1>Not on the Wire</h1>
    <p>That page does not exist. The settlement rules, however, do — start from the <a href="/">latest posts</a> or the <a href="/posts/gulf-final-exit-master-checklist/">final-exit master checklist</a>.</p>
    <p><strong>Information, not legal advice.</strong></p>
  </div>
</main>
"""
    return head(title, desc, "/404.html", noindex=True) + body + footer()

FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
           '<rect width="64" height="64" rx="14" fill="#795548"/>'
           '<path d="M32 8a13 13 0 0 1 13 13c0 9-13 24-13 24S19 30 19 21a13 13 0 0 1 13-13Z" fill="#ffffff"/>'
           '<circle cx="32" cy="21" r="6" fill="#795548"/>'
           '<path d="M8 52 Q20 46 32 52 Q44 58 56 52" stroke="#ffffff" stroke-width="5" '
           'fill="none" stroke-linecap="round"/></svg>')

# ---------------------------------------------------------------- main
def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    return path

def main():
    urls = []
    def emit(path, html, url):
        write(path, html); urls.append(url)
    emit("index.html", page_home(), "/")
    emit("calculators/index.html", page_calculators(), "/calculators/")
    for p in POSTS:
        emit(f'posts/{p["slug"]}/index.html', page_post(p), f'/posts/{p["slug"]}/')
    for slug in CATEGORIES:
        emit(f"category/{slug}/index.html", page_category(slug), f"/category/{slug}/")
    emit("what-is-included-in-final-settlement/index.html", page_what_included(), "/what-is-included-in-final-settlement/")
    emit("saved/index.html", page_saved(), "/saved/")
    emit("about/index.html", page_about(), "/about/")
    emit("privacy/index.html", page_privacy(), "/privacy/")
    write("404.html", page_404())
    index = [{"slug": p["slug"], "title": p["title"], "desc": p["desc"],
              "category": CATEGORIES[p["category"]][0], "law": p["law"],
              "url": f'/posts/{p["slug"]}/'} for p in POSTS]
    index.append({"slug": "what-is-included-in-final-settlement",
                  "title": "What else is in final settlement besides gratuity?",
                  "desc": "Final settlement checklist: gratuity, unused leave pay, notice pay, deadlines.",
                  "category": "Leaving the Gulf", "law": "Saudi Arts 84-88, 111 \u00b7 UAE Arts 29, 43, 51, 53",
                  "url": "/what-is-included-in-final-settlement/"})
    write("posts.json", json.dumps(index, indent=1))
    write("favicon.svg", FAVICON)
    # logo.svg is the 13 Dec brand mark - generator must not overwrite it
    items = "".join(f'  <url><loc>{BASE}{u}</loc><lastmod>2026-12-19</lastmod></url>\n' for u in urls if u != "/saved/")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    write(INDEXNOW_KEY + ".txt", INDEXNOW_KEY)
    print(f"Built {len(urls)} pages + 404")

if __name__ == "__main__":
    main()
