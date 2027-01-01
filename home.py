"""Home page, rebuilt from measurements of the live Framer page (1440 px wide) taken on 3 Dec 2026."""
import build as B
from build import E, SITE, write, shell

# Shorter home-page alt texts: stone and subject, location only where it is a real project.
HOME_ALT = {
    "Rosa Portogallo pink marble bathroom with marble wall cladding, niche and double vanity in a London townhouse": "Rosa Portogallo pink marble bathroom with wall cladding, niche and double vanity",
    "Crema Marfil marble staircase and flooring in a London entrance hall": "Crema Marfil marble staircase and entrance hall flooring",
    "Calacatta marble flooring with Verde Guatemala inlay border in a luxury London interior": "Calacatta marble flooring with Verde Guatemala inlay border",
    "Calacatta Viola marble fireplace with bold veining in a bright London living room with matching stone coffee table": "Calacatta Viola marble fireplace with matching stone coffee table",
    "Calacatta Viola marble kitchen island with bold purple veining and waterfall edge in a modern London kitchen": "Calacatta Viola marble kitchen island with purple veining and waterfall edge",
    "Curved staircase clad in Statuario marble with white stone steps and decorative wrought iron railing in a London residence": "Curved Statuario marble staircase with wrought iron railing",
    "Travertine marble bathroom with bookmatched feature wall and integrated bathtub in a luxury London interior": "Travertine bathroom with bookmatched feature wall and integrated bath",
    "Verde Guatemala marble bathroom with large-format stone flooring, raised platform, freestanding bath and matching vanity top in a London home": "Verde Guatemala marble bathroom with stone flooring, freestanding bath and vanity top",
    "Bespoke Rosso Alicante marble fireplace surround with carved natural stone detail for a luxury London interior": "Bespoke Rosso Alicante marble fireplace surround with carved detail",
    "Polished Deep Green marble with white veining, quarried by our group and supplied, fabricated and installed in London": "Polished Deep Green marble with white veining, from our group’s own quarry",
    "Silver Wave, Black Imperial, Tundra Grey and Thassos marble floor medallion at Private Residence Totteridge in London": "Marble floor medallion in Silver Wave, Black Imperial, Tundra Grey and Thassos, Totteridge, London",
    "Bianco Carrara C and Alexandrette Black marble feature wall and flooring at Timothy Oulton Surfaces showroom in Chelsea, London": "Bianco Carrara and Alexandrette Black marble feature wall at Timothy Oulton Surfaces, Chelsea, London",
    "Statuario marble staircase with a Verde Guatemala border, installed with a wrought iron balustrade in a London residence": "Statuario marble staircase with Verde Guatemala border and wrought iron balustrade",
    "Travertine bathroom with full-height stone wall cladding for a luxury London interior.": "Travertine bathroom with full-height stone wall cladding",
    "Vein-cut Grey Onyx backlit feature wall with black marble basin, London powder room": "Vein-cut Grey Onyx backlit feature wall with black marble basin in a powder room",
    "Polished Crema Marfil marble flooring with Rosso Levanto inlay border for a hotel lobby and commercial hospitality interior in London": "Polished Crema Marfil marble hotel lobby flooring with Rosso Levanto inlay border",
    "Classic bathroom with Thassos White and Emperador Light waterjet marble mosaic flooring, marble vanity top and bronze fittings in a London home": "Thassos White and Emperador Light waterjet marble mosaic bathroom floor with marble vanity top",
    "Spa and wellness jacuzzi with bespoke cut-to-size Crema Marfil marble cladding, Rosso Verona inlay detailing and mosaic tile lining in a London interior": "Spa jacuzzi clad in cut-to-size Crema Marfil marble with Rosso Verona inlay and mosaic lining",
    "Calacatta marble slab being cut to size with CNC stone cutting machinery in a London stone fabrication workshop": "Calacatta marble slab being cut to size on CNC machinery in our fabrication workshop",
    "Taj Mahal quartzite kitchen island with a waterfall edge in a London home, from our quartzite kitchen worktops guide.": "Taj Mahal quartzite kitchen island with a waterfall edge, from our quartzite worktops guide",
    "Burdur Beige marble powder room vanity with integrated basin in a London home.": "Burdur Beige marble powder room vanity with integrated basin"
}

FR = 'https://framerusercontent.com/images/'


def build(P):
    pic, STOCK, LOTS, BUSINESS = P.pic, P.STOCK, P.LOTS, P.BUSINESS
    title = 'Natural Stone Supplier, Fabricator & Installer London | Marla Stone'
    desc = 'Natural stone supplier, fabricator and installer in London: marble, quartzite, travertine and onyx for worktops, bathrooms and floors, from our own quarry.'

    lot = P.stock_card

    def proj(slug):
        return B.pcard(B.PROJ[slug])

    def tile(url, fid, name, alt, label, cls='', key=''):
        d = P.SERV_TILE.get(key, key)
        return '<a class="hm-tile band %s" href="%s">%s<h3>%s</h3><i>%s</i></a>' % (cls, url, pic(fid, name, alt, '(max-width:820px) 92vw, 544px'), label, E(d))


    sby = {x['Slug']: x for x in B.SERV}
    SV = [('marble-stone-installation-london', 'Marble & Stone Installation', 'Floors, walls, staircases and bathrooms fitted by our own installers.'),
          ('natural-stone-worktops-london', 'Kitchen Worktops', 'Marble, quartzite and granite worktops, templated and made to measure.'),
          ('bathroom-stone-projects-london', 'Bathroom Stone Projects', 'Vanities, shower walls, floors and full stone bathrooms.'),
          ('bespoke-stone-furniture-london', 'Bespoke Stone Furniture', 'Tables, consoles, sinks and one-off pieces cut from selected slabs.'),
          ('stone-fabrication-london', 'Fabrication & Cut to Size', 'Stone cut, edged and finished in our own workshops.'),
          ('natural-stone-export', 'Stone Supply & Export', 'Blocks and slabs from our own quarry and factory, shipped worldwide.')]

    def svc(k, t, d, cls='', img=None, sizes='(max-width:820px) 78vw, 400px'):
        x = sby[k]
        im = pic(*img, sizes) if img else B.picture(x['Image'], 'service-' + k, x['Image:alt'] or t, sizes)
        return '<a class="sv-card %s" href="/services/%s"><div class="ph">%s</div><div class="tx"><h3>%s</h3><p>%s</p></div></a>' % (cls, k, im, E(t), E(d))

    stair = ('dbp7X7F9emNFvoQNFGiP2CvYSPU.jpg', 'statuario-marble-staircase-verde-guatemala-border', 'Statuario marble staircase with a Verde Guatemala border, installed with a wrought iron balustrade in a London residence')
    table = ('calacatta-turquoise-antico-dining-table-concept.png', 'calacatta-turquoise-antico-marble-dining-table-concept', 'Bespoke stone furniture: sculptural dining table concept in Calacatta Turquoise Antico marble with bronze details')
    _lot = 'rosso-levanto-20mm-polished'
    depot = (P.LOTS[_lot]['photos'][0][0], 'in-stock-%s-1' % _lot, 'Stone supply: Rosso Levanto marble slab in stock among slab racks')
    sv_html = (svc(*SV[0], cls='big', img=stair, sizes='(max-width:820px) 92vw, 560px')
               + '<div class="sv-four">' + ''.join(svc(*x, img=(table if x[0] == 'bespoke-stone-furniture-london' else None)) for x in SV[1:5]) + '</div>'
               + svc(*SV[5], cls='wide', img=depot, sizes='(max-width:820px) 92vw, 1360px'))

    feat = ['regents-crescent', 'private-residence-dormans-park', 'private-residence-totteridge', 'victoria-road-kensington', 'peninsula-hotel', 'timothy-oulton-surfaces-showroom']
    steps = [('01.', 'Consultation', 'We understand your project, space, style and budget before recommending the right stone direction.'),
             ('02.', 'Material Selection', 'We review marble, granite, onyx, travertine, limestone and quartz options suited to your project.'),
             ('03.', 'Fabrication Details', 'We plan finishes, measurements, worktops, splashbacks and bespoke stone details around your space.'),
             ('04.', 'Installation', 'Our team completes the stone installation with careful workmanship, practical coordination and attention to detail.')]
    gby = {g['Slug']: g for g in B.GUIDES}
    guides = [('marble-kitchen-worktops-london', '14ZHll3Fdq2TCF2hiuQeQz7vH0o.webp', 'Kitchens', 'Marble Kitchen Worktops — Living With Real Marble in a London Kitchen', 'Alpin Green marble kitchen island concept with veined green stone worktop and bespoke interior detailing.'),
              ('quartzite-kitchen-worktops-london', '', 'Quartzite', 'Quartzite Kitchen Worktops in London — Taj Mahal, Cristallo and Patagonia', 'Taj Mahal quartzite kitchen island with a waterfall edge in a London home, from our quartzite kitchen worktops guide.'),
              ('bespoke-stone-furniture-integrated-sinks-london', 'L8JHzfeNwfoUkIZuqD5CN1yltc.webp', 'Bespoke', 'Bespoke Stone Furniture and Integrated Sinks — Crafted Stone Details for London Interiors', 'Burdur Beige marble powder room vanity with integrated basin in a London home.')]
    gt = ''.join('<a class="hm-tile hm-guide" href="/guides/%s">%s<small>%s</small><em class="arr" aria-hidden="true">→</em><h3>%s</h3></a>' % (s, B.picture(gby[s]['Image'], B.gimg(gby[s]), a, '(max-width:820px) 92vw, 400px') if s in gby else pic(f, 'guide-' + s, a), c, t)
                 for s, f, c, t, a in guides)
    SL = [('2SolvVCvJ8ZWbsJFNppto0tdJDI.webp', 'tundra-grey-marble-staircase-regents-crescent', "Tundra Grey marble staircase, Regent's Crescent, Marylebone, London"),
          ('hero-home-pink-marble.jpg', 'rosa-portogallo-pink-marble-bathroom', 'Rosa Portogallo pink marble bathroom with marble wall cladding, niche and double vanity in a London townhouse'),
          ('06fq3H77SAFSerxGlkAJ3UJCM.webp', 'crema-marfil-marble-staircase-entrance-hall', 'Crema Marfil marble staircase and flooring in a London entrance hall'),
          ('hall-hero-v3.jpg', 'calacatta-marble-floor-verde-guatemala-inlay-borders', 'Calacatta marble flooring with Verde Guatemala inlay border in a luxury London interior'),
          ('4w4g2P5wI53V7pSOnQWY8w34S4.webp', 'calacatta-viola-marble-fireplace', 'Calacatta Viola marble fireplace with bold veining in a bright London living room with matching stone coffee table'),
          ('NXOobCjR3orlPUEGKQkLUWWcM.webp', 'calacatta-viola-marble-kitchen-island', 'Calacatta Viola marble kitchen island with bold purple veining and waterfall edge in a modern London kitchen'),
          ('igbMUmXQmoHVq47BeIbAGHekfRY.webp', 'statuario-marble-curved-staircase', 'Curved staircase clad in Statuario marble with white stone steps and decorative wrought iron railing in a London residence'),
          ('Q54mIpZH8pFlY1LE1msZ2rkllLs.png', 'travertine-bathroom-bookmatched-feature-wall', 'Travertine marble bathroom with bookmatched feature wall and integrated bathtub in a luxury London interior'),
          ('M1VhK76ntkXB7weuIqOBJT4o3Y.webp', 'verde-guatemala-marble-bathroom', 'Verde Guatemala marble bathroom with large-format stone flooring, raised platform, freestanding bath and matching vanity top in a London home'),
          ('5hGVIABM9U8cnc3WXKM831PehNU.webp', 'rosso-alicante-marble-fireplace-surround', 'Bespoke Rosso Alicante marble fireplace surround with carved natural stone detail for a luxury London interior')]
    slides = ''.join(pic(f, 'home-hero-' + n, a, '100vw', eager=(i == 0), cls='on' if i == 0 else '') for i, (f, n, a) in enumerate(SL))
    slides = slides.replace('<img ', '<img fetchpriority="low" decoding="async" ').replace('<img fetchpriority="low" decoding="async" ', '<img ', 1) if 'fetchpriority="high"' in slides.split('<img ', 2)[1] else slides
    # only the first photo loads with the page; the others wait (they sit in the viewport, so the browser would fetch all nine at once)
    first, rest = slides.split('><img ', 1)
    rest = (' ' + rest).replace(' src="', ' data-src="').replace(' srcset="', ' data-srcset="').replace(' loading="lazy" decoding="async"', ' decoding="async"')
    slides = first + '><img' + rest
    # phones show only the middle of these wide photos: give them an upright cut of the same photo (sharper and lighter)
    import os
    from PIL import Image
    def upright(f, n):
        out = os.path.join(B.IMG_OUT, 'home-hero-%s-p.webp' % n)
        if not os.path.exists(out):
            src = os.path.join(B.SRC, f)
            if not os.path.exists(src):
                src = src.rsplit('.', 1)[0] + '.webp'
            im = Image.open(src).convert('RGB')
            w = min(im.width, round(im.height * 0.62))
            im = im.crop(((im.width - w) // 2, 0, (im.width - w) // 2 + w, im.height))
            if im.height > 1300:
                im = im.resize((round(im.width * 1300 / im.height), 1300), Image.LANCZOS)
            im.save(out, 'WEBP', quality=72, method=6)
        return '/assets/img/home-hero-%s-p.webp' % n
    ups = [upright(f, n) for f, n, a in SL]
    parts = slides.split('><img ')
    parts = [parts[0]] + [' data-srcp="%s" %s' % (u, p) for u, p in zip(ups[1:], parts[1:])]
    slides = '><img'.join(parts)
    slides = '<picture><source media="(max-width:600px)" srcset="%s">%s</picture>' % (ups[0], slides.split('><img', 1)[0] + '>') + '<img' + slides.split('><img', 1)[1]
    main = f'''<div class="hm-hero" id="hm-hero">
{slides}
<button type="button" class="hm-prev" aria-label="Previous photo">‹</button><button type="button" class="hm-next" aria-label="Next photo">›</button>
<a class="hm-stock" href="/in-stock"><i>●</i>Slabs in stock →</a>
<div class="hm-copy"><p class="k">STONE. SELECTED. CRAFTED. INSTALLED.</p><p class="big">BUILT ELEGANT<br>BUILT TO LAST</p>
<p class="s">Natural stone slabs and bespoke marble, granite, onyx and travertine surfaces for refined interiors across the UK and internationally</p></div>
<style>.hm-news>div{{animation-duration:92s}}.hm-news a{{flex:none;color:inherit;text-decoration:none}}.hm-news span{{display:block}}.hm-hero .hm-news{{background:linear-gradient(rgba(246,235,216,.15),rgba(246,235,216,.15)),url(https://travertineuk.co.uk/assets/brand/home-travertine-band.webp) center 54%/cover no-repeat #efe6d6;color:#38291e}}.hm-news b{{background:#55402e;color:#fff7ea}}</style><div class="hm-news"><div><a href="https://travertineuk.co.uk/" target="_blank" rel="noopener" aria-label="Travertine UK is now open: natural travertine tiles, slabs and mosaics, supplied to order. Visit travertineuk.co.uk"><span><b>New</b> Travertine UK is now open — natural travertine tiles, slabs and mosaics, supplied to order <i>travertineuk.co.uk →</i></span></a><a href="https://marlagarden.co.uk/" target="_blank" rel="noopener" aria-label="Marla Garden is now open: wrought iron conservatories, orangeries and garden structures. Visit marlagarden.co.uk"><span><b>New</b> Marla Garden is now open — wrought iron conservatories, orangeries and garden structures, made to measure <i>marlagarden.co.uk →</i></span></a><a href="https://travertineuk.co.uk/" target="_blank" rel="noopener" aria-hidden="true" tabindex="-1"><span><b>New</b> Travertine UK is now open — natural travertine tiles, slabs and mosaics, supplied to order <i>travertineuk.co.uk →</i></span></a><a href="https://marlagarden.co.uk/" target="_blank" rel="noopener" aria-hidden="true" tabindex="-1"><span><b>New</b> Marla Garden is now open — wrought iron conservatories, orangeries and garden structures, made to measure <i>marlagarden.co.uk →</i></span></a><a href="https://travertineuk.co.uk/" target="_blank" rel="noopener" aria-hidden="true" tabindex="-1"><span><b>New</b> Travertine UK is now open — natural travertine tiles, slabs and mosaics, supplied to order <i>travertineuk.co.uk →</i></span></a><a href="https://marlagarden.co.uk/" target="_blank" rel="noopener" aria-hidden="true" tabindex="-1"><span><b>New</b> Marla Garden is now open — wrought iron conservatories, orangeries and garden structures, made to measure <i>marlagarden.co.uk →</i></span></a><a href="https://travertineuk.co.uk/" target="_blank" rel="noopener" aria-hidden="true" tabindex="-1"><span><b>New</b> Travertine UK is now open — natural travertine tiles, slabs and mosaics, supplied to order <i>travertineuk.co.uk →</i></span></a><a href="https://marlagarden.co.uk/" target="_blank" rel="noopener" aria-hidden="true" tabindex="-1"><span><b>New</b> Marla Garden is now open — wrought iron conservatories, orangeries and garden structures, made to measure <i>marlagarden.co.uk →</i></span></a></div></div></div>
<main class="hm">
<div class="hm-band">{pic('4G7ehNKhVHuncDZwVOpNu8BKQ.jpg', 'deep-green-diabase-polished-surface', 'Polished Deep Green marble with white veining, quarried by our group and supplied, fabricated and installed in London', '100vw')}<div><h1>NATURAL STONE SUPPLIER, FABRICATOR &amp; INSTALLER IN LONDON</h1>
<p>25+ years of stone expertise — supplied, fabricated and installed for hotels, residences and commercial interiors worldwide.</p></div></div>
<section class="hm-feat v2"><div class="hm-h2"><h2>Featured Natural Stone Projects</h2><p>See our completed natural stone projects — bespoke marble bathrooms, kitchen worktops, feature walls and travertine flooring crafted and installed for refined homes, showrooms and commercial interiors across London and beyond.</p></div>
<div class="hm-projs">{''.join(proj(s) for s in feat)}</div><p class="sv-links c pjb"><a class="sv-all" href="/projects">All projects <span aria-hidden="true">→</span></a></p></section>
<section class="hm-serv v2"><div class="sv-head"><div><h2>Bespoke Natural Stone Services</h2><p>Supply, fabrication and installation under one roof, from a single worktop to a full hotel fit-out. Planning to use marble in your project? Read our guide to <a href="/guides/specialist-natural-stone-installation-london">marble installation in London</a>.</p></div></div>
<div class="sv-grid">{sv_html}</div><p class="sv-links c pjb"><a class="sv-all" href="/services">All services <span aria-hidden="true">→</span></a></p></section>
<div class="hm-green"><p>PLANNING A BESPOKE STONE PROJECT?</p><a class="hbtn" href="/contact">ENQUIRE NOW</a></div>
<section class="hm-split"><div class="img">{pic('FupGhf1QKwyv3VfZZuUIeV5JzMY.webp', 'vein-cut-grey-onyx-backlit-feature-wall', 'Vein-cut Grey Onyx backlit feature wall with black marble basin, London powder room', '(max-width:820px) 92vw, 593px')}</div>
<div class="txt"><p class="kick">Our approach</p><h2>From Our Own Quarry to Installation</h2>
<p>Marla Stone London is part of Tasca Stone Group, with more than 25 years in luxury residential, hotel and commercial stonework. Stone is sourced worldwide and from our group’s own quarries in Safranbolu, cut to size at our factory in Istanbul and in our UK workshop in Great Amwell, Hertfordshire, then installed in London by our own team.</p>
<ul><li>Own quarries since 2005: Deep Green Diabase, Grinette, Oreno Latte and Safran Rouge</li><li>182,400 m² certified annual cutting capacity in Istanbul, plus a UK workshop with bridge saw and 3-axis CNC</li><li>Installation led by our own UK team, from survey and templating to handover</li></ul>
<p class="sv-links"><a class="sv-all" href="/our-quarry">Visit our quarry <span aria-hidden="true">→</span></a><a class="sv-all" href="/projects">Our portfolio <span aria-hidden="true">→</span></a></p></div></section>
<section class="hm-banner b1">{pic('MpbGojx7kVH6aPMcALjxAZ4rNg.webp', 'crema-marfil-rosso-levanto-hotel-lobby-floor', 'Polished Crema Marfil marble flooring with Rosso Levanto inlay border for a hotel lobby and commercial hospitality interior in London', '100vw')}
<div class="c"><h2>HOSPITALITY &amp;<br>COMMERCIAL SPACES</h2><p>Natural stone surfaces for hotels, offices, lobbies and shared architectural spaces.</p><a class="hbtn" href="/projects/hotels-hospitality">OUR PORTFOLIO</a></div>
<p class="foot">Design-Led Stonework For Timeless Spaces</p></section>
<section class="hm-split two"><div class="img">{pic('mj9dgJbmsq6KeXVZBKCRngCnwU.webp', 'thassos-emperador-waterjet-mosaic-bathroom-floor', 'Classic bathroom with Thassos White and Emperador Light waterjet marble mosaic flooring, marble vanity top and bronze fittings in a London home', '(max-width:820px) 92vw, 622px')}</div>
<div class="txt"><p class="kick">Our commitment</p><h2>Bespoke Stone Surfaces for Every Project</h2>
<p>From marble worktops and splashbacks to bathrooms, gardens, fireplaces and commercial interiors, we help you choose the right natural stone with clear design direction, practical guidance and attention to detail.</p>
<a class="hbtn" href="/materials">EXPLORE MATERIALS</a></div></section>
<section class="hm-banner b2">{pic('jHruHpg3E0bQFfdhVztmilW8yY.webp', 'crema-marfil-marble-spa-jacuzzi-cladding', 'Spa and wellness jacuzzi with bespoke cut-to-size Crema Marfil marble cladding, Rosso Verona inlay detailing and mosaic tile lining in a London interior', '100vw')}
<div class="c"><h2>WELLNESS BATHROOMS, SPAS &amp; SAUNAS</h2><p>Create calm, design-led wellness spaces with natural stone surfaces for bathrooms, steam rooms, saunas, wet rooms and private spa areas.</p><a class="hbtn" href="/projects/spa-wellness">OUR PORTFOLIO</a></div>
<div class="bar"><a href="/services/bathroom-stone-projects-london">{pic('rosso-verona-asiago-swatch.jpg', 'rosso-verona-marble-swatch', 'Rosso Verona marble, used for the inlay detailing of this spa', '60px')}<b>Spa Bathrooms</b>Natural stone bathrooms →</a><a href="/projects/spa-wellness">{pic('rosso-verona-asiago-swatch.jpg', 'rosso-verona-marble-swatch', '', '60px')}<b>Steam Rooms &amp; Wet Rooms</b>Stone surfaces for water spaces →</a><a href="/projects/spa-wellness">{pic('rosso-verona-asiago-swatch.jpg', 'rosso-verona-marble-swatch', '', '60px')}<b>Saunas &amp; Wellness Areas</b>Warm materials for calm retreats →</a></div></section>
<div class="hm-strip mid"></div>
<section class="hm-proc">{pic('rCpQLw8Kgcdh1mu3lSmYVjEw2Q.webp', 'calacatta-marble-slab-cnc-cutting-workshop', 'Calacatta marble slab being cut to size with CNC stone cutting machinery in a London stone fabrication workshop', '100vw', cls='bgimg')}
<div class="in"><div class="l"><div class="p"><h2>OUR<br>PROCESS</h2><p>A design-led path from material choice to expert installation.</p></div><a class="hbtn" href="/contact">START YOUR PROJECT</a></div>
<div class="r">{''.join('<a href="/about-us"><span>%s</span><h3>%s</h3><p>%s</p></a>' % s for s in steps)}</div></div></section>
<div class="hm-white"><section class="hm-stocksec"><div class="hm-h"><h2>Slabs in stock now</h2><p><a href="/in-stock">Slabs ready to view at our Great Amwell workshop. Open a card for the full slab photos, sizes and quantity, or see all stock →</a></p></div>
<div class="hm-lots">{''.join(lot(r) for r in STOCK)}</div></section></div>
<section class="hm-guides v2"><h2>Natural Stone Guide for London Interiors</h2>
<p class="sub">Practical guidance on selecting, designing and installing natural stone in London interiors, from marble bathrooms to feature walls.</p><p class="sv-links c"><a class="sv-all" href="/guides">All natural stone guides <span aria-hidden="true">→</span></a></p><div class="g">{gt}</div></section></main>'''
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": "Marla Stone London", "url": SITE + "/"}
    for _old, _new in HOME_ALT.items():
        main = main.replace('alt="%s"' % E(_old), 'alt="%s"' % E(_new))
    write('/', shell('/', title, desc, main, cur='/', og_image=B.pic_url(FR + '2SolvVCvJ8ZWbsJFNppto0tdJDI.webp', 'home-hero-tundra-grey-marble-staircase-regents-crescent'), ld=[site, BUSINESS]))
    return '/'
