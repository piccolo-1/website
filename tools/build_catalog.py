"""Build the printable wholesale catalog pages (catalog/print-en.html, catalog/print-fr.html).

Run from the repository root:  python3 tools/build_catalog.py
Photos come from catalog/img/ (cut-outs flattened onto their tint as JPEG; regenerate when photos change).
Then save them as PDFs (see tools/print_catalog.mjs) into assets/les-delices-nadia-catalog-{en,fr}.pdf.
Contact details come from CONTACT below: update them along with the website.
"""
import html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from flavours import FLAVOURS, NUTS, CATEGORIES, CATEGORY, SKU, SMALL, WEIGHT, WEIGHT_SMALL, WEIGHT_4PACK, WEIGHT_TRAY

CONTACT = {'email': 'hello@lesdelicesnadia.com', 'phone': '+1 (514) 000-0000', 'web': 'lesdelicesnadia.com'}
YEAR = '2026'

T = {
 'en': dict(
   title='Wholesale catalog', tagline='Handmade cookies · Made in Montréal', products='The range',
   products_note='Regular cookies come baked and individually wrapped, or as frozen dough to bake on site. Small cookies come by the dozen.',
   size='Size', small='Small', sold_by='Sold by', dozen='The dozen', box12='Box of 12',
   code='Item', net='Net wt', case='Case', shelf='Shelf life', units='12 units', days='21 days',
   baked='Baked, wrapped', frozen='Frozen dough', nuts='Contains tree nuts',
   order_title='Formats & ordering', pricing='Pricing on request',
   pricing_text='Tell us your business type, locations and volumes, and we’ll send case pricing and a free sample box within one working day.',
   formats=[('Baked & individually wrapped', '4.5 oz (128 g) · 12 per case · 21 days at room temperature. Bilingual EN/FR labels.'),
            ('Frozen dough', 'Pre-portioned dough balls. Bake from frozen in 12 minutes. Keeps 6 months frozen.'),
            ('Shelf-ready display tray', '12 wrapped singles in a tray that goes straight from case to counter.'),
            ('Assorted 4-pack gift box', '18 oz (510 g) · 6 per case.')],
   foodservice='Cafés & food service', foodservice_text='Cases of 24, 48 or 96+ cookies, any mix of flavours, weekly standing orders.',
   corporate='Corporate & events', corporate_text='Branded gift boxes, logo cookies and white label for larger accounts.',
   contact='Contact', allergens='All products contain wheat, milk and egg and are made in a facility that handles tree nuts.',
   page='Page'),
 'fr': dict(
   title='Catalogue de gros', tagline='Biscuits faits à la main · Fait à Montréal', products='La gamme',
   products_note='Les biscuits réguliers sont offerts cuits et emballés individuellement, ou en pâte congelée à cuire sur place. Les petits biscuits sont vendus à la douzaine.',
   size='Format', small='Petit', sold_by='Vendu à la', dozen='Douzaine', box12='Boîte de 12',
   code='Article', net='Poids net', case='Caisse', shelf='Conservation', units='12 unités', days='21 jours',
   baked='Cuit, emballé', frozen='Pâte congelée', nuts='Contient des noix',
   order_title='Formats et commandes', pricing='Prix sur demande',
   pricing_text='Indiquez-nous votre type d’entreprise, vos emplacements et vos volumes : nous vous enverrons nos prix à la caisse et une boîte d’échantillons gratuite en un jour ouvrable.',
   formats=[('Cuits et emballés individuellement', '4,5 oz (128 g) · 12 par caisse · 21 jours à température ambiante. Étiquettes bilingues FR/EN.'),
            ('Pâte congelée', 'Boules de pâte portionnées. Cuisson directement du congélateur en 12 minutes. Se conserve 6 mois congelée.'),
            ('Présentoir prêt pour la tablette', '12 biscuits emballés dans un présentoir qui passe directement de la caisse au comptoir.'),
            ('Boîte-cadeau assortie de 4', '18 oz (510 g) · 6 par caisse.')],
   foodservice='Cafés et restauration', foodservice_text='Caisses de 24, 48 ou 96+ biscuits, toutes les saveurs au choix, commandes hebdomadaires récurrentes.',
   corporate='Entreprises et événements', corporate_text='Boîtes-cadeaux personnalisées, biscuits à votre logo et marque blanche pour les grands comptes.',
   contact='Contact', allergens='Tous nos produits contiennent du blé, du lait et des œufs et sont fabriqués dans un établissement qui manipule des noix.',
   page='Page'),
}

e = html.escape

# French text for strings shared with the website comes from i18n.js (the site's dictionary).
def _site_fr():
    import json, re
    src = open('i18n.js', encoding='utf-8').read().split('const FR_FORMATS')[0]
    out = {}
    for m in re.finditer(r"^\s*('(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\"):\s*\n?\s*('(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\")", src, re.M):
        k, v = (eval(x) for x in m.groups())
        out[k] = v
    return out
SITE_FR = _site_fr()
EXTRA_FR = {
    'Cookies worth putting on the counter.': 'Des biscuits dignes de votre comptoir.',
    'Made to be broken open.': 'Faits pour être partagés.',
    'Our story': 'Notre histoire', 'Wholesale': 'Vente en gros', 'For home & gifting': 'Pour la maison et les cadeaux',
    'Build your own box': 'Composez votre boîte', 'Choose a size, then pick any mix of flavours.': 'Choisissez un format, puis composez votre mélange de saveurs.',
    'Order at': 'Commandez sur', 'Fresh from the oven': 'Tout juste sortis du four',
    'Branded versions of every box are available for corporate gifting.': 'Chaque boîte existe aussi en version personnalisée pour les cadeaux d’entreprise.',
    'Cafés & food service': 'Cafés et restauration', 'Corporate & events': 'Entreprises et événements',
}
def L(text, lang):
    if lang == 'en':
        return text
    fr = EXTRA_FR.get(text) or SITE_FR.get(text)
    if fr is None:
        raise KeyError(f'No French for: {text!r} (add it to i18n.js or EXTRA_FR)')
    return fr
CSS = '''
@page { size: Letter; margin: 0; }
* { box-sizing: border-box; }
:root { --burgundy: #74202c; --cream: #f7eedf; --cream-2: #efe1cc; --ink: #3a1117; --muted: #8a5a5f; --line: rgba(116, 32, 44, .16); --rose: #b4485a; }
html, body { margin: 0; background: #fff; color: var(--ink); font-family: "Inter", system-ui, sans-serif; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
h1, h2, h3 { font-family: "Fraunces", Georgia, serif; font-weight: 400; margin: 0; letter-spacing: -.01em; }
.page { width: 8.5in; height: 11in; padding: .55in .6in; position: relative; overflow: hidden; page-break-after: always; background: var(--cream); display: flex; flex-direction: column; }
.page:last-child { page-break-after: auto; }
.mark { display: block; background: currentColor; -webkit-mask: var(--src) center / contain no-repeat; mask: var(--src) center / contain no-repeat; }
.mark--full { --src: url("../assets/logo.png"); aspect-ratio: 958 / 816; }
.mark--word { --src: url("../assets/logo-wordmark.png"); aspect-ratio: 958 / 588; }
.eyebrow { font-size: 8pt; letter-spacing: .18em; text-transform: uppercase; font-weight: 600; color: var(--muted); margin: 0 0 6pt; }

.cover { background: var(--burgundy); color: var(--cream); justify-content: space-between; }
.cover .mark--full { width: 3.4in; color: var(--cream); margin-top: .6in; }
.cover h1 { font-size: 44pt; line-height: 1; }
.cover h1 em { color: #f0bcb4; font-weight: 300; }
.cover .tag { font-size: 12pt; opacity: .8; margin-top: 10pt; }
.cover .cookies { display: flex; gap: 6pt; margin-top: 26pt; }
.cover .cookies img { width: 1.05in; }
.cover footer { display: flex; justify-content: space-between; font-size: 9.5pt; opacity: .85; border-top: 1px solid rgba(247,238,223,.3); padding-top: 12pt; }

.head { display: flex; justify-content: space-between; align-items: flex-end; margin-bottom: 14pt; }
.head h2 { font-size: 24pt; }
.head .mark--word { width: .9in; color: var(--burgundy); }
.note { font-size: 9pt; color: var(--muted); margin: -6pt 0 12pt; }
.grid { display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(4, minmax(0, 1fr)); gap: 9pt; flex: 1; min-height: 0; margin-bottom: .15in; }
.item { background: #fff; border-radius: 12pt; display: grid; grid-template-columns: 1.2in 1fr; overflow: hidden; }
.item__img { background: var(--tint); display: grid; place-items: center; }
.item__img img { width: 92%; }
.item__body { padding: 7pt 11pt; display: flex; flex-direction: column; gap: 2pt; min-width: 0; }
.meta { font-size: 6.2pt; letter-spacing: .1em; white-space: nowrap; text-transform: uppercase; color: var(--muted); font-weight: 600; }
.item h3 { font-size: 13pt; line-height: 1.1; }
.alt { font-size: 7.5pt; color: var(--muted); font-style: italic; margin-top: -2pt; }
.desc { font-size: 7.4pt; line-height: 1.35; color: #5f3036; margin: 0; }
.specs { display: grid; grid-template-columns: repeat(3, auto); justify-content: start; column-gap: 6pt; margin: 2pt 0 0; padding-top: 5pt; border-top: 1px solid var(--line); }
.specs dt { white-space: nowrap; font-size: 5.6pt; letter-spacing: .06em; text-transform: uppercase; color: var(--muted); font-weight: 600; }
.specs dd { margin: 0; font-size: 7.6pt; font-weight: 600; white-space: nowrap; }
.chips { display: flex; flex-wrap: wrap; gap: 3pt; margin-top: auto; }
.chips span { font-size: 6.5pt; font-weight: 600; padding: 2pt 6pt; border-radius: 99pt; background: var(--cream-2); color: #5f3036; }
.chips .nuts { background: transparent; color: var(--rose); padding-left: 0; }
.pageno { position: absolute; bottom: .3in; right: .6in; font-size: 7.5pt; color: var(--muted); }

.order h2 { font-size: 24pt; margin-bottom: 14pt; }
.formats { display: grid; grid-template-columns: 1fr 1fr; gap: 10pt; }
.box { background: #fff; border-radius: 12pt; padding: 14pt 16pt; }
.box h3 { font-size: 13pt; margin-bottom: 4pt; }
.box p { font-size: 9pt; line-height: 1.45; margin: 0; color: #5f3036; }
.pricing { margin-top: 16pt; background: var(--burgundy); color: var(--cream); border-radius: 14pt; padding: 20pt 22pt; display: grid; grid-template-columns: 1.2fr 1fr; gap: 20pt; align-items: center; }
.pricing h3 { font-size: 22pt; }
.pricing h3 em { color: #f0bcb4; font-weight: 300; }
.pricing p { font-size: 9.5pt; line-height: 1.5; opacity: .9; margin: 6pt 0 0; }
.pricing dl { margin: 0; display: grid; gap: 6pt; font-size: 10pt; }
.pricing dt { font-size: 7pt; letter-spacing: .14em; text-transform: uppercase; opacity: .7; }
.pricing dd { margin: 0 0 4pt; font-weight: 600; }
.allergens { margin-top: auto; font-size: 8pt; color: var(--muted); border-top: 1px solid var(--line); padding-top: 10pt; }
.cover__line { font-family: "Fraunces", Georgia, serif; font-style: italic; font-weight: 300; font-size: 20pt; color: #f0bcb4; margin: 14pt 0 0; }
.lead { font-size: 24pt; line-height: 1.08; margin: 0 0 8pt; max-width: 6.2in; }
.lead em { color: var(--burgundy); font-weight: 300; }
.intro { font-size: 9.5pt; line-height: 1.5; color: #5f3036; margin: 0 0 14pt; max-width: 6.4in; }
.small { font-size: 7.5pt; color: var(--muted); margin: 6pt 0 12pt; line-height: 1.4; }
.page .eyebrow { margin-top: 4pt; }
h4 { font-family: "Fraunces", Georgia, serif; font-weight: 500; font-size: 11.5pt; margin: 0 0 3pt; }
.photos { display: grid; grid-template-columns: minmax(0,1.25fr) minmax(0,1fr) minmax(0,1fr); gap: 8pt; height: 3.3in; margin-bottom: 18pt; }
.photos img, .gallery img, .gbox img { width: 100%; height: 100%; min-height: 0; object-fit: cover; border-radius: 10pt; display: block; }
.pillars { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14pt; margin-bottom: 16pt; }
.pillars .num { font-family: "Fraunces", Georgia, serif; font-size: 18pt; color: var(--rose); display: block; margin-bottom: 4pt; }
.pillars p, .why p, .steps p, .gbox p, .case li { font-size: 8.3pt; line-height: 1.45; color: #5f3036; margin: 0; }
.story .found { margin-top: auto; }
.grid--short { flex: 0 0 auto; grid-template-rows: repeat(2, 2.15in); margin-bottom: 12pt; }
.banner { flex: 1; margin: 0 0 .15in; position: relative; border-radius: 12pt; overflow: hidden; min-height: 0; }
.banner img { width: 100%; height: 100%; object-fit: cover; display: block; }
.banner figcaption { position: absolute; left: 16pt; bottom: 14pt; font-family: "Fraunces", Georgia, serif; font-style: italic; font-size: 22pt; color: #fff; text-shadow: 0 2px 12px rgba(0,0,0,.45); }
.stats { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); background: var(--burgundy); color: var(--cream); border-radius: 14pt; padding: 16pt 18pt; gap: 10pt; margin-bottom: 16pt; }
.stats strong { font-family: "Fraunces", Georgia, serif; font-weight: 400; font-size: 26pt; display: block; line-height: 1; }
.stats small { font-size: 12pt; margin-left: 2pt; color: #f0bcb4; }
.stats span { font-size: 8pt; opacity: .85; display: block; margin-top: 4pt; }
.found ul, .claims { list-style: none; padding: 0; margin: 0 0 14pt; display: flex; flex-wrap: wrap; gap: 5pt; }
.found li, .claims li { font-size: 8pt; font-weight: 600; padding: 4pt 9pt; border-radius: 99pt; background: #fff; color: var(--burgundy); border: 1px solid var(--line); }
table.spec { width: 100%; border-collapse: collapse; background: #fff; border-radius: 10pt; overflow: hidden; font-size: 8pt; }
.spec th { text-align: left; font-size: 6.5pt; letter-spacing: .1em; text-transform: uppercase; color: var(--cream); background: var(--burgundy); padding: 6pt 8pt; font-weight: 600; }
.spec td { padding: 4.6pt 7pt; border-top: 1px solid var(--line); }
.spec th { padding: 6pt 7pt; }
.spec td { white-space: nowrap; }
.spec td:first-child { font-weight: 600; }
.why { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 9pt; margin-top: auto; }
.why > div, .case, .gbox { background: #fff; border-radius: 12pt; padding: 12pt 14pt; }
.cases { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 9pt; margin-bottom: 12pt; }
.case { position: relative; }
.case strong { font-family: "Fraunces", Georgia, serif; font-weight: 400; font-size: 30pt; color: var(--burgundy); display: block; line-height: 1; margin-bottom: 4pt; }
.case ul { padding-left: 12pt; margin: 4pt 0 0; }
.case--hot { background: var(--burgundy); color: var(--cream); }
.case--hot strong, .case--hot li { color: var(--cream); }
.badge { position: absolute; top: 10pt; right: 10pt; font-size: 6.5pt; font-weight: 600; letter-spacing: .08em; text-transform: uppercase; background: #f0bcb4; color: var(--burgundy); padding: 3pt 7pt; border-radius: 99pt; z-index: 1; }
.offers { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 9pt; margin-bottom: 12pt; }
.offers .box { padding: 11pt 14pt; }
.offers .box h3 { font-size: 12pt; }
.offers .box p { font-size: 8.5pt; }
.steps { list-style: none; padding: 0; margin: 0; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12pt; }
.steps span { display: inline-grid; place-items: center; width: 20pt; height: 20pt; border-radius: 50%; background: var(--burgundy); color: var(--cream); font-size: 9pt; font-weight: 600; margin-bottom: 6pt; }
.order .pricing { margin-top: auto; }
.gboxes { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 9pt; margin-bottom: 14pt; }
.gbox { position: relative; padding: 0 0 10pt; overflow: hidden; }
.gbox img { height: 1.75in; border-radius: 0; margin-bottom: 8pt; }
.gbox h4, .gbox p { padding: 0 10pt; }
.gallery { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 6pt; height: 1.45in; margin-bottom: 18pt; }
.quotes { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12pt; }
.quotes figure { margin: 0; border-left: 2px solid var(--rose); padding-left: 10pt; }
.quotes blockquote { margin: 0 0 6pt; font-family: "Fraunces", Georgia, serif; font-style: italic; font-size: 10.5pt; line-height: 1.35; }
.quotes figcaption { font-size: 7.5pt; color: var(--muted); }
.home .allergens { margin-top: auto; }
'''

LIFE = '../assets/life/'

def head(title, lang):
    return f'<div class="head"><h2>{e(L(title, lang))}</h2><span class="mark mark--word"></span></div>'

def story_page(lang):
    pillars = [('01', 'Proper ingredients', 'Real butter, good chocolate in generous chunks, proper pistachio cream. No shortcuts.'),
               ('02', 'Rested 48 hours', 'Every batch of dough rests for two days. It deepens the toffee flavour and gives that crisp-edge, soft-centre bite.'),
               ('03', 'Baked to order', 'We bake against orders, not forecasts, so nothing sits on a shelf. What arrives with you was dough a day or two ago.')]
    stats = [('120', '+', 'Stockists'), ('48', 'hr', 'From order to delivery'), ('12', '', 'Units per retail case'), ('21', 'days', 'Shelf life, wrapped')]
    found = ['Épiceries fines', 'Grocery stores', 'Independent cafés', 'Boutique hotels', 'Office pantries', 'Event caterers', 'Delis']
    unit = {'hr': 'h', 'days': 'jours', '+': '+', '': ''}
    photos = ''.join(f'<img src="{LIFE}{f}.webp" alt="">' for f in ('hero-stack-trio', 'g-knife-cut', 'g-cookies-group'))
    return f'''<section class="page story">
  {head('Our story', lang)}
  <h3 class="lead">{e(L("Started in Nadia's kitchen,", lang))} <em>{e(L('still made by hand.', lang))}</em></h3>
  <p class="intro">{e(L("What began as weekend batches for friends and family grew into a bakery supplying businesses and homes alike. The recipes haven't changed, and neither has the way we make them.", lang))}</p>
  <div class="photos">{photos}</div>
  <div class="pillars">{''.join(f'<div><span class="num">{n}</span><h4>{e(L(h, lang))}</h4><p>{e(L(d, lang))}</p></div>' for n, h, d in pillars)}</div>
  <div class="stats">{''.join(f'<div><strong>{v}<small>{e(u if lang == "en" else unit[u])}</small></strong><span>{e(L(l, lang))}</span></div>' for v, u, l in stats)}</div>
  <div class="found"><p class="eyebrow">{e(L('Found in', lang))}</p><ul>{''.join(f'<li>{e(L(x, lang))}</li>' for x in found)}</ul></div>
  <span class="pageno">Page 2</span>
</section>'''

def wholesale_page(lang, t, n):
    claims = ['Made in Montréal', 'Individually wrapped', 'Bilingual EN/FR labels', 'Shelf-ready display trays', 'Fresh or frozen dough']
    cols = ['Product', 'Format', 'Net wt', 'Units / case', 'Shelf life', 'Storage']
    days = L('21 days', lang)
    amb = 'Ambient' if lang == 'en' else 'Ambiante'
    rows = []
    for h, en, fr, *_ in FLAVOURS:
        name = en if lang == 'en' else fr
        if h in SMALL:
            rows.append((name, L('Box of 12, small', lang), WEIGHT_SMALL[lang] + (' each' if lang == 'en' else ' chacun'), '—'))
        else:
            rows.append((name, L('Single, wrapped', lang), WEIGHT[lang], '12'))
    rows.append((L('Assorted 4-pack', lang), L('Gift box', lang), WEIGHT_4PACK[lang], '6'))
    rows.append((L('Display tray', lang), L('12 singles, shelf-ready', lang), WEIGHT_TRAY[lang], '1'))
    body = ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td><td>{d}</td><td>{e(days)}</td><td>{e(amb)}</td></tr>' for a, b, c, d in rows)
    why = [('Built for the shelf', 'Individually wrapped singles and display trays that go straight from case to counter.'),
           ('Québec-ready labels', 'Bilingual English and French packaging on every product.'),
           ('Sell-through support', 'Shelf talkers, product photos and in-store tasting days for new stockists.'),
           ('Reliable supply', 'Standing orders and direct delivery across Greater Montréal.')]
    return f'''<section class="page wholesale">
  {head('Wholesale', lang)}
  <h3 class="lead">{e(L('The cookie your customers', lang))} <em>{e(L('come back for.', lang))}</em></h3>
  <p class="intro">{e(L('From épiceries fines and grocery shelves to café counters and office pantries. Shelf-ready packaging for retail, bulk cases for food service, and custom boxes for events.', lang))}</p>
  <ul class="claims">{''.join(f'<li>{e(L(c, lang))}</li>' for c in claims)}</ul>
  <p class="eyebrow">{e(L('Product specs', lang))}</p>
  <table class="spec"><thead><tr>{''.join(f'<th>{e(L(c, lang))}</th>' for c in cols)}</tr></thead><tbody>{body}</tbody></table>
  <p class="small">{e(L('UPC codes, nutrition facts and full ingredient lists are on our sell sheet. Contains wheat, milk and egg; pistachio, almond and hazelnut flavours contain tree nuts.', lang))}</p>
  <div class="why">{''.join(f'<div><h4>{e(L(a, lang))}</h4><p>{e(L(b, lang))}</p></div>' for a, b in why)}</div>
  <span class="pageno">{t['page']} {n}</span>
</section>'''

def ordering_page(lang, t, n):
    cases = [('24', 'Starter case', ['Up to 2 flavours', 'Baked or frozen dough', 'Ideal for trialling a counter'], ''),
             ('48', 'Café case', ['Mix all flavours', 'Weekly standing orders', 'Free display cards & menu photos'], 'Most popular'),
             ('96+', 'Volume', ['Any mix, any volume', 'Tiered pricing', '30-day terms'], '')]
    offers = [('Baked & delivered', 'Fully baked, wrapped or loose for display. Great for grab-and-go counters.'),
              ('Frozen dough', 'Pre-portioned dough balls. Bake from frozen in 12 minutes for warm cookies all day.'),
              ('Branded gift boxes', 'Boxes with your logo, a printed note and your choice of flavours. For clients, teams and launches.'),
              ('White label', 'Your brand, our bake. Recipe development and packaging support for larger accounts.')]
    steps = [('Get in touch', 'Tell us about your stores or business and volumes.'),
             ('Taste the range', 'We send our sell sheet and a free sample box.'),
             ('Set up your account', 'Simple case pricing, standing orders, 30-day terms.'),
             ('Watch them sell', 'Shelf talkers, photos and tasting days included.')]
    case_html = ''.join(f'''<div class="case{' case--hot' if badge else ''}">{f'<span class="badge">{e(L(badge, lang))}</span>' if badge else ''}<strong>{size}</strong><h4>{e(L(name, lang))}</h4><ul>{''.join(f'<li>{e(L(x, lang))}</li>' for x in items)}</ul></div>''' for size, name, items, badge in cases)
    return f'''<section class="page order">
  {head(t['order_title'], lang) if lang == 'en' else f'<div class="head"><h2>{e(t["order_title"])}</h2><span class="mark mark--word"></span></div>'}
  <p class="eyebrow">{e(L('Cafés & food service', lang))}</p>
  <div class="cases">{case_html}</div>
  <div class="offers">{''.join(f'<div class="box"><h3>{e(L(a, lang))}</h3><p>{e(L(b, lang))}</p></div>' for a, b in offers)}</div>
  <p class="eyebrow">{e(L('How it works', lang))}</p>
  <ol class="steps">{''.join(f'<li><span>{i}</span><h4>{e(L(a, lang))}</h4><p>{e(L(b, lang))}</p></li>' for i, (a, b) in enumerate(steps, 1))}</ol>
  <div class="pricing">
    <div><h3><em>{e(t['pricing'])}</em></h3><p>{e(t['pricing_text'])}</p></div>
    <dl><dt>{t['contact']}</dt><dd>{CONTACT['email']}</dd><dd>{CONTACT['phone']}</dd><dd>{CONTACT['web']}</dd></dl>
  </div>
  <span class="pageno">{t['page']} {n}</span>
</section>'''

def home_page(lang, t, n):
    boxes = [('box-taster', 'The Taster', '4 cookies · Salted Chocolate Chunk', ''),
             ('box-gift', 'The Gift Box', '6 cookies · ribbon & handwritten note', 'Most gifted'),
             ('box-collection', 'The Full Collection', '12 cookies · a mix of our favourites', ''),
             ('tray-wide', 'Build your own box', 'Choose a size, then pick any mix of flavours.', '')]
    perks = ['Boxes of 4, 6 or 12', 'Nationwide delivery', 'Local collection available']
    gallery = ['g-nutella-drizzle', 'g-pistachio-close', 'g-almond-sugar', 'g-blueberry-side', 'g-sea-salt', 'g-hand-nutella']
    quotes = [('“They outsell everything else on our counter. Customers ask for them by name.”', 'Owner, independent coffee shop'),
              ('“The frozen dough is a game-changer. Warm cookies all afternoon with zero waste.”', 'Head chef, boutique hotel'),
              ("“Ordered a box of 12 for my mum's birthday. Gone in a day. Ordering again.”", 'Home customer')]
    box_html = ''.join(f'''<div class="gbox">{f'<span class="badge">{e(L(b, lang))}</span>' if b else ''}<img src="{LIFE}{img}.webp" alt=""><h4>{e(L(name, lang))}</h4><p>{e(L(d, lang))}</p></div>''' for img, name, d, b in boxes)
    return f'''<section class="page home">
  {head('For home & gifting', lang)}
  <h3 class="lead">{e(L('Gift boxes and', lang))} <em>{e(L('build-your-own boxes.', lang))}</em></h3>
  <p class="intro">{e(L('Small batches for birthdays, thank-yous and treats, delivered or ready for pickup.', lang))} {e(L('Branded versions of every box are available for corporate gifting.', lang))}</p>
  <ul class="claims">{''.join(f'<li>{e(L(p, lang))}</li>' for p in perks)}<li>{e(L('Order at', lang))} {CONTACT['web']}</li></ul>
  <div class="gboxes">{box_html}</div>
  <p class="eyebrow">{e(L('Fresh from the oven', lang))}</p>
  <div class="gallery">{''.join(f'<img src="{LIFE}{g}.webp" alt="">' for g in gallery)}</div>
  <div class="quotes">{''.join(f'<figure><blockquote>{e(L(q, lang))}</blockquote><figcaption>{e(L(c, lang))}</figcaption></figure>' for q, c in quotes)}</div>
  <p class="allergens">{e(t['allergens'])}</p>
  <span class="pageno">{t['page']} {n}</span>
</section>'''

def build(lang):
    t = T[lang]
    other_name = {f[0]: (f[2] if lang == 'en' else f[1]) for f in FLAVOURS}
    cat = {k: (en if lang == 'en' else fr) for k, en, fr in CATEGORIES}
    pages = []
    cover_cookies = ''.join(f'<img src="img/cover-{h}.jpg" alt="">' for h in
                            ['pistachio', 'cookies-and-cream', 'salted-chocolate-chunk', 'almond-amaretti', 'lemon-blueberry'])
    pages.append(f'''<section class="page cover">
  <span class="mark mark--full" role="img" aria-label="Les délices Nadia"></span>
  <div>
    <p class="eyebrow" style="color:#f0bcb4">{YEAR}</p>
    <h1>{e(t['title'])}</h1>
    <p class="tag">{e(t['tagline'])}</p>
    <p class="cover__line">{e(L('Cookies worth putting on the counter.', lang))}</p>
    <div class="cookies">{cover_cookies}</div>
  </div>
  <footer><span>{CONTACT['web']}</span><span>{CONTACT['email']}</span><span>{CONTACT['phone']}</span></footer>
</section>''')
    pages.append(story_page(lang))
    per_page = 8
    ordered = [f for f in FLAVOURS if f[0] not in SMALL] + [f for f in FLAVOURS if f[0] in SMALL]
    chunks = [ordered[i:i + per_page] for i in range(0, len(ordered), per_page)]
    for n, chunk in enumerate(chunks, 3):
        cards = ''
        for h, en, fr, de, dfr, badge, band, tint in chunk:
            name, desc = (en, de) if lang == 'en' else (fr, dfr)
            nuts = f'<span class="nuts">⚠ {e(t["nuts"])}</span>' if h in NUTS else ''
            if h in SMALL:
                specs = f"<div><dt>{t['net']}</dt><dd>{WEIGHT_SMALL[lang]}</dd></div><div><dt>{t['sold_by']}</dt><dd>{e(t['dozen'])}</dd></div><div><dt>{t['shelf']}</dt><dd>{t['days']}</dd></div>"
                chips = f"<span>{e(t['box12'])}</span>"
            else:
                specs = f"<div><dt>{t['net']}</dt><dd>{WEIGHT[lang]}</dd></div><div><dt>{t['case']}</dt><dd>{t['units']}</dd></div><div><dt>{t['shelf']}</dt><dd>{t['days']}</dd></div>"
                chips = f"<span>{e(t['baked'])}</span><span>{e(t['frozen'])}</span>"
            cards += f'''
    <article class="item">
      <div class="item__img" style="--tint:{tint}"><img src="img/{h}.jpg" alt=""></div>
      <div class="item__body">
        <p class="meta">{t['code']} {SKU[h]} · {e(cat[CATEGORY[h]])}</p>
        <h3>{e(name)}</h3>
        <p class="alt">{e(other_name[h])}</p>
        <p class="desc">{e(desc)}</p>
        <dl class="specs">{specs}</dl>
        <div class="chips">{chips}{nuts}</div>
      </div>
    </article>'''
        banner = f'<figure class="banner"><img src="{LIFE}tray-wide.webp" alt=""><figcaption>{e(L("Made to be broken open.", lang))}</figcaption></figure>'
        intro = f'<p class="note">{e(t["products_note"])}</p>' if n == 3 else ''
        pages.append(f'''<section class="page">
  <div class="head"><h2>{e(t['products'])}</h2><span class="mark mark--word"></span></div>
  {intro}
  <div class="grid{' grid--short' if len(chunk) <= 4 else ''}">{cards}
  </div>{banner if len(chunk) <= 4 else ''}
  <span class="pageno">{t['page']} {n}</span>
</section>''')
    n = len(chunks) + 3
    pages.append(wholesale_page(lang, t, n))
    pages.append(ordering_page(lang, t, n + 1))
    pages.append(home_page(lang, t, n + 2))
    return f'''<!doctype html>
<html lang="{'fr-CA' if lang == 'fr' else 'en'}"><head><meta charset="utf-8">
<title>Les délices Nadia — {e(t['title'])} {YEAR}</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..600;1,9..144,300..600&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
{chr(10).join(pages)}
</body></html>
'''

os.makedirs('catalog', exist_ok=True)
for lang in ('en', 'fr'):
    open(f'catalog/print-{lang}.html', 'w', encoding='utf-8').write(build(lang))
print('wrote catalog/print-en.html and catalog/print-fr.html')
