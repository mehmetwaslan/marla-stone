"""RSS feeds for Pinterest auto-publish: one feed per Pinterest board, built from the finished pages.

Each item takes its title, description, image and URL from the page's own Open Graph tags,
so the feeds always match what is live. Run after the site build (build.py calls it).
"""
import html
import json
import os
import re
from email.utils import format_datetime
from datetime import datetime, timezone

SITE = 'https://www.marlastone.co.uk'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'feeds')

BOARDS = {
    'marble': 'Marble Slabs & Natural Stone Materials',
    'granite-quartzite': 'Granite, Quartzite & Worktop Stones',
    'travertine-limestone': 'Travertine & Limestone',
    'onyx-semi-precious': 'Onyx & Semi-Precious Stone',
    'deep-green': 'Deep Green Marble',
    'london-projects': 'London Stone Projects',
    'international-projects': 'International Natural Stone Projects',
    'kitchens': 'Kitchen Worktops & Stone Islands',
    'bathrooms': 'Stone Bathrooms & Wet Rooms',
    'furniture': 'Bespoke Stone Furniture & Sinks',
    'staircases-flooring': 'Stone Staircases & Flooring',
    'walls-fireplaces': 'Feature Walls, Fireplaces & Cladding',
    'installation': 'Stone Installation & Craft',
    'garden': 'Garden Stone & Exterior Paving',
}

MATERIAL_BOARD = {
    'marble': 'marble', 'speciality': 'marble',
    'granite': 'granite-quartzite', 'quartzite': 'granite-quartzite',
    'travertine': 'travertine-limestone', 'limestone': 'travertine-limestone',
    'onyx': 'onyx-semi-precious', 'semi-precious': 'onyx-semi-precious',
}

# Guides and services go to a board by the words in their address.
TOPIC_BOARD = [
    (r'kitchen|worktop', 'kitchens'),
    (r'bathroom|wet-room', 'bathrooms'),
    (r'furniture|sink|table', 'furniture'),
    (r'stair|floor', 'staircases-flooring'),
    (r'fireplace|wall|cladding|backlit', 'walls-fireplaces'),
    (r'garden|paving|outdoor|exterior', 'garden'),
]


def meta(page, prop):
    m = re.search(r'<meta (?:property|name)="%s" content="([^"]*)"' % re.escape(prop), page)
    return html.unescape(m.group(1)) if m else ''


def noindex(page):
    return bool(re.search(r'<meta name="robots" content="[^"]*noindex', page))


def topic_board(slug):
    for pat, board in TOPIC_BOARD:
        if re.search(pat, slug):
            return board
    return 'installation'


def collect(root):
    import csv
    mats = {r['Slug']: r for r in csv.DictReader(open(os.path.join(root, 'data', 'material-list.csv'), encoding='utf-8'))}
    projects = {r['Slug']: r for r in csv.DictReader(open(os.path.join(root, 'data', 'projects.csv'), encoding='utf-8'))}
    try:
        lastmod = json.load(open(os.path.join(root, 'data', 'lastmod.json')))
    except Exception:
        lastmod = {}
    items = []
    for folder in ('material', 'project', 'guides', 'services', 'in-stock'):
        d = os.path.join(root, folder)
        if not os.path.isdir(d):
            continue
        for f in sorted(os.listdir(d)):
            if not f.endswith('.html'):
                continue
            slug = f[:-5]
            page = open(os.path.join(d, f), encoding='utf-8').read()
            if noindex(page):
                continue
            img = meta(page, 'og:image')
            title = meta(page, 'og:title') or slug
            desc = meta(page, 'og:description') or meta(page, 'description')
            if not img:
                continue
            board = None
            if folder == 'material':
                m = mats.get(slug)
                if not m or m.get('Visible') == 'false':
                    continue
                if 'deep-green' in slug:
                    board = 'deep-green'
                else:
                    board = MATERIAL_BOARD.get(m['Material Category'])
            elif folder == 'project':
                p = projects.get(slug, {})
                loc = (p.get('Location', '') + ' ' + slug).lower()
                board = 'london-projects' if ('london' in loc or 'dormans' in loc) else 'international-projects'
            elif folder == 'in-stock':
                board = 'deep-green' if 'deep-green' in slug else 'marble'
            else:
                board = topic_board(slug)
            if not board:
                continue
            url = '%s/%s/%s' % (SITE, folder, slug)
            title = re.sub(r'\s*\|\s*Marla Stone.*$', '', title).strip()[:100]
            when = lastmod.get('/%s/%s' % (folder, slug)) or '2026-12-13'
            if isinstance(when, list):
                when = when[-1]
            items.append((board, when, url, title, desc, img))
    return items


def write(items):
    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        if old.endswith('.xml'):
            os.remove(os.path.join(OUT, old))
    counts = {}
    for key, name in BOARDS.items():
        rows = sorted([i for i in items if i[0] == key], key=lambda i: i[1])
        if not rows:
            continue
        parts = []
        for _, when, url, title, desc, img in rows:
            try:
                dt = datetime.fromisoformat(str(when)[:19]).replace(tzinfo=timezone.utc)
            except ValueError:
                dt = datetime(2026, 12, 13, tzinfo=timezone.utc)
            ext = img.rsplit('.', 1)[-1].lower()
            mime = 'image/webp' if ext == 'webp' else 'image/jpeg' if ext in ('jpg', 'jpeg') else 'image/png'
            parts.append(
                '<item><title>%s</title><link>%s</link><guid isPermaLink="true">%s</guid>'
                '<description>%s</description><pubDate>%s</pubDate>'
                '<enclosure url="%s" type="%s" length="0"/><media:content url="%s" medium="image"/></item>'
                % (html.escape(title), url, url, html.escape(desc), format_datetime(dt), img, mime, img))
        xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/">'
               '<channel><title>Marla Stone London: %s</title><link>%s</link>'
               '<description>%s from Marla Stone London, natural stone supplier, fabricator and installer.</description>'
               '<language>en-gb</language>%s</channel></rss>\n'
               % (html.escape(name), SITE, html.escape(name), ''.join(parts)))
        open(os.path.join(OUT, key + '.xml'), 'w', encoding='utf-8').write(xml)
        counts[key] = len(rows)
    return counts


def build(root=None):
    root = root or os.path.dirname(os.path.abspath(__file__))
    return write(collect(root))


if __name__ == '__main__':
    c = build()
    print(sum(c.values()), 'items in', len(c), 'feeds:', c)
