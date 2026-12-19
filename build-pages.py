#!/usr/bin/env python3
"""Builds the story pages of the Pocket FM stories site from STORIES below.

Usage:  python3 build-pages.py
Writes <slug>/index.html for every story. index.html, sitemap.xml, robots.txt and
llms.txt are edited by hand when a story is added.
"""
import json, os

BASE = "https://prayagi-store-and-services.github.io/pocketfm"
CHECKED = "19 दिसंबर 2026"

STORIES = [
 dict(
  slug="srk-netra", hi="SRK Netra", en="एसआरके नेत्रा",
  genre="Drama", genre_hi="ड्रामा", eps=30, completed=True,
  pf="https://www.pocketfm.com/show/srk-netra/72dadfc40f4ff6db99e3dd745dfa61d8ddb5ff02",
  meta="एसआरके नेत्रा (SRK Netra) — Deepak Kushwaha की हिंदी ड्रामा सीरीज़, पूरे 30 एपिसोड के साथ Pocket FM पर। प्रयागराज की तीन दोस्त — श्रेया, ऋषु और खुशी — अपने पैरों पर खड़े होने की राह निकालती हैं।",
  lead="प्रयागराज की हलचल भरी सुबह में श्रेया, ऋषु और खुशी की आँखें एक ही सपने को देखती हैं: अपने पैरों पर खड़ा होना।",
  story=[
   "जब नौकरी की तलाश उन्हें सिर्फ़ निराशा देती है, तो एक चाय की दुकान पर बैठी ये तीन दोस्त एक ऐसा रास्ता ढूँढ निकालती हैं जो उनकी पढ़ाई और कमाई दोनों को साथ आगे बढ़ा सके।",
   "उनके पास अलग-अलग कौशल हैं, लेकिन पूँजी नहीं। फिर भी वे स्थानीय कारोबारियों को डिजिटल सहायता देने का एक अनूठा आइडिया लेकर आती हैं।",
   "पहली ही मुलाक़ात में उन्हें एक ऐसा प्रस्ताव मिलता है जो उनके काम को बड़ा कर सकता है — लेकिन उसकी शर्तें अधूरी हैं। क्या ये तीन लड़कियाँ अपने सिद्धांतों पर कायम रहते हुए इस अनिश्चित राह पर आगे बढ़ पाएँगी?",
  ],
  bullets=[
   "तीन दोस्त, एक सपना — पढ़ाई के साथ कमाई का रास्ता।",
   "प्रयागराज के छोटे कारोबार और डिजिटल काम की ज़मीनी कहानी।",
   "सवाल: बड़ा मौक़ा मिले तो सिद्धांत छोड़ें या रास्ता बदलें?",
  ],
  faq=[
   ("एसआरके नेत्रा (SRK Netra) कहाँ सुन सकते हैं?", "Pocket FM पर। ऊपर दिया बटन सीधे सीरीज़ के पेज पर ले जाता है।"),
   ("सीरीज़ में कितने एपिसोड हैं?", "30 एपिसोड — और सीरीज़ पूरी हो चुकी है, इसलिए सारे एपिसोड Pocket FM पर उपलब्ध हैं।"),
   ("कहानी किस बारे में है?", "प्रयागराज की तीन दोस्त — श्रेया, ऋषु और खुशी — पढ़ाई के साथ कमाई का रास्ता खोजती हैं और एक ऐसे प्रस्ताव तक पहुँचती हैं जिसकी शर्तें अधूरी हैं।"),
   ("क्या यह लव स्टोरी है?", "नहीं। यह करियर, कमाई और अपने पैरों पर खड़े होने की कहानी है।"),
  ],
 ),
 dict(
  slug="zero-to-hero-prayagi", hi="ज़ीरो टू हीरो प्रयागी", en="Zero to Hero Prayagi",
  genre="Sci-Fi", genre_hi="साइंस फ़िक्शन", eps=30, completed=True,
  pf="https://www.pocketfm.com/show/zero-to-hero-prayagi/5a6d75da8d63721ac77e2dfaf18dc6920a9b7ef4",
  meta="ज़ीरो टू हीरो प्रयागी (Zero to Hero Prayagi) — Deepak Kushwaha की हिंदी साइंस-फ़िक्शन सीरीज़, पूरे 30 एपिसोड के साथ Pocket FM पर। एक उदास शिक्षक, पिता के संदूक में मिला बंद लोहे का बक्सा और एक नीली डिश।",
  lead="एक उदास शिक्षक की ज़िंदगी तब पलट जाती है जब उसे अपने पिता के पुराने संदूक में एक रहस्यमयी लोहे का बक्सा मिलता है। उस बक्से में न ताला है, न चाबी — फिर भी वह बंद है।",
  story=[
   "एक रात वह बक्सा अपने आप खुल जाता है और अंदर से निकलती है एक नीली रोशनी वाली डिश, जो समय के चक्र को उलटने लगती है। प्रयाग के सामने अब वे सवाल खड़े होते हैं जिनसे वह भागता रहा है — अपना बीता कल, अपने फ़ैसले और अपना घर।",
   "कहानी 30 एपिसोड में पूरी होती है: हर एपिसोड में एक नया सुराग़, एक नई मुश्किल और यह सवाल कि वक़्त बदलने का हक़ किसे है।",
   "यही वह कहानी है जहाँ से सीज़न 2 आगे बढ़ता है। पहला सीज़न सुन लें, तभी दूसरे सीज़न के किरदार और राज़ खुलते हैं।",
  ],
  bullets=[
   "30 एपिसोड की पूरी कहानी, एक साथ उपलब्ध।",
   "पुराने संदूक, बंद लोहे के बक्से और नीली डिश का राज़।",
   "साइंस-फ़िक्शन के साथ परिवार, अफ़सोस और दूसरा मौक़ा।",
  ],
  faq=[
   ("ज़ीरो टू हीरो प्रयागी (सीज़न 1) कहाँ सुन सकते हैं?", "Pocket FM पर। ऊपर दिया बटन सीधे सीरीज़ के पेज पर ले जाता है, जहाँ से सारे एपिसोड सुन सकते हैं।"),
   ("सीरीज़ में कितने एपिसोड हैं?", "30 एपिसोड — और कहानी पूरी हो चुकी है, इसलिए सारे एपिसोड Pocket FM पर उपलब्ध हैं।"),
   ("क्या सीज़न 2 से पहले सीज़न 1 सुनना ज़रूरी है?", "हाँ। सीज़न 2 की कहानी वहीं से शुरू होती है जहाँ सीज़न 1 खत्म हुआ था।"),
   ("क्या सीज़न 1 के बाद कहानी आगे बढ़ी है?", "हाँ, उसी कहानी का दूसरा सीज़न 'ज़ीरो टू हीरो प्रयागी 2' नाम से चल रहा है।"),
  ],
  season_note='<p class="season-note">यह सीज़न 1 है · <a href="/pocketfm/zero-to-hero-prayagi-2.html">सीज़न 2 (ज़ीरो टू हीरो प्रयागी 2) सुनिए →</a></p>',
 ),
 dict(
  slug="zero-to-hero-prayagi-2", hi="ज़ीरो टू हीरो प्रयागी 2", en="Zero to Hero Prayagi 2",
  season_note='<p class="season-note">यह सीज़न 2 है · <a href="/pocketfm/zero-to-hero-prayagi.html">पहले सीज़न 1 सुनिए →</a></p>',
  genre="Fantasy", genre_hi="फ़ैंटेसी (रहस्य और जादुई दुनिया)", eps=146,
  pf="https://www.pocketfm.com/show/zero-to-hero-prayagi-2/6af4ffcef593ee5e00b0fe11eaaa2d3c5bdc31b4",
  meta="ज़ीरो टू हीरो प्रयागी 2 (Zero to Hero Prayagi 2) — Deepak Kushwaha की हिंदी फ़ैंटेसी सीरीज़ Pocket FM पर। प्रयाग मिश्रा के पास सिर्फ़ चौबीस घंटे हैं। कहानी, आज का एपिसोड और सीधा Pocket FM लिंक।",
  lead="साइंस टीचर प्रयाग मिश्रा के पास अब सिर्फ़ चौबीस घंटे हैं। वैरा गायब है, तान्या कहीं लापता है, और आधी रात एक नंगे पाँव वाली बच्ची नीला पत्थर थामे उसे पुराने स्टेशन की ओर खींच ले जाती है।",
  story=[
   "यह सीरीज़ वहीं से शुरू होती है जहाँ पहला सीज़न खत्म हुआ था। प्रयाग के पास चौबीस घंटे हैं और हर बीतता घंटा उससे कुछ छीन लेता है।",
   "ज़मीन के नीचे ऐसे दरवाज़े हैं जो हर सच की कीमत माँगते हैं। एक पेंडेंट, एक टूटी नीली थाली और एक अधूरा वादा — इन तीनों में वह राज़ छिपा है जो प्रयाग के अपने मिटे हुए बीते कल से जुड़ा है।",
   "सवाल सिर्फ़ यह नहीं है कि वह सबको बचा पाएगा या नहीं। सवाल यह भी है कि कई साल पहले एक बच्चे से किया अपना वादा वह निभा पाएगा या नहीं।",
  ],
  bullets=[
   "चौबीस घंटे की उलटी गिनती — हर एपिसोड एक नया दरवाज़ा खोलता है।",
   "रहस्य और पहेलियाँ, जहाँ हर सच की अपनी कीमत है।",
   "भरोसा, कुर्बानी और एक पुराना वादा, जो सीज़न 1 की कहानी से जुड़ा है।",
  ],
  faq=[
   ("ज़ीरो टू हीरो प्रयागी 2 कहाँ सुन सकते हैं?", "Pocket FM पर। ऊपर दिया बटन सीधे सीरीज़ के पेज पर ले जाता है, जहाँ से आप एपिसोड सुन सकते हैं।"),
   ("नया एपिसोड कब आता है?", "सीरीज़ चल रही है और लगभग रोज़ नया एपिसोड आता है। इस पेज पर 'आज के एपिसोड में' वाला हिस्सा सबसे नया एपिसोड दिखाता है।"),
   ("क्या पहले सीज़न की कहानी सुनना ज़रूरी है?", "इसकी कहानी सीज़न 1 के ठीक बाद से शुरू होती है, इसलिए सीज़न 1 पहले सुन लें — कई किरदार और राज़ वहीं से आते हैं।"),
   ("क्या सुनने के पैसे लगते हैं?", "सुनने के लिए Pocket FM ऐप चाहिए और ऐप की अपनी शर्तें लागू होती हैं। कुछ एपिसोड मुफ़्त होते हैं, आगे के लिए ऐप के नियम चलते हैं।"),
  ],
 ),
 dict(
  slug="ghar-ka-sara-bojh", hi="घर का सारा बोझ", en="Ghar Ka Sara Bojh",
  genre="Family Drama", genre_hi="पारिवारिक ड्रामा", eps=129,
  pf="https://www.pocketfm.com/show/ghar-ka-sara-bojh/cc89ed0ffb9ddda2f65f340488cad5fec456f0b5",
  meta="घर का सारा बोझ (Ghar Ka Sara Bojh) — Deepak Kushwaha की हिंदी फैमिली ड्रामा सीरीज़ Pocket FM पर। रवि पाँच साल से घर का सारा बोझ उठा रहा है। कहानी, आज का एपिसोड और सीधा Pocket FM लिंक।",
  lead="रवि पाँच साल से घर का सारा बोझ अकेले उठा रहा है — और किसी को हिसाब नहीं देता। फिर परिवार एक सफ़र पर निकलता है और उसे पीछे छोड़ देता है।",
  story=[
   "यह प्रयागराज के एक घर की कहानी है, जहाँ सब कुछ चलता रहता है क्योंकि रवि चुपचाप सब सँभाल लेता है। सुबह पाँच बजे घर सबसे पहले उसी को जगाता है, और रात में सबसे आखिर में वही सोता है।",
   "जिस दिन परिवार उसे छोड़कर निकल जाता है, घर को एहसास होता है कि रोज़ का बोझ किसके कंधों पर था। छोटी-छोटी चीज़ें — खाना, बिल, दवाई, किसी का इंतज़ार — अचानक किसी का नाम लेने लगती हैं।",
   "कहानी एक सीधा सवाल पूछती है: जो इंसान हर दिन सबके लिए मौजूद रहता है, क्या कोई एक दिन उसके लिए मौजूद होगा?",
  ],
  bullets=[
   "रोज़ की वो छोटी-छोटी बातें जो हर घर में होती हैं।",
   "रवि का संयम और वो बोझ जिसे कोई देखता नहीं।",
   "सवाल: परिवार उसे देख पाएगा, या देर हो जाएगी?",
  ],
  faq=[
   ("घर का सारा बोझ कहाँ सुन सकते हैं?", "Pocket FM पर। ऊपर दिया बटन सीधे सीरीज़ के पेज पर ले जाता है।"),
   ("कहानी किस शहर में है?", "कहानी प्रयागराज के एक घर में चलती है।"),
   ("नए एपिसोड कब आते हैं?", "सीरीज़ चल रही है और लगभग रोज़ नया एपिसोड आता है।"),
   ("क्या यह सीरीज़ पूरी हो चुकी है?", "नहीं, सीरीज़ अभी चल रही है — नए एपिसोड Pocket FM पर आते रहते हैं।"),
  ],
 ),
 dict(
  slug="triveni-ka-sanket", hi="त्रिवेणी के संकेत", en="Triveni Ka Sanket",
  genre="Suspense & Thriller", genre_hi="सस्पेंस और थ्रिलर", eps=121,
  pf="https://www.pocketfm.com/show/triveni-sanket/b80511c2b26d592f23be0c7f1f889858f31d2586",
  meta="त्रिवेणी के संकेत (Triveni Ka Sanket) — Deepak Kushwaha की हिंदी सस्पेंस-थ्रिलर सीरीज़ Pocket FM पर। तांबे की प्लेट के संकेत, पूरे भारत का सफ़र। कहानी, आज का एपिसोड और सीधा Pocket FM लिंक।",
  lead="आधी रात, हथेली पर चमकती रेखा और माँ का काँपता फ़ोन: “बेटा, वे तुम्हारा नाम ले रहे हैं। उन्होंने कहा, अर्जुन कहाँ है?”",
  story=[
   "त्रिवेणी के संकेत एक सस्पेंस-थ्रिलर है जो प्रयागराज से शुरू होकर पूरे भारत की यात्रा करता है। अर्जुन के हाथ एक तांबे की प्लेट और उस पर बने निशान लगते हैं — और हर निशान उसे एक नई जगह खींच ले जाता है।",
   "हर पड़ाव पर सिर्फ़ अगला सुराग़ नहीं मिलता; उस जगह का इतिहास, उसकी मान्यता और वहाँ के लोग भी सामने आते हैं। तीर्थ, नदियाँ और पुराने रास्ते कहानी का हिस्सा बन जाते हैं।",
   "कहानी 2025 के महाकुंभ से ठीक पहले के प्रयागराज से शुरू होती है, इसलिए असली जगहें और असली तारीख़ें इसे ज़मीन से जोड़े रखती हैं।",
  ],
  bullets=[
   "भारत के असली शहर, तीर्थ और उनसे जुड़ी कहानियाँ।",
   "हर एपिसोड के अंत में एक नया सुराग़, जो अगले एपिसोड तक पीछा नहीं छोड़ता।",
   "अतीत का राज़, परिवार और एक ऐसा सच जो किसी कीमत पर बाहर आना है।",
  ],
  faq=[
   ("त्रिवेणी के संकेत कहाँ सुन सकते हैं?", "Pocket FM पर। ऊपर दिया बटन सीधे सीरीज़ के पेज पर ले जाता है।"),
   ("क्या यह सच्ची कहानी है?", "नहीं। यह एक काल्पनिक कहानी है। इसमें आए असली शहर, तीर्थ और तारीख़ें कहानी को ज़मीन से जोड़ने के लिए हैं; घटनाएँ और किरदार काल्पनिक हैं।"),
   ("नए एपिसोड कब आते हैं?", "सीरीज़ चल रही है और लगभग रोज़ नया एपिसोड आता है।"),
   ("क्या बीच से सुनना समझ आएगा?", "कहानी एक सुराग़ से दूसरे सुराग़ तक चलती है, इसलिए एपिसोड 1 से शुरू करना सबसे ठीक रहेगा।"),
  ],
  disclaimer="यह एक काल्पनिक कहानी है। इसमें आए असली शहर, तीर्थ और तारीख़ें कहानी को ज़मीन से जोड़ने के लिए हैं; घटनाएँ और किरदार काल्पनिक हैं।",
 ),
]

HEAD = """<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{meta}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#12365c">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Deepak Kushwaha – Pocket FM Stories">
<meta property="og:locale" content="hi_IN">
<meta property="og:title" content="{ogtitle}">
<meta property="og:description" content="{meta}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/pocketfm/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/pocketfm/style.css">
<script type="application/ld+json">
{jsonld}
</script>
</head>
<body>
<a class="skip" href="#main">सीधे कहानी पर जाएँ</a>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="/pocketfm/">Deepak Kushwaha की कहानियाँ<span>POCKET FM · HINDI AUDIO STORIES</span></a>
    <nav class="site-nav">
      <a href="/pocketfm/#stories">सभी कहानियाँ</a>
      <a href="{pf}" target="_blank" rel="noopener">Pocket FM</a>
    </nav>
  </div>
</header>
"""

BODY = """<main class="wrap" id="main">
  <p class="crumbs"><a href="/pocketfm/">कहानियाँ</a> › <span>{hi}</span></p>

  <section class="series-hero">
    <div class="hero-copy">
      <p class="kicker">Pocket FM · हिंदी ऑडियो सीरीज़</p>
      <h1>{hi}</h1>
      <p class="alt">{en}</p>
      <div class="meta"><span>{genre}</span><span>हिंदी</span><span>{status_hi}</span><span>लेखक: Deepak Kushwaha</span></div>
      <p class="lead">{lead}</p>
      <div class="actions">
        <a class="btn" href="{pf}" target="_blank" rel="noopener">Pocket FM पर सुनिए</a>
        {second_btn}
      </div>
      <p class="listen-note">सुनने के लिए Pocket FM ऐप चाहिए; ऐप की अपनी शर्तें लागू होती हैं।</p>
      {season_note}
    </div>
    <img class="hero-cover" src="/pocketfm/cover-{slug}.webp" alt="{hi} का कवर — Pocket FM" width="320" height="320" loading="eager">
  </section>

  <article class="series-body">
{latest_block}

      <section class="section">
        <h2>कहानी</h2>
        {story}
      </section>

      <section class="section">
        <h2>कहानी में क्या है</h2>
        <ul>{bullets}</ul>
      </section>
{disclaimer}
      <section class="section">
        <h2>जानकारी</h2>
        <div class="facts-table">
          <div>श्रेणी</div><div>{genre_hi}</div>
          <div>भाषा</div><div>हिंदी</div>
          <div>स्थिति</div><div>{status_full}</div>
          <div>लेखक</div><div>Deepak Kushwaha</div>
          <div>प्लेटफ़ॉर्म</div><div>Pocket FM</div>
          <div>एपिसोड</div><div>अब तक {eps} ({checked} तक)</div>
          <div>नए एपिसोड</div><div>{new_eps}</div>
        </div>
      </section>

      <section class="section">
        <h2>सवाल-जवाब</h2>
        {faq}
      </section>

      <section class="section">
        <h2>दूसरी कहानियाँ</h2>
        <div class="more">{more}</div>
      </section>
  </article>
</main>

<footer class="site-foot">
  <div class="wrap">
    <p>© 2026 Deepak Kushwaha · Prayagraj, Uttar Pradesh</p>
    <p>कहानियाँ <a href="https://pocketfm.com/" target="_blank" rel="noopener">Pocket FM</a> पर प्रकाशित हैं और वहीं सुनने के लिए उपलब्ध हैं।</p>
  </div>
</footer>
<script src="/pocketfm/latest.js" defer></script>
</body>
</html>
"""


def build(story):
    url = f"{BASE}/{story['slug']}.html"
    img = f"{BASE}/cover-{story['slug']}.webp"
    story_html = "\n        ".join(f"<p>{p}</p>" for p in story["story"])
    bullets_html = "\n          ".join(f"<li>{b}</li>" for b in story["bullets"])
    faq_html = "\n        ".join(
        f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in story["faq"])
    more_html = "\n          ".join(
        f'<a href="/pocketfm/{o["slug"]}.html"><img src="/pocketfm/og-{o["slug"]}.png" '
        f'alt="{o["hi"]}" width="1200" height="630" loading="lazy"><span><b>{o["hi"]}</b>'
        f'<small>{o["en"]} · {o["genre_hi"]}</small></span></a>'
        for o in STORIES if o["slug"] != story["slug"])
    if story.get("completed"):
        latest_block = (
            '      <section class="section latest" id="poori-series">\n'
            '        <h2>पूरी सीरीज़</h2>\n'
            '        <div class="latest-card">\n'
            '          <p class="latest-meta"><span class="done-dot" aria-hidden="true"></span> पूरे <b>' + str(story["eps"]) + '</b> एपिसोड <span class="sep">·</span> कहानी पूरी</p>\n'
            '          <h3>यह सीरीज़ पूरी हो चुकी है</h3>\n'
            '          <p>सारे ' + str(story["eps"]) + ' एपिसोड Pocket FM पर उपलब्ध हैं — एपिसोड 1 से शुरू करें और आखिर तक सुनें।</p>\n'
            '          <a class="btn" href="' + story["pf"] + '" target="_blank" rel="noopener">सीरीज़ सुनिए</a>\n'
            '        </div>\n'
            '      </section>')
    else:
        latest_block = (
            '      <section class="section latest" id="aaj-ka-episode">\n'
            '        <h2>आज के एपिसोड में</h2>\n'
            '        <div class="latest-card" data-story="' + story["slug"] + '">\n'
            '          <p class="latest-meta"><span class="live-dot" aria-hidden="true"></span> एपिसोड <b data-field="number">' + str(story["eps"]) + '</b> <span class="sep">·</span> अपडेट: <span data-field="date">' + CHECKED + '</span></p>\n'
            '          <h3 data-field="title">नया एपिसोड Pocket FM पर लाइव है</h3>\n'
            '          <p data-field="teaser">एपिसोड ' + str(story["eps"]) + ' अब Pocket FM पर सुनने के लिए उपलब्ध है। नीचे दिए बटन से सीधे उसी सीरीज़ पर जाएँ और नया एपिसोड सुनें।</p>\n'
            '          <a class="btn" data-field="link" href="' + story["pf"] + '" target="_blank" rel="noopener">यह एपिसोड सुनिए</a>\n'
            '        </div>\n'
            '      </section>')
    disc_html = ""
    if story.get("disclaimer"):
        disc_html = ('      <section class="section"><div class="callout"><p><strong>नोट:</strong> '
                     f'{story["disclaimer"]}</p></div></section>\n')
    jsonld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "CreativeWorkSeries", "@id": url + "#series", "name": story["en"],
         "alternateName": story["hi"], "url": url, "inLanguage": "hi", "genre": story["genre"],
         "author": {"@type": "Person", "name": "Deepak Kushwaha", "url": BASE + "/"},
         "publisher": {"@type": "Organization", "name": "Pocket FM", "url": "https://pocketfm.com/"},
         "sameAs": story["pf"], "description": story["meta"],
         "isPartOf": {"@id": BASE + "/#website"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "कहानियाँ", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": story["hi"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in story["faq"]]}]}, ensure_ascii=False)
    html = HEAD.format(
        title=f'{story["hi"]} ({story["en"]}) – Pocket FM हिंदी ऑडियो सीरीज़ | Deepak Kushwaha',
        meta=story["meta"], url=url, ogtitle=f'{story["hi"]} – Pocket FM हिंदी ऑडियो सीरीज़',
        img=img, jsonld=jsonld, pf=story["pf"]) + BODY.format(
        hi=story["hi"], en=story["en"], genre=story["genre"], genre_hi=story["genre_hi"],
        lead=story["lead"], pf=story["pf"], slug=story["slug"], eps=story["eps"],
        checked=CHECKED, story=story_html, bullets=bullets_html, faq=faq_html,
        more=more_html, disclaimer=disc_html, latest_block=latest_block,
        status_hi=("पूरी हो चुकी सीरीज़" if story.get("completed") else "चल रही सीरीज़"),
        status_full=("पूरी हो चुकी सीरीज़ (Completed)" if story.get("completed") else "चल रही सीरीज़ (Ongoing)"),
        new_eps=("सारे एपिसोड उपलब्ध" if story.get("completed") else "लगभग रोज़"),
        second_btn=('<a class="btn ghost" href="#poori-series">पूरी सीरीज़</a>' if story.get("completed")
                    else '<a class="btn ghost" href="#aaj-ka-episode">आज का एपिसोड</a>'),
        season_note=story.get("season_note", ""))
    with open(story["slug"] + ".html", "w", encoding="utf-8") as f:
        f.write(html)
    return len(html)


if __name__ == "__main__":
    for s in STORIES:
        print(s["slug"], build(s))
