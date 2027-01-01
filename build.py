import re
# -*- coding: utf-8 -*-
"""Marla Stone static site generator. Data: data/*.csv (Framer CMS export). Output: clean URLs,
no trailing slash (GitHub Pages serves material/x.html at /material/x)."""
import csv, html, json, os, re, sys

csv.field_size_limit(10**9)
SITE = 'https://www.marlastone.co.uk'
ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = os.environ.get('BASE', '')   # e.g. /marla-stone for the GitHub Pages preview; empty on the real domain
E = html.escape


# redirects set in Framer (Settings > Redirects), kept so old addresses keep working after the move
REDIRECTS = {
    '/material/rosa-portogallo-extra': '/material/rose-aurora',
    '/material/sodalite-blue-extra': '/material/sodalite-blue',
    '/material/silver-grey': '/material/silver',
 '/project/private-residence-istanbul-4298': '/project/private-residence-istanbul-emirgan',
 '/project/private-residence': '/project/private-residence-istanbul-pierre-yovanovitch',
 '/project/private-residence-istanbul-3': '/project/private-residence-istanbul-kadikoy',
 '/project/private-residence-istanbul': '/project/private-residence-istanbul-tarabya',
 '/project/private-residence-pptx': '/project/private-residence-izmir',
 '/project/private-residence-bursa': '/project/zorlu-residence-bursa',
 '/project/zorlu-residence': '/project/zorlu-residence-bursa',
 '/services/materials-slab-selection-london': '/guides/natural-stone-selection-guide-london',
 '/project/private-residence-istanbul-2': '/project/private-residence-istanbul-beykoz',
 '/project/private-residence-istanbul-5': '/project/private-residence-istanbul-dragos',
 '/material/arana-marron': '/material/arana-maroon',
 '/project/camiler': '/projects',
 '/guides/marble-installation-london': '/services/marble-stone-installation-london',
 '/services/kitchen-worktops-london': '/services/natural-stone-worktops-london',
 '/materials/marble-tiles': '/services/marble-flooring-london',
 '/materials/marble-slabs': '/materials/marble',
 # old addresses that still have links pointing at them (Semrush, Dec 2026)
 '/about-3': '/about-us',
 '/contact-8': '/contact',
 '/copy-of-restaurants': '/projects/restaurants-bars',
 '/offices-1': '/projects/commercial-offices',
 # same stone as /material/bianco-antico (identical title and H1), merged so the two pages stop competing
 '/material/bianco-antico-quartzite': '/material/bianco-antico',
}
FIXLINKS = dict(REDIRECTS)  # links inside the pages go straight to the final address


def load(name):
    return list(csv.DictReader(open(os.path.join(ROOT, 'data', name), encoding='utf-8-sig')))


def clean_rich(s):
    """Framer rich text -> plain semantic HTML."""
    s = s or ''
    s = re.sub(r'\s(dir|data-preset-tag|class)="[^"]*"', '', s)
    s = re.sub(r'<p>(\s|<br[^>]*>)*</p>', '', s)
    s = re.sub(r'<li><p>(.*?)</p></li>', r'<li>\1</li>', s, flags=re.S)
    s = s.replace(SITE + '/', '/')
    for old, new in FIXLINKS.items():
        s = s.replace('href="%s"' % old, 'href="%s"' % new)
    return s.strip()


NAV = [('/', 'Home'), ('/materials', 'Materials'), ('/projects', 'Projects'), ('/services', 'Services'),
       ('/guides', 'Guides'), ('/about-us', 'About'), ('/our-quarry', 'Our Quarry'), ('/contact', 'Contact')]
LOGO = '<img src="/assets/marla-stone-logo-white.svg" alt="Marla Stone London logo" width="150" height="92">'
WA = 'https://wa.me/447423290778'
_SOC = [('https://www.instagram.com/marlalondon.co.uk/', 'Marla Stone London on Instagram', '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.6" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.3" cy="6.7" r=".9" fill="#fff" stroke="none"/></svg>'),
        ('https://www.facebook.com/marlalondon.co.uk/', 'Marla Stone London on Facebook', '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M14.5 21v-7.5h2.7l.5-3.3h-3.2V8.3c0-1 .4-1.7 1.8-1.7h1.6V3.7c-.5-.1-1.5-.2-2.5-.2-2.6 0-4.2 1.5-4.2 4.300v2.400H8.3v3.300h2.900V21z"/></svg>'),
        ('https://www.linkedin.com/company/marla-stone-london', 'Marla Stone London on LinkedIn', '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="4"/><path d="M8 10.5V17M8 7.3v.1M11.5 17v-6.5M11.5 13.5c0-1.800 1.200-3 2.700-3s2.300 1 2.300 2.800V17"/></svg>'),
        ('https://www.threads.com/@marlalondon.co.uk', 'Marla Stone London on Threads', '<img src="/assets/icon-threads.svg" alt="" width="40" height="40" loading="lazy">'),
        ('https://uk.pinterest.com/marlastonelondon/', 'Marla Stone London on Pinterest', '<img src="/assets/icon-pinterest.png" alt="" width="40" height="40" loading="lazy">'),
        ('https://www.houzz.co.uk/pro/webuser-903397090/marla-stone-london', 'Marla Stone London on Houzz', '<img class="hz" src="/assets/icon-houzz.svg" alt="" width="40" height="40" loading="lazy">'),
        ('https://archello.com/brand/marla-stone-london', 'Marla Stone London on Archello', '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M4.500 20 12 4l7.500 16M7.300 14.500h9.400"/></svg>'.replace('4.500','4.5').replace('7.500','7.5').replace('7.300','7.3').replace('14.500','14.5'))]
FOOT = '''<footer><div class="in">
<div class="f-top"><div class="social">%s</div><a class="f-cta" href="/contact">Start the conversation</a></div>
<h3 class="f-h">Discuss Your Stone Project</h3>
<p class="f-p">Share your drawings, material direction or project brief with Marla Stone. We can advise on suitable stone, slab selection, fabrication details and specialist installation for your London project.</p>
<div class="f-box"><div class="f-tagwrap"><a class="f-logo" href="/"><img src="/assets/marla-stone-logo-white.svg" alt="Marla Stone London logo" width="130" height="79" loading="lazy"></a>
<p class="f-tag">Natural stone atelier for marble, travertine, limestone, onyx, quartzite, granite and quartz interiors, worktops, bathrooms, gardens and bespoke stonework.</p></div><i class="f-line"></i>
<div class="f-col"><h4>Company</h4><a href="/">Home</a><a href="/about-us">About Us</a><a href="/our-quarry">Our Quarry</a><a href="/projects">Projects</a><a href="/guides">Natural Stone Guide</a><a href="/contact">Contact</a><a href="/privacy-policy">Privacy Policy</a></div>
<div class="f-col"><h4>Materials</h4><a href="/materials">All Categories</a><a href="/materials/marble">Marble</a><a href="/materials/granite">Granite</a><a href="/materials/quartzite">Quartzite</a><a href="/materials/travertine">Travertine</a><a href="/materials/limestone">Limestone</a><a href="/materials/onyx">Onyx</a><a href="/all-materials">All Materials</a><a href="/in-stock">In Stock</a></div>
<div class="f-col"><h4><a href="/services">Services</a></h4><a href="/services/marble-stone-installation-london">Marble &amp; Stone Installation</a><a href="/services/natural-stone-worktops-london">Kitchen Worktops</a><a href="/services/bathroom-stone-projects-london">Bathroom Stone Projects</a><a href="/services/bespoke-stone-furniture-london">Bespoke Stone Furniture</a><a href="/services/garden-paving-exterior-stone-london">Garden Paving &amp; Exterior Stone</a><a href="/services/commercial-hospitality-stone-london">Commercial &amp; Hospitality Stone</a><a href="/services/stone-fabrication-london">Stone Fabrication &amp; Cut to Size</a><a href="/services/natural-stone-export">Natural Stone Supply &amp; Export</a><a href="/services/architects-designers-london">For Architects &amp; Designers</a><a href="/services/natural-stone-consultation-london">Stone Selection &amp; Consultation</a><a href="/services/natural-stone-interior-design-london">Natural Stone &amp; Interior Design</a><a href="/services/stone-care-maintenance-london">Stone Care &amp; Maintenance</a><a href="/tools/slab-calculator">Slab Calculator</a></div>
<div class="f-col f-contact"><h4>Contact</h4><address><b>Office</b>167-169 Great Portland Street, 5th Floor, London, W1W 5PF</address><address><b>Workshop</b>Unit 4/5, Byfield Nursery, Great Amwell, Ware SG12 9RJ</address><a href="tel:+447423290778">+44 7423 290778</a><a href="mailto:info@marlastone.co.uk">info@marlastone.co.uk</a><a href="https://wa.me/447423290778" rel="noopener">WhatsApp</a></div></div>
<div class="f-bot"><p class="c">© Marla Stone London. All rights reserved.</p><p class="s">Marla Stone London supplies, fabricates and installs marble, quartzite, granite, travertine, limestone and onyx for homes, hotels and commercial interiors across London.</p></div>
</div></footer>''' % ''.join('<a href="%s" rel="noopener" aria-label="%s">%s</a>' % x for x in _SOC)


FONTS_CSS = open(os.path.join(ROOT, 'fonts.css')).read().replace('url(assets/', 'url(/assets/').replace('\n', '')


def _tc(m):
    t = m.group(1)
    small = {'in', 'of', 'and', 'the', 'for', 'to', 'a', 'on', 'at'}
    w = [x.capitalize() if i == 0 or x.lower() not in small else x.lower() for i, x in enumerate(t.lower().split(' '))]
    return '<div class="hero-copy"><h1>%s</h1>' % ' '.join(w)



def shell(path, title, desc, main, cur='', og_image='', ld=()):
    """Page shell; plain WhatsApp links get a prefilled message naming the page, so enquiries show where they came from."""
    html = _shell(path, title, desc, main, cur=cur, og_image=og_image, ld=ld)
    label = 'home' if path == '/' else re.sub(r'\s+', ' ', title.split('|')[0]).strip()
    msg = 'Hello, I am writing from the Marla Stone website (%s page).' % label
    from urllib.parse import quote
    return html.replace('href="%s"' % WA, 'href="%s?text=%s"' % (WA, quote(msg, safe='')))


def _shell(path, title, desc, main, cur='', og_image='', ld=()):
    fpre = '<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/bodoni-moda-latin-400-normal.woff2" crossorigin>' if 'class="hero ' in main or 'class="hero"' in main else ''
    main = re.sub(r'<div class="hero-copy"><h1>((?:[^<a-z&]|&amp;)*[A-Z](?:[^<a-z&]|&amp;)*)</h1>', _tc, main)
    nav = ''.join('<a href="%s"%s>%s</a>' % (u, ' aria-current="page"' if u == cur else '', n) for u, n in NAV)
    nav += '<a class="navstock" href="/in-stock"><i aria-hidden="true">●</i>Slabs in stock →</a>'
    lds = ''.join('<script type="application/ld+json">%s</script>' % (x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)) for x in ld if x)
    canon = SITE + (path if path != '/' else '/')
    if og_image.startswith('/'):
        og_image = SITE + og_image
    og = '<meta property="og:image" content="%s"><meta name="twitter:card" content="summary_large_image">' % E(og_image) if og_image else ''
    return f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large"><link rel="canonical" href="{canon}">
<meta name="google-site-verification" content="W4JkHV0FDdnaC_WBC4IsAW5QacCBZ6Pbl0Du-Vy7wUA"><meta name="msvalidate.01" content="E43BB87C475EFDAD4AA33E3E35DE82EB"><meta name="p:domain_verify" content="221f6b49d132baffc584d63f01ce99d8">
<meta property="og:type" content="website"><meta property="og:site_name" content="Marla Stone London"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}">{og}
<link rel="icon" href="/assets/favicon.png"><style>{FONTS_CSS}</style><link rel="preload" as="style" href="/fonts2.css?v=2" id="f2" fetchpriority="low"><noscript><link rel="stylesheet" href="/fonts2.css?v=2"></noscript><link rel="stylesheet" href="/site.css?v=113">{fpre}{lds}</head><body>
<header class="site-header"><a class="brand" href="/" aria-label="Marla Stone London home">{LOGO}</a>
<button class="menu-toggle" aria-expanded="false" aria-controls="nav">Menu</button><nav class="pill" id="nav" aria-label="Main menu">{nav}</nav></header>
{main}
{FOOT}
<script src="/site.js?v=24" defer></script><script>const t=document.querySelector('.menu-toggle'),n=document.getElementById('nav');t.addEventListener('click',()=>{{const o=n.classList.toggle('open');t.setAttribute('aria-expanded',o)}})</script>
</body></html>'''


def write(path, content):
    f = os.path.join(ROOT, 'index.html' if path == '/' else path.strip('/') + '.html')
    os.makedirs(os.path.dirname(f), exist_ok=True)
    # any project photo still written as a Cloudinary address (schema data, rich text) is pointed at the local copy
    content = re.sub(r'https://res\.cloudinary\.com/dufj9uaia/image/upload/[^"\\\s<)]+', lambda m: (SITE + cdn(m.group(0), 1600)) if has_local(m.group(0)) else m.group(0), content)
    if BASE:  # preview build: prefix root-relative URLs and keep it out of Google
        content = content.replace('="/', '="' + BASE + '/').replace(', /assets/', ', ' + BASE + '/assets/').replace('url(/assets/', 'url(' + BASE + '/assets/')
        content = content.replace('content="index, follow, max-image-preview:large"', 'content="noindex, nofollow"')
    open(f, 'w', encoding='utf-8').write(content)


# ---------------------------------------------------------------- materials
MAT = [m for m in load('material-list.csv') if '/material/' + m['Slug'] not in REDIRECTS]
CATS = {c['Slug']: c for c in load('materials.csv')}
BY = {m['Slug']: m for m in MAT}
SUPPLY = ('Available for international project supply. Slabs and cut-to-size pieces are fabricated in our Istanbul factory '
          'and delivered to the UK, Europe and Gulf cities such as Dubai, Abu Dhabi and Doha. Finishes to order include polished, honed, brushed, leathered, '
          'sandblasted and bush-hammered.')
SUPPLY_Q = ('Supplied as Çimstone factory slabs, then templated, cut, edged and fitted by our own team in London.')


from PIL import Image
INSTOCK = {r['Material Page'].rstrip('/').split('/')[-1]: r for r in load('in-stock.csv') if r.get('Material Page')}
SRC = os.path.join(ROOT, '_src-images')          # original CMS images, by Framer file name (not published)
OUT = os.path.join(ROOT, 'assets', 'stone')
os.makedirs(OUT, exist_ok=True)


def _built(outdir, name, widths=(480, 800)):
    """Sizes already written for an image (used when the source originals in _src-images are not on this machine)."""
    have = sorted(int(f[len(name) + 1:-5]) for f in os.listdir(outdir) if re.fullmatch(re.escape(name) + r'-\d+\.webp', f))
    if not have:
        return None
    extra = [w for w in have if w not in widths]
    top = min(extra) if extra else have[-1]
    ws = [w for w in have if w in widths and w < top] + [top]
    im = Image.open(os.path.join(outdir, '%s-%d.webp' % (name, top)))
    return name, ws, im.width, im.height


def seo_name(m):
    n = (m['Needed File Name'] or (m['Slug'] + '-slab.jpg')).rsplit('.', 1)[0]
    return re.sub(r'[^a-z0-9-]+', '-', n.lower()).strip('-')


def pics(m):
    """Write SEO-named webp sizes for a material's main image; return (name, widths, w, h) or None if source missing."""
    src = os.path.join(SRC, m['Main Image'].split('/')[-1])
    name = seo_name(m)
    if not os.path.exists(src):
        return _built(OUT, name)
    im = Image.open(src).convert('RGB')
    ws = [w for w in (480, 800) if w < im.width] + [im.width]
    for w in ws:
        f = os.path.join(OUT, '%s-%d.webp' % (name, w))
        if not os.path.exists(f):
            im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(f, 'WEBP', quality=82, method=6)
    return name, ws, im.width, im.height


def imgtag(m, sizes, cls='', eager=False):
    p = pics(m)
    alt = E(m['Main Image:alt'] or m['Alt Text'] or m['Title'] + ' slab')
    if not p:
        return '<img src="%s" alt="%s"%s>' % (m['Main Image'], alt, cls and ' class="%s"' % cls)
    name, ws, w, h = p
    srcset = ', '.join('/assets/stone/%s-%d.webp %dw' % (name, x, x) for x in ws)
    return '<img src="/assets/stone/%s-%d.webp" srcset="%s" sizes="%s" alt="%s" width="%d" height="%d"%s%s>' % (
        name, ws[-1], srcset, sizes, alt, w, h, ' class="%s"' % cls if cls else '',
        ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"')


PROJ = {p['Slug']: p for p in load('projects.csv')}


PROJ_SRC = os.path.join(ROOT, '_src-images', 'proj')   # project photos copied from Cloudinary (1600 px wide webp)
PROJ_OUT = os.path.join(ROOT, 'assets', 'proj')
os.makedirs(PROJ_OUT, exist_ok=True)


def cdn(url, w, h=None):
    """Project photo at a given width. Served from the site when a local copy exists, otherwise from Cloudinary."""
    if 'res.cloudinary.com' not in url:
        return url
    base = url.split('/')[-1].split('?')[0]
    src = os.path.join(PROJ_SRC, base)
    size = 480 if w <= 480 else 900 if w <= 900 else 1600
    stem = base.rsplit('.', 1)[0]
    out = os.path.join(PROJ_OUT, '%s-%d.webp' % (stem, size))
    if os.path.exists(src) or os.path.exists(out):
        if not os.path.exists(out):
            im = Image.open(src)
            if size >= im.width:
                with open(src, 'rb') as f, open(out, 'wb') as o:
                    o.write(f.read())
            else:
                im.convert('RGB').resize((size, round(im.height * size / im.width)), Image.LANCZOS).save(out, 'WEBP', quality=80, method=6)
        return '/assets/proj/%s-%d.webp' % (stem, size)
    t = 'f_auto,q_auto,c_fill,w_%d%s' % (w, ',h_%d' % h if h else '')
    return url.replace('/image/upload/', '/image/upload/%s/' % t, 1)


def has_local(url):
    if 'res.cloudinary.com' not in url:
        return False
    base = url.split('/')[-1].split('?')[0]
    return os.path.exists(os.path.join(PROJ_SRC, base)) or bool(_built(PROJ_OUT, base.rsplit('.', 1)[0], (480, 900, 1600)))


def project_cards(html_links):
    return ''.join(pcard(PROJ[slug]) for slug in re.findall(r'href="/project/([^"]+)"', html_links) if slug in PROJ)


# phrase -> service page; first match per service is linked, text inside existing links is left alone
AUTOLINK = [
    (r'kitchen worktops?|worktops?|kitchen islands?|countertops?|splashbacks?', 'natural-stone-worktops-london'),
    (r'vanity tops?|vanity units?|vanities|vanity', 'marble-vanity-tops-london'),
    (r'bathrooms?|shower walls?|showers?|wet rooms?', 'bathroom-stone-projects-london'),
    (r'marble dining tables?|marble tables?|dining tables?|coffee tables?|side tables?|table tops?', 'marble-dining-tables-london'),
    (r'fireplace surrounds?|fireplaces?|bespoke furniture|console tables?|tables?|bar tops?|bar fronts?|furniture', 'bespoke-stone-furniture-london'),
    (r'facades?|exterior cladding|cladding|terraces?|pool surrounds?|pools?|paving|garden', 'garden-paving-exterior-stone-london'),
    (r'marble flooring|marble floors?|marble floor tiles?|floor tiles?', 'marble-flooring-london'),
    (r'flooring|floors?|feature walls?|wall cladding|staircases?|stairs', 'marble-stone-installation-london'),
    (r'hotels?|lobbies|lobby|reception desks?|restaurants?|hospitality|commercial interiors?', 'commercial-hospitality-stone-london'),
    (r'resealed|sealed|sealing|sealer|etch(?:es|ing)?', 'stone-care-maintenance-london'),
    (r'bookmatch(?:ed|es|ing)?|mitres?|templating|cut to size', 'stone-fabrication-london'),
]
AUTOLINK = [(re.compile(r'\b(%s)\b' % p, re.I), '/services/' + u) for p, u in AUTOLINK]


def autolink(htm, used, limit):
    """Link the first mention of each service topic in htm (max `limit` new links). `used` carries targets already linked on the page."""
    parts = re.split(r'(<a\b.*?</a>|<h[1-6][^>]*>.*?</h[1-6]>|<[^>]+>)', htm, flags=re.S)
    for m in re.findall(r'href="(/services/[^"]+)"', htm):
        used.add(m)
    n = 0
    for i, part in enumerate(parts):
        if n >= limit:
            break
        if not part or part.startswith('<'):
            continue
        for rx, url in AUTOLINK:
            if url in used or n >= limit:
                continue
            new, k = rx.subn(lambda mo: '<a href="%s">%s</a>' % (url, mo.group(1)), part, count=1)
            if k:
                # re-split so later patterns never match inside the link just added
                head, link, tail = new.partition('<a href="%s">' % url)
                inner, close, rest = tail.partition('</a>')
                parts[i] = part = head  # continue matching only in the text before the link
                parts.insert(i + 1, link + inner + close)
                parts.insert(i + 2, rest)
                used.add(url); n += 1
    return ''.join(parts)


def chip(text):
    for rx, url in AUTOLINK:
        if rx.search(text):
            return '<li><a href="%s">%s</a></li>' % (url, E(text))
    return '<li>%s</li>' % E(text)


def row(h, body):
    if not body.strip():
        return ''
    return '<section class="row"><div class="head"><h2>%s</h2></div><div class="body">%s</div></section>' % (h, body)


_USES = {}


def project_uses():
    """Stone slug -> projects that list it (UK projects first), so every stone page links back to the jobs it was used on."""
    if not _USES:
        for p in PROJ.values():
            if p.get('Visible') == 'false' or p.get(':draft') == 'true':
                continue
            for x in dict.fromkeys(re.findall(r'/material/([a-z0-9-]+)', p.get('materials_used_links_content', '') + p.get('Overview Link', ''))):
                _USES.setdefault(x, []).append(p['Slug'])
        uk = lambda x: 0 if re.search(r'London|United Kingdom|England', ' '.join(PROJ[x].get(k, '') for k in ('Location', 'Country', 'City'))) else 1
        for k in _USES:
            _USES[k].sort(key=uk)
        _USES['_'] = []
    return _USES


MAT_FAQ = {}
try:
    MAT_FAQ = json.load(open(os.path.join(ROOT, 'data', 'material-faq.json')))
except (OSError, ValueError):
    pass


def material(m):
    slug, name = m['Slug'], m['Title']
    path = '/material/' + slug
    cat = CATS.get(m['Material Category'], {})
    catname = m['Category'] or cat.get('Category', '')
    caturl = '/materials/' + m['Material Category']
    wa = '%s?text=%s' % (WA, E('Hello, I would like to ask about ' + name + '.').replace(' ', '%20'))
    P = lambda t: '<p>%s</p>' % E(t) if t.strip() else ''
    proj = clean_rich(m['featured_projects_content']) if m['featured_projects_count'] not in ('', '0') else ''
    extra = [x for x in project_uses().get(slug, []) if ('/project/' + x + '"') not in proj]
    if extra:
        links = ', '.join('<a href="/project/%s">%s</a>' % (x, E(PROJ[x].get('Project Name') or PROJ[x]['Title'])) for x in extra)
        proj = (proj + '<p>Also used in: %s.</p>' % links) if proj else '<p>Featured in projects: %s.</p>' % links
    faq_items = MAT_FAQ.get(slug, [])
    faq_html = ''.join('<details><summary>%s</summary><div><p>%s</p></div></details>' % (E(q), E(a)) for q, a in faq_items)
    rel = [BY[x] for x in m['related_materials'].split(',') if x in BY]
    cards = ''.join('<a class="card" href="/material/%s">%s<b>%s</b></a>' % (r['Slug'], imgtag(r, '(max-width:820px) 46vw, 320px'), E(r['Title'])) for r in rel)
    facts = [('Colour', m['Colour']), ('Veining / Movement', m['Veining / Movement']), ('Origin', m['Origin']),
             ('Finish Options', m['Finish Options']), ('Slab Size', cat.get('Slab Format', '')),
             ('Supply &amp; Export', None)]
    spec = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (k, (E(v).rstrip('.') + ('. <a href="/tools/slab-calculator">Calculate how many slabs you need</a>' if k == 'Slab Size' else '')) if v is not None else '%s <a href="%s" rel="noopener">Ask on WhatsApp</a>' % (E(SUPPLY_Q if m['Material Category'] == 'quartz' else SUPPLY).replace('Dubai, Abu Dhabi and Doha', '<a href="/natural-stone-supplier-dubai-uae">Dubai, Abu Dhabi and Doha</a>'), wa))
                   for k, v in facts if v is None or v.strip())
    st = INSTOCK.get(slug)
    stock = ('<a class="stock" href="/in-stock/%s"><i></i>In UK stock: %s. <u>View the slabs</u></a>' % (st['Slug'], E(st['Quantity']))) if st else ''
    apps = [a.strip() for a in m['Applications'].split(',') if a.strip()]
    appl = '<ul class="chips">%s</ul>' % ''.join(chip(a) for a in apps) if apps else ''
    used = set()
    overview = autolink(localize(clean_rich(m['Overview Link']), 'material-' + slug) or P(m['Overview']), used, 3)
    notes = autolink(P(m['Design Notes']), used, 2)
    hero = imgtag(m, '100vw', eager=True)
    slab = imgtag(m, '(max-width:820px) 92vw, 500px', cls='zoom')
    main = f'''<div class="hero tall">{hero}
<div class="hero-copy"><h1>{E(name)}</h1><p>{E(m['Stone Description'])}</p></div><a class="scrl nl" href="#main-start" aria-label="Scroll down"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v15M5.5 12.5 12 19l6.5-6.5"/></svg></a></div>
<main id="main-start"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>&gt;</span><a href="/materials">Materials</a><span>&gt;</span><a href="{caturl}">{E(catname)}</a><span>&gt;</span><b>{E(name)}</b></nav>
<p class="catline">Category: <a href="{caturl}">{E(catname)}</a>{subcat_links(m)}</p>{stock}
<div class="spec">
<section class="row first"><div class="head"><h2>Overview</h2><figure class="slab"><button type="button" aria-label="Enlarge the {E(name)} reference photo">{slab}</button><figcaption><b>{E(name)}</b>{'Reference photo. As a manufactured surface its colour is consistent; we still check the slab batch before cutting.' if m['Material Category'] == 'quartz' else 'Reference photo. Colour and veining vary from block to block; slabs are sourced to order.'}</figcaption></figure></div><div class="body">{overview}</div></section>
<section class="row"><div class="head"><h2>Specification</h2></div><div class="body"><dl class="facts">{spec}</dl></div></section>
{row('Applications', appl)}
{row('Design Notes', notes)}
</div>
{('<section class="faq panel"><h2>%s FAQs</h2>%s</section>' % (E(name), faq_html)) if faq_html else ''}
{('<section class="related"><div class="rel-head"><h2>Used in Our Projects</h2><div class="rel-text">%s</div></div><div class="cards">%s</div></section>' % (proj, project_cards(proj))) if proj else ''}
<section class="related"><div class="rel-head"><h2>Related Materials</h2><div class="rel-text">{re.sub(r', selected for comparable [^.<]*', '', clean_rich(m['related_links_content']))}</div></div><div class="cards">{cards}</div></section>
<section class="help"><h3>Need help choosing the right material?</h3><p>Share your project details and our team will help you review available slabs, finishes, quantities and pricing options.</p>
<div class="cta"><a class="btn solid" href="{wa}" rel="noopener">Ask on WhatsApp</a><a class="btn" href="/contact">Start the conversation</a></div>
<a class="more" href="{caturl}">Explore more {E(catname.lower())} slabs</a></section></main>
<dialog id="lb"><button type="button" aria-label="Close">×</button><img alt=""></dialog>'''
    p = pics(m)
    imgurl = SITE + '/assets/stone/%s-%d.webp' % (p[0], p[1][-1]) if p else m['Main Image']
    page_ld = {"@context": "https://schema.org", "@type": "WebPage", "@id": SITE + path + "#webpage", "url": SITE + path,
               "name": m['SEO Title'], "description": m['SEO Description'], "inLanguage": "en-GB",
               "isPartOf": {"@type": "WebSite", "name": "Marla Stone London", "url": SITE + "/"},
               "about": {"@type": "Thing", "name": name, "description": m['Stone Description']},
               "primaryImageOfPage": {"@type": "ImageObject", "contentUrl": imgurl, "url": imgurl, "caption": m['Main Image:alt'] or name,
                                      "width": p[2] if p else None, "height": p[3] if p else None,
                                      "creditText": "Marla Stone London", "copyrightNotice": "© Marla Stone London", "acquireLicensePage": SITE + "/contact", "creator": {"@type": "Organization", "name": "Marla Stone London"}}}
    ld = [fix_ld(m['MaterialSchemaJSON'], 'material-' + slug + '-ld', imgurl), page_ld]
    if faq_items:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]})
    write(path, shell(path, m['SEO Title'], m['SEO Description'], main, cur='/materials', og_image=imgurl, ld=ld))
    return path


# ---------------------------------------------------------------- generic images
IMG_OUT = os.path.join(ROOT, 'assets', 'img')
os.makedirs(IMG_OUT, exist_ok=True)


def slugify(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')[:80]


def local_pic(url, name, widths=(480, 750, 960, 1600)):
    """Copy a CMS image into assets/img under an SEO name at several widths. Returns (name, widths, w, h) or None."""
    src = os.path.join(SRC, url.split('/')[-1].split('?')[0])
    if not os.path.exists(src):
        src = src.rsplit('.', 1)[0] + '.webp'   # static-page images were transferred as webp
    if not os.path.exists(src):
        return _built(IMG_OUT, name, widths)
    im = Image.open(src)
    im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
    cap = 2560 if name.startswith(('home-hero-', 'category-')) else 1920
    if os.environ.get('PICMAP'):
        open(os.environ['PICMAP'], 'a').write('%s\t%s\n' % (name, src))
    ws = [w for w in widths if w < im.width] + [min(im.width, cap)]
    for w in ws:
        f = os.path.join(IMG_OUT, '%s-%d.webp' % (name, w))
        if not os.path.exists(f):
            im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(f, 'WEBP', quality=82, method=6)
    return name, ws, ws[-1], round(im.height * ws[-1] / im.width)


def picture(url, name, alt, sizes='100vw', eager=False, cls=''):
    p = local_pic(url, name) if 'framerusercontent' in url else None
    c = ' class="%s"' % cls if cls else ''
    load = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    if not p:
        if 'res.cloudinary.com' in url:
            return '<img src="%s" srcset="%s 800w, %s 1400w, %s 1920w" sizes="%s" alt="%s"%s%s>' % (cdn(url, 1400), cdn(url, 800), cdn(url, 1400), cdn(url, 1920), sizes, E(alt), c, load)
        return '<img src="%s" alt="%s"%s%s>' % (url, E(alt), c, load)
    n, ws, w, h = p
    return '<img src="/assets/img/%s-%d.webp" srcset="%s" sizes="%s" alt="%s" width="%d" height="%d"%s%s>' % (
        n, ws[-1], ', '.join('/assets/img/%s-%d.webp %dw' % (n, x, x) for x in ws), sizes, E(alt), w, h, c, load)


def pic_url(url, name):
    p = local_pic(url, name) if 'framerusercontent' in url else None
    return SITE + '/assets/img/%s-%d.webp' % (p[0], p[1][-1]) if p else url


FILLER = ('Project-specific finish',)


def drop_ld_keys(js, keys):
    """Remove JSON-LD properties that are invalid for the item's type (e.g. additionalProperty on Project/CreativeWork)."""
    try:
        data = json.loads(js)
    except Exception:
        return js

    def walk(o):
        if isinstance(o, dict):
            return {k: walk(v) for k, v in o.items() if k not in keys}
        if isinstance(o, list):
            return [walk(v) for v in o]
        return o
    return json.dumps(walk(data), ensure_ascii=False)


def strip_filler(js):
    """Drop JSON-LD properties whose value is a CMS placeholder."""
    try:
        data = json.loads(js)
    except Exception:
        return js

    def walk(o):
        if isinstance(o, dict):
            return {k: walk(v) for k, v in o.items() if not (isinstance(v, str) and v.strip() in FILLER)
                    and not (isinstance(v, dict) and str(v.get('value', '')).strip() in FILLER)}
        if isinstance(o, list):
            return [walk(v) for v in o if not (isinstance(v, dict) and str(v.get('value', '')).strip() in FILLER)]
        return o
    return json.dumps(walk(data), ensure_ascii=False)


def fix_ld(js, prefix, fallback=''):
    """Point Framer-hosted image URLs inside JSON-LD at the local copies."""
    n = [0]

    def rep(mo):
        n[0] += 1
        u = pic_url(mo.group(0).split('?')[0], '%s-%d' % (prefix, n[0]))
        return u if 'framerusercontent' not in u else (fallback or u)
    return re.sub(r'https://framerusercontent\.com/images/[A-Za-z0-9]+\.[a-z]+(?:\?[^"\\]*)?', rep, js or '')




def localize(htm, prefix):
    """Replace Framer-hosted images inside rich text with local, SEO-named copies."""
    n = [0]

    def rep(mo):
        tag = mo.group(0)
        src = re.search(r'src="([^"]+)"', tag)
        if not src or 'framerusercontent' not in src.group(1):
            return tag
        alt = re.search(r'alt="([^"]*)"', tag)
        alt = html.unescape(alt.group(1)) if alt else ''
        n[0] += 1
        return picture(src.group(1), '%s-%s' % (prefix, slugify(alt)[:50] or n[0]), alt, '(max-width:820px) 92vw, 700px')
    return re.sub(r'<img\b[^>]*>', rep, htm)


CATLINK = [(re.compile(r'\b(%s)\b' % p, re.I), '/materials/' + u) for p, u in (
    ('marble', 'marble'), ('quartzite', 'quartzite'), ('granite', 'granite'), ('travertine', 'travertine'),
    ('limestone', 'limestone'), ('onyx', 'onyx'), ('engineered quartz|quartz', 'quartz'))]


def linkcats(htm, used, limit):
    """Link the first mention of each stone type to its category page."""
    global AUTOLINK
    keep, AUTOLINK = AUTOLINK, CATLINK
    try:
        return autolink(htm, used, limit)
    finally:
        AUTOLINK = keep


# ---------------------------------------------------------------- services
SERV = load('services.csv')
SERV_ORDER = ['marble-stone-installation-london', 'natural-stone-worktops-london', 'bathroom-stone-projects-london', 'bespoke-stone-furniture-london',
              'garden-paving-exterior-stone-london', 'commercial-hospitality-stone-london', 'stone-fabrication-london', 'natural-stone-export',
              'architects-designers-london', 'natural-stone-consultation-london', 'natural-stone-interior-design-london', 'stone-care-maintenance-london']
SERV.sort(key=lambda x: SERV_ORDER.index(x['Slug']) if x['Slug'] in SERV_ORDER else 99)


def scard(x):
    return '<a class="card pcard" href="/services/%s">%s<b>%s</b><small>%s</small></a>' % (
        x['Slug'], picture(x['Image'], 'service-' + x['Slug'], x['Image:alt'] or x['Title'], '(max-width:820px) 92vw, 440px'), E(x['Title']), E(x['Short Description']))


def faq_html(htm):
    """Framer FAQ rich text (h3 question + paragraphs) -> section title + question/answer blocks."""
    htm = clean_rich(htm)
    parts = re.split(r'<h3>(.*?)</h3>', htm, flags=re.S)
    title, items, i = '', [], 1
    while i < len(parts):
        q, a = parts[i].strip(), parts[i + 1].strip() if i + 1 < len(parts) else ''
        if not a and not title:
            title = q
        elif a:
            items.append('<details><summary>%s</summary><div>%s</div></details>' % (q, a))
        i += 2
    return title, ''.join(items)


# Guides that a service page links to in a "Further Reading" row (guides with few internal links)
SERVICE_GUIDES = {
    'marble-flooring-london': ['natural-stone-flooring-london', 'indoor-outdoor-natural-stone-guide-london', 'natural-stone-staircases-london'],
    'garden-paving-exterior-stone-london': ['natural-stone-garden-paving-steps-london', 'indoor-outdoor-natural-stone-guide-london'],
    'bespoke-stone-furniture-london': ['bespoke-stone-furniture-integrated-sinks-london', 'made-to-measure-bespoke-stone-london', 'marble-fireplaces-london'],
    'marble-vanity-tops-london': ['bespoke-stone-furniture-integrated-sinks-london', 'made-to-measure-bespoke-stone-london'],
    'marble-dining-tables-london': ['made-to-measure-bespoke-stone-london', 'calacatta-statuario-carrara-marble-london'],
    'kitchen-worktops-london': ['quartzite-kitchen-worktops-london', 'quartz-worktops-vs-natural-stone-london', 'calacatta-statuario-carrara-marble-london'],
    'natural-stone-worktops-london': ['quartzite-kitchen-worktops-london', 'quartz-worktops-vs-natural-stone-london'],
    'bathroom-stone-projects-london': ['travertine-interiors-london', 'bookmatched-marble-walls-london', 'backlit-onyx-feature-walls-london'],
    'marble-stone-installation-london': ['bookmatched-marble-walls-london', 'natural-stone-staircases-london', 'marble-fireplaces-london'],
    'commercial-hospitality-stone-london': ['backlit-onyx-feature-walls-london', 'natural-stone-staircases-london'],
    'natural-stone-interior-design-london': ['travertine-interiors-london', 'backlit-onyx-feature-walls-london', 'bookmatched-marble-walls-london'],
    'stone-fabrication-london': ['made-to-measure-bespoke-stone-london', 'bookmatched-marble-walls-london'],
    'materials-slab-selection-london': ['calacatta-statuario-carrara-marble-london', 'quartz-worktops-vs-natural-stone-london', 'travertine-interiors-london'],
    'architects-designers-london': ['made-to-measure-bespoke-stone-london', 'natural-stone-staircases-london'],
}
# Guides that a material category page links to in the same "Further Reading" row
CAT_GUIDES = {
    'travertine': ['travertine-interiors-london', 'natural-stone-flooring-london'],
    'onyx': ['backlit-onyx-feature-walls-london'],
    'backlit-stones': ['backlit-onyx-feature-walls-london', 'bookmatched-marble-walls-london'],
    'semi-precious': ['backlit-onyx-feature-walls-london'],
    'quartz': ['quartz-worktops-vs-natural-stone-london'],
    'quartzite': ['quartzite-kitchen-worktops-london', 'quartz-worktops-vs-natural-stone-london'],
    'quartzite-worktops': ['quartzite-kitchen-worktops-london', 'quartz-worktops-vs-natural-stone-london'],
    'marble': ['calacatta-statuario-carrara-marble-london', 'bookmatched-marble-walls-london', 'marble-fireplaces-london'],
    'italian-marble': ['calacatta-statuario-carrara-marble-london', 'bookmatched-marble-walls-london'],
    'calacatta-marble': ['calacatta-statuario-carrara-marble-london', 'bookmatched-marble-walls-london'],
    'white-marble': ['calacatta-statuario-carrara-marble-london'],
    'marble-slabs': ['bookmatched-marble-walls-london', 'made-to-measure-bespoke-stone-london'],
    'marble-tiles': ['natural-stone-flooring-london', 'natural-stone-staircases-london'],
    'marble-worktops': ['quartz-worktops-vs-natural-stone-london', 'made-to-measure-bespoke-stone-london'],
    'granite-worktops': ['quartz-worktops-vs-natural-stone-london', 'made-to-measure-bespoke-stone-london'],
    'limestone': ['natural-stone-flooring-london', 'natural-stone-garden-paving-steps-london', 'natural-stone-staircases-london'],
    'granite': ['indoor-outdoor-natural-stone-guide-london', 'natural-stone-garden-paving-steps-london'],
    'black-marble': ['marble-fireplaces-london'],
    'green-marble': ['marble-fireplaces-london'],
}
_MORE = {}


def more_guides(slug):
    """Three 'More Guides' per guide page, spread so every guide is linked from others (same category first)."""
    if not _MORE:
        got = {g['Slug']: 0 for g in GUIDES}
        for g in GUIDES:
            cands = [o for o in GUIDES if o['Slug'] != g['Slug']]
            cands.sort(key=lambda o: (got[o['Slug']], o['Category etq'] != g['Category etq']))
            pick = cands[:3]
            for o in pick:
                got[o['Slug']] += 1
            _MORE[g['Slug']] = pick
    return _MORE[slug]

# Extra line in the bottom help box of selected service pages
SERVICE_HELP_NOTE = {
    'natural-stone-export': 'Project in the Gulf? See <a href="/natural-stone-supplier-dubai-uae">natural stone supply for Dubai, Abu Dhabi and Doha</a>: FOB or CIF delivery and installation on site.',
    'marble-stone-installation-london': 'Already bought your stone elsewhere? We also cut and install customer-supplied slabs. Send photos of the slabs, your drawings and your postcode.',
    'stone-fabrication-london': 'Already bought your stone elsewhere? We also cut and install customer-supplied slabs. Send photos of the slabs, your drawings and your postcode.',
}

# One contextual line on selected project pages pointing to the matching service
# Project pages whose CMS title ran the project name and work type together ("Hotel Hotel flooring").
PROJECT_TITLE = {
    'aghdam-city-hotel': 'Aghdam City Hotel | Hotel Stone Flooring | Marla Stone',
    'allium-bodrum-spa': 'Allium Bodrum Spa | Spa Stonework | Marla Stone',
    'allium-bodrum': 'Allium Bodrum | Stone Wall Cladding | Marla Stone',
    'club-mea': 'Club Mea Istanbul | Nightclub Stone Flooring | Marla Stone',
    'curio-collection-by-hilton': 'Curio Collection by Hilton | Hotel Stone Flooring',
    'divan-hotel-spa': 'Divan Hotel Spa | Spa Stonework | Marla Stone',
    'karakoy-gulluoglu': 'Karakoy Gulluoglu | Restaurant Stone Flooring | Marla Stone',
    'kasibeyaz': 'Kasibeyaz Restaurant | Stone Flooring | Marla Stone',
    'lokanta-yogurt': 'Lokanta Yogurt | Restaurant Stone Flooring | Marla Stone',
    'mandarin-oriental-istanbul': 'Mandarin Oriental Istanbul | Spa Stonework | Marla Stone',
    'menzere-susha': 'Menzere Susha | Restaurant Stone Flooring | Marla Stone',
    'taksim-hill': 'Taksim Hill Istanbul | Stone Wall Cladding | Marla Stone',
    'tekfen-tower': 'Tekfen Tower Istanbul | Commercial Stone Flooring | Marla Stone',
}
# Project category descriptions that were cut off mid-sentence in the CMS export.
PCAT_DESC = {
    'hotels-hospitality': 'Natural stone supply, fabrication and installation for hotels, resorts, lobbies, bathrooms and spas. View selected hospitality projects by Marla Stone.',
    'residential': 'Residential marble, travertine, limestone and natural stone installation for private homes, apartments and villas. View selected residential projects.',
    'restaurants-bars': 'Stone flooring, bar fronts, wall cladding and bespoke stonework for restaurants and bars. View selected projects by Marla Stone London.',
    'spa-wellness': 'Natural stone installation for spas, hammams, pools, wet rooms and wellness interiors. View selected spa projects by Marla Stone London.',
}
# Service pages whose first content heading repeated the intro heading.
SERVICE_H2 = {
    'stone-care-maintenance-london': 'What Our Stone Care Covers',
    'architects-designers-london': 'How We Work With Design Teams',
    'commercial-hospitality-stone-london': 'One Team for the Full Stone Package',
    'natural-stone-interior-design-london': 'What the Service Covers',
    'marble-stone-installation-london': 'What We Install',
}
PROJECT_SERVICE_NOTE = {
    'emaar-square': 'Planning a hotel, spa or villa project in the Gulf? See <a href="/natural-stone-supplier-dubai-uae">natural stone supply for Dubai, Abu Dhabi and Doha</a>.',
    'peninsula-hotel': 'Planning a hotel, spa or villa project in the Gulf? See <a href="/natural-stone-supplier-dubai-uae">natural stone supply for Dubai, Abu Dhabi and Doha</a>.',
    'divan-hotel': 'Planning a hotel, spa or villa project in the Gulf? See <a href="/natural-stone-supplier-dubai-uae">natural stone supply for Dubai, Abu Dhabi and Doha</a>.',
    'one-only-hotel': 'Sourcing stone for a project outside the UK? See our <a href="/services/natural-stone-export">natural stone export service</a>, supplied from our own quarry and Istanbul factory.',
    'chenot-spa': 'Sourcing stone for a project outside the UK? See our <a href="/services/natural-stone-export">natural stone export service</a> and <a href="/natural-stone-supplier-dubai-uae">supply for Dubai and the UAE</a>, from our own quarry and Istanbul factory.',
    'timothy-oulton-surfaces-showroom': 'Specifying stone for a scheme? See <a href="/services/architects-designers-london">how we work with architects and designers</a>, from slab selection to installation.',
}


def service(x):
    slug = x['Slug']
    path = '/services/' + slug
    used = {path}
    content = localize(clean_rich(x['Content']), 'service-' + slug)
    if slug in SERVICE_H2:
        content = re.sub(r'(<h2[^>]*>).*?(</h2>)', lambda m: m.group(1) + SERVICE_H2[slug] + m.group(2), content, count=1, flags=re.S)
    content = autolink(content, used, 4)
    content = linkcats(content, set(), 6)
    ftitle, faq = faq_html(x['FAQ'])
    rel = clean_rich(x['Related Materials'])
    others = ''.join(scard(o) for o in SERV if o['Slug'] != slug)
    wa = '%s?text=%s' % (WA, E('Hello, I would like to ask about ' + x['Title'] + '.').replace(' ', '%20'))
    side = clean_rich(x['Sidebar'])
    gby = {g['Slug']: g for g in GUIDES}
    reads = [gby[s] for s in SERVICE_GUIDES.get(slug, ()) if s in gby and ('/guides/%s"' % s) not in content]
    further = ('<section class="related"><div class="rel-head"><h2>Further Reading</h2><div class="rel-text"><p>%s</p></div></div></section>'
               % ' · '.join('<a href="/guides/%s">%s</a>' % (g['Slug'], E(g['Short Title'] or g['Title'])) for g in reads)) if reads else ''
    main = f"""<div class="hero tall svc">{picture(x['Image'], 'service-' + slug, x['Hero Image Alt Text'] or x['Image:alt'] or x['Title'], '100vw', eager=True)}
<div class="hero-copy"><h1>{E(x['H1'] or x['Title'])}</h1><p>{E(x['Subtitle'] or x['Short Description'])}</p></div></div>
<main><div class="svc-cta"><a class="hbtn" href="/contact">REQUEST A QUOTE</a><a class="hbtn" href="{wa}" rel="noopener">CALL OR WHATSAPP +44 7423 290778</a><p class="svc-reply">We reply within one working day.</p></div>
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>&gt;</span><a href="/services">Services</a><span>&gt;</span><b>{E(x['Title'])}</b></nav>
{('<section class="intro"><h2>%s</h2><p>%s</p></section>' % (E(x['SEO Intro Title']), E(x['SEO Intro Text']))) if x['SEO Intro Title'].strip() else ''}
<div class="article-wrap svc"><article class="prose gd">{content}</article>
<aside class="side">{side}<div class="side-cta"><a class="btn solid" href="{wa}" rel="noopener">Ask on WhatsApp</a><a class="btn" href="/contact">Start the conversation</a></div></aside></div>
{('<section class="faq panel"><h2>%s</h2>%s</section>' % (ftitle or 'Frequently asked questions', faq)) if faq else ''}
{('<section class="related"><div class="rel-head"><h2>Related Materials</h2><div class="rel-text">%s</div></div></section>' % rel) if rel else ''}
{further}
<section class="related"><div class="rel-head"><h2>Other Services</h2></div><div class="cards three">{others}</div></section>
<section class="help"><h3>{E(x['Bottom CTA Title'] or 'Discuss your project')}</h3><p>{E(x['Bottom CTA Text'])}</p>{('<p>%s</p>' % SERVICE_HELP_NOTE[slug]) if slug in SERVICE_HELP_NOTE else ''}<p>Our fabrication and installation work carries a 12-month workmanship guarantee, covering defects that are not caused by misuse. This is in addition to your statutory rights.</p>
<div class="cta"><a class="btn solid" href="{wa}" rel="noopener">Ask on WhatsApp</a><a class="btn" href="/contact">{E((x['Bottom CTA Button'] or 'Start the conversation').capitalize())}</a></div></section></main>"""
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "/services"},
        {"@type": "ListItem", "position": 3, "name": x['Title'], "item": SITE + path}]}
    svc = {"@context": "https://schema.org", "@type": "Service", "name": x['Title'], "description": x['SEO Description'], "url": SITE + path,
           "areaServed": {"@type": "City", "name": "London"}, "provider": {"@type": "HomeAndConstructionBusiness", "@id": SITE + "/#business", "name": "Marla Stone London", "url": SITE + "/", "telephone": "+44 7423 290778",
                        "address": {"@type": "PostalAddress", "streetAddress": "167-169 Great Portland Street, 5th Floor", "addressLocality": "London", "postalCode": "W1W 5PF", "addressCountry": "GB"}},
           "image": pic_url(x['Image'], 'service-' + slug)}
    write(path, shell(path, x['SEO Title'], x['SEO Description'], main, cur='/services', og_image=pic_url(x['Image'], 'service-' + slug),
                      ld=[crumbs, svc, x['FAQSchemaJSON'] if x['FAQSchemaJSON'].strip().startswith('{') else None]))
    return path


# ---------------------------------------------------------------- guides

def gimg(g):
    """File-name stem for a guide's hero; an image named ...-v2.webp gets new file names so caches refresh."""
    vm = re.search(r'-(v\d+)\.\w+$', g.get('Image', ''))
    return 'guide-' + g['Slug'] + ('-' + vm.group(1) if vm else '')

GUIDES = [g for g in load('guides.csv') if g.get(':draft') != 'true']
GUIDES.sort(key=lambda g: g['Date'], reverse=True)


def gcard(g):
    return '<a class="card pcard" href="/guides/%s">%s<b>%s</b><small>%s</small></a>' % (
        g['Slug'], picture(g['Image'], gimg(g), g['Image:alt'] or g['Title'], '(max-width:820px) 92vw, 440px'), E(g['Short Title'] or g['Title']), E(g['Category etq']))


LASTMOD = {}
try:
    LASTMOD = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'lastmod.json')))
except (OSError, ValueError):
    pass


def guide(g):
    slug = g['Slug']
    path = '/guides/' + slug
    body = localize(clean_rich(g['Content']), 'guide-' + slug)
    body = autolink(body, set(), 5)
    heads = re.findall(r'<h2>(.*?)</h2>', body, flags=re.S)
    toc = ''
    if len(heads) >= 3:
        ids = []
        for i, h in enumerate(heads):
            hid = slugify(re.sub(r'<[^>]+>', '', h)) or 's%d' % i
            ids.append(hid)
            body = body.replace('<h2>%s</h2>' % h, '<h2 id="%s">%s</h2>' % (hid, h), 1)
        toc = '<details class="toc"><summary>Contents</summary><ol>%s</ol></details>' % ''.join(
            '<li><a href="#%s">%s</a></li>' % (i, re.sub(r'<[^>]+>', '', h)) for i, h in zip(ids, heads))
    same = [o for o in GUIDES if o['Slug'] != slug and o['Category etq'] == g['Category etq']]
    rest = [o for o in GUIDES if o['Slug'] != slug and o not in same]
    more = ''.join(gcard(o) for o in more_guides(slug))
    date = g['Date'][:10]
    upd = LASTMOD.get(path, [None, date])[1] or date
    upd = max(upd, date)
    fmt = lambda d: '%d %s %s' % (int(d[8:10]), ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][int(d[5:7]) - 1], d[:4])
    byline = '<p class="byline">By <b>Mem Aslan</b>, founder of Marla Stone London <span>·</span> Published <time datetime="%s">%s</time>%s</p>' % (
        date, fmt(date), (' <span>·</span> Updated <time datetime="%s">%s</time>' % (upd, fmt(upd))) if upd != date else '')
    gname = gimg(g)
    main = f"""<div class="hero tall">{picture(g['Image'], gname, g['Image:alt'] or g['Title'], '100vw', eager=True)}
<div class="hero-copy"><h1>{E(g['Title'])}</h1><p>{E(g['Subtitle'])}</p></div></div>
<main><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>&gt;</span><a href="/guides">Guides</a><span>&gt;</span><b>{E(g['Short Title'] or g['Title'])}</b></nav>
{byline}
<div class="article-wrap one gd"><article class="prose gd">{toc}{body}</article></div>
<section class="related"><div class="rel-head"><h2>More Guides</h2></div><div class="cards three">{more}</div></section>
<section class="help"><h3>Need help choosing the right material?</h3><p>Share your project details and our team will help you review available slabs, finishes, quantities and pricing options.</p>
<div class="cta"><a class="btn solid" href="{WA}" rel="noopener">Ask on WhatsApp</a><a class="btn" href="/contact">Start the conversation</a></div>
<a class="more" href="/guides">All natural stone guides</a></section></main>"""
    hero_url = pic_url(g['Image'], gname)
    ld = [fix_ld(g['GuideSchemaJSON'], 'guide-' + slug + '-ld', hero_url) if g['GuideSchemaJSON'].strip().startswith(('{', '[')) else None]
    if ld[0]:
        try:
            j = json.loads(ld[0])
            for n in (j.get('@graph') or [j]):
                if n.get('@type') == 'Article':
                    n['author'] = {"@type": "Person", "name": "Mem Aslan", "jobTitle": "Founder", "worksFor": {"@type": "Organization", "name": "Marla Stone London", "url": SITE}}
                    n['datePublished'] = date
                    n['dateModified'] = upd
            ld = [json.dumps(j, ensure_ascii=False)]
        except ValueError:
            pass
    write(path, shell(path, g['SEO Title'], g['SEO Description'], main, cur='/guides', og_image=pic_url(g['Image'], gname), ld=ld))
    return path


# ---------------------------------------------------------------- material categories
CAT_ROWS = load('materials.csv')
MAIN_CATS = ['marble', 'granite', 'quartzite', 'travertine', 'limestone', 'onyx', 'semi-precious', 'speciality', 'quartz']


_SUB = {}
# Stones that genuinely let light through (checked against supplier data, 12 Dec 2026). Dark Black Onyx / Picasso Dark,
# Black Agate, Taj Mahal, Perla Venata and Luce di Luna are left out on purpose; marble and granite are not backlit stones.
BACKLIT = {
    'blue-onyx', 'brown-onyx', 'cappuccino-onyx', 'caramel-onyx', 'cloud-onyx', 'cristallo-onyx', 'emerald-vein-cut', 'fantastico-onyx',
    'fire-onyx', 'golden-onyx', 'green-onyx', 'honey-cross-cut', 'ice-onyx', 'ivory-vein-cut', 'multicolor-pakistan', 'orange-onyx',
    'pakistan-green', 'picasso-light', 'pink-onyx', 'rainbow-onyx', 'red-onyx', 'tiger-onyx', 'vanilla-onyx', 'white-blue-onyx',
    'white-yellow-onyx', 'white-onyx',
    'cristallo', 'cristallo-oro', 'cristallo-tiffany', 'patagonia', 'pink-patagonia', 'white-diamond', 'amazonite-quartzite',
    'amethyst', 'blue-agate', 'crystal-quartz', 'natural-agate', 'red-agate', 'rose-quartz', 'smoky-quartz', 'white-agate',
    'cast-glass', 'white-alabaster', 'honey-alabaster'}


def subcat_links(m):
    """Links from a stone to the colour / origin sub-categories that list it (white marble, Italian marble ...)."""
    if not _SUB:
        for c in CATS.values():
            if c['Slug'] in MAIN_CATS or c['Page Colour'].strip() in ('', 'No list', 'No restriction'):
                continue
            for x in cat_materials(c):
                _SUB.setdefault(x['Slug'], []).append(c)
        _SUB['_'] = []
    return ''.join(' <span>·</span> <a href="/materials/%s">%s</a>' % (c['Slug'], E((c.get('Title') or c['Slug'].replace('-', ' ')).title())) for c in _SUB.get(m['Slug'], []))


def cat_materials(c):
    col = c['Page Colour'].strip()
    if col == 'No list':
        return []
    ms = [m for m in MAT if m['Material Category'] == c['Category'] and m['Visible'] != 'false']
    if col == 'Backlit':
        ms = [m for m in MAT if m['Slug'] in BACKLIT and m['Visible'] != 'false']
        cat_order = ['onyx', 'quartzite', 'semi-precious', 'speciality']
        return sorted(ms, key=lambda m: (cat_order.index(m['Material Category']), int(m['Sort Order'] or 9999), m['Title']))
    if col == 'Worktop':
        ms = [m for m in ms if re.search(r'worktop|kitchen|island|counter', m['Applications'], re.I)]
    elif col == 'Calacatta':
        ms = [m for m in ms if 'calacatta' in m['Title'].lower()]
    elif col == 'Italian':
        ms = [m for m in ms if 'ital' in (m['Origin'] + ' ' + m['Origin Raw']).lower()]
    elif col and col != 'No restriction':
        ms = [m for m in ms if m['Colour Filter'].strip() == col]
    if c['Slug'] == 'emperador-marble':
        ms += [m for m in MAT if 'emperador' in m['Title'].lower() and m not in ms]
    return sorted(ms, key=lambda m: (int(m['Sort Order'] or 9999), m['Title']))


def namelinks(htm, ms, limit=8):
    """Link the first mention of each listed stone's name inside rich text to its page."""
    n = 0
    for m in sorted(ms, key=lambda m: -len(m['Title'])):
        if n >= limit:
            break
        base = re.sub(r'\s+(Marble|Granite|Quartzite|Travertine|Limestone|Onyx|Quartz)$', '', m['Title']).strip()
        if len(base) < 5:
            continue
        parts = re.split(r'(<a\b.*?</a>|<h[1-6][^>]*>.*?</h[1-6]>|<[^>]+>)', htm, flags=re.S)
        for i, part in enumerate(parts):
            if not part or part.startswith('<'):
                continue
            new, k = re.subn(r'\b(%s)\b' % re.escape(base), r'<a href="/material/%s">\1</a>' % m['Slug'], part, count=1)
            if k:
                parts[i] = new
                n += 1
                break
        htm = ''.join(parts)
    return htm


def mcard(m):
    return '<a class="card" href="/material/%s">%s<b>%s</b></a>' % (m['Slug'], imgtag(m, '(max-width:820px) 46vw, 320px'), E(m['Title']))


def mcard_full(m):
    """Material card as on the live category pages: photo, origin tag, serif name, short description."""
    tag = '<mark>%s</mark>' % E(m['Origin']) if m['Origin'].strip() else ''
    return '<a class="mc" data-c="%s" href="/material/%s">%s<div>%s<h3>%s</h3><p>%s</p></div></a>' % (
        E(m['Colour Filter'].strip()), m['Slug'], imgtag(m, '(max-width:820px) 92vw, 440px'), tag, E(m['Title']), E(m['Stone Description']))


def faq_blocks(htm):
    """h2 title + h3 question/answer rich text -> (title, details html, FAQPage json-ld)."""
    htm = clean_rich(htm)
    t = re.search(r'<h2>(.*?)</h2>', htm, flags=re.S)
    title = re.sub(r'<[^>]+>', '', t.group(1)) if t else ''
    htm = re.sub(r'<h2>.*?</h2>', '', htm, count=1, flags=re.S)
    parts = re.split(r'<h3>(.*?)</h3>', htm, flags=re.S)
    items, qa = [], []
    for i in range(1, len(parts) - 1, 2):
        q, a = re.sub(r'<[^>]+>', '', parts[i]).strip(), parts[i + 1].strip()
        if q and a:
            items.append('<details><summary>%s</summary><div>%s</div></details>' % (E(html.unescape(q)), a))
            qa.append({"@type": "Question", "name": html.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub(r'<[^>]+>', ' ', a)).strip()}})
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": qa} if qa else None
    return title, ''.join(items), ld


# Titles matched to how people search (most colour searches carry no city); decided 3 Dec 2026 from Search Console + Semrush.
CAT_TITLE = {c + '-marble': ('%s Marble | Slabs & Cut-to-Size | Marla Stone London' % c.title(), '%s Marble' % c.title())
             for c in ('green', 'black', 'white', 'grey', 'pink', 'red', 'brown', 'beige', 'cream')}
CAT_TITLE.update({
    'emperador-marble': ('Emperador Marble | Dark & Light Emperador | Marla Stone London', 'Emperador Marble'),
    'italian-marble': ('Italian Marble | Calacatta & Carrara | Marla Stone London', 'Italian Marble'),
    'marble-worktops': ('Marble Worktops London | Made to Measure | Marla Stone', 'Marble Worktops in London'),
    'calacatta-marble': ('Calacatta Marble | Oro, Viola & Classic Slabs | Marla Stone', 'Calacatta Marble'),
    'quartzite-worktops': ('Quartzite Worktops London | Made to Measure | Marla Stone', 'Quartzite Worktops'),
    'granite-worktops': ('Granite Worktops London | Made to Measure | Marla Stone', 'Granite Worktops'),
    'backlit-stones': ('Backlit Stone | Onyx, Agate & Translucent Quartzite | Marla Stone', 'Backlit Stone'),
})


HERO_NAME = {'backlit-stones': 'backlit-onyx-bar-feature-wall', 'quartzite': 'quartzite-amazonite-bar-hero'}


def category(c):
    slug = c['Slug']
    if slug in CAT_TITLE:
        c = dict(c)
        c['SEO Title'], c['H1'] = CAT_TITLE[slug]
    path = '/materials/' + slug
    main_slug = c['Category']
    is_main = slug == main_slug
    cross = c['Page Colour'].strip() == 'Backlit'
    ms = cat_materials(c)
    label = c['Category Link Label'] or main_slug.title()
    intro = linkcats(autolink(clean_rich(c['SEO Intro Rich Text']) or '<p>%s</p>' % E(c['SEO Intro Text']), {path}, 4), {path}, 3)
    intro = namelinks(intro, ms)
    best = namelinks(autolink('<p>%s</p>' % E(c['Where Works Best Answer']), set(), 3), ms, 4) if c['Where Works Best Answer'].strip() else ''
    ftitle, faq, faq_ld = faq_blocks(c['FAQ'])
    subs = [o for o in CAT_ROWS if o['Category'] == main_slug and o['Slug'] != main_slug and o['Slug'] != slug]
    sub_html = ''
    if cross:
        sub_html = '<nav class="subcats" aria-label="Backlit stone by material"><b>Browse by material</b>%s</nav>' % ''.join(
            '<a href="/materials/%s">%s</a>' % (k, v) for k, v in (('onyx', 'Onyx'), ('quartzite', 'Quartzite'), ('semi-precious', 'Semi-Precious'), ('speciality', 'Speciality')))
    elif subs or not is_main:
        links = ([] if is_main else ['<a href="/materials/%s">All %s</a>' % (main_slug, E(label.lower()))]) + ['<a href="/materials/%s">%s</a>' % (o['Slug'], E(o['Title'].title())) for o in subs]
        sub_html = '<nav class="subcats" aria-label="%s by colour and type"><b>Browse %s</b>%s</nav>' % (E(label), E(label.lower()), ''.join(links))
    fig = ''
    if c['Material Page Pics'].strip():
        fig = '<figure class="catfig">%s<figcaption><b>%s</b>%s</figcaption></figure>' % (
            picture(c['Material Page Pics'], 'category-' + slug + '-feature', c['Material Page Pics:alt'] or c['Image Caption Title'], '(max-width:820px) 92vw, 500px'), E(c['Image Caption Title']), E(c['Image Caption']))
    grid = ''
    if ms:
        cols = sorted({m['Colour Filter'].strip() for m in ms if m['Colour Filter'].strip()})
        filt = ''
        if (is_main or cross) and len(cols) > 1:
            filt = '<label class="mfilter">Primary Colour<select id="mfilter"><option value="">All</option>%s</select></label>' % ''.join('<option>%s</option>' % E(x) for x in cols)
        grid = '<section class="related catgrid mcs"><div class="rel-head"><h2><small>Our Materials</small>%s</h2><div class="rel-text"><p>%s</p></div></div>%s<div class="cards" id="mgrid">%s</div></section>' % (
            E(c['Stock Section Title'] or label + ' Materials'), E(c['Stock Section Description']), filt, ''.join(mcard_full(m) for m in ms))
    crumb = '<a href="/materials/%s">%s</a><span>&gt;</span>' % (main_slug, E(label)) if not (is_main or cross) else ''
    _gby = {g['Slug']: g for g in GUIDES}
    _ctext = ' '.join(str(v) for v in c.values())
    _reads = [_gby[x] for x in CAT_GUIDES.get(slug, ()) if x in _gby and ('/guides/%s"' % x) not in _ctext]
    cat_further = ('<section class="related"><div class="rel-head"><h2>Further Reading</h2><div class="rel-text"><p>%s</p></div></div></section>'
                   % ' · '.join('<a href="/guides/%s">%s</a>' % (g['Slug'], E(g['Short Title'] or g['Title'])) for g in _reads)) if _reads else ''
    main = f"""<div class="hero tall cat">{picture(c['Image'], HERO_NAME.get(slug, 'category-' + slug), c['Hero Image Alt Text'] or c['Image:alt'] or c['H1'], '100vw', eager=True)}
<div class="hero-copy"><h1>{E(c['H1'] or c['Title'].title())}</h1><p>{E(c['Hero Subtitle'])}</p></div></div>
<main><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>&gt;</span><a href="/materials">Materials</a><span>&gt;</span>{crumb}<b>{E(c['Title'].title())}</b></nav>
{sub_html}
{grid}
<div class="spec"><section class="row first"><div class="head"><h2>{E(c['SEO Intro Title'] or 'About ' + c['Title'].title())}</h2></div><div class="body">{intro}</div></section></div>
{('<figure class="catwide">%s<figcaption><b>%s</b>%s</figcaption></figure>' % (picture(c['Material Page Pics'], 'category-' + slug + '-feature', c['Material Page Pics:alt'] or c['Image Caption Title'], '(max-width:820px) 100vw, 1400px'), E(c['Image Caption Title']), E(c['Image Caption']))) if c['Material Page Pics'].strip() else ''}
{('<section class="wb"><h2>%s</h2><div>%s</div></section>' % (E(c['Where Works Best']), best)) if best else ''}
{('<section class="faq panel"><h2>%s</h2>%s</section>' % (E(ftitle or c['Title'].title() + ' FAQs'), faq)) if faq else ''}
<section class="help"><h3>{E(c['Bottom CTA Title'] or 'Need help choosing the right material?')}</h3><p>{E(c['Bottom CTA Text'])}</p>
<div class="cta"><a class="btn solid" href="{WA}" rel="noopener">Ask on WhatsApp</a><a class="btn" href="/contact">Start the conversation</a></div>
<a class="more" href="/all-materials">Browse all materials</a></section>{cat_further}</main>"""
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Materials", "item": SITE + "/materials"}]
    if not (is_main or cross):
        items.append({"@type": "ListItem", "position": 3, "name": label, "item": SITE + "/materials/" + main_slug})
    items.append({"@type": "ListItem", "position": len(items) + 1, "name": c['Title'].title(), "item": SITE + path})
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}
    coll = {"@context": "https://schema.org", "@type": "CollectionPage", "name": c['SEO Title'], "description": c['SEO Description'], "url": SITE + path,
            "mainEntity": {"@type": "ItemList", "numberOfItems": len(ms), "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": m['Title'], "url": SITE + "/material/" + m['Slug']} for i, m in enumerate(ms[:60])]}} if ms else None
    write(path, shell(path, c['SEO Title'], c['SEO Description'], main, cur='/materials', og_image=pic_url(c['Image'], HERO_NAME.get(slug, 'category-' + slug)), ld=[crumbs, coll, faq_ld]))
    return path


# ---------------------------------------------------------------- projects
GAL = {}
for g in load('projects-gallery.csv'):
    if g.get(':draft') == 'true' or g.get('Visible') == 'false' or not g.get('Image'):
        continue
    GAL.setdefault(g['Project Slug'], []).append(g)
for v in GAL.values():
    v.sort(key=lambda g: int(g['Sort Order'] or 0))
PCATS = {c['Slug']: c for c in load('project-categories.csv')}


def fr(*vals):
    """First Framer-hosted URL among the given CMS values."""
    for v in vals:
        m = re.search(r'https://framerusercontent\.com/images/[A-Za-z0-9]+\.[a-z]+', v or '')
        if m:
            return m.group(0)
    return ''


PROJ_PIC_VER = {'private-residence-dormans-park': '-v2'}   # bump to change a project's cover files (assets are cached 30 days)


def pname(slug):
    return 'project-' + slug + PROJ_PIC_VER.get(slug, '')


def proj_hero(p):
    """(url, is_local) for a project's cover: Cloudinary when the CMS has it, otherwise the local copy."""
    u = p['Hero Image'] or p['Image']
    if has_local(u):
        return u
    return fr(p['Hero Image Link'], p['Image Link'], p['Social Image']) or u


def pimg(url, name, alt, sizes, w, h, eager=False):
    if 'res.cloudinary.com' in url:
        return '<img src="%s" srcset="%s 480w, %s %dw" sizes="%s" alt="%s" width="%d" height="%d"%s>' % (
            cdn(url, w, h), cdn(url, 480, round(480 * h / w)), cdn(url, w, h), w, sizes, E(alt), w, h, ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"')
    return picture(url, name, alt, sizes, eager=eager)


def similar_projects(p, n=3):
    """Other visible projects ranked by shared type, shared stones and same city."""
    stones = {x.strip().lower() for x in p['Materials'].split(';') if x.strip()}
    scored = []
    for q in PROJ.values():
        if q['Slug'] == p['Slug'] or q['Visible'] == 'false':
            continue
        qs = {x.strip().lower() for x in q['Materials'].split(';') if x.strip()}
        score = 3 * (q['Project Type Slug'] == p['Project Type Slug']) + 2 * len(stones & qs) + (q['City'] == p['City'] and bool(p['City']))
        scored.append((-score, int(q['Sort Order'] or 999), q['Slug']))
    return [PROJ[s] for _, _, s in sorted(scored)[:n]]


def pcard(q):
    """Project card as on the live site: area badge, serif name, location, stones, application chips."""
    chips = ''.join('<i>%s</i>' % E(x.strip()) for x in q['Applications'].split(';') if x.strip())
    area = '<em>%s</em>' % E(q['Stoneworks']) if q['Stoneworks'].strip() else ''
    return '<a class="hm-proj" href="/project/%s"><span class="hm-ph">%s%s</span><div><h3>%s</h3><p class="loc">%s</p><p class="st">%s</p><p class="ch">%s</p></div></a>' % (
        q['Slug'], pimg(proj_hero(q), pname(q['Slug']), q['Hero Image Alt Text'] or q['Alt Text'] or q['Project Name'], '(max-width:820px) 92vw, 440px', 880, 660),
        area, E(q['Project Name'] or q['Title']), E(q['Location']), E(q['Materials']), chips)


def project(p):
    if p['Slug'] in PROJECT_TITLE:
        p['SEO Title'] = PROJECT_TITLE[p['Slug']]
    slug, name = p['Slug'], p['Project Name'] or p['Title']
    path = '/project/' + slug
    hero = proj_hero(p)
    halt = p['Hero Image Alt Text'] or p['Alt Text'] or name
    if 'res.cloudinary.com' in hero:
        hero_tag = '<img src="%s" srcset="%s 800w, %s 1400w, %s 1920w" sizes="100vw" alt="%s" width="1920" height="1080" fetchpriority="high">' % (cdn(hero, 1920), cdn(hero, 800), cdn(hero, 1400), cdn(hero, 1920), E(halt))
        og = cdn(hero, 1200, 630)
    else:
        hero_tag = picture(hero, pname(slug), halt, '100vw', eager=True)
        og = pic_url(hero, pname(slug))
    cslug = p['Project Type Slug'] or p['Project Category']
    cname = p['Project Type'] or cslug.title()
    used = set()
    overview = autolink(localize(clean_rich(p['Overview Link']), 'project-' + slug) or ('<p>%s</p>' % E(p['Overview Text']) if p['Overview Text'].strip() else ''), used, 3)
    feat = autolink('<p>%s</p>' % E(p['Featured Stonework Text']) if p['Featured Stonework Text'].strip() else '', used, 2)
    mats = clean_rich(p['materials_used_links_content']) if p['materials_used_links_count'] not in ('', '0') else ''
    mcards = ''.join('<a class="card" href="/material/%s">%s<b>%s</b></a>' % (r['Slug'], imgtag(r, '(max-width:820px) 46vw, 320px'), E(r['Title']))
                     for r in (BY.get(x) for x in re.findall(r'href="/material/([^"]+)"', mats)) if r)
    facts = [('Location', E(p['Location'])), ('Project type', '<a href="/projects/%s">%s</a>' % (cslug, E(cname)) if cslug else E(cname)),
             ('Stonework', E(p['Stoneworks'])), ('Stones', E(p['Materials'].replace(';', ','))),
             ('Applications', autolink(E(p['Applications'].replace(';', ',')), set(), 4))]
    for label, key in (('Design', 'Design'), ('Contractor', 'Contractor'), ('Project control', 'Controller')):
        cm = re.search(key + r':\s*([^.;|]+)', p['Data Notes'])   # credits recorded from the group's project list
        if cm:
            facts.append((label, E(cm.group(1).strip())))
    spec = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in facts if v.strip())
    gal = ''
    for g in GAL.get(slug, []):
        alt = E(g['Alt Text'] or g['Caption'] or name)
        if has_local(g['Image']):
            gal += ('<button type="button" data-full="%s" aria-label="Enlarge photo"><img src="%s" srcset="%s 480w, %s 900w" sizes="(max-width:820px) 46vw, 360px" alt="%s" width="900" height="812" loading="lazy" decoding="async"></button>'
                    % (cdn(g['Image'], 1920), cdn(g['Image'], 900, 812), cdn(g['Image'], 480, 433), cdn(g['Image'], 900, 812), alt))
        else:
            gname = slugify((g['Image File Name'] or g['Slug']).rsplit('.', 1)[0])
            fu = fr(g['Cloudinary URL'], g['Image Link 1'], g['Image Link 2'])
            lp = local_pic(fu, gname) if fu else None
            if lp:
                gal += '<button type="button" data-full="/assets/img/%s-%d.webp" aria-label="Enlarge photo">%s</button>' % (lp[0], lp[1][-1], picture(fu, gname, g['Alt Text'] or g['Caption'] or name, '(max-width:820px) 46vw, 360px'))
    wa = '%s?text=%s' % (WA, E('Hello, I would like to discuss a project like ' + name + '.').replace(' ', '%20'))
    main = f'''<div class="hero tall">{hero_tag}
<div class="hero-copy"><h1>{E(name)}</h1><p>{E(p['Hero Subtitle'] or p['Short Description'])}</p></div></div>
<main><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>&gt;</span><a href="/projects">Projects</a><span>&gt;</span><a href="/projects/{cslug}">{E(cname)}</a><span>&gt;</span><b>{E(name)}</b></nav>
<div class="spec">
<dl class="facts band">{spec}</dl>
<section class="row first"><div class="head"><p class="pkick">Project Info</p><h2>Overview</h2></div><div class="body">{overview}</div></section>
{row('Featured Stonework', feat)}
</div>
{('<section class="gallery%s" aria-label="Project photographs">%s</section>' % (' sh', gal)) if gal else ''}
{('<section class="related"><div class="rel-head"><h2>Materials Used</h2><div class="rel-text">%s</div></div><div class="cards">%s</div></section>' % (mats, mcards)) if mats else ''}
<section class="related"><div class="rel-head"><h2>Similar Projects</h2></div><div class="cards three">{''.join(pcard(q) for q in similar_projects(p))}</div></section>
<section class="help"><h3>Planning a similar project?</h3><p>Share your drawings or brief and we will advise on stone selection, fabrication and installation.</p>{('<p>%s</p>' % PROJECT_SERVICE_NOTE[slug]) if slug in PROJECT_SERVICE_NOTE else ''}
<div class="cta"><a class="btn solid" href="{wa}" rel="noopener">Ask on WhatsApp</a><a class="btn" href="/contact">Start the conversation</a></div>
<a class="more" href="/projects/{cslug}">More {E(cname.lower())} projects</a></section></main>
<dialog id="lb"><button type="button" aria-label="Close">×</button><img alt=""></dialog>'''
    write(path, shell(path, p['SEO Title'], p['SEO Description'], main, cur='/projects', og_image=og, ld=[drop_ld_keys(strip_filler(fix_ld(p['ProjectSchemaJSON'], 'project-' + slug + '-ld', og)), {'additionalProperty'})]))
    return path



LIVE_ORDER = {  # order of the cards on the live category pages, read 3 Dec 2026
    'residential': 'regents-crescent,private-residence-dormans-park,private-residence-totteridge,victoria-road-kensington,private-residence-wimbledon,emaar-square,roseville-residence,private-residence-baku,private-residence-istanbul-emirgan,private-residence-bilgah,private-residence-istanbul-tarabya,private-residence-istanbul-beykoz,private-residence-istanbul-kadikoy,zorlu-residence-bursa,private-residence-istanbul-dragos,private-residence-istanbul-pierre-yovanovitch,emiroglu-residence,hilton-residence,pelikan-hill,private-residence-izmir',
    'hotels-hospitality': 'peninsula-hotel,sheraton-hotel,one-only-hotel,divan-hotel,fer-hotel,allium-bodrum,taksim-hill,curio-collection-by-hilton,bilgah-beach-hotel,rixos-hotel',
    'restaurants-bars': 'tapasake-restaurant,karakoy-gulluoglu,kasibeyaz,gallada,lokanta-yogurt,menzere-susha,club-mea',
    'spa-wellness': 'mandarin-oriental-istanbul,chenot-spa,allium-bodrum-spa,aghdam-city-hotel,divan-hotel-spa',
    'commercial-offices': 'timothy-oulton-surfaces-showroom,qnb-finansbank-hq,cemberlitas-office,tekfen-tower,shendell,soyak-kristal-kule',
    'cultural-public-spaces': 'emsey-hastanesi'}


def projects_of(slug):
    ps = [p for p in PROJ.values() if p['Project Type Slug'] == slug and p.get(':draft') != 'true']
    order = LIVE_ORDER.get(slug, '').split(',')
    return sorted(ps, key=lambda p: (order.index(p['Slug']) if p['Slug'] in order else 999, int(p['Sort Order'] or 999)))


def pcat_nav(cur):
    cats = sorted(PCATS.values(), key=lambda c: int(c['Sort Order'] or 99))
    links = ['<a href="/projects"%s>All projects</a>' % (' aria-current="page"' if cur == '' else '')]
    links += ['<a href="/projects/%s"%s>%s</a>' % (c['Slug'], ' aria-current="page"' if c['Slug'] == cur else '', E(c['Title'])) for c in cats]
    return '<nav class="subcats" aria-label="Project types"><b>Project type</b>%s</nav>' % ''.join(links)


def project_category(c):
    if c['Slug'] in PCAT_DESC:
        c['SEO Description'] = PCAT_DESC[c['Slug']]
    slug = c['Slug']
    path = '/projects/' + slug
    ps = projects_of(slug)
    used = {path}
    body = autolink('<p>%s</p>' % E(c['SEO Content Text']), used, 4)
    pts = [x.strip() for x in c['SEO Support Points'].split(';') if x.strip()]
    if pts:
        body += '<ul class="points">%s</ul>' % ''.join('<li>%s</li>' % autolink(E(x), used, 1) for x in pts)
    bottom = autolink('<p>%s</p>' % E(c['Bottom SEO Text']), used, 3)
    stones = []
    for p in ps:
        for m in re.findall(r'href="[^"]*?/material/([a-z0-9-]+)"', p.get('materials_used_links_content', '')):
            if m in BY and BY[m] not in stones:
                stones.append(BY[m])
    stone_html = ''
    if stones:
        stone_html = '<section class="related catgrid"><div class="rel-head"><h2>Stones used in these projects</h2><div class="rel-text"><p>Materials specified across our %s work. Each page covers origin, finishes and suitable applications.</p></div></div><div class="cards">%s</div></section>' % (
            E(c['Title'].lower()), ''.join(mcard(m) for m in stones[:8]))
    hero = c['Hero Image'] or c['Image']
    main = f"""<div class="hero tall">{picture(hero, 'projects-' + slug, c['Hero Image Alt Text'] or c['H1 Title'], '100vw', eager=True)}
<div class="hero-copy"><h1>{E(c['H1 Title'])}</h1><p>{E(c['Hero Subtitle'])}</p></div></div>
<main><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>&gt;</span><a href="/projects">Projects</a><span>&gt;</span><b>{E(c['Title'])}</b></nav>
{pcat_nav(slug)}
<div class="spec"><section class="row first"><div class="head"><h2>{E(c['SEO Content Heading'])}</h2></div><div class="body"><p class="lede">{E(c['Intro Text'])}</p>{body}</div></section></div>
<section class="related pgrid"><div class="rel-head"><h2>{E(c['Title'])} projects</h2><div class="rel-text"><p>{len(ps)} completed {'project' if len(ps) == 1 else 'projects'}. Open any of them for the stones used, the scope of work and the photo gallery.</p></div></div><div class="cards">{''.join(pcard(p) for p in ps)}</div></section>
<div class="spec">{row(E(c['Bottom SEO Heading']), bottom)}</div>
{stone_html}
<section class="help"><h3>{E(c['CTA Title'])}</h3><p>{E(c['CTA Text'])}</p>
<div class="cta"><a class="btn solid" href="{WA}" rel="noopener">Ask on WhatsApp</a><a class="btn" href="/contact">Start the conversation</a></div>
<a class="more" href="/projects">View all projects</a></section></main>"""
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Projects", "item": SITE + "/projects"},
        {"@type": "ListItem", "position": 3, "name": c['Title'], "item": SITE + path}]}
    coll = {"@context": "https://schema.org", "@type": "CollectionPage", "name": c['SEO Title'], "description": c['SEO Description'], "url": SITE + path,
            "mainEntity": {"@type": "ItemList", "numberOfItems": len(ps), "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": p['Project Name'] or p['Title'], "url": SITE + "/project/" + p['Slug']} for i, p in enumerate(ps)]}}
    write(path, shell(path, c['SEO Title'], c['SEO Description'], main, cur='/projects', og_image=pic_url(hero, 'projects-' + slug), ld=[crumbs, coll]))
    return path

if __name__ == '__main__':
    only = sys.argv[1:] or None
    paths = [material(m) for m in MAT if not only or m['Slug'] in only]
    print(len(paths), 'material pages')
    pp = [project(p) for p in PROJ.values() if not only or p['Slug'] in only]
    print(len(pp), 'project pages')
    sp = [service(x) for x in SERV if not only or x['Slug'] in only]
    print(len(sp), 'service pages')
    cp = [category(c) for c in CAT_ROWS if not only or c['Slug'] in only]
    print(len(cp), 'category pages')
    pc = [project_category(c) for c in PCATS.values() if not only or c['Slug'] in only]
    print(len(pc), 'project category pages')
    gp = [guide(g) for g in GUIDES if not only or g['Slug'] in only]
    print(len(gp), 'guide pages')
    if not only or 'static' in only:
        import pages
        print(len(pages.run()), 'static pages')
    if not only:
        import feeds
        print(sum(feeds.build().values()), 'Pinterest feed items')

