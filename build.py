# -*- coding: utf-8 -*-
import os, html, shutil

BASE = "https://savecodee.github.io/codely-templates"
GUM  = "https://codelystore.gumroad.com/l/arabic-landing-pages"
CH   = "https://t.me/codely_source"

T = [
 ("perfumes","العطور","منتجات","قالب صفحة هبوط عربي لمتجر عطور: هيرو واسع بصورة المنتج، أقسام للنوتات العطرية، آراء عملاء، وسعر واضح جنب فورم طلب بيفتح واتساب برسالة جاهزة.","لمتجر عطور بيبيع أونلاين أو على واتساب وعايز صفحة واحدة بدل منشورات متفرقة.","pin-01-perfume.jpg"),
 ("bags","الشنط","منتجات","قالب لصفحة هبوط عربية للشنط: معرض صور، مقاسات وخامات، سعر، وآراء عملاء في نفس الصفحة.","لبراند شنط صغير محتاج يعرض الموديلات ويستقبل الطلبات على واتساب.",""),
 ("watches","الساعات","منتجات","صفحة هبوط عربية للساعات: صورة كبيرة للمنتج، تفاصيل الموديل، سعر، وضمان، مع فورم طلب جاهز.","لمتجر ساعات أو تاجر بيبيع موديلات محدودة.","pin-02-watch.jpg"),
 ("honey","العسل","منتجات","قالب صفحة هبوط لمنتجات العسل: صور قريبة، شرح المصدر والجودة، سعر، وآراء عملاء.","لمنتج عسل أو منتجات طبيعية بيتباع على واتساب.","pin-08-honey.jpg"),
 ("shoes","الأحذية","منتجات","قالب صفحة هبوط عربية للأحذية: مقاسات، ألوان، سعر، وسياسة استبدال، مع فورم طلب.","لمتجر أحذية أونلاين محتاج صفحة واحدة لكل موديل.",""),
 ("skincare","منتجات العناية بالبشرة","منتجات","صفحة هبوط عربية لمنتجات السكين كير: مكونات، طريقة الاستخدام، قبل وبعد، وسعر.","لبراند عناية بالبشرة بيبدأ ويحتاج صفحة بيع مقنعة.",""),
 ("cake","الكيك والحلويات","منتجات","قالب صفحة هبوط لمحل كيك: صور المنتجات، نكهات ومقاسات، سعر، وطلب على واتساب.","لمحل كيك أو حلويات بيستقبل طلبات مناسبات.",""),
 ("gold","الذهب والمجوهرات","منتجات","صفحة هبوط عربية للذهب والمجوهرات: صور عالية الجودة، تفاصيل الوزن والعيار، وسعر، مع فورم استفسار.","لجواهرجي أو براند مجوهرات بيبيع أونلاين.","pin-07-jewelry.jpg"),
 ("tshirts","التيشيرتات","منتجات","قالب صفحة هبوط عربية للتيشيرتات: مقاسات، خامات، ألوان، وسعر، مع فورم طلب بيفتح واتساب.","لبراند ملابس أو برنتنج بيبيع تيشيرتات.",""),
 ("plumbing","السباكة","خدمات","قالب صفحة هبوط عربي لخدمات السباكة: خدماتك، مناطق التغطية، آراء عملاء، وزر اتصال وواتساب.","لسباك أو شركة سباكة عايزة عملاء من جوجل.",""),
 ("electrician","الكهرباء","خدمات","صفحة هبوط عربية لفني أو شركة كهرباء: الخدمات، سرعة الاستجابة، وآراء عملاء، مع فورم طلب.","لكهربائي بيشتغل في منطقة معينة وعايز صفحة تليق بشغله.",""),
 ("carpentry","النجارة","خدمات","قالب لصفحة هبوط عربية لورشة نجارة: أعمال سابقة، أنواع الخشب، وطلب معاينة على واتساب.","لورشة نجارة أو نجار موبيليا بيشتغل بالطلب.",""),
 ("painting","النقاشة","خدمات","صفحة هبوط عربية لخدمات النقاشة: قبل وبعد، أنواع الدهانات، ومناطق التغطية، مع فورم طلب.","لمقاول نقاشة أو دهانات عايز يعرض شغله.",""),
 ("cleaning","التنظيف","خدمات","قالب صفحة هبوط لشركة تنظيف: الباقات، آراء عملاء، وسعر واضح، مع حجز على واتساب.","لشركة تنظيف منازل أو مكاتب.",""),
 ("moving","نقل العفش","خدمات","صفحة هبوط عربية لنقل عفش: الخدمات، العربية والمعدات، تغطية المناطق، وطلب معاينة.","لشركة نقل عفش عايزة طلبات من البحث.",""),
 ("pest-control","مكافحة الحشرات","خدمات","قالب صفحة هبوط لمكافحة حشرات: شرح الخدمة، الأمان، ضمان، وطلب زيارة على واتساب.","لشركة مكافحة حشرات محتاجة صفحة مقنعة.",""),
 ("car-wash","غسيل السيارات","خدمات","صفحة هبوط عربية لغسيل سيارات: الباقات، الموقع، والمواعيد، مع حجز على واتساب.","لمغسلة سيارات أو خدمة غسيل متنقلة.",""),
 ("locksmith","الأقفال","خدمات","قالب صفحة هبوط عربي لخدمات الأقفال: فتح أبواب، تغيير كالون، وخدمة ٢٤ ساعة، مع زر اتصال.","لفني أقفال محتاج يظهر في البحث وقت الطوارئ.",""),
 ("hvac","التكييف","خدمات","صفحة هبوط عربية لخدمات التكييف: تركيب وصيانة، أنواع الأجهزة، وطلب زيارة.","لفني أو شركة تكييفات.",""),
 ("photography","التصوير","خدمات","قالب صفحة هبوط عربي لمصور: أعمالك، الباقات، وآراء عملاء، مع فورم حجز.","لمصور فوتوغرافي أو فيديو بيشتغل مناسبات.",""),
 ("tutoring","الدروس الخصوصية","خدمات","صفحة هبوط عربية لمدرّس: المواد، المواعيد، نتائج الطلبة، وفورم حجز حصة.","لمدرّس أو سنتر دروس عايز ينظم الحجز.",""),
 ("barber","الحلاقة","خدمات","قالب صفحة هبوط لصالون حلاقة: الخدمات والأسعار، صور المكان، وحجز موعد على واتساب.","لصالون حلاقة أو باربر محتاج حجز منظم.",""),
 ("cafe","الكافيه","خدمات","صفحة هبوط عربية لكافيه: المنيو، صور المكان، الموقع والمواعيد، مع حجز أو استفسار.","لكافيه أو مكان قعدة عايز صفحة واحدة بسيطة.",""),
 ("pharmacy","الصيدلية","خدمات","قالب صفحة هبوط لصيدلية: الخدمات، ساعات العمل، وطلب على واتساب.","لصيدلية أو خدمة توصيل أدوية.",""),
 ("dental","الأسنان","خدمات","صفحة هبوط عربية لعيادة أسنان: الخدمات، صور العيادة، آراء المرضى، وحجز موعد.","لعيادة أسنان أو طبيب بيبدأ عيادة خاصة.","pin-05-clinic.jpg"),
 ("grills","المشويات","خدمات","قالب صفحة هبوط لمطعم مشويات: المنيو، صور الأطباق، الموقع، وطلب أو حجز.","لمطعم مشويات أو أكل مشوي بالطلب.",""),
 ("course","الكورسات","خدمات","صفحة هبوط عربية لكورس: المحتوى، المدرّب، آراء المتدربين، وسعر، مع فورم تسجيل.","لمدرّب أو أكاديمية بتطلق كورس.",""),
 ("umrah","العمرة","خدمات","قالب صفحة هبوط عربي لباقات عمرة: البرامج، السعر، والمدة، مع فورم استفسار على واتساب.","لشركة سياحة دينية أو منظم رحلات عمرة.",""),
 ("realestate","العقارات","خدمات","صفحة هبوط عربية للعقارات: صور الوحدات، المواصفات، السعر، ومنطقة المشروع، مع فورم معاينة.","لمكتب عقاري أو مطور بيبيع وحدات.","pin-06-realestate.jpg"),
 ("koshary","الكشري","صفحة مصرية","قالب صفحة هبوط عربي لمحل كشري: المنيو، الأسعار، الموقع، وطلب دليفري على واتساب.","لمحل كشري أو أكل شعبي عايز صفحة بتحس إنها مصرية.","pin-03-koshary.jpg"),
 ("microbuses","الميكروباص","صفحة مصرية","صفحة هبوط عربية لخط ميكروباص أو نقل جماعي: الخط، المواعيد، والسعر، مع تواصل على واتساب.","لصاحب خط أو خدمة نقل بين المدن.",""),
 ("ahwa","القهوة البلدي","صفحة مصرية","قالب صفحة هبوط لقهوة بلدي: المنيو، صور المكان، والمواعيد.","لقعدة أو قهوة بلدي عايزة صفحة بسيطة دمها خفيف.",""),
 ("wedding-dj","DJ الأفراح","صفحة مصرية","صفحة هبوط عربية لـDJ أفراح: فيديوهات وصور من الحفلات، والباقات، مع حجز.","لـDJ أو فريق أفراح بيشتغل مناسبات.",""),
]

os.makedirs("q", exist_ok=True)

CSS = """
:root{--ink:#0b1220;--muted:#5b6478;--bg:#f7f8fa;--card:#fff;--line:#e6e9ef}
*{box-sizing:border-box}
body{margin:0;font-family:"Segoe UI",Tahoma,"Noto Kufi Arabic",Arial,sans-serif;background:var(--bg);color:var(--ink);line-height:1.85}
.wrap{max-width:820px;margin:0 auto;padding:28px 20px 64px}
header a{color:var(--muted);text-decoration:none;font-size:15px}
h1{font-size:clamp(26px,4vw,40px);line-height:1.35;margin:18px 0 10px}
h2{font-size:21px;margin:18px 0 6px}
p.lead{font-size:19px;color:#243}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px;margin:22px 0}
ul{padding-inline-start:22px}
li{margin:6px 0}
.cta{display:inline-block;background:var(--ink);color:#fff;text-decoration:none;padding:14px 22px;border-radius:10px;font-weight:700}
.cta.alt{background:#fff;color:var(--ink);border:1px solid var(--line);margin-inline-start:8px}
img{max-width:100%;height:auto;border-radius:12px;display:block;margin:18px 0;border:1px solid var(--line)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px;margin:18px 0}
.grid a{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 16px;text-decoration:none;color:var(--ink);font-weight:600}
footer{color:var(--muted);font-size:14px;margin-top:40px;border-top:1px solid var(--line);padding-top:18px}
footer a{color:var(--muted)}
"""

def page(slug,name,fam,intro,who,img):
    title = "قالب صفحة هبوط عربي: " + name + " | جاهز HTML وRTL"
    desc  = "قالب صفحة هبوط عربي لـ" + name + ": ملف HTML واحد، RTL كامل، فورم طلب بيفتح واتساب. " + who
    desc  = desc[:desc.rfind(" ", 0, 158)] if len(desc) > 158 else desc
    rel = "".join('<a href="../%s/">قالب %s</a>' % (s, n) for s, n, f, *_ in T if f == fam and s != slug)
    img_html = ('<img src="%s" alt="قالب صفحة هبوط عربي %s" loading="lazy">' % (img, html.escape(name))) if img else ""
    return """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}/q/{slug}/">
<meta property="og:type" content="product">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="stylesheet" href="../../styles.css">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{{"@type":"ListItem","position":1,"name":"الرئيسية","item":"{BASE}/"}},{{"@type":"ListItem","position":2,"name":"قالب {name}","item":"{BASE}/q/{slug}/"}}]}}</script>
</head>
<body><div class="wrap">
<header><a href="../../">قوالب صفحة هبوط عربية · Codely</a></header>
<main>
<h1>قالب صفحة هبوط عربي: {name}</h1>
<p class="lead">{intro}</p>
{img_html}
<div class="card">
<h2>القالب ده لمين</h2>
<p>{who}</p>
<h2>إيه اللي جوه</h2>
<ul>
<li>هيرو، أقسام، آراء عملاء، وسعر، في صفحة واحدة.</li>
<li>فورم طلب بيفتح واتساب برسالة جاهزة فيها تفاصيل الطلب.</li>
<li>ملف HTML واحد بس، من غير build ومن غير مكتبات.</li>
<li>RTL كامل وكلام عربي طبيعي، مش ترجمة.</li>
<li>الألوان متغيرات CSS في أول الملف، فتغييرها سطر واحد.</li>
</ul>
<p><a class="cta" href="{GUM}" rel="noopener">شوف الحزمة كاملة — ٤٤ قالب</a>
<a class="cta alt" href="{CH}" rel="noopener">قناة تليجرام</a></p>
</div>
<div class="card"><h2>قوالب قريبة</h2><div class="grid">{rel}</div></div>
</main>
<footer>صفحات هبوط عربية جاهزة · الحزمة فيها ٤٤ قالب، كل قالب ملف HTML مستقل · <a href="{GUM}">الصفحة على Gumroad</a></footer>
</div></body></html>""".format(BASE=BASE, GUM=GUM, CH=CH, slug=slug, name=html.escape(name),
                                intro=html.escape(intro), who=html.escape(who),
                                title=html.escape(title), desc=html.escape(desc),
                                img_html=img_html, rel=rel)

for slug, name, fam, intro, who, img in T:
    d = os.path.join("q", slug)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(slug, name, fam, intro, who, img))
    if img:
        cands = [f for f in os.listdir("/downloads/tpl-imgs") if f.startswith(img)]
        if cands:
            shutil.copy(os.path.join("/downloads/tpl-imgs", cands[0]), os.path.join(d, img))

cards = "".join('<a href="q/%s/">قالب صفحة هبوط عربي: %s</a>' % (s, html.escape(n)) for s, n, *_ in T)
open("index.html", "w", encoding="utf-8").write("""<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>قوالب صفحة هبوط عربية جاهزة — ٤٤ قالب HTML</title>
<meta name="description" content="٤٤ قالب صفحة هبوط عربي جاهز: عطور، عقارات، عيادات، مطاعم، خدمات وصفحات مصرية. كل قالب ملف HTML واحد، RTL كامل، وفورم طلب بيفتح واتساب.">
<link rel="canonical" href="{BASE}/">
<link rel="stylesheet" href="styles.css"></head>
<body><div class="wrap"><header><a href="/">Codely</a></header>
<main><h1>قوالب صفحة هبوط عربية جاهزة</h1>
<p class="lead">٤٤ قالب صفحة هبوط عربي، كل قالب ملف HTML واحد مستقل: RTL كامل، ألوان في متغيرات CSS، وفورم طلب بيفتح واتساب برسالة جاهزة. من غير build ومن غير مكتبات.</p>
<p><a class="cta" href="{GUM}" rel="noopener">الحزمة كاملة على Gumroad</a></p>
<div class="grid">{cards}</div>
</main><footer>Codely · <a href="{CH}">قناة تليجرام</a></footer></div></body></html>""".format(BASE=BASE, GUM=GUM, CH=CH, cards=cards))

open("styles.css", "w", encoding="utf-8").write(CSS)
open("robots.txt", "w", encoding="utf-8").write("User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % BASE)

urls = ["%s/" % BASE] + ["%s/q/%s/" % (BASE, s) for s, *_ in T]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for i, u in enumerate(urls):
    sm += "  <url><loc>%s</loc><changefreq>monthly</changefreq><priority>%s</priority></url>\n" % (u, "1.0" if i == 0 else "0.8")
sm += "</urlset>\n"
open("sitemap.xml", "w", encoding="utf-8").write(sm)
print("pages:", len(T), "dirs:", len(os.listdir("q")))
