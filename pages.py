#!/usr/bin/env python3
"""Static (non-CMS) pages: home, index pages, in-stock, quarry, about, contact, privacy, sitemap, robots, 404.
Text was read from the live Framer site on 3 Dec 2026."""
import os, re, json, glob, datetime
import build as B
from build import E, SITE, WA, picture, pic_url, row, write, shell

FR = 'https://framerusercontent.com/images/'
TEL = 'tel:+447423290778'
MAIL = 'info@marlastone.co.uk'


def pic(fid, name, alt, sizes='100vw', eager=False, cls=''):
    return picture(FR + fid, name, alt, sizes, eager=eager, cls=cls)


def hero(fid, name, alt, h1, sub='', extra='', cls='tall'):
    return '<div class="hero %s">%s<div class="hero-copy"><h1>%s</h1>%s%s</div></div>' % (
        cls, pic(fid, name, alt, eager=True), h1, '<p>%s</p>' % sub if sub else '', extra)


SCRL = '<a class="scrl" href="#main-start" aria-label="Scroll down"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v15M5.5 12.5 12 19l6.5-6.5"/></svg></a>'


def full(h, strip=''):
    return h.replace('class="hero tall', 'class="hero tall full', 1)[:-6] + strip + SCRL + '</div>'


def strip(label, items):
    return '<nav class="ct-strip mstrip" aria-label="%s">' % label + ''.join('<a href="#%s">%s</a>' % (i, E(t)) for i, t in items) + '</nav>'


def crumbs(*items):
    out = ['<a href="/">Home</a>']
    for i, (name, url) in enumerate(items):
        out.append('<span>&gt;</span>' + ('<b>%s</b>' % E(name) if i == len(items) - 1 else '<a href="%s">%s</a>' % (url, E(name))))
    return '<nav class="crumbs" aria-label="Breadcrumb">%s</nav>' % ''.join(out)


def crumb_ld(*items):
    els = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
    for name, url in items:
        els.append({"@type": "ListItem", "position": len(els) + 1, "name": name, "item": SITE + url})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": els}


def help_box(title, text, more=('/materials', 'Explore materials')):
    return f'''<section class="help"><h3>{title}</h3><p>{text}</p>
<div class="cta"><a class="btn solid" href="{WA}" rel="noopener">Ask on WhatsApp</a><a class="btn" href="/contact">Start the conversation</a></div>
<a class="more" href="{more[0]}">{more[1]}</a></section>'''


def split(kicker, h, body, fid, name, alt, flip=False, btn=None):
    b = ''.join('<a class="btn%s" href="%s">%s</a>' % (' solid' if i == 0 else '', u, t) for i, (u, t) in enumerate(btn or []))
    return '<section class="split%s"><div class="split-img">%s</div><div class="split-txt">%s<h2>%s</h2>%s%s</div></section>' % (
        ' flip' if flip else '', pic(fid, name, alt, '(max-width:820px) 100vw, 50vw'), '<span class="kicker">%s</span>' % kicker if kicker else '', h, body,
        '<div class="cta left">%s</div>' % b if b else '')


def section(h, text, cards, cls='', more=None):
    m = '<a class="more" href="%s">%s</a>' % more if more else ''
    return '<section class="related %s"><div class="rel-head"><h2>%s</h2><div class="rel-text"><p>%s</p></div></div><div class="cards">%s</div>%s</section>' % (cls, h, text, cards, m)


def faq(title, qa):
    items = ''.join('<details><summary>%s</summary><div><p>%s</p></div></details>' % (E(q), a) for q, a in qa)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r'<[^>]+>', '', a)}} for q, a in qa]}
    return '<section class="faq"><h2>%s</h2>%s</section>' % (title, items), ld


def otile(url, img, title, text='', tag=''):
    return '<a class="otile" href="%s">%s%s<em class="arr" aria-hidden="true">→</em><span><b>%s</b>%s</span></a>' % (url, img, '<small>%s</small>' % E(tag) if tag else '', title, '<i>%s</i>' % E(text) if text else '')



# ---------------------------------------------------------------- stock
STOCK = B.load('in-stock.csv')
LOTS = {
    'green-onyx-20mm-polished': dict(
        h1='Green Onyx Slabs in Stock', name='Green Onyx',
        title='Green Onyx Slabs in Stock London, 20 mm Polished | Marla Stone',
        desc='Green Onyx slabs in UK stock: 24 polished slabs, 20 mm, 2100–2400 × 1600–1700 mm. View them at Great Amwell; cut and installed in London.',
        hero='Green Onyx slabs in UK stock: 24 polished slabs, 20 mm, in six bundles of four, 2100–2400 × 1600–1700 mm. View them at Great Amwell; cut and installed in London.',
        pv='-b6',
        photos=[('vokeVzEzd8ayxZHqsckhuMKHvY.jpg', 'Green Onyx slabs in stock in London: polished 20 mm slab from Bundle 6, c. 2400 x 1600 mm, lot of 24 slabs'),
                ('bF6brinZiVZ3x9k5owWSjTidmn8.jpg', 'Green Onyx slabs in stock in London: lot of 24 polished 20 mm slabs in six bundles'),
                ('XntGPQjgl9s7wykv1Tird11uRoE.jpg', 'Green Onyx polished slab, Bundle 1, c. 2400 x 1600 mm, 20 mm thick, in UK stock'),
                ('b4ULjYurWBYh5uW2IRmEq9anQa8.jpg', 'Green Onyx polished slab, Bundle 2, c. 2400 x 1600 mm, 20 mm thick, in UK stock'),
                ('sH1BJDotPBVmo1ay2d4QVxIIOm8.jpg', 'Green Onyx polished slab, Bundle 3, c. 2110 x 1650 mm, 20 mm thick, in UK stock'),
                ('sszfTUC9G0Uwrp0vzaQwAc3vym0.jpg', 'Green Onyx polished slab, Bundle 4, c. 2100 x 1700 mm, 20 mm thick, in UK stock'),
                ('itH5aWDnty1McX11kBTHNFJZDMQ.jpg', 'Green Onyx polished slab, Bundle 5, c. 2100 x 1700 mm, 20 mm thick, in UK stock')],
        bundles=[('Bundle 1', 'c. 2400 × 1600 mm'), ('Bundle 2', 'c. 2400 × 1600 mm'), ('Bundle 3', 'c. 2110 × 1650 mm'),
                 ('Bundle 4', 'c. 2100 × 1700 mm'), ('Bundle 5', 'c. 2100 × 1700 mm'), ('Bundle 6', 'c. 2400 × 1600 mm')],
        text=['Twenty-four polished Green Onyx slabs are held in stock at our Great Amwell workshop in Hertfordshire. They are 20 mm thick and kept in six bundles of four, with slabs from 2100 to 2400 mm long and 1600 to 1700 mm high. Each bundle has its own colour and veining, so we can show you which slabs work together for a wall, a bar front or a vanity.',
              'This Green Onyx has a pale mint to sea-green ground broken by honey, rust and wine-red veins. Some bundles carry broad caramel bands, others a fine web of veining. Onyx lets light through, so these slabs suit backlit walls, bar fronts and reception desks as well as vanities, fireplaces and table tops. It is softer than marble, so we recommend it for walls and low-wear surfaces rather than busy floors or kitchen worktops.',
              'View the slabs at Great Amwell before you choose. We cut, edge and finish them in our UK workshop and install across London. Prices are given on request, based on the number of slabs and the work required.'],
        links=[('/materials/onyx', 'All onyx'), ('/guides/backlit-onyx-feature-walls-london', 'Backlit onyx guide'), ('/services/stone-fabrication-london', 'Cut to size')]),
    'deep-green-marble-block-m1439-20mm-polished': dict(
        h1='Deep Green Marble Slabs in Stock', name='Deep Green Marble',
        title='Deep Green Marble Slabs, 97 in UK Stock | Marla Stone',
        desc='Green marble slabs in UK stock: Deep Green (Diabase) from our own quarry, 97 polished slabs, 442 m², 20 mm. Dark green with white veins.',
        hero='Green marble slabs in UK stock: Deep Green Marble (Diabase) from our own quarry, 97 polished slabs, 442 m², 20 mm. Dark green marble with white veining. View the slabs at Great Amwell.',
        photos=[('Jgs0TCqOWvkNJIUlYT4BWG9qhI0.jpg', 'Deep Green Marble (Diabase) polished slab 2, 20 mm thick, in UK stock at Great Amwell'),
                ('f1PaIibKFnbwFVWzMpS5vKMc.jpg', 'Deep Green Marble (Diabase) polished slab 3, 20 mm thick, in UK stock at Great Amwell'),
                ('QJLr7AvEK3SGL4m68DiyaIVdAo.jpg', 'Deep Green Marble (Diabase) polished slab 6, 20 mm thick, in UK stock at Great Amwell')],
        bundles=[('Deep Green Marble', '2520–2820 × 1440–1790 mm')],
        text=['We hold 97 polished slabs of Deep Green Marble, 442 m² in total, in stock at our Great Amwell workshop in Hertfordshire. The slabs are 20 mm thick and range from 2520 to 2820 mm in length and 1440 to 1790 mm in height. The photographs show slabs from this stock.',
              'Deep Green Marble (Deep Green Diabase) comes from <a href="/our-quarry">our own quarry in Safranbolu, Turkey</a>. It is a dense, deep green stone with fine white veining, used for floors, walls, bathrooms, pools and exterior facades. With 442 m² in the UK, there is enough for a large floor, wall or facade, and we choose the slabs together so the tone and veining work across the area. For anyone looking for green marble slabs in London, this is a dark green marble with real depth, in UK stock and ready to view.',
              'Visit Great Amwell to see the slabs before you decide. We cut, edge and finish in our UK workshop and install across London. Prices are given on request, based on the number of slabs and the work required.'],
        links=[('/our-quarry', 'Our quarry'), ('/materials/green-marble', 'All green marble'), ('/services/natural-stone-export', 'Trade supply and export')]),
    'rosso-levanto-20mm-polished': dict(
        h1='Rosso Levanto Red Marble Slabs in Stock', name='Rosso Levanto Red Marble',
        title='Rosso Levanto Red Marble Lot, 8 Slabs in Stock | Marla Stone',
        desc='Rosso Levanto red marble slabs in UK stock: 8 polished slabs, 20 mm, 2520 × 1570 mm. Burgundy with white veins. View at Great Amwell, installed in London.',
        hero='Rosso Levanto red marble slabs in UK stock: 8 polished slabs, 20 mm, 2520 × 1570 mm (31.65 m²). Deep burgundy marble with white veining. View them at Great Amwell; cut and installed in London.',
        photos=[('ZSVwgqg503jmKqob5bpohSgnU.jpg', 'Rosso Levanto red marble slab, 2520 x 1570 mm, 20 mm polished, burgundy marble with white veining, in UK stock')],
        bundles=[('Lot of 8', '2520 × 1570 mm')],
        text=['Eight polished Rosso Levanto slabs are held in stock at our Great Amwell workshop in Hertfordshire. Each slab measures 2520 × 1570 mm at 20 mm thick, 31.65 m² in total, from one lot, so a kitchen island and splashback, a vanity run, a bar fascia or a feature floor border can be cut from matching material.',
              'Rosso Levanto has a deep cherry red to burgundy ground broken by a dense network of sharp white and pale green veins. No two slabs look the same, so we recommend seeing these slabs before you decide. Book a visit to Great Amwell and we will show you the full lot. As a red marble with burgundy depth, these slabs suit statement bathrooms, fireplaces, bar fronts and feature walls.',
              'We cut, edge and finish the slabs in our UK workshop and install across London. Prices are given on request, based on the number of slabs and the work required.'],
        links=[('/materials/red-marble', 'All red marble'), ('/materials/italian-marble', 'Italian marble'), ('/services/stone-fabrication-london', 'Cut to size')]),
    'dark-emperador-bookmatched-pair-20mm-polished': dict(
        cv='-closeup',
        h1='Dark Emperador Bookmatched Slabs in Stock', name='Dark Emperador Marble',
        title='Dark Emperador Marble, 9 Bookmatched Slabs in Stock | Marla Stone',
        desc='Dark Emperador brown marble in UK stock: 9 bookmatched polished slabs, 2700 × 1700 mm, 20 mm, 41.31 m². View them at Great Amwell, installed in London.',
        hero='Dark Emperador brown marble in UK stock: 9 bookmatched polished slabs, 2700 × 1700 mm, 20 mm (41.31 m²). View them at Great Amwell; cut and installed in London.',
        photos=[('dark-emperador-bookmatched-pair-stock.jpg', 'Dark Emperador marble slabs in stock, two polished 20 mm slabs of 2700 x 1700 mm opened as a bookmatch with mirrored veining')],
        bundles=[('Lot of 9, bookmatched', '2700 × 1700 mm')],
        text=['Nine polished Dark Emperador slabs are held in stock at our Great Amwell workshop in Hertfordshire. Each slab measures 2700 × 1700 mm at 20 mm thick, 41.31 m² in total. The slabs were cut one after another from the same block, so neighbouring slabs open as bookmatched pairs and the veining mirrors along the joint, as the photograph shows.',
              'Dark Emperador is a Spanish marble from Murcia with a deep espresso to chocolate-brown ground, broken into fragments by a web of cream and pale beige calcite veins. Opened as a pair, two slabs cover about 5.4 × 1.7 m with a mirrored pattern, enough for a feature wall behind a bath or a bed, a fireplace chimney breast, a bar front or a reception desk. The full lot of nine can clad a bathroom or a larger wall with matching stone from one block.',
              'View the slabs at Great Amwell before you decide. We cut, edge and finish in our UK workshop and install across London, keeping the bookmatch aligned at every joint. Prices are given on request, based on the number of slabs and the work required.'],
        links=[('/materials/emperador-marble', 'All Emperador marble'), ('/materials/brown-marble', 'All brown marble'), ('/guides/bookmatched-marble-walls-london', 'Bookmatched walls guide')]),
    'emperador-white-marble-20mm-polished': dict(
        cv='-closeup',
        h1='Emperador White Marble Slabs in Stock', name='Emperador White Marble',
        title='Emperador White Marble Slabs in Stock, 20 mm | Marla Stone',
        desc='Emperador White marble in UK stock: 13 large polished slabs, 20 mm. Milky white with soft grey clouding. View at Great Amwell, installed in London.',
        hero='Emperador White marble in UK stock: 13 large polished slabs, 20 mm. A milky white marble with soft grey clouding. View them at Great Amwell; cut and installed in London.',
        hero_img='emperador-white-slab-surface.jpg', hero_alt='Emperador White marble surface, polished milky white stone with soft grey cloudy veining',
        about=('/materials/white-marble', 'All white marble'),
        v='-v2', photos=[('emperador-white-stock-slab-v2.png', 'Emperador White marble slab in stock, large polished 20 mm white marble slab with soft grey clouding')],
        bundles=[('Lot of 13', 'c. 3000 × 1850 mm')],
        text=['Thirteen polished Emperador White slabs are held in stock at our Great Amwell workshop in Hertfordshire. The slabs are 20 mm thick and large format, at roughly 3000 × 1850 mm each. They come from one lot, so a bathroom, a floor or a run of wall cladding can be cut from matching stone.',
              'Emperador White is a Turkish marble with a milky white to off-white ground and soft grey and pale beige clouding, crossed here and there by fine darker threads. The pattern is calm and even rather than strongly veined, which keeps large surfaces quiet: full bathroom walls, floors, vanity tops and wet-room linings. Polished, it brightens a room; it can also be honed for floors.',
              'Like any marble it is softer than granite or quartzite and reacts to acids, so it is sealed after installation. View the slabs at Great Amwell before you decide. We cut, edge and finish in our UK workshop and install across London. Prices are given on request, based on the number of slabs and the work required.'],
        links=[('/materials/emperador-marble', 'All Emperador marble'), ('/guides/marble-bathrooms-london', 'Marble bathrooms guide'), ('/services/stone-fabrication-london', 'Cut to size')]),
    'miami-beige-marble-20mm-polished': dict(
        cv='-closeup',
        h1='Miami Beige Marble Slabs in Stock', name='Miami Beige Marble',
        title='Miami Beige Marble Slabs in Stock, 20 mm | Marla Stone',
        desc='Miami Beige marble in UK stock: 6 polished slabs, 20 mm, c. 2700 × 1700 mm. Warm beige with fine brown veins. View at Great Amwell, installed in London.',
        hero='Miami Beige marble in UK stock: 6 polished slabs, 20 mm, roughly 2700 × 1700 mm. A warm beige marble with taupe clouding and fine brown veins. View them at Great Amwell; cut and installed in London.',
        hero_img='miami-beige-slab-surface.jpg', hero_alt='Miami Beige marble surface close-up, polished warm beige stone with fine brown veins',
        photos=[('miami-beige-stock-slab.png', 'Miami Beige marble slab in stock, large polished 20 mm beige marble slab with taupe clouding and fine brown veins')],
        bundles=[('Lot of 6', 'c. 2700 × 1700 mm')],
        text=['Six polished Miami Beige slabs are held in stock at our Great Amwell workshop in Hertfordshire. The slabs are 20 mm thick and roughly 2700 × 1700 mm each, from one lot, so a bathroom, a floor or a fireplace wall can be cut from matching stone.',
              'Miami Beige is a warm beige marble with a soft, cloudy ground in sand, taupe and pale cream. Fine brown and dark threads cross the surface in irregular, map-like shapes, and paler streaks drift diagonally across the slab. The effect is calm and warm rather than boldly veined, which suits bathroom walls and floors, vanity tops, fireplace surrounds and stair treads.',
              'Like any marble it is softer than granite or quartzite and reacts to acids, so it is sealed after installation. View the slabs at Great Amwell before you decide. We cut, edge and finish in our UK workshop and install across London. Prices are given on request, based on the number of slabs and the work required.'],
        links=[('/materials/beige-marble', 'All beige marble'), ('/guides/marble-bathrooms-london', 'Marble bathrooms guide'), ('/services/stone-fabrication-london', 'Cut to size')]),
}


PRICE = {'deep-green-marble-block-m1439-20mm-polished': (125, False), 'rosso-levanto-20mm-polished': (295, True), 'green-onyx-20mm-polished': (300, False),
         'dark-emperador-bookmatched-pair-20mm-polished': (170, False), 'emperador-white-marble-20mm-polished': (270, True), 'miami-beige-marble-20mm-polished': (120, False)}
PRICE_OLD = 'Prices are given on request, based on the number of slabs and the work required.'


def price_tag(slug):
    p, prem = PRICE[slug]
    return ('Premium selection · ' if prem else '') + '£%d/m² + VAT' % p


def price_text(slug):
    p, prem = PRICE[slug]
    return ('These are premium slabs, large and clean, chosen for feature work. ' if prem else '') + \
        'The price is £%d per m² plus VAT for full slabs at Great Amwell; cutting, edging, delivery and installation are quoted separately.' % p


def stock_card(r):
    """Stock card as on the live site."""
    cat = r['Category'] + (' · Block ' + r['Block'] if r['Block'] else '')
    return '''<a class="hm-lot" href="/in-stock/%s">%s<div><mark>In stock</mark><b>%s</b><span>%s</span><span>%s · %s</span><span>%s</span><span>%s</span><span>%s</span><span>%s</span><u>View slabs →</u></div></a>''' % (
        r['Slug'], picture(r['Photo'], 'in-stock-%s%s' % (r['Slug'], LOTS[r['Slug']].get('cv', '')), r['Photo:alt'], '(max-width:820px) 92vw, 400px'), E(LOTS[r['Slug']]['name']), E(cat),
        E(r['Thickness']), E(r['Finish']), E(r['Slab Size']), E(r['Quantity']), E(r['Location']), E(price_tag(r['Slug'])))


def stock_page(r):
    slug = r['Slug']
    L = LOTS[slug]
    path = '/in-stock/' + slug
    m = B.BY.get(r['Material List']) or dict(Slug='', **{'Main Image': FR + L['hero_img'], 'Main Image:alt': L['hero_alt']})
    about = ('/material/' + m['Slug'], 'About this stone') if m['Slug'] else L['about']
    wa = '%s?text=%s' % (WA, E("Hello, I'm interested in the %s slabs in stock (%s, %s)." % (L['name'], r['Thickness'], r['Finish'].lower())).replace(' ', '%20'))
    mail = 'mailto:%s?subject=%s' % (MAIL, E('Stock enquiry: %s %s %s' % (L['name'], r['Thickness'], r['Finish'].lower())).replace(' ', '%20'))
    from urllib.parse import quote as _q
    ref = L['name'] + (' \u2014 Block ' + r['Block'] if r['Block'] else ' (%s %s)' % (r['Thickness'], r['Finish'].lower()))
    wa_view = '%s?text=%s' % (WA, _q("Hi Marla Stone, I'd like to book a slab viewing for %s." % ref))
    wa_quote = '%s?text=%s' % (WA, _q("Hi Marla Stone, I'd like a cut-and-fit quote for %s." % ref))
    mail = 'mailto:%s?subject=%s' % (MAIL, _q('Stock enquiry: ' + ref))
    cat = r['Category'] + (' · Block ' + r['Block'] if r['Block'] else '')
    facts = [('Stone', '%s (%s)' % (L['name'], cat)), ('Thickness', r['Thickness']), ('Finish', r['Finish']), ('Slab size', r['Slab Size']),
             ('Quantity', r['Quantity']), ('Location', r['Location']), ('Price', price_tag(slug))]
    spec = '<dl class="facts">%s</dl>' % ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (k, E(v)) for k, v in facts)
    ph = L['photos']
    big = '<button type="button" class="lot-main" aria-label="Enlarge photo">%s</button>' % pic(ph[0][0], 'in-stock-%s-1%s%s' % (slug, L.get('pv', ''), L.get('v', '')), ph[0][1], '(max-width:820px) 100vw, 58vw', eager=True)
    thumbs = ''.join('<button type="button"%s aria-label="Show photo %d">%s</button>' % (' aria-current="true"' if i == 0 else '', i + 1, pic(f, 'in-stock-%s-%d%s%s' % (slug, i + 1, L.get('pv', ''), L.get('v', '') if i == 0 else ''), a, '160px'))
                     for i, (f, a) in enumerate(ph))
    grid = [('Thickness', r['Thickness']), ('Finish', r['Finish']), ('Slab size', r['Slab Size']), ('Quantity', r['Quantity']), ('Location', r['Location'])]
    spec = '<dl class="lot-grid">%s</dl>' % ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (k, E(v)) for k, v in grid)
    rows = ''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s · %s</td><td><a href="%s?text=%s" rel="noopener">Enquire</a></td></tr>' % (
        E(n), E(sz), E(r['Thickness']), E(r['Finish']), WA, E("Hello, I'm interested in %s %s (%s) from your stock." % (L['name'], n, sz)).replace(' ', '%20')) for n, sz in L['bundles'])
    others = ''.join(stock_card(o) for o in STOCK if o['Slug'] != slug)
    main = f"""<div class="hero">{picture(FR + L['hero_img'] if L.get('hero_img') else m['Main Image'], 'in-stock-hero-' + slug, L.get('hero_alt') or m['Main Image:alt'] or L['name'], '100vw')}
<div class="hero-copy"><h1>{E(L['h1'])}</h1><p>{E(L.get('hero', L['desc']))}</p></div></div>
<main>{crumbs(('In stock', '/in-stock'), (L['name'], path))}
<section class="lot-top"><div class="lot-photos">{big}<div class="lot-thumbs">{thumbs}</div></div>
<div class="lot-info"><span class="lot-state"><i></i>In stock</span><p class="lot-cat">{E(cat)}</p>{spec}<p class="lot-price">{E(price_tag(slug))}</p><p class="lot-note">Price is for full slabs, material only. Cutting, delivery and installation are quoted separately.</p>
<div class="cta left lot-cta"><a class="btn solid" href="{E(wa_view)}" rel="noopener">Book a slab viewing</a><a class="btn" href="{E(wa_quote)}" rel="noopener">Get a cut-and-fit quote</a></div>
<p class="lot-alt">Or call <a href="{TEL}">+44 7423 290778</a> or <a href="{E(mail)}">email us</a></p>
<p class="inline-links"><a href="{about[0]}">{about[1]}</a>{''.join('<a href="%s">%s</a>' % x for x in L['links'])}</p></div></section>
<div class="lot-text">{''.join('<p>%s</p>' % t.replace(PRICE_OLD, price_text(slug)) for t in L['text'])}</div>
<section class="related"><div class="rel-head"><h2>{E(L['name'])} bundles in stock</h2><div class="rel-text"><p>Sizes are approximate. Every bundle can be viewed at Great Amwell, Hertfordshire before you choose. To see how many slabs your pieces need, use our <a href="/tools/slab-calculator">slab calculator</a>.</p></div></div>
<div class="tablewrap"><table class="bundles"><thead><tr><th>Bundle</th><th>Slab size</th><th>Thickness and finish</th><th></th></tr></thead><tbody>{rows}</tbody></table></div></section>
<dialog id="lb"><button type="button" aria-label="Close">×</button><img alt=""></dialog>
{section('Other slabs in stock', 'Other lots held at our Great Amwell workshop.', others, 'lots', ('/in-stock', 'All slabs in stock'))}
{help_box('Discuss your stone project', 'Share your drawings, material direction or project brief. We can advise on suitable stone, slab selection, fabrication details and specialist installation for your London project.')}</main>"""
    page = {"@context": "https://schema.org", "@type": "ItemPage", "name": L['title'], "description": L['desc'], "url": SITE + path,
            "about": {"@type": "Thing", "name": L['name'], "url": SITE + about[0]},
            "image": [pic_url(FR + f, 'in-stock-%s-%d%s%s' % (slug, i + 1, L.get('pv', ''), L.get('v', '') if i == 0 else '')) for i, (f, a) in enumerate(L['photos'])]}
    pr = '%d.00' % PRICE[slug][0]
    product = {"@context": "https://schema.org", "@type": "Product", "name": '%s slabs, %s %s' % (L['name'], r['Thickness'], r['Finish'].lower()),
               "description": L['desc'], "image": page["image"], "url": SITE + path, "brand": {"@type": "Brand", "name": "Marla Stone London"},
               "offers": {"@type": "Offer", "url": SITE + path, "price": pr, "priceCurrency": "GBP", "availability": "https://schema.org/InStock",
                          "itemCondition": "https://schema.org/NewCondition", "seller": {"@type": "Organization", "name": "Marla Stone London"},
                          "priceSpecification": {"@type": "UnitPriceSpecification", "price": pr, "priceCurrency": "GBP", "unitCode": "MTK", "valueAddedTaxIncluded": False}}}
    write(path, shell(path, L['title'], L['desc'], main, cur='/materials', og_image=pic_url(FR + L['photos'][0][0], 'in-stock-%s-1%s%s' % (slug, L.get('pv', ''), L.get('v', ''))),
                      ld=[crumb_ld(('In stock', '/in-stock'), (L['name'], path)), page, product]))
    return path


def stock_index():
    path = '/in-stock'
    title = 'Marble Slabs for Sale in London | In Stock | Marla Stone'
    desc = 'Marble slabs for sale in UK stock at Great Amwell: our own Deep Green, Rosso Levanto, Dark Emperador, Emperador White, Miami Beige and green onyx.'
    main = f'''{hero('tXTKVMB81KvCuZMG6egtjyH7OU.png', 'natural-stone-slabs-london', 'Natural stone slabs displayed for selection, including marble, travertine, onyx, limestone and quartzite', 'Marble Slabs in Stock London', 'Slabs held at our Great Amwell workshop in Hertfordshire, ready to view, cut and install across London. Prices from £%d per m² plus VAT.' % min(p for p, _ in PRICE.values()))}
<main>{crumbs(('Materials', '/materials'), ('In stock', path))}
{section('Slabs in stock now', 'Each card is one lot of slabs held at our Great Amwell workshop. Open a card to see the full slabs, sizes and quantity, then call, WhatsApp or email us to reserve slabs or arrange a viewing. This page is updated as lots arrive and sell.', ''.join(stock_card(r) for r in STOCK), 'lots')}
<div class="spec">{row('Looking for another stone?', '<p>Stock is only part of what we supply. Our <a href="/all-materials">material library</a> covers more than 400 stones sourced to order, including <a href="/materials/marble">marble</a>, <a href="/materials/quartzite">quartzite</a>, <a href="/materials/travertine">travertine</a>, <a href="/materials/onyx">onyx</a> and <a href="/materials/granite">granite</a>, and Deep Green comes from <a href="/our-quarry">our own quarry</a>. Slabs are <a href="/services/stone-fabrication-london">cut to size</a> in our workshop and <a href="/services/marble-stone-installation-london">installed</a> by our own team.</p>')}</div>
{help_box('Need help choosing the right material?', 'Share your drawings, reference images or material direction and we can advise on slabs, finishes, book-matching, suitability and fabrication details for your London project.', ('/all-materials', 'Browse all materials'))}</main>'''
    coll = {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": desc, "url": SITE + path,
            "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": LOTS[r['Slug']]['h1'], "url": SITE + '/in-stock/' + r['Slug']} for i, r in enumerate(STOCK)]}}
    write(path, shell(path, title, desc, main, cur='/materials', og_image=pic_url(FR + 'tXTKVMB81KvCuZMG6egtjyH7OU.png', 'natural-stone-slabs-london'), ld=[crumb_ld(('Materials', '/materials'), ('In stock', path)), coll]))
    return path


# ---------------------------------------------------------------- index pages
def catcard(c):
    tile = c['Material Page Pics'].strip()
    img = picture(tile, 'category-' + c['Slug'] + '-feature', c['Material Page Pics:alt'] or c['Image Caption Title'] or c['Title'], '(max-width:820px) 92vw, 440px') if tile else \
        picture(c['Image'], 'category-' + c['Slug'], c['Hero Image Alt Text'] or c['Image:alt'] or c['Title'], '(max-width:820px) 92vw, 440px')
    return otile('/materials/' + c['Slug'], img,
                 E(c['Title'].title()), c['Short Desc']).replace('<a class="otile"', '<a id="cat-%s" class="otile"' % c['Slug'], 1)


def materials_index():
    path = '/materials'
    title = 'Marble, Quartzite & Natural Stone Slabs London | Marla Stone'
    desc = 'Over 400 natural stones for London interiors: marble, granite, travertine, limestone, onyx, quartzite and semi-precious slabs, selected and fabricated in-house.'
    mains = [B.CATS[s] for s in B.MAIN_CATS]
    groups = ''
    for s in ('marble', 'granite'):
        subs = [o for o in B.CAT_ROWS if o['Category'] == s and o['Slug'] != s]
        groups += '<nav class="subcats" aria-label="%s by colour and type"><b>%s</b>%s</nav>' % (
            s.title(), s.title(), ''.join('<a href="/materials/%s">%s</a>' % (o['Slug'], E(o['Title'].title())) for o in subs))
    MSTRIP = '<nav class="ct-strip mstrip" aria-label="Material categories">' + ''.join('<a href="#cat-%s">%s</a>' % (c['Slug'], {'semi-precious': 'Semi-Precious', 'speciality': 'Specialty'}.get(c['Slug'], c['Title'].title())) for c in mains) + '</nav>'
    main = f'''{hero('tXTKVMB81KvCuZMG6egtjyH7OU.png', 'natural-stone-slabs-london', 'Natural stone slabs displayed for selection, including marble, travertine, onyx, limestone and quartzite', 'Natural Stone Materials London', 'Marla Stone supplies, selects, fabricates and installs marble, travertine, limestone, onyx, quartzite, granite and quartz for London interiors, kitchens, bathrooms, furniture and exterior stone projects.').replace('class="hero tall"','class="hero tall full"',1)[:-6] + MSTRIP + SCRL + '</div>'}
<main id="main-start">{crumbs(('Materials', path))}
<a class="stock" href="/in-stock"><i></i>Slabs in UK stock now. <u>View the slabs</u></a>
{section('Natural stone materials for interiors &amp; exteriors', 'Explore marble, travertine, limestone, onyx, quartzite, granite and quartz for London kitchens, bathrooms, furniture, interiors and exterior stone projects. Marla Stone supports material selection from first direction to slab viewing, fabrication and installation.', ''.join(catcard(c) for c in mains), 'pgrid tiles sq mat')}
<section class="browse"><h2>Browse by colour and origin</h2>{groups}</section>
{help_box('Need help choosing the right material?', 'Share your drawings, reference images or material direction and we can advise on slabs, finishes, book-matching, suitability and fabrication details for your London project.', ('/all-materials', 'Browse all 400+ materials'))}</main>'''
    coll = {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": desc, "url": SITE + path,
            "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": c['Title'].title(), "url": SITE + '/materials/' + c['Slug']} for i, c in enumerate(mains)]}}
    write(path, shell(path, title, desc, main, cur='/materials', og_image=pic_url(FR + 'tXTKVMB81KvCuZMG6egtjyH7OU.png', 'natural-stone-slabs-london'), ld=[crumb_ld(('Materials', path)), coll]))
    return path


ALL_ORDER = ['camouflage-green', 'pink-patagonia', 'cristallo-tiffany', 'pink-rhino', 'calacatta-rosa', 'calacatta-turquoise-antico', 'bianco-dolomiti', 'delicatus-white', 'white-diamond', 'explosion-blue', 'black-fusion', 'rhino-white', 'grigio-carnico', 'fantastico-arni', 'white-wood', 'toros-black', 'adara-beige', 'agora-beige', 'alexandrette-black', 'amedian-beige', 'antique-beige', 'arabescato-corchia', 'arabescato', 'arabescato-orobico-grigio', 'arabescato-vagli', 'arana-maroon', 'atlantic-grey', 'avangarde', 'bardiglietto', 'bardiglio-imperiale', 'bardiglio-nuvolato', 'bianco-carrara-c', 'bianco-carrara-cd', 'bianco-carrara-gioia', 'bianco-carrara-venato', 'bianco-lasa', 'bianco-lasa-vena-oro', 'bianco-lasa-vena-verde', 'bianco-sivec-extra', 'bianco-sivec', 'bianco-thassos-extra', 'black-emperador', 'black-pearl', 'bleu-de-savoie', 'botticino-classico', 'botticino-fiorito', 'botticino-semiclassico', 'breccia-adonis', 'breccia-violetta', 'breccia-capraia', 'burdur-light-beige', 'burdur-rose', 'bursa-dark-beige', 'calacatta-amber', 'calacatta-bluette', 'calacatta-borghini', 'calacatta-lincoln', 'calacatta-macchia-vecchia', 'calacatta', 'calacatta-michelangelo', 'calacatta-monet', 'calacatta-ondulato', 'calacatta-oro', 'calacatta-paonazzo', 'calacatta-vagli', 'calacatta-verde', 'calacatta-viola', 'cipollino-ondulato', 'claros-grey', 'cream-karaman', 'crema-evora', 'crema-marfil', 'crema-valencia', 'crystal-emperador', 'daino-reale', 'dark-emperador', 'deep-green', 'desert-grey', 'egeo-ondulato', 'elios-beige', 'emotion-grey', 'eramosa-cross-cut', 'eramosa-vein-cut', 'fior-di-bosco', 'fior-di-pesco-carnico', 'fossil-black', 'giallo-siena', 'golden-dragon', 'golden-spider', 'green-bowenite-dark', 'grizio-shire', 'hekate-dragon', 'imperial-white', 'infinito', 'invisible-grey', 'jasmin-grey', 'kale-sugar', 'kaman-beige', 'kemalpasa-white', 'koky-beige', 'light-emperador', 'light-emperador-turkish', 'marinace-grey', 'marmara-equator', 'marmara-grey', 'marmara-white', 'marron-imperial', 'matarazzo', 'milas-lilac', 'ming-green', 'nero-marquina', 'nero-notre-dame', 'nero-portoro', 'new-portoro-gold', 'nimbus-white', 'noir-grand-antique', 'noir-saint-laurent', 'oceans-blue', 'odeon-beige', 'olive-avangarde', 'olive-maron', 'olive-pearl', 'opera-d-arte', 'opera-fantastico', 'orient-pink', 'palissandro', 'palissandro-nuvolato', 'panda-white', 'patara-beige', 'perlato-svevo', 'perlino-bianco', 'perlino-rosato', 'pietra-grey', 'pirgon-white', 'port-laurent', 'premium-grey', 'rain-forest-brown', 'rain-forest-green', 'rosa-egeo', 'rosa-norvegia', 'rosa-portogallo-extra', 'rose-aurora', 'rosso-alicante', 'rosso-collemandina', 'rosso-damasco', 'rosso-levanto', 'rosso-verona-cc-asiago', 'sahara-noir', 'savana-pearl', 'silver-serpeggiante', 'silver-shadow', 'silver-silk', 'solto-white', 'statuario', 'statuario-venato', 'striato-elegante', 'swb-beige', 'thassos-white', 'toros-emperador', 'tundra-grey', 'vanilla-beige', 'verde-alpi', 'verde-antique', 'verde-guatemala', 'verde-levanto', 'verde-st-denis', 'verde-tinos', 'volakas', 'white-pearl', 'yellow-river', 'absolute-black', 'andromeda-white', 'azul-aran', 'azul-bahia', 'azul-platino', 'baltic-brown', 'baltic-green', 'black-mosaic', 'blue-notte', 'bordeaux', 'brown-antique', 'carmen-red', 'coffee-blue', 'cosmic-black', 'ghibli', 'giallo-california', 'giallo-fiorito', 'giallo-imperiale', 'giallo-ornamentale', 'giallo-santa-cecilia', 'golden-lightning', 'labrador-antique', 'labradorite-bianca', 'labradorite-blue-green', 'multicolour-red', 'nero-impala', 'new-caledonia', 'new-imperial-red', 'red-marinace', 'azul-imperiale', 'azul-macaubas', 'sodalite-blue-extra', 'angola-black', 'bianco-antico', 'black-pearl-granite', 'blue-pearl', 'colonial-white', 'copacabana', 'emerald-pearl', 'ivory-fantasy', 'magma-gold', 'river-white', 'sapphire-blue', 'star-galaxy', 'steel-grey', 'tan-brown', 'verde-butterfly', 'verde-fantastico', 'verde-marinace', 'verde-savana', 'verde-tropical', 'verde-ubatuba', 'viscount-white', 'volga-blue', 'verde-bamboo', 'verde-lapponia', 'light-beige-cross-cut']  # first cards on the live all-materials page, in its order (3 Dec 2026)


def all_materials():
    path = '/all-materials'
    title = 'Natural Stone Library London | %d Stones & Slabs | Marla Stone' % len([m for m in B.MAT if m['Visible'] != 'false'])
    desc = 'Browse %d natural stones: marble, quartzite, granite, travertine, limestone, onyx and semi-precious slabs for worktops, bathrooms and floors in London.' % len([m for m in B.MAT if m['Visible'] != 'false'])
    ms = sorted(B.MAT, key=lambda m: ALL_ORDER.index(m['Slug']) if m['Slug'] in ALL_ORDER else 9999)
    types = [(s, B.CATS[s]['Category Link Label'] or s.title()) for s in B.MAIN_CATS if any(m['Material Category'] == s for m in ms)]
    filt = '<label class="mfilter">Stone type<select id="mfilter"><option value="">All</option>%s</select></label>' % ''.join('<option value="%s">%s</option>' % (s, E(l)) for s, l in types)
    cards = ''.join(B.mcard_full(m).replace('data-c="%s"' % E(m['Colour Filter'].strip()), 'data-c="%s"' % m['Material Category'], 1) for m in ms)
    main = f'''{hero('tXTKVMB81KvCuZMG6egtjyH7OU.png', 'natural-stone-slabs-london', 'Natural stone slabs displayed for selection, including marble, travertine, onyx, limestone and quartzite', 'Natural Stone Materials London', 'Marla Stone supplies, selects, fabricates and installs marble, travertine, limestone, onyx, quartzite, granite and quartz for London interiors, kitchens, bathrooms, furniture and exterior stone projects.')}
<main>{crumbs(('Materials', '/materials'), ('All materials', path))}
<section class="related catgrid mcs"><div class="rel-head"><h2>Natural stone materials for interiors &amp; exteriors</h2><div class="rel-text"><p>Explore marble, travertine, limestone, onyx, quartzite, granite and quartz for London kitchens, bathrooms, furniture, interiors and exterior stone projects. Marla Stone supports material selection from first direction to slab viewing, fabrication and installation.</p></div></div>
{filt}<div class="cards" id="mgrid">{cards}</div></section>
{help_box('Need help choosing the right material?', 'Share your drawings, reference images or material direction and we can advise on slabs, finishes, book-matching, suitability and fabrication details for your London project.', ('/in-stock', 'Slabs in stock now'))}</main>'''
    write(path, shell(path, title, desc, main, cur='/materials', og_image=pic_url(FR + 'tXTKVMB81KvCuZMG6egtjyH7OU.png', 'natural-stone-slabs-london'),
                      ld=[crumb_ld(('Materials', '/materials'), ('All materials', path)), {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": desc, "url": SITE + path,
                           "mainEntity": {"@type": "ItemList", "numberOfItems": len(ms), "itemListElement": [
                               {"@type": "ListItem", "position": i + 1, "name": m['Title'], "url": SITE + '/material/' + m['Slug']} for i, m in enumerate(ms)]}}]))
    return path


def projects_index():
    path = '/projects'
    title = 'Natural Stone Projects London | Homes & Hotels | Marla Stone'
    desc = 'Stonework projects across homes, hotels and commercial interiors: staircases, bathrooms, flooring, cladding and bespoke stone details, delivered end to end.'
    cats = sorted(B.PCATS.values(), key=lambda c: int(c['Sort Order'] or 99))
    ccards = ''.join(otile('/projects/' + c['Slug'], picture(c['Hero Image'], 'projects-' + c['Slug'], c['Hero Image Alt Text'], '(max-width:820px) 92vw, 440px'), E(c['Title']), c['Intro Text']).replace('<a class="otile"', '<a id="pc-%s" class="otile"' % c['Slug'], 1) for c in cats)
    PSHORT = {'cultural-public-spaces': 'Cultural & Public'}
    ps = list({q['Slug']: q for c in cats for q in B.projects_of(c['Slug'])}.values())
    is_uk = lambda q: bool(re.search(r'London|United Kingdom|England', ' '.join(q.get(k, '') for k in ('Location', 'Country', 'City'))))
    uk, intl = [q for q in ps if is_uk(q)], [q for q in ps if not is_uk(q)]
    ps = uk + intl
    main = f'''{full(hero('0g2AVRc78AIaqwCLLHEyyf5qIS8.jpg', 'chenot-spa-travertine-corridor-portonovi', 'Vein-cut light travertine arched corridor with bronze detailing and dark Emperador marble floor inlays at the Chenot Spa, Portonovi', 'Natural Stone Projects London', 'Selected natural stone projects across residential, hospitality, spa, commercial and public spaces.'), strip('Project categories', [('pc-' + c['Slug'], PSHORT.get(c['Slug'], c['Title'])) for c in cats]))}
<main id="main-start">{crumbs(('Projects', path))}
{B.pcat_nav('')}
{section('Natural stone projects for interiors, hotels and commercial spaces', 'Explore Marla Stone projects across private residences, hotels, restaurants, spas, commercial interiors and public spaces. Each project reflects stone selection, fabrication, delivery, installation and aftercare for high-end interiors and architectural surfaces.', ccards, 'pgrid tiles centred')}
{section('London and UK projects', 'Stonework we have supplied, fabricated and installed in London and across the UK: Regent’s Crescent in Marylebone, private houses in Kensington, Wimbledon and Totteridge, a Chelsea showroom and a country house in Dormans Park. Open any project for the stones used, the scope of work and the photo gallery.', ''.join(B.pcard(p) for p in uk), 'pgrid')}
{section('International projects', '%d projects delivered by Marla Stone and its group abroad, from hotels and spas to large residences in Istanbul, Baku and beyond. They show the scale of stonework the same team selects, cuts and installs in London.' % len(intl), ''.join(B.pcard(p) for p in intl), 'pgrid')}
{help_box('Planning a natural stone project?', 'Speak with Marla Stone about stone selection, site measurement, fabrication, delivery and installation for a home, hotel or commercial interior.', ('/services', 'See our services'))}</main>'''
    coll = {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": desc, "url": SITE + path,
            "mainEntity": {"@type": "ItemList", "numberOfItems": len(ps), "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p['Project Name'] or p['Title'], "url": SITE + '/project/' + p['Slug']} for i, p in enumerate(ps)]}}
    write(path, shell(path, title, desc, main, cur='/projects', og_image=pic_url(FR + '0g2AVRc78AIaqwCLLHEyyf5qIS8.jpg', 'chenot-spa-travertine-corridor-portonovi'), ld=[crumb_ld(('Projects', path)), coll]))
    return path


# Short tile descriptions for the services and guides list pages (written for these tiles, shown on hover)
SERV_TILE = {
    'natural-stone-export': 'Deep Green Diabase and Turkish marbles as blocks, slabs and cut-to-size pieces, direct from our own quarry and Istanbul factory.',
    'natural-stone-interior-design-london': 'Stone-led schemes for London homes: slab choice, vein direction and details drawn by our in-house architectural designers before anything is cut.',
    'marble-stone-installation-london': 'Our own fitters install marble floors, wall cladding, staircases and bathrooms across London, from survey and templating to sealing.',
    'natural-stone-worktops-london': 'Marble, quartzite and granite kitchen worktops, islands and splashbacks, templated on site and cut in our Hertfordshire workshop.',
    'bathroom-stone-projects-london': 'Marble and travertine bathrooms with full-height cladding, shower walls, vanity tops and basins carved from the same stone.',
    'bespoke-stone-furniture-london': 'Dining tables, consoles, bar counters and plinths made to order in marble, onyx and quartzite, with the base engineered for the weight.',
    'commercial-hospitality-stone-london': 'Full stone packages for hotels, spas, restaurants and offices: lobby floors, cladding, bars and washrooms, phased to the programme.',
    'architects-designers-london': 'Samples, slab reservations, shop drawings and setting-out for architects and designers who are specifying natural stone.',
    'garden-paving-exterior-stone-london': 'Limestone and travertine paving, bullnose steps, copings and terraces in frost-tested stone for London gardens.',
    'stone-care-maintenance-london': 'Honing, re-polishing, stain removal and sealing that bring worn marble, limestone and travertine back, plus care advice.',
    'natural-stone-consultation-london': 'Bring your drawings: we compare stones for the room, show full slabs and set a realistic budget before you commit.',
    'stone-fabrication-london': 'Slabs cut to size on our bridge saw and CNC in Great Amwell: mitred edges, sink cut-outs, drainer grooves and bookmatched panels.'}
SERV_SHORT = {'marble-stone-installation-london': 'Marble & Stone Installation', 'natural-stone-worktops-london': 'Kitchen Worktops', 'natural-stone-consultation-london': 'Stone Selection & Consultation',
              'commercial-hospitality-stone-london': 'Commercial & Hospitality', 'stone-fabrication-london': 'Fabrication & Cut to Size', 'natural-stone-export': 'Stone Supply & Export'}
GUIDE_TILE = {
    'marble-kitchen-worktops-london': 'How marble really behaves in a working kitchen: etching, staining, honed against polished, and which marbles cope best.',
    'stone-cladding-interior-exterior-london': 'Stone wall cladding for rooms and facades: panel thickness, fixing methods, joints and which stones can go outside.',
    'bespoke-stone-furniture-integrated-sinks-london': 'Integrated marble sinks, carved basins and made-to-order stone furniture: how they are built and what to decide first.',
    'exotic-coloured-marble-london-interiors': 'Calacatta Viola, Verde Alpi, Rosso Levanto and other coloured marbles, and where a strong stone works without taking over.',
    'quartzite-kitchen-worktops-london': 'Taj Mahal, Cristallo and Patagonia compared: hardness, sealing, edge profiles and what quartzite costs you in fabrication.',
    'natural-stone-garden-paving-steps-london': 'Choosing paving and steps that survive frost and stay safe when wet: stone types, finishes, thickness and laying.',
    'quartz-worktops-vs-natural-stone-london': 'Engineered quartz against marble, granite and quartzite: heat, stains, repairs, pattern and how each one ages.',
    'indoor-outdoor-natural-stone-guide-london': 'Running one stone from the kitchen to the terrace: slip ratings, frost resistance, levels and matching finishes.',
    'travertine-interiors-london': 'Vein cut or cross cut, filled or unfilled: how to specify travertine for floors, bathrooms and wall cladding.',
    'backlit-onyx-feature-walls-london': 'How backlit onyx walls and bars are built: slab selection, LED panels, access for maintenance and safe fixing.',
    'natural-stone-selection-guide-london': 'A room-by-room way to choose stone: what each space demands and which materials meet it.',
    'marble-cladding-vs-tiles-london': 'Large slab cladding or marble tiles: joints, cost, waste, lead time and the look each one gives a room.',
    'natural-stone-feature-walls-london': 'Bookmatched marble, fluted stone and media walls: planning one strong surface, from slab layout to lighting.',
    'marble-fireplaces-london': 'Marble fireplace surrounds, hearths and slab chimney breasts: heat, clearances, fixing and suitable stones.',
    'calacatta-statuario-carrara-marble-london': 'How to tell Calacatta, Statuario and Carrara apart: ground colour, veining, availability and price level.',
    'specialist-natural-stone-installation-london': 'What happens between survey and handover: substrates, setting-out, adhesives, movement joints and protection on site.',
    'natural-stone-staircases-london': 'Stone treads, risers and landings: thickness, nosing profiles, slip resistance and how a staircase is templated.',
    'natural-stone-aftercare-london': 'Looking after marble, limestone and travertine: sealers, daily cleaning, what causes etching and when to re-hone.',
    'limestone-flooring-staircases-london': 'Limestone for floors and stairs: density, finish, colour consistency and the types that suit busy London homes.',
    'how-much-does-marble-cost-london': 'What actually sets the price of a marble job in London: slab grade, waste, edges, cut-outs, access and fitting.',
    'natural-stone-flooring-london': 'Marble, limestone and travertine floors: tile formats, underfloor heating, substrates, finishes and wear.',
    'marble-bathrooms-london': 'Planning a marble bathroom or wet room: waterproofing, slab layout, shower details, sealing and upkeep.',
    'botticino-marble-guide-finishes-london': 'Botticino Classico, Fiorito and Semiclassico compared, with the finishes that suit floors, walls and bathrooms.',
    'natural-stone-finishes-guide-london': 'Polished, honed, brushed, leathered and tumbled: how each finish changes colour, grip and maintenance.',
    'made-to-measure-bespoke-stone-london': 'How made-to-measure stonework is produced: survey, slab selection, templating, cutting and fitting, step by step.',
    'buying-natural-stone-slabs-london': 'How to view, reserve and buy slabs in London: lot matching, bookmatched pairs, sizes, deposits and delivery.',
    'bookmatched-marble-walls-london': 'How mirrored slab walls are planned: which stones bookmatch well, slab sequence, joints and what to approve before cutting.'}


SERV_ORDER = ['natural-stone-export', 'natural-stone-interior-design-london', 'marble-stone-installation-london', 'natural-stone-worktops-london', 'bathroom-stone-projects-london', 'bespoke-stone-furniture-london', 'commercial-hospitality-stone-london', 'architects-designers-london', 'garden-paving-exterior-stone-london', 'stone-care-maintenance-london', 'natural-stone-consultation-london', 'stone-fabrication-london']


SWATCH_ALT = {'rosso-levanto-marble-swatch': 'Rosso Levanto marble sample, deep burgundy with white veining',
              'deep-green-diabase-polished-surface': 'Deep Green marble sample, polished, from our own quarry',
              'agora-beige-marble-sample': 'Agora Beige marble sample, warm cream-beige tone'}


def services_index():
    path = '/services'
    title = 'Stone Supply, Fabrication & Installation London | Marla Stone'
    desc = 'Stone services in London: slab sourcing and selection, cut-to-size fabrication in our own workshop, and installation of worktops, bathrooms, stairs and floors.'
    steps = [('1. Material Direction', 'We help compare <a href="/materials/marble">marble</a>, <a href="/materials/quartzite">quartzite</a>, <a href="/materials/travertine">travertine</a>, <a href="/materials/limestone">limestone</a>, <a href="/materials/onyx">onyx</a>, <a href="/materials/granite">granite</a> and <a href="/materials/quartz">quartz</a> based on the room, use, finish and design intent.',
              'z3X49JNVL12HXcXnFQ3CZPJhJoQ.webp', 'rosso-levanto-marble-bathroom-concept', 'Rosso Levanto marble bathroom concept with burgundy stone walls, vanity surfaces and shower detailing.', 'v3XDFzbtLMQknF5Xf28z60q2JA.webp', 'rosso-levanto-marble-swatch'),
             ('2. Fabrication Detail', 'We plan slab size, veining, edge profiles, joints, mitred details, book-matching and how the stone works with joinery, lighting and surrounding materials.',
              'Re2Wy18tCQmhbWWmthapsx91AM.webp', 'deep-green-marble-kitchen-concept', 'Deep Green marble kitchen concept with dark green stone island, worktops and bespoke interior detailing.', '4G7ehNKhVHuncDZwVOpNu8BKQ.jpg', 'deep-green-diabase-polished-surface'),
             ('3. Specialist Installation', 'We coordinate fabrication and installation so the finished stonework feels integrated, considered and suitable for the space.',
              '06fq3H77SAFSerxGlkAJ3UJCM.webp', 'burdur-beige-marble-staircase-concept', 'Burdur Beige marble staircase concept with soft beige stone steps, flooring and entrance hall detailing.', 'Vj12xA7KPd1usMMDVC1EFVZgY.webp', 'agora-beige-marble-sample')]
    tiles = ''.join(otile('/services/' + x['Slug'], picture(x['Image'], 'service-' + x['Slug'], x['Image:alt'] or x['Title'], '(max-width:820px) 92vw, 610px'), E(SERV_SHORT.get(x['Slug'], x['Title'])), SERV_TILE.get(x['Slug'], x['Short Description'])).replace('<a class="otile"', '<a id="sv-%s" class="otile"' % x['Slug'], 1) for x in sorted(B.SERV, key=lambda x: SERV_ORDER.index(x['Slug']) if x['Slug'] in SERV_ORDER else 99))
    scards = ''.join('<figure><span>%s%s</span><figcaption><b>%s</b><p>%s</p></figcaption></figure>' % (
        pic(f, n, a, '(max-width:820px) 92vw, 440px'), pic(sf, sn, SWATCH_ALT.get(sn, ''), '70px', cls='sw'), t, d) for t, d, f, n, a, sf, sn in steps)
    main = f"""{full(hero('WnMZyE6v5EpaCaGqJB28qh1xyI.webp', 'arabescato-marble-bathroom-vanity-london', 'Arabescato marble bathroom vanity with integrated stone basin and freestanding bath in a London interior.', 'Natural Stone Services in London', 'Slab sourcing, cut-to-size fabrication in our own workshop and specialist installation.'), strip('Services', [('sv-marble-stone-installation-london', 'Installation'), ('sv-natural-stone-worktops-london', 'Kitchen Worktops'), ('sv-bathroom-stone-projects-london', 'Bathrooms'), ('sv-bespoke-stone-furniture-london', 'Furniture'), ('sv-stone-fabrication-london', 'Fabrication'), ('sv-garden-paving-exterior-stone-london', 'Exterior'), ('sv-natural-stone-export', 'Supply & Export'), ('sv-all', 'All services')]))}
<main id="main-start">{crumbs(('Services', path))}
<span id="sv-all"></span>{section('Stone services for interiors and outdoor spaces', 'Marla Stone supplies, selects, fabricates and installs natural stone for London homes and residential projects. Our services cover stone-led interior design, kitchen worktops, bathroom stone projects, bespoke stone furniture, slab selection, consultation and exterior stonework. Each service is built around the same approach: specific material knowledge, careful detailing and specialist installation.', tiles, 'pgrid tiles sq mat sv')}
<section class="sv-mid"><h2>Stone services in London projects</h2><p>See how material selection, fabrication and installation come together across residential and commercial stonework in our <a href="/projects">project portfolio</a>, from <a href="/projects/residential">private residences</a> to <a href="/projects/hotels-hospitality">hotels</a> and <a href="/projects/spa-wellness">spas</a>. Our <a href="/guides">natural stone guides</a> cover the practical questions along the way.</p></section>
<section class="sv-steps">{scards}</section>
{help_box('Discuss your stone project', 'Share your drawings, material direction or project brief with Marla Stone. We can advise on suitable stone, slab selection, fabrication details and specialist installation for your London project.', ('/projects', 'View our projects'))}</main>"""
    coll = {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": desc, "url": SITE + path,
            "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": x['Title'], "url": SITE + '/services/' + x['Slug']} for i, x in enumerate(B.SERV)]}}
    write(path, shell(path, title, desc, main, cur='/services', og_image=pic_url(FR + 'WnMZyE6v5EpaCaGqJB28qh1xyI.webp', 'arabescato-marble-bathroom-vanity-london'), ld=[crumb_ld(('Services', path)), coll]))
    return path


GUIDE_ORDER = ['marble-kitchen-worktops-london', 'stone-cladding-interior-exterior-london', 'bespoke-stone-furniture-integrated-sinks-london', 'exotic-coloured-marble-london-interiors', 'quartzite-kitchen-worktops-london', 'natural-stone-garden-paving-steps-london', 'quartz-worktops-vs-natural-stone-london', 'indoor-outdoor-natural-stone-guide-london', 'travertine-interiors-london', 'backlit-onyx-feature-walls-london', 'natural-stone-selection-guide-london', 'marble-cladding-vs-tiles-london', 'natural-stone-feature-walls-london', 'marble-fireplaces-london', 'calacatta-statuario-carrara-marble-london', 'specialist-natural-stone-installation-london', 'natural-stone-staircases-london', 'natural-stone-aftercare-london', 'limestone-flooring-staircases-london', 'how-much-does-marble-cost-london', 'natural-stone-flooring-london', 'marble-bathrooms-london', 'botticino-marble-guide-finishes-london', 'natural-stone-finishes-guide-london', 'made-to-measure-bespoke-stone-london', 'buying-natural-stone-slabs-london', 'bookmatched-marble-walls-london']  # card order on the live guides page, 3 Dec 2026


def guides_index():
    path = '/guides'
    title = 'Natural Stone Guides: Choosing & Care | Marla Stone'
    desc = 'Practical guides to choosing, installing and caring for natural stone in London interiors, written from workshop and site experience.'
    main = f'''{full(hero('marla-travertine-herringbone-bathroom-hero.png', 'travertine-bathroom-herringbone-shower-wall-stone-vanity', 'Travertine bathroom with a herringbone mosaic shower wall, floating travertine vanity with integrated basin and a solid stone bath.', 'Natural Stone Guides London', 'Practical guidance on selecting, designing and caring for marble, travertine and natural stone in London interiors.', cls='tall gd'), strip('Guides', [('gd-marble-kitchen-worktops-london', 'Kitchen Worktops'), ('gd-marble-bathrooms-london', 'Bathrooms'), ('gd-natural-stone-flooring-london', 'Flooring'), ('gd-marble-fireplaces-london', 'Fireplaces'), ('gd-natural-stone-staircases-london', 'Staircases'), ('gd-how-much-does-marble-cost-london', 'Marble Cost'), ('gd-natural-stone-aftercare-london', 'Aftercare'), ('gd-all', 'All guides')]))}
<main id="main-start">{crumbs(('Guides', path))}
<span id="gd-all"></span>{section('Natural Stone Guides', 'Practical guidance on selecting, designing and caring for natural stone in London interiors, from marble bathrooms and quartzite worktops to feature walls, paving and specialist installation.', ''.join(otile('/guides/' + g['Slug'], picture(g['Image'], B.gimg(g), g['Image:alt'] or g['Title'], '(max-width:820px) 92vw, 440px'), E(g['Short Title'] or g['Title']), GUIDE_TILE.get(g['Slug'], g['Subtitle']), tag=g['Category etq']).replace('<a class="otile"', '<a id="gd-%s" class="otile"' % g['Slug'], 1) for g in sorted(B.GUIDES, key=lambda g: GUIDE_ORDER.index(g['Slug']) if g['Slug'] in GUIDE_ORDER else 999)), 'pgrid tiles sq')}
{help_box('Have a question about your own project?', 'Send us your drawings or photos and we will tell you which stone, finish and detail suit the room.', ('/services', 'See our services'))}</main>'''
    coll = {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": desc, "url": SITE + path,
            "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g['Title'], "url": SITE + '/guides/' + g['Slug']} for i, g in enumerate(B.GUIDES)]}}
    write(path, shell(path, title, desc, main, cur='/guides', og_image=pic_url(FR + 'marla-travertine-herringbone-bathroom-hero.png', 'travertine-bathroom-herringbone-shower-wall-stone-vanity'), ld=[crumb_ld(('Guides', path)), coll]))
    return path


# ---------------------------------------------------------------- quarry
def quarry():
    path = '/our-quarry'
    title = 'Our Quarry: Deep Green Marble, Safranbolu | Marla Stone'
    desc = 'Marla Stone quarries its own stone in Safranbolu, Turkey: Deep Green marble (Diabase), Grinette and Safran Rouge. Tested, UK stock, installed in London.'
    def fig(fid, name, alt):
        return '<button type="button" aria-label="Enlarge photo">%s</button>' % pic(fid, name, alt, '(max-width:820px) 46vw, 400px')
    stones = [('4G7ehNKhVHuncDZwVOpNu8BKQ.jpg', 'deep-green-diabase-polished-surface', 'Polished Deep Green Diabase marble surface with white veins, an exclusive green stone from our own Safranbolu quarry, in UK stock', 'Deep Green Diabase', 'A deep green stone with fine white veining, found only in our quarry. Tested for floors, walls, facades, pools and showers, inside and out.', '/material/deep-green'),
              ('AxuMD5fbfoFAAQITNrBrBueFu8.jpg', 'grinette-marble-safranbolu', 'Grinette marble, a grey-taupe Turkish marble with soft veining, quarried by our group in Safranbolu for floors, walls and bathrooms', 'Grinette and Oreno Latte Marbles', 'Two quiet Turkish marbles, Grinette in grey-taupe and Oreno Latte in coffee-grey, for interior floors, walls and bathrooms.', '/materials/grey-marble'),
              ('DkoJMMoRRn8NqOz6oIEAgUJK0.jpeg', 'safran-rouge-limestone-safranbolu', 'Safran Rouge limestone in warm honey to rust tones, a Turkish limestone from our Safranbolu quarry, cut to size for interiors and exteriors', 'Safran Rouge Limestone', 'A warm limestone moving from honey to rust, supplied cut to size for interior and exterior spaces.', '/materials/limestone')]
    scards = ''.join('<a class="card pcard" href="%s">%s<b>%s</b><small>%s</small></a>' % (u, pic(f, n, a, '(max-width:820px) 92vw, 440px'), E(t), E(d)) for f, n, a, t, d, u in stones)
    uses = [('WVYBgLruwlKToP0pKCiaxPo8.jpg', 'deep-green-marble-fluted-coffee-table', 'Fluted Deep Green marble coffee table carved from a single block of Deep Green Diabase in a contemporary London living room', 'Furniture', '/services/bespoke-stone-furniture-london'),
            ('N8mxhrRksP2GmnIR1mHFdCRLEc.jpg', 'deep-green-diabase-facade-cladding', 'Contemporary house facade clad in Deep Green Diabase stone panels, a frost-resistant green marble for exterior cladding in the UK', 'Exterior cladding', '/guides/stone-cladding-interior-exterior-london'),
            ('IIz7ICehJmcQbPpWGD4NP7e85u0.jpg', 'deep-green-marble-bathroom', 'Luxury bathroom with Deep Green marble floor, walls and vanity top beside a freestanding stone bath', 'Bathrooms and wet rooms', '/services/bathroom-stone-projects-london'),
            ('ppDjQVqD4tx2uv6ZGTsqc6DQK88.jpg', 'deep-green-marble-kitchen-island', 'Deep Green marble kitchen island and splashback with white veining in a modern open-plan kitchen', 'Kitchen islands', '/services/natural-stone-worktops-london'),
            ('Q2VmoblrK98g0q1OknegDPAoNsw.jpg', 'deep-green-diabase-sculpture', 'Sculpture carved from a single block of Deep Green Diabase, showing the stone polished to a deep mineral green', 'Objects and sculpture', '/services/bespoke-stone-furniture-london')]
    ucards = ''.join('<a class="card pcard" href="%s">%s<b>%s</b></a>' % (u, pic(f, n, a, '(max-width:820px) 92vw, 440px'), E(t)) for f, n, a, t, u in uses)
    tech = [('Strength and density', 'Uniaxial compressive strength of 132.25 MPa, with flexural strength of 5.71 MPa under concentrated load and 9.65 MPa under constant moment. Real density is 2.788 g/cm³ and dry unit mass 2.687 g/cm³: a dense stone for floors, stairs and heavy-use areas.'),
            ('Low water absorption', 'Water absorption is 1.091% by weight and 3.290% by volume, with porosity of 3.60% and a fullness ratio of 96.40%, which is why it suits showers, wet rooms and pool surrounds as well as interiors.'),
            ('Frost resistance', 'After 14 freeze-thaw cycles, compressive strength remained at 121.35 MPa with a weight loss of only 0.79%, supporting its use for exterior paving, facades and pool edges in the UK climate.'),
            ('Hardness and care', 'Deep Green Diabase measures 3.5 to 4 on the Mohs scale. It is not as hard as granite or quartzite, so it should be sealed after installation and cleaned with pH-neutral products, with acidic spills wiped up promptly.')]
    band = [('Compressive strength', '132.25 MPa'), ('Water absorption', '1.091% by weight'), ('After 14 freeze-thaw cycles', '121.35 MPa, 0.79% loss'), ('Mohs hardness', '3.5 to 4')]
    fq, fq_ld = faq('Deep Green Diabase FAQ', [
        ('Is Deep Green a marble or a granite?', 'Neither, strictly. It is a diabase, an igneous stone sold as Deep Green Marble. It is worked and finished like marble but is denser and lower in absorption than most marbles.'),
        ('Can Deep Green be used outdoors in the UK?', 'Yes. After 14 freeze-thaw cycles it kept a compressive strength of 121.35 MPa and lost only 0.79% of its weight, so it is used for facades, paving and pool surrounds.'),
        ('Where is Deep Green quarried?', 'At our own quarry in Eflani, Safranbolu, northern Turkey. It is not available from any other quarry.'),
        ('Do you supply blocks and slabs to the trade?', 'Yes. We supply blocks, slabs, tiles and cut-to-size pieces to fabricators, contractors and architects, and hold polished 2 cm slabs in the UK.'),
        ('How should Deep Green be maintained?', 'Seal it after installation, clean it with pH-neutral products and wipe acidic spills such as lemon or wine promptly. At 3.5 to 4 on the Mohs scale it is softer than granite or quartzite.')])
    compare = ('If you are choosing a green stone, these are the ones <a href="/material/deep-green">Deep Green</a> is most often compared with. <a href="/material/verde-guatemala">Verde Guatemala</a> from India and <a href="/material/verde-alpi">Verde Alpi</a> from Italy’s Aosta Valley are darker serpentine greens with stronger white veining. '
               '<a href="/material/ming-green">Ming Green</a> from China is lighter and more jade-toned. <a href="/material/verde-tinos">Verde Tinos</a> from Greece mixes green with grey and white, and <a href="/material/rain-forest-green">Rain Forest Green</a> from India carries brown, branch-like veins. '
               '<a href="/material/verde-ubatuba">Verde Ubatuba</a> is a Brazilian granite: very hard, but speckled rather than veined. Deep Green sits between them: a calm, mineral green with fine veining, tested for exterior use, and supplied directly from our own quarry with slabs in UK stock. See all <a href="/materials/green-marble">green marble</a>.')
    def im(fid, name, alt, sizes='(max-width:820px) 92vw, 600px'):
        return pic(fid, name, alt, sizes)
    scards2 = ''.join('<a href="%s">%s<b>%s</b><p>%s</p></a>' % (u, im(f, n, a, '(max-width:820px) 92vw, 380px'), E(t), E(d)) for f, n, a, t, d, u in stones)
    techtxt = ''.join('<p><strong>%s</strong></p><p>%s</p>' % (t.title().replace(' And ', ' and '), d) for t, d in tech)
    ub = {t: (f, n, a, u) for f, n, a, t, u in uses}
    def use(t, cls=''):
        f, n, a, u = ub[t]
        return '<a class="%s" href="%s">%s<span>%s</span></a>' % (cls, u, im(f, n, a, '(max-width:820px) 92vw, 1240px'), E(t))
    faqs = [('Is Deep Green a marble or a granite?', 'Neither, strictly. It is a diabase, an igneous stone sold as Deep Green Marble. It is worked and finished like marble but is denser and lower in absorption than most marbles.'),
            ('Can Deep Green be used outdoors in the UK?', 'Yes. After 14 freeze-thaw cycles it kept a compressive strength of 121.35 MPa and lost only 0.79% of its weight, so it is used for facades, paving and pool surrounds.'),
            ('Where is Deep Green quarried?', 'At our own quarry in Eflani, Safranbolu, northern Turkey. It is not available from any other quarry.'),
            ('Do you supply blocks and slabs to the trade?', 'Yes. We supply blocks, slabs, tiles and cut-to-size pieces to fabricators, contractors and architects, and hold polished 2 cm slabs in the UK.'),
            ('How should Deep Green be maintained?', 'Seal it after installation, clean it with pH-neutral products and wipe acidic spills such as lemon or wine promptly. At 3.5 to 4 on the Mohs scale it is softer than granite or quartzite.')]
    qhero = hero('quarry-video-poster.jpg', 'oreno-stone-quarry-eflani-safranbolu-aerial-drone', 'Aerial view of the quarry at Eflani, Safranbolu, with cut stone blocks and haul roads', 'OUR OWN QUARRY IN SAFRANBOLU', 'Deep Green Diabase and our Turkish marbles come from our own quarry in Safranbolu: selected at the quarry face, cut in our own factories and installed in London by our own team.', cls='tall svc full')
    qvid = '<video class="hv" autoplay muted loop playsinline preload="auto" aria-hidden="true" tabindex="-1"><source src="/assets/video/oreno-quarry-drone-720.mp4" type="video/mp4" media="(max-width:820px)"><source src="/assets/video/oreno-quarry-drone-1080.mp4" type="video/mp4"></video>'
    qhero = qhero.replace('<div class="hero-copy">', qvid + '<div class="hero-copy">', 1)
    stats = [('2005', '', 'Quarrying since'), ('183.49', ' ha', 'Licensed area'), ('20,000', ' t', 'Blocks a year'), ('15M', ' m³', 'Visible reserve'), ('97', '', 'Slabs in UK stock')]
    qstats = '<div class="qstats" aria-label="Our quarry in numbers">' + ''.join('<div><b data-n="%s">%s</b><i>%s</i><span>%s</span></div>' % (n, n, u, l) for n, u, l in stats) + '</div>'
    qhero = qhero[:-6] + qstats + '<a class="scrl" href="#qr-start" aria-label="Scroll down"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v15M5.5 12.5 12 19l6.5-6.5"/></svg></a></div>'
    video_ld = {'@context': 'https://schema.org', '@type': 'VideoObject', 'name': 'Drone view of our quarry at Eflani, Safranbolu',
                'description': 'Aerial drone footage of the Oreno Stone quarry at Eflani, Safranbolu, northern Turkey, showing the quarry faces, cut stone blocks and haul roads where Deep Green Diabase and our Turkish stones are extracted.',
                'thumbnailUrl': pic_url(FR + 'quarry-video-poster.jpg', 'oreno-stone-quarry-eflani-safranbolu-aerial-drone'),
                'contentUrl': SITE + '/assets/video/oreno-quarry-drone-1080.mp4', 'uploadDate': '2026-12-12', 'duration': 'PT12S'}
    main = f"""{qhero}
<main class="ab qr" id="qr-start">
<section class="ab-intro"><div><p class="kick">Our quarry</p><h2>From Safranbolu to London</h2>
<p>Marla Stone is part of Tasca Stone Group, which has quarried natural stone at Eflani, Safranbolu, 47 km from Karabük in northern Turkey, since 2005 through its quarry company Oreno Stone. The licensed site covers 183.49 hectares, with a visible reserve of around 15 million m³ and a possible reserve of up to 72 million m³.</p>
<p>The stone formed in the Eocene, 33 to 50 million years ago. The quarry produces around 20,000 tonnes of blocks a year, and Deep Green Diabase is found only on our land, so when it is specified for a London project it comes straight from source rather than through a chain of traders.</p>
<p><a href="/in-stock/deep-green-marble-block-m1439-20mm-polished">Deep Green in UK stock: 97 slabs · 442 m² →</a></p></div>
{im('yb9ROwGz9fE6ph2HK53OBVcCU.jpg', 'deep-green-marble-block-quarry-face-safranbolu', 'Freshly cut Deep Green marble block at our own quarry face in Safranbolu, Turkey, with fine white veins across a deep mineral green surface')}</section>
<section class="ab-intro second"><div><p class="kick">Our story</p><h2>Fifty Million Years, One Quarry</h2>
<p>The hills around Eflani, near Safranbolu in northern Turkey, hold stone laid down in the Eocene, 33 to 50 million years ago. Our group began quarrying here in 2005 as Oreno Stone, opening faces of grey-taupe Grinette, coffee-toned Oreno Latte and honey-to-rust Safran Rouge.</p>
<p>Deep Green Diabase is the stone the quarry is best known for. It is an igneous stone found on our land and nowhere else: dense, frost-resistant and low in absorption, with a mineral green ground and fine white veins. Few green stones behave as well outdoors as they do inside, which is why it is used on facades and around pools as readily as on bathroom floors.</p>
<p>Owning the quarry changes what we can promise a London client. We choose blocks at the face, cut them in our own factories in Safranbolu and Istanbul and finish them in our Great Amwell workshop, so the slab you approve, the slab we install and any slab you add later all come from the same source, with no traders in between.</p></div>
{im('2qm7cllUGvxs6rN7lGlO6Wns290.jpg', 'deep-green-diabase-numbered-block-quarry', 'Numbered Deep Green Diabase block at the Oreno Stone quarry in Safranbolu, Turkey, selected for colour and veining before cutting')}</section>
<section class="ab-approach qr-face">{pic('0oR8oUJwSLKE7aMz863zDyDpZw.jpg', 'deep-green-marble-pool-wall-cladding', 'Frost-resistant Deep Green marble exterior wall cladding beside a swimming pool, showing white veining on large-format panels', '100vw', cls='bg')}
<div class="panel"><h2>Selected at the Quarry Face</h2><p>Blocks are chosen at the quarry for colour, veining and soundness before they are cut, so slabs stay consistent across a project and further slabs can be drawn from the same face when a project grows.</p>
<h2>From Block to Installation</h2><p>Blocks are sawn and polished at our factory beside the quarry and at our Istanbul factory in Beykoz, then templated and <a href="/services/stone-fabrication-london">finished in our Great Amwell workshop</a> before our own UK team <a href="/services/marble-stone-installation-london">installs them in London</a>.</p></div>
<div class="sw">{pic('SeEa2WRRnw9DUhuMEGjvp1Hm0s.jpg', 'deep-green-marble-slab-workshop-crane', 'Polished Deep Green marble slab lifted by crane in our workshop, showing fine white veining on a mineral green ground', '150px')}</div></section>
<section class="qr-stones"><div class="hm-h2"><h2>Stones From<br>Our Quarry</h2><p>Our quarry produces four natural stones, each available as blocks, slabs, cut-to-size and tiles, in polished, honed, leathered, brushed or sandblasted finishes.</p></div><div class="box">{scards2}</div></section>
<section class="ab-atelier qr-tech"><p class="kick">Technical data</p><h2>Deep Green Diabase: Tested Performance</h2>
<div class="two"><div class="txt">{techtxt}</div>{im('58lQyiwTW9VGt5lJANkum1ZSlM.jpg', 'deep-green-marble-hotel-reception-desk', 'Hotel reception desk clad in Deep Green marble with white veining and brass lamps, a statement use of a green stone')}</div></section>
<section class="qr-sec"><p class="kick">The blocks</p><h2>Consistent, Block After Block</h2><p>Every block is numbered at the quarry and checked for colour, veining and soundness before it is cut. Blocks are supplied as quarried for export, or sawn into slabs, tiles and cut-to-size pieces in our own factories. Our Istanbul factory in Beykoz runs five bridge saws, two CNC waterjets and two CNC cutting machines, with 182,400 m² of certified annual cut-to-size capacity.</p>
<div class="g2">{im('HvhhpzyLVbnhD8q0sXDeETn4Pk.jpg', 'deep-green-marble-block-sawn-face', 'Sawn face of a Deep Green marble block at the quarry, showing consistent green colour and white veins from block to block')}{im('kqZJMMgG73uGQtVson2x72i7s.jpg', 'deep-green-diabase-squared-block', 'Squared Deep Green Diabase block at the quarry, ready for transport to our factory to be cut into slabs and tiles')}</div></section>
<section class="qr-sec"><p class="kick">The slabs</p><h2>Polished Slabs, Ready in the UK</h2><p>Polished 2 cm Deep Green slabs, roughly 144 to 179 cm by 252 to 282 cm, are <a href="/in-stock/deep-green-marble-block-m1439-20mm-polished">held in stock in the UK</a>. Every slab is different within the same calm green, so we recommend choosing your slabs in person or from photographs of current stock before fabrication begins.</p>
<div class="g3">{im('KrVZxl0CFeEBw82UsoiKaAtHKPw.jpg', 'deep-green-diabase-full-slab-uk-stock', 'Full polished Deep Green Diabase slab standing in our UK stock, showing white veins across a deep mineral green surface')}{im('lj1TojrBlcPpa0f0s9sxKIqcGhI.jpg', 'deep-green-marble-slab-cloudy-pattern', 'Polished Deep Green marble slab with cloudy green patterning and fine white veining, from our own quarry in Safranbolu')}{im('NpJa3UNmol8elm4rBYGtDH97Pw.jpg', 'deep-green-diabase-slab-diagonal-veins', 'Deep Green Diabase slab with long diagonal white veins, polished 2 cm, available for London projects')}</div></section>
<section class="qr-sec"><p class="kick">Applications</p><h2>Deep Green in Use</h2><p>One stone, used inside and out: exterior cladding, pools, bathrooms, kitchens and furniture. The same dense green carries from a facade to a bathroom floor, and polished, honed, leathered or sandblasted finishes let it move from glossy to softly matt.</p>
<div class="uses">{use('Furniture', 'w')}{use('Exterior cladding', 'w')}{use('Bathrooms and wet rooms')}{use('Kitchen islands')}{use('Objects and sculpture', 'c')}</div></section>
<section class="qr-sec"><p class="kick">Similar stones</p><h2>Comparing Green Stones</h2><p>{compare}</p></section>
<section class="qr-sec qr-faq"><p class="kick">Questions</p><h2>Deep Green Diabase FAQ</h2>{''.join('<h3>%s</h3><p>%s</p>' % (E(q), a) for q, a in faqs)}</section>
<section class="help"><h3>Trade supply</h3><p>We supply <a href="/material/deep-green">Deep Green Diabase</a> and our other quarry stones to fabricators, contractors, architects and developers in the UK and abroad. Polished 2 cm Deep Green slabs are held in stock in the UK, and export blocks are handled by our quarry company, <a href="https://orenostone.com/en-home/" rel="noopener">Oreno Stone</a>.</p>
<div class="cta"><a class="btn solid" href="/contact">Request trade prices</a><a class="btn" href="{WA}" rel="noopener">Ask on WhatsApp</a></div><a class="more" href="/services/natural-stone-export">Natural stone supply and export</a></section></main>"""
    write(path, shell(path, title, desc, main, cur='/our-quarry', og_image=pic_url(FR + 'gaTJGIYHxqhIeCdJqrWxJRUMVU.jpg', 'oreno-stone-quarry-eflani-safranbolu-aerial'), ld=[crumb_ld(('Our quarry', path)), fq_ld, video_ld]))
    return path


# ---------------------------------------------------------------- Dubai / UAE / Gulf supply
def gulf():
    """Claims on this page were checked on 1 Jan 2027: quarry and stones (orenostone.com, company profile), Istanbul capacity and
    project figures (our own project pages), Gulf projects (Mem). No Dubai office, no Izmir, no performance claims."""
    path = '/natural-stone-supplier-dubai-uae'
    title = 'Natural Stone Supplier Dubai & UAE | Marble & Quartzite | Marla Stone'
    desc = 'Marble, quartzite and travertine for villas and hotels in Dubai, Abu Dhabi and Doha: fabricated in Istanbul, delivered FOB or CIF to Gulf ports, installed on site.'
    qa = [('Do you have an office or showroom in Dubai?', 'No. We fabricate in Istanbul, ship to Gulf ports and install on site. Slabs are selected from photographs, video and samples, and clients who want to see the stone in person are welcome at our Istanbul factory.'),
          ('Can you supply marble slabs to Dubai by container?', 'Yes. We supply slabs by the bundle or by the container, FOB Istanbul, or CIF Jebel Ali, selected and photographed before loading.'),
          ('Do you install, or only supply?', 'Both. Our own team installs in Dubai, Abu Dhabi and Doha, or we supply cut-to-size stone as numbered pieces with installation drawings for your contractor.'),
          ('What is the minimum order?', 'For Gulf projects we work from around 100 m² of stone. A villa package of bathrooms, kitchen and floors normally travels as a single consignment.'),
          ('How long does delivery to Jebel Ali take?', 'Sea freight from Istanbul to Jebel Ali typically takes three to five weeks port to port, depending on carrier and routing. Fabrication time depends on the scope, and we confirm a programme in writing before you commit.'),
          ('Which stones do you supply to the Gulf?', 'Any stone in our <a href="/all-materials">library of more than 400 stones</a>: <a href="/materials/marble">marble</a>, <a href="/materials/quartzite">quartzite</a>, <a href="/materials/travertine">travertine</a>, <a href="/materials/onyx">onyx</a> and <a href="/materials/granite">granite</a>, as well as the four stones from <a href="/our-quarry">our own quarry</a>.')]
    _, fq_ld = faq('Questions', qa)
    body = f"""<p>Marla Stone supplies natural stone to Dubai and the wider Gulf from our own quarry and factories in Türkiye. We supply marble, quartzite and travertine as slabs and cut-to-size stone for private villas, hotels and commercial projects in the UAE and Qatar, fabricate every piece in Istanbul, deliver FOB or CIF to Gulf ports, and install on site with our own team.</p>
<p>We do not have a showroom in Dubai. What we have is the whole chain in one group: <a href="/our-quarry">our own quarry in Safranbolu</a>, a factory in Istanbul with 182,400 m² of certified annual cutting capacity, a library of more than 400 stones, and 25+ years of experience as part of Tasca Stone Group.</p>
<h2>What We Supply to the Gulf</h2>
<ul><li><b>Slabs.</b> Marble, quartzite, travertine, onyx and granite slabs from <a href="/all-materials">our stone library</a>, chosen slab by slab from photographs and measurements before shipping, by the bundle or by the container.</li>
<li><b>Cut-to-size stone.</b> Flooring, wall cladding, stairs, vanity tops, bath surrounds and pool coping, cut and finished in Istanbul to your drawings, then numbered and crated by room or area.</li>
<li><b>Bespoke stone furniture.</b> Integrated sinks, solid-block baths, kitchen islands, dining tables and reception desks, made in our own workshops. See our <a href="/services/bespoke-stone-furniture-london">bespoke stone furniture</a>.</li>
<li><b>Hotel and spa packages.</b> Guest bathrooms, lobbies, hammams, pool areas and public spaces, supplied and installed as one package to the developer's programme.</li></ul>
<h2>Villas and Hotels We Have Delivered</h2>
<p>Our group has delivered private villas in Dubai, Abu Dhabi and Doha. Villa clients do not publish their homes, so we do not name them here; references can be discussed privately where a client agrees.</p>
<p>At developer scale, the group delivered around 75,000 m² of stonework at <a href="/project/emaar-square">EMAAR Square in Istanbul</a>. Hotel and spa work includes <a href="/project/peninsula-hotel">The Peninsula Istanbul</a>, the <a href="/project/divan-hotel">Divan Hotel</a>, and 4,300 m² at the <a href="/project/chenot-spa">Chenot Spa in Portonovi, Montenegro</a>, with vein-cut Marmara Equator marble and Roman travertine across the spa.</p>
<h2>Fabrication in Istanbul</h2>
<p>Every piece is fabricated in Türkiye before it travels. Our Istanbul factory in Beykoz runs bridge saws, CNC waterjet and CNC cutting machines, for integrated sinks, mitred edges and matched panels as well as flooring and cladding at volume. Pieces are checked against the approved drawings, numbered and crated by room or area.</p>
<p>Our own quarry in Safranbolu produces <a href="/material/deep-green">Deep Green Diabase</a>, Grinette, Oreno Latte and Safran Rouge. For every other stone we buy at source, from Carrara to the quartzite quarries of Brazil and the travertine of Denizli.</p>
<h2>Delivery: FOB or CIF</h2>
<ul><li><b>FOB Istanbul.</b> We load at the port and your forwarder takes over from there.</li>
<li><b>CIF Jebel Ali (Dubai), Khalifa Port (Abu Dhabi) or Hamad Port (Doha).</b> We arrange freight and insurance to your port.</li></ul>
<p>Stone travels in seaworthy crates with a packing list matched to the installation drawings. Sea freight from Istanbul to Jebel Ali typically takes three to five weeks port to port, depending on carrier and routing. For Gulf projects we work from around 100 m² of stone.</p>
<h2>Installation on Site</h2>
<p>Our own installation team travels to the Gulf for stone installation in Dubai, Abu Dhabi and Doha: setting out, fixing, grouting and final finishing, working alongside your main contractor. Because the same company measured and fabricated the stone, one party is responsible for the fit.</p>
<p>For villas the usual scope is bathrooms, kitchens, majlis and entrance halls, staircases and pool surrounds. For hotels we take complete areas, such as a spa, a lobby or a floor of guest bathrooms. If your contractor prefers to fix the stone, we supply numbered pieces with installation drawings.</p>
<h2>Choosing Stone for Gulf Villas and Hotels</h2>
<p><a href="/materials/quartzite">Quartzite</a> is what most villa clients ask us for in kitchens, in the white and gold families, and we tell you plainly which stones sold as quartzite are in fact dolomitic marble. <a href="/materials/marble">Marble</a> is the usual choice for bathrooms, entrance halls and majlis rooms; vein-cut <a href="/material/marmara-equator">Marmara Equator</a>, the striped Turkish marble long used in hammams, suits the pared-back bathrooms now common in Gulf villas. <a href="/materials/travertine">Travertine</a> is most often specified outdoors, for pool surrounds, terraces and courtyards, and for hotel spas and hammams.</p>
<h2>How a Gulf Project Runs</h2>
<ol><li><b>Drawings and stone selection.</b> Send plans or a scope; we propose stones from the library with slab photographs, and send samples where needed.</li>
<li><b>Quotation.</b> One price for supply, fabrication, delivery on your chosen terms, and installation if required.</li>
<li><b>Fabrication.</b> Cutting and finishing in Istanbul, with photographs for your approval before packing.</li>
<li><b>Shipping.</b> FOB or CIF to Jebel Ali, Khalifa Port or Hamad Port, with full packing lists.</li>
<li><b>Installation.</b> Our team on site until handover, or supply only with installation drawings.</li></ol>
<p>More on how we export: <a href="/services/natural-stone-export">natural stone supply and export</a>. Choosing stone for a kitchen: <a href="/guides/quartzite-for-dubai-villas">quartzite for Dubai villas</a>. Hotel packages: <a href="/guides/natural-stone-hotels-spas-gulf">natural stone for hotels and spas in the Gulf</a>.</p>
<h2>Questions</h2>{''.join('<h3>%s</h3><p>%s</p>' % (E(q), a) for q, a in qa)}"""
    hname = 'natural-stone-supplier-dubai-marina-skyline'
    h = hero('marla-dubai-marina-hero.jpg', hname, 'Dubai Marina skyline from above in daylight, where Marla Stone supplies and installs marble, quartzite and travertine for villas and hotels.', 'Natural Stone Supplier for Dubai, Abu Dhabi and Doha', 'Marble, quartzite and travertine: supplied, fabricated in Istanbul and installed on site.')
    main = f"""{h}<main>{crumbs(('Services', '/services'), ('Dubai and UAE', path))}<div class="article-wrap one"><article class="prose legal">{body}</article></div>
<section class="help"><h3>Planning a project in Dubai, Abu Dhabi or Doha?</h3><p>Send us the drawings or a simple scope and we will come back with stone options and a delivered price. Mem Aslan, Founder and Architectural Designer, Marla Stone London, part of Tasca Stone Group.</p>
<div class="cta"><a class="btn solid" href="{WA}" rel="noopener">Ask on WhatsApp</a><a class="btn" href="/contact">Start the conversation</a></div><a class="more" href="/all-materials">Browse the stone library</a></section></main>"""
    svc = {"@context": "https://schema.org", "@type": "Service", "name": "Natural stone supply, fabrication and installation for Dubai and the UAE",
           "serviceType": "Natural stone supply, fabrication and installation", "description": desc, "url": SITE + path,
           "areaServed": [{"@type": "Country", "name": "United Arab Emirates"}, {"@type": "Country", "name": "Qatar"},
                          {"@type": "City", "name": "Dubai"}, {"@type": "City", "name": "Abu Dhabi"}, {"@type": "City", "name": "Doha"}],
           "provider": {"@type": "Organization", "@id": SITE + "/#business", "name": "Marla Stone London", "url": SITE + "/"}}
    write(path, shell(path, title, desc, main, cur='/services', og_image=pic_url(FR + 'marla-dubai-marina-hero.jpg', hname),
                      ld=[crumb_ld(('Services', '/services'), ('Dubai and UAE', path)), svc, fq_ld]))
    return path



# ---------------------------------------------------------------- about
def about():
    """Rebuilt from measurements of the live page (1440 px), 3 Dec 2026."""
    path = '/about-us'
    title = 'About Marla Stone London | Natural Stone Atelier, 25+ Years'
    desc = 'London natural stone atelier with 25+ years of experience: sourcing, fabricating and installing marble, onyx, travertine and quartzite for homes and hotels.'
    atelier = [('Designed and Detailed In-House', 'Every project at Marla Stone is designed and detailed by our in-house architectural designers. The work begins with the stone itself — slab selection, vein direction, book-matching and joint planning are resolved on the drawing before the first cut is made, so the finished marble, travertine or quartzite surface looks intentional rather than assembled.'),
               ('A Working Stone Library in London', 'Our curated <a href="/all-materials">stone library</a> brings together hundreds of natural stones — Calacatta and Carrara marbles, Roman travertines, onyx, quartzite, limestone and granite — as a working selection tool for clients, architects and interior designers. It is built from more than 25 years of knowing how each material behaves in real interiors: which marbles suit a <a href="/services/natural-stone-worktops-london">kitchen worktop</a>, which travertines belong in a <a href="/services/bathroom-stone-projects-london">bathroom or spa</a>, which stones carry a staircase or a feature wall. For supply-only orders of travertine tiles, slabs and mosaics, without fabrication or installation, our sister brand <a href="https://travertineuk.co.uk/">Travertine UK</a> takes material enquiries directly.'),
               ('Fabrication and Installation Under One Roof', '<a href="/services/stone-fabrication-london">Cut-to-size fabrication</a> and <a href="/services/marble-stone-installation-london">specialist stone installation</a> sit within the same team. That is how tolerances hold, how book-matched walls align, and how large stone packages — from a single London townhouse to a full hotel programme — stay consistent from first drawing to final polish.'),
               ('From Kensington to International Projects', 'We deliver natural stone projects across London — Kensington, Chelsea, Mayfair, St John’s Wood and beyond — alongside work across the wider UK and selected international commissions. Whatever the scale, the approach is the same: specific material knowledge, careful detailing and installation by specialists who work with stone every day.')]
    resp = [('Durable Material Choices', 'We help select marble, limestone, travertine, quartzite, onyx, granite and quartz according to the room, level of use, finish and long-term expectations.'),
            ('Considered Sourcing', 'We review material suitability, availability, provenance and project intent before stone is specified, fabricated or installed.'),
            ('Built to Last', 'We plan slab layout, edge details, joints and installation carefully so the finished stonework feels timeless, repairable where possible and appropriate for the space.')]
    NETMAP = '''<section class="netsec"><div class="netcopy"><p class="kick">Our network</p><h2>From Our Quarries to London</h2><p>Every stone we supply passes through hands we know. Blocks are chosen at our own quarries in Safranbolu, sawn and finished in our factories beside the quarry and in Beykoz, Istanbul, then templated and finished in our UK factory in Great Amwell before our own team installs them in London.</p>
<ul class="netlist"><li><b>Safranbolu, Turkey</b>Our quarries and factory</li><li><b>Beykoz, Istanbul</b>Fabrication and cut-to-size</li><li><b>Great Amwell, Hertfordshire</b>UK factory and slab stock</li><li><b>London</b>Office, studio and installation team</li></ul></div>
<div class="netmapwrap">''' + open('assets/netmap-inline.svg').read() + '''</div></section>
'''
    main = f"""<div class="hero cover ab-hero tall full" style="--pos:50% 52%">{pic('marla-travertine-pool-villa-hero.png', 'travertine-facade-cladding-villa-pool-terrace', 'Contemporary villa with vein-cut travertine facade cladding, travertine pool terrace paving and a curved stone garden wall.', eager=True)}
<div class="hero-copy"><h1>ABOUT MARLA STONE LONDON</h1><p>A London-based natural stone atelier specialising in stone-led interiors, bespoke furniture, slab selection, fabrication and specialist installation.</p></div><div class="qstats" aria-label="Marla Stone in numbers"><div><b data-n="25">25</b><i>+</i><span>Years of experience</span></div><div><b data-n="12">12</b><i></i><span>Countries</span></div><div><b data-n="123">123</b><i></i><span>Projects</span></div><div><b data-n="3">3</b><i></i><span>Own factories</span></div><div><b data-n="3">3</b><i></i><span>Own quarries</span></div></div><a class="scrl" href="#ab-start" aria-label="Scroll down"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v15M5.5 12.5 12 19l6.5-6.5"/></svg></a></div>
<main class="ab" id="ab-start">
<section class="ab-intro"><div><p class="kick">Our journey</p><h2>About Marla Stone</h2>
<p>Marla Stone is a London-based natural stone atelier built on more than 25 years of specialist stonework experience — supplying, fabricating and installing marble, travertine, limestone, onyx, quartzite and granite for demanding residential, hospitality and commercial projects.</p>
<p>Our team’s portfolio includes stonework across luxury hotels and spas — including properties associated with <a href="/project/peninsula-hotel">The Peninsula</a>, <a href="/project/one-only-hotel">One&amp;Only</a> and <a href="/project/mandarin-oriental-istanbul">Mandarin Oriental</a> — alongside <a href="/projects/residential">private residences</a>, bespoke bathrooms, staircases and feature walls across London. Our Deep Green Diabase comes from <a href="/our-quarry">our own quarry</a> in Safranbolu, Turkey.</p></div>
{pic('5Y7OHPkJLGrtaYRrx5OpFOXyCM.webp', 'rosso-levanto-arabescato-marble-bathroom', 'Luxury bathroom with Rosso Levanto marble flooring and wall detailing, an Arabescato marble vanity, and carved solid stone basins.', '(max-width:820px) 92vw, 583px')}</section>
{NETMAP}<section class="ab-approach">{pic('q5oW68FaKTEXNcCPXkEREG8ruiw.webp', 'bianco-lasa-fireplace-portoro-gold-bar-london-townhouse', 'Private London townhouse interior with a Bianco Lasa marble fireplace, Agora Beige wall cladding and Portoro Gold marble home bar.', '100vw', cls='bg')}
<div class="panel"><h2>Our Stone-Led Approach</h2><p>Every stone project starts with the material. We consider tone, movement, finish, slab size, veining and how the stone will work with light, joinery, metalwork and surrounding materials.</p>
<h2>From Selection to Installation</h2><p>We support clients, architects and designers from early material direction through to slab selection, fabrication details and specialist installation, so the finished stonework feels considered, precise and lasting.</p>
<h2>12-Month Workmanship Guarantee</h2><p>Our fabrication and installation work carries a 12-month workmanship guarantee, covering defects that are not caused by misuse. This is in addition to your statutory rights.</p></div>
<div class="sw">{pic('QHC1seTS7ZKUFhmjzzFWLv1aDGs.webp', 'bianco-lasa-marble-sample', 'Bianco Lasa marble with a white base and refined grey-beige veining for interior stone surfaces.', '150px')}{pic('9VuDVa8dS0oWhYyZQVoMu7lgdzo.webp', 'portoro-gold-marble-sample', 'Portoro Gold marble with a deep black surface and dramatic gold veining for statement interior stone surfaces.', '150px')}{pic('Vj12xA7KPd1usMMDVC1EFVZgY.webp', 'agora-beige-marble-sample', 'Agora Beige marble with soft beige tone and subtle white veining for interior stone surfaces.', '150px')}</div></section>
<section class="ab-resp">{pic('dnkm5CYeeu4dT3395Au49V9weeE.webp', 'natural-stone-atelier-samples-drawings', 'Natural stone atelier table with marble and limestone samples, project drawings and material selection details.', '100vw', cls='bg')}
<div class="top"><h2>Responsible Natural Stone Practice</h2><p>We approach stone responsibly by focusing on longevity, careful material selection and precise fabrication rather than short-term trends.</p></div>
<div class="cols">{''.join('<div><h3>%s</h3><p>%s</p></div>' % x for x in resp)}</div></section>
<section class="ab-atelier"><p class="kick">Our Atelier</p><h2>A London Natural Stone Atelier</h2>
<div class="txt">{''.join('<p><strong>%s</strong></p><p>%s</p>' % x for x in atelier)}</div>
<a class="hbtn" href="/contact">START THE CONVERSATION</a>
<p class="sig">{B.LOGO}<span>Marla Stone London is a London-based atelier specialising in natural stone interiors, bespoke furniture and architectural stonework.</span></p></section></main>"""
    org = {"@context": "https://schema.org", "@type": "AboutPage", "name": title, "description": desc, "url": SITE + path, "mainEntity": {"@id": SITE + "/#business"}}
    write(path, shell(path, title, desc, main, cur='/about-us', og_image=pic_url(FR + 'marla-travertine-pool-villa-hero.png', 'travertine-facade-cladding-villa-pool-terrace'), ld=[crumb_ld(('About', path)), org]))
    return path


# ---------------------------------------------------------------- contact
BUSINESS = {"@context": "https://schema.org", "@type": ["HomeAndConstructionBusiness", "Organization"], "@id": SITE + "/#business", "name": "Marla Stone London", "url": SITE + "/",
            "description": "Natural stone supplier, fabricator and installer in London: marble, quartzite, travertine, limestone and onyx for worktops, bathrooms and floors.",
            "telephone": "+44 7423 290778", "email": MAIL, "logo": SITE + "/assets/marla-stone-logo-box.png",
            "address": {"@type": "PostalAddress", "streetAddress": "167-169 Great Portland Street, 5th Floor", "addressLocality": "London", "postalCode": "W1W 5PF", "addressCountry": "GB"},
            "location": [{"@type": "Place", "name": "Marla Stone workshop", "address": {"@type": "PostalAddress", "streetAddress": "Unit 4/5, Byfield Nursery, Great Amwell", "addressLocality": "Ware", "postalCode": "SG12 9RJ", "addressCountry": "GB"}}],
            "areaServed": [{"@type": "City", "name": "London"}, {"@type": "Country", "name": "United Kingdom"}],
            "parentOrganization": {"@type": "Organization", "name": "Tasca Stone Group"},
            "sameAs": ["https://www.instagram.com/marlalondon.co.uk/", "https://www.facebook.com/marlalondon.co.uk/", "https://www.linkedin.com/company/marla-stone-london",
                       "https://www.threads.com/@marlalondon.co.uk", "https://uk.pinterest.com/marlastonelondon/", "https://www.wikidata.org/wiki/Q142555043", "https://www.houzz.co.uk/professionals/tiles-stone-and-worktops/marla-stone-london-pfvwgb-pf~156507323"]}


def contact():
    """Rebuilt to match the live page (centred column, underlined fields, file drop), 3 Dec 2026."""
    path = '/contact'
    title = 'Contact Marla Stone London | Atelier Visits & Enquiries'
    desc = 'Contact Marla Stone about a natural stone project in London. Call 07423 290778, email info@marlastone.co.uk or visit our atelier to see materials.'
    soc = ''.join('<a href="%s" rel="noopener" aria-label="%s">%s</a>' % (u, E(l), i) for u, l, i in B._SOC)
    main = f"""<div class="hero cover ab-hero tall full day" style="--pos:50% 50%">{pic('contact-video-parliament-square.jpg', 'contact-marla-stone-london-parliament-square', 'Sunny day at Parliament Square in central London, with Big Ben, a red double-decker bus and a black cab, a short ride from the Marla Stone office on Great Portland Street', eager=True)}<video class="hv" autoplay muted loop playsinline preload="auto" aria-hidden="true" tabindex="-1"><source src="/assets/video/london-parliament-square-720.mp4" type="video/mp4" media="(max-width:820px)"><source src="/assets/video/london-parliament-square-1080.mp4" type="video/mp4"></video>
<div class="hero-copy"><h1>CONTACT MARLA STONE LONDON</h1><p>Discuss a natural stone project, arrange slab selection or share drawings for a London interior, kitchen, bathroom, furniture or exterior stone installation.</p></div><nav class="ct-strip" aria-label="Contact options"><a href="#enquiry"><small>Email</small>info@marlastone.co.uk</a><a href="#enquiry"><small>WhatsApp</small>+44 7423 290778</a><a href="#ct-addr"><small>Studio</small>Great Portland Street, London</a><a href="#ct-addr"><small>Factory</small>Great Amwell, Hertfordshire</a><a href="#enquiry"><small>Enquiry form</small>Send drawings &amp; photos</a></nav><a class="scrl" href="#ct-start" aria-label="Scroll down"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v15M5.5 12.5 12 19l6.5-6.5"/></svg></a></div><span id="ct-start"></span>
<main class="ct">
<p class="ct-k">Contact us</p><h2>Start the Conversation</h2>
<div class="ct-intro"><p>Share drawings, room photos, preferred materials, approximate dimensions and your project location using the form below — or email us directly at <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<p>If you are not sure which material is right, we can advise on marble, travertine, limestone, onyx, quartzite, granite and quartz based on the application, finish and level of use.</p>
<p>We reply within one working day to discuss your project. Quotes follow once we have your drawings and stone selection.</p></div>
<form class="ct-form" id="enquiry" novalidate>
<label><span>Name</span><input name="name" autocomplete="name" required maxlength="100"></label>
<label><span>Email</span><input name="email" type="email" autocomplete="email" required maxlength="254"></label>
<label><span>I am a</span><select name="role" required><option value="">Select…</option><option>Private client</option><option>Architect / Designer</option><option>Developer / Contractor</option><option>Fabricator / Stone yard</option><option>Overseas / export buyer</option><option>Other</option></select></label>
<label><span>Phone (optional)</span><input name="phone" type="tel" autocomplete="tel" maxlength="40"></label>
<label><span>Project location (optional)</span><input name="location" autocomplete="address-level2" maxlength="120"></label>
<label><span>Your project</span><textarea name="message" rows="3" required maxlength="5000" placeholder="Rooms, approximate sizes, materials you have in mind. Anything helps."></textarea></label>
<div class="ct-files"><span>Drawings or photos (optional)</span>
<div class="file-drop" id="file-drop" role="button" tabindex="0" aria-label="Add drawings or photos"><b>Drop files here or <u>browse</u></b><small>PDF, DWG, JPG, PNG · up to 10 files, 10 MB each</small></div>
<input type="file" id="file-input" multiple accept=".pdf,.jpg,.jpeg,.png,.webp,.heic,.dwg,.dxf" hidden><div class="file-list" id="file-list"></div><p class="ct-msg" id="file-message" role="status"></p></div>
<input name="website" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
<button type="submit">Start the conversation</button>
<p class="ct-msg" id="form-status" role="status"></p></form>
<p class="ct-note">We’ll only use your details to reply to your enquiry. See our <a href="/privacy-policy">Privacy Policy</a>.</p>
<address class="ct-addr" id="ct-addr"><p><b>Office.</b> 167-169 Great Portland Street, 5th Floor, London, W1W 5PF</p><p><b>Workshop.</b> Unit 4/5, Byfield Nursery, Great Amwell, Ware SG12 9RJ</p></address>
<p class="ct-logo">{B.LOGO}</p>
<p class="ct-direct"><a href="mailto:{MAIL}">{MAIL}</a><a href="{TEL}">+44 7423 290778</a></p>
<a class="ct-qr" href="{WA}" rel="noopener"><img src="/assets/qr-whatsapp.svg" alt="QR code that opens a WhatsApp chat with Marla Stone London" width="132" height="132" loading="lazy"><span>Scan to message us on WhatsApp</span></a>
<p class="ct-soc">{soc}</p>
<p class="ct-strap">Marla Stone London is a London-based atelier specialising in natural stone interiors, bespoke furniture and architectural stonework.</p></main>"""
    cp = {"@context": "https://schema.org", "@type": "ContactPage", "name": title, "description": desc, "url": SITE + path, "mainEntity": {"@id": SITE + "/#business"}}
    write(path, shell(path, title, desc, main, cur='/contact', og_image=pic_url(FR + 'y3LluqjtZUr0F8sq3knjF1eFonI.webp', 'rosso-levanto-marble-feature-wall-london'), ld=[crumb_ld(('Contact', path)), cp, BUSINESS]))
    return path


# ---------------------------------------------------------------- privacy
def privacy():
    path = '/privacy-policy'
    title = 'Privacy Policy | Marla Stone London'
    desc = 'How Marla London Ltd collects, uses and protects your personal data when you visit our website or enquire about a natural stone project.'
    body = f'''<h1>Privacy Policy</h1><p>Last updated: 23 December 2026</p>
<p>This policy explains how Marla Stone London collects and uses your personal information when you visit marlastone.co.uk, send us an enquiry, or work with us on a project.</p>
<h2>Who we are</h2><p>Marla Stone London is the trading name of Marla London Ltd, a company registered in England and Wales (company number 13726639). We are the “controller” of your personal data under the UK General Data Protection Regulation (UK GDPR) and the Data Protection Act 2018.</p>
<p>Address: 167-169 Great Portland Street, 5th Floor, London W1W 5PF<br>Email: <a href="mailto:{MAIL}">{MAIL}</a><br>Phone: <a href="{TEL}">+44 7423 290778</a></p>
<p>If you have any questions about this policy or your data, email us at {MAIL}.</p>
<h2>What information we collect</h2><p>When you contact us through our website form, we collect:</p>
<ul><li>your name</li><li>your email address</li><li>your phone number (optional)</li><li>your project location (optional)</li><li>your message and project details</li><li>any files you choose to upload, such as photos, drawings or plans</li></ul>
<p>When you contact us by email, phone, WhatsApp or social media, we collect the information you choose to share with us.</p>
<p>When you become a client, we also collect what we need to deliver your project: site address, billing details, project specifications, and photographs of the site and finished work.</p>
<p>When you browse our website, we do not run analytics that identify you and we do not set cookies. Our hosting provider, Cloudflare, counts visits anonymously (page views and load times) without cookies or personal identifiers. Our hosting provider keeps short-term technical logs, which include IP addresses, for security and to keep the site running.</p>
<h2>How we use your information and our legal basis</h2>
<ul><li>Replying to your enquiry and preparing a quote — taking steps at your request before entering into a contract</li><li>Carrying out your project, arranging site visits, supply and installation — performance of a contract</li><li>Keeping business, tax and accounting records — legal obligation</li><li>Keeping our website secure and understanding how it is used — our legitimate interests</li><li>Showing photographs of completed projects in our portfolio — your consent (we never publish photos showing people or identifying a private address without asking you first)</li></ul>
<p>We do not send marketing emails unless you have asked us to, and you can opt out at any time.</p>
<h2>Who we share your information with</h2><p>We never sell your personal data. We only share it where needed with:</p>
<ul><li>GitHub, Inc., which hosts our website</li><li>Google, which processes contact form submissions and provides our email</li><li>Cloudinary, which stores any files you upload with the form</li><li>fabricators, installers and suppliers working with us on your project, only to the extent they need it</li><li>our accountants and professional advisers</li><li>authorities or regulators where the law requires us to</li></ul>
<p>All images and fonts on our website are served from the website itself, so browsing it does not send your details to third-party content services.</p>
<h2>International transfers</h2><p>Some of our service providers may process data outside the UK, for example in the European Economic Area or the United States. Where this happens, we make sure the transfer is protected by UK adequacy regulations or by approved safeguards such as the International Data Transfer Agreement or the UK Addendum to the EU Standard Contractual Clauses.</p>
<h2>How long we keep your information</h2><ul><li>Enquiries that don’t lead to a project: up to 2 years from your last contact with us</li><li>Client and project records: 6 years after the project ends, to meet tax and legal requirements</li></ul>
<p>After these periods, we securely delete or anonymise your information.</p>
<h2>Your rights</h2><p>Under UK data protection law, you have the right to:</p>
<ul><li>ask for a copy of the personal data we hold about you</li><li>ask us to correct inaccurate or incomplete data</li><li>ask us to delete your data</li><li>ask us to restrict or stop using your data</li><li>object to us using your data on the basis of legitimate interests</li><li>ask us to transfer your data to another organisation</li><li>withdraw your consent at any time, where we rely on consent</li></ul>
<p>To exercise any of these rights, email {MAIL}. We will reply within one month. There is normally no fee.</p>
<h2>Complaints</h2><p>If you are unhappy with how we have handled your data, please contact us first so we can put it right. You also have the right to complain to the Information Commissioner’s Office (ICO):</p>
<p>Website: <a href="https://ico.org.uk" rel="noopener">ico.org.uk</a><br>Helpline: 0303 123 1113</p>
<h2>Cookies</h2><p>Our website does not use advertising, tracking or other non-essential cookies, so we do not show a cookie banner. The social media icons on our site are plain links, and no tracking code from those platforms loads until you click through to them. If we add non-essential cookies in future, we will ask for your consent first and update this policy.</p>
<h2>Children</h2><p>Our services are aimed at adults. We do not knowingly collect personal data from children under 16.</p>
<h2>Changes to this policy</h2><p>We may update this policy from time to time. The date at the top shows when it last changed.</p>'''
    main = f'<div class="hero short"></div><main>{crumbs(("Privacy policy", path))}<div class="article-wrap one"><article class="prose legal">{body}</article></div></main>'
    write(path, shell(path, title, desc, main, og_image=SITE + '/assets/marla-stone-logo-box.png', ld=[crumb_ld(('Privacy policy', path))]))
    return path


# ---------------------------------------------------------------- home
def home():
    path = '/'
    title = 'Natural Stone Supplier, Fabricator & Installer London | Marla Stone'
    desc = 'Natural stone supplier, fabricator and installer in London: marble, quartzite, travertine and onyx for worktops, bathrooms and floors, from our own quarry.'
    feat = [('regents-crescent', '2,400 m²'), ('private-residence-dormans-park', '743 m²'), ('private-residence-totteridge', '850 m²'),
            ('victoria-road-kensington', '350 m²'), ('peninsula-hotel', '22,000 m²'), ('timothy-oulton-surfaces-showroom', '225 m²')]
    fcards = ''.join(B.pcard(B.PROJ[s]).replace('<b>', '<span class="lot-tag">%s</span><b>' % a, 1) for s, a in feat)
    svc = ['natural-stone-interior-design-london', 'bathroom-stone-projects-london', 'natural-stone-worktops-london', 'marble-stone-installation-london', 'stone-fabrication-london', 'natural-stone-export']
    by = {x['Slug']: x for x in B.SERV}
    steps = [('01', 'Consultation', 'We understand your project, space, style and budget before recommending the right stone direction.', '/services/natural-stone-consultation-london'),
             ('02', 'Material selection', 'We review marble, granite, onyx, travertine, limestone and quartz options suited to your project.', '/materials'),
             ('03', 'Fabrication details', 'We plan finishes, measurements, worktops, splashbacks and bespoke stone details around your space.', '/services/stone-fabrication-london'),
             ('04', 'Installation', 'Our team completes the stone installation with careful workmanship, practical coordination and attention to detail.', '/services/marble-stone-installation-london')]
    gsel = ['marble-kitchen-worktops-london', 'stone-cladding-interior-exterior-london', 'bespoke-stone-furniture-integrated-sinks-london']
    gby = {g['Slug']: g for g in B.GUIDES}
    hp = B.PROJ['regents-crescent']
    main = f'''<div class="hero home">{B.pimg(B.proj_hero(hp), 'home-hero-regents-crescent', "Tundra Grey marble staircase, Regent's Crescent, Marylebone, London", '100vw', 1920, 1080, eager=True)}
<div class="hero-copy"><span class="kicker">Stone. Selected. Crafted. Installed.</span><p class="tagline">Built elegant<br>Built to last</p>
<p>Natural stone slabs and bespoke marble, granite, onyx and travertine surfaces for refined interiors across the UK and internationally.</p>
<div class="cta"><a class="btn solid" href="/projects">Our portfolio</a><a class="btn" href="/in-stock"><i class="dot"></i>Slabs in stock</a></div></div></div>
<div class="band"><h1>Natural Stone Supplier, Fabricator &amp; Installer in London</h1><p>25+ years of stone expertise — supplied, fabricated and installed for hotels, residences and commercial interiors worldwide.</p></div>
<main>
{section('Slabs in stock now', 'Slabs ready to view at our Great Amwell workshop. Open a card for the full slab photos, sizes and quantity.', ''.join(stock_card(r) for r in STOCK), 'lots', ('/in-stock', 'See all stock'))}
{section('Featured Natural Stone Projects', 'Bespoke marble bathrooms, kitchen worktops, feature walls and travertine flooring crafted and installed for refined homes, showrooms and commercial interiors across London and beyond.', fcards, 'pgrid', ('/projects', 'All projects'))}
{section('Bespoke Natural Stone Services', 'Premium marble, granite, onyx, travertine and quartz surfaces for refined interiors across London and the UK — from material selection to bathrooms, kitchens, fireplaces and bespoke stone applications. Planning to use marble? Read our guide to <a href="/guides/specialist-natural-stone-installation-london">marble installation in London</a>.', ''.join(B.scard(by[s]) for s in svc if s in by), 'pgrid', ('/services', 'All services'))}
<div class="band slim"><h2>Planning a bespoke stone project?</h2><a class="btn" href="/contact">Enquire now</a></div>
{split('Our approach', 'From Our Own Quarry to Installation', """<p>Marla Stone London is part of Tasca Stone Group, with more than 25 years in luxury residential, hotel and commercial stonework. Stone is sourced worldwide and from our group’s own quarries in Safranbolu, cut to size at our factory in Istanbul and in our UK workshop in Great Amwell, Hertfordshire, then installed in London by our own team.</p>
<ul class="points"><li>Own quarries since 2005: Deep Green Diabase, Grinette, Oreno Latte and Safran Rouge</li><li>182,400 m² certified annual cutting capacity in Istanbul, plus a UK workshop with bridge saw and 3-axis CNC</li><li>Installation led by our own UK team, from survey and templating to handover</li></ul>""", 'LJt0Ob6j76GyoaXiArmBycE9dU.webp', 'backlit-onyx-feature-wall-powder-room-london', 'Backlit onyx feature wall with dramatic banded veining and a black marble pedestal basin in a London powder room', btn=[('/our-quarry', 'Visit our quarry'), ('/about-us', 'About us')])}
<section class="banner">{pic('MpbGojx7kVH6aPMcALjxAZ4rNg.webp', 'crema-marfil-rosso-levanto-hotel-lobby-floor', 'Polished Crema Marfil marble flooring with Rosso Levanto inlay border for a hotel lobby and commercial hospitality interior in London', '100vw')}<div><h2>Hospitality &amp; Commercial Spaces</h2><p>Natural stone surfaces for hotels, offices, lobbies and shared architectural spaces.</p><div class="cta"><a class="btn" href="/projects/hotels-hospitality">Hotel projects</a><a class="btn" href="/projects/commercial-offices">Commercial projects</a></div></div></section>
{split('Our commitment', 'Bespoke Stone Surfaces for Every Project', '<p>From marble worktops and splashbacks to bathrooms, gardens, fireplaces and commercial interiors, we help you choose the right natural stone with clear design direction, practical guidance and attention to detail.</p>', 'mj9dgJbmsq6KeXVZBKCRngCnwU.webp', 'thassos-emperador-waterjet-mosaic-bathroom-floor', 'Classic bathroom with Thassos White and Emperador Light waterjet marble mosaic flooring, marble vanity top and bronze fittings in a London home', btn=[('/materials', 'Explore materials'), ('/all-materials', 'Full library')])}
<section class="banner">{pic('jHruHpg3E0bQFfdhVztmilW8yY.webp', 'crema-marfil-marble-spa-jacuzzi-cladding', 'Spa and wellness jacuzzi with bespoke cut-to-size Crema Marfil marble cladding, Rosso Verona inlay detailing and mosaic tile lining in a London interior', '100vw')}<div><h2>Wellness Bathrooms, Spas &amp; Saunas</h2><p>Create calm, design-led wellness spaces with natural stone surfaces for bathrooms, steam rooms, saunas, wet rooms and private spa areas.</p><div class="cta"><a class="btn" href="/projects/spa-wellness">Spa projects</a><a class="btn" href="/services/bathroom-stone-projects-london">Bathroom stonework</a></div></div></section>
<section class="related process"><div class="rel-head"><h2>Our Process</h2><div class="rel-text"><p>A design-led path from material choice to expert installation.</p></div></div>
<ol class="steps">{''.join('<li><a href="%s"><span>%s</span><b>%s</b><p>%s</p></a></li>' % (u, n, t, d) for n, t, d, u in steps)}</ol></section>
{section('Natural Stone Guide for London Interiors', 'Practical guidance on selecting, designing and installing natural stone in London interiors, from marble bathrooms to feature walls.', ''.join(B.gcard(gby[s]) for s in gsel if s in gby), 'pgrid', ('/guides', 'All natural stone guides'))}
{help_box('Planning a bespoke stone project?', 'Share your drawings, material direction or project brief with Marla Stone. We can advise on suitable stone, slab selection, fabrication details and specialist installation for your London project.')}</main>'''
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": "Marla Stone London", "url": SITE + "/"}
    write(path, shell(path, title, desc, main, cur='/', og_image=B.cdn(B.proj_hero(hp), 1200, 630) if 'cloudinary' in B.proj_hero(hp) else pic_url(B.proj_hero(hp), 'home-hero-regents-crescent'), ld=[site, BUSINESS]))
    return path


# ---------------------------------------------------------------- sitemap, robots, 404
def extras():
    root = B.ROOT
    urls = []
    for f in sorted(glob.glob(os.path.join(root, '**', '*.html'), recursive=True)):
        rel = os.path.relpath(f, root)[:-5]
        if rel in ('404',) or rel.startswith(('_', 'assets')) or '/' + rel in B.REDIRECTS:
            continue
        urls.append('/' if rel == 'index' else '/' + rel)
    today = datetime.date.today().isoformat()
    # lastmod changes only when a page's own content changes (hash of <main>, BASE prefix removed)
    import hashlib, json
    lm_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'lastmod.json')
    try:
        lm = json.load(open(lm_path))
    except Exception:
        lm = {}
    base = os.environ.get('BASE', '')
    dates = {}
    for u in urls:
        f = os.path.join(root, 'index.html' if u == '/' else u.lstrip('/') + '.html')
        h = open(f, encoding='utf-8').read()
        m = re.search(r'<main.*?</main>', h, re.S)
        body = (m.group(0) if m else h)
        if base:
            body = body.replace(base + '/', '/').replace(base + '"', '/"')
        dig = hashlib.sha1(body.encode('utf-8')).hexdigest()[:16]
        old = lm.get(u)
        dates[u] = old[1] if old and old[0] == dig else today
        lm[u] = [dig, dates[u]]
    lm = {u: lm[u] for u in urls}
    if os.environ.get('LASTMOD_WRITE', '1') == '1':
        json.dump(lm, open(lm_path, 'w'), indent=0, sort_keys=True)
    open(os.path.join(root, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % ''.join(
        '<url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n' % (SITE, u, dates[u]) for u in urls))
    open(os.path.join(root, 'robots.txt'), 'w').write("""# Marla Stone robots.txt
# All crawlers are welcome: search engines, AI search and AI training bots alike.

User-agent: *
Allow: /

Sitemap: %s/sitemap.xml
""" % SITE)
    # IndexNow key (Bing): same key the daily IndexNow job uses
    open(os.path.join(root, '29244266656d76ca373e7b2ca7cf6c9e.txt'), 'w').write('29244266656d76ca373e7b2ca7cf6c9e')
    open(os.path.join(root, '.nojekyll'), 'w').write('')
    nf = shell('/404', 'Page not found | Marla Stone London', 'This page could not be found.', '''<div class="hero short"></div><main><section class="help"><h3>Page not found</h3><p>The page you were looking for has moved or no longer exists.</p>
<div class="cta"><a class="btn solid" href="/">Home</a><a class="btn" href="/materials">Materials</a><a class="btn" href="/projects">Projects</a></div><a class="more" href="/contact">Contact us</a></section></main>''')
    nf = nf.replace('content="index, follow, max-image-preview:large"', 'content="noindex"')
    nf = nf.replace('</head>', '<script>(function(){var p=location.pathname,q=p.replace(/\\/+$/,"").replace(/\\.html$/,"").toLowerCase();if(q&&q!==p)location.replace(q+location.search+location.hash)})()</script></head>', 1)
    if B.BASE:
        nf = nf.replace('="/', '="' + B.BASE + '/').replace('url(/assets/', 'url(' + B.BASE + '/assets/')
    open(os.path.join(root, '404.html'), 'w', encoding='utf-8').write(nf)
    # Cloudflare Pages: real 301 redirects and cache rules (GitHub Pages ignores these files)
    open(os.path.join(root, '_redirects'), 'w').write(''.join('%s %s 301\n' % (o, n) for o, n in B.REDIRECTS.items()))
    open(os.path.join(root, '_headers'), 'w').write(
        '/assets/*\n  Cache-Control: public, max-age=2592000\n'
        '/site.css\n  Cache-Control: public, max-age=31536000, immutable\n'
        '/site.js\n  Cache-Control: public, max-age=31536000, immutable\n'
        '/fonts2.css\n  Cache-Control: public, max-age=31536000, immutable\n'
        'https://:project.pages.dev/*\n  X-Robots-Tag: noindex\n')
    for old, new in B.REDIRECTS.items():
        f = os.path.join(root, old.strip('/') + '.html')
        os.makedirs(os.path.dirname(f), exist_ok=True)
        open(f, 'w', encoding='utf-8').write('<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="%s%s"><meta http-equiv="refresh" content="0; url=%s%s"><meta name="robots" content="noindex, follow"></head><body><p>This page has moved to <a href="%s%s">%s%s</a>.</p></body></html>\n' % (SITE, new, B.BASE, new, B.BASE, new, SITE, new))
    return urls


def run():
    import home as H
    out = [H.build(__import__(__name__)), materials_index(), all_materials(), projects_index(), services_index(), guides_index(), stock_index(), quarry(), gulf(), about(), contact(), privacy()]
    out += [stock_page(r) for r in STOCK]
    import tools_pages
    out.append(tools_pages.slab_calculator())
    urls = extras()
    print(len(urls), 'URLs in sitemap')
    return out


if __name__ == '__main__':
    run()
