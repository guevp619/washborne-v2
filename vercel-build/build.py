"""Vercel build for washborne.com, December 18, 2026.

Copies the live site exactly as it is, then makes these changes and writes everything to dist/:
  - Whole Firm support: from $1,000 a month (was from $1,500).
  - Pilot: adds "Optional extra memory for large files, billed at cost".
  - Hero text: search in seconds, long files in minutes.
  - FAQ "Who is Washborne for?": names insurance defense firms.
  - Phones: a short "Book a call" button in the header, larger tap targets, the comparison table as
    stacked cards, no doubled lines (new stylesheet assets/fixes-20261218.css on every page).
  - Sitemap dates.

Safety: the build stops, and nothing is published, if any live page differs from the copy these
changes were tested on, if any file fails to download, or if any change does not apply exactly once.
"""
import hashlib
import os
import re
import shutil
import sys
import urllib.error
import urllib.request

BASE = 'https://www.washborne.com'
LOCAL = os.environ.get('WB_LOCAL_DIR')  # local test: read the live copy from this folder
OUT = os.environ.get('WB_OUT', 'dist')
HERE = os.path.dirname(os.path.abspath(__file__))
FIXES_CSS = 'assets/fixes-20261218.css'
TODAY = '2026-12-18'

PAGES = {'index.html': '/', 'compare.html': '/compare', 'why-it-matters.html': '/why-it-matters',
         'security.html': '/security', 'privacy.html': '/privacy', 'terms.html': '/terms',
         '404.html': '/page-that-does-not-exist'}
EXTRA = ['robots.txt', 'favicon.svg', 'favicon.png', 'apple-touch-icon.png', 'paul-guevara.webp',
         'og-washborne-private-ai-v2.png']

# The live files these changes were written and tested against.
EXPECTED = {
    'index.html': '8988e925b7d1c3babb771bd0aae6be562a5a3f698638d74e986511d0cf21dd5b',
    'compare.html': '5fcaaa609b34bd6ba694e6568b588c62a140c2e7dfa375b78fcc4c6720747663',
    'why-it-matters.html': '7ed8f685bfc60137476f508841179ac3b97b1220d257606c15d3685dfcfbac6b',
    'security.html': '20a961f915667707ab7a044e84ceb25f72ebd989df7970c33a7052cd60b1c726',
    'privacy.html': '8c26b0a9792d0afaaa804245604385f373b9f459b94f6df431343c521384d364',
    'terms.html': '025a2ef4fad1f9952736ff1d92e4da86d33e7aa86b2c9cd502d807dcea16f76f',
    '404.html': '55fd582f2be2a49cde4eeb5311a862ddf99aa047ad80df8fa8a06cfa9461881d',
    'assets/client-wb-20261217.css': '01b6e9d923e7d3528a4fb3a4ee0e8c8b31c5b2156ea0608c81234de641757f32',
    'assets/light-20261217d.css': '41574da43d6d8711104b525e3c7bb988e803af2014dec6a419bd742edfc58bdc',
    'assets/client-DOa4l0hG.js': '008c1f5fa1333cbc8d8f9db9c3de1c0ff537bef625e926446e58b0a6d4394e6b',
    'assets/chat-demo-20261217c.js': 'ec4ca391c11773e170aa9075e8e343d9d58a5dfe440a64196c64e09008bdf772',
}

LIGHT_LINK = '<link rel="stylesheet" href="/assets/light-20261217d.css" />'
FIXES_LINK = '<link rel="stylesheet" href="/%s" />' % FIXES_CSS
HDR_CTA = ('<div class="flex items-center gap-3"><a href="/#contact" class="btn-primary hidden !px-4 !py-2.5 '
           '!text-[14px] sm:inline-flex">Book a Walkthrough</a>')
HDR_CTA_NEW = ('<div class="flex items-center gap-3"><a href="/#contact" class="btn-primary hdr-cta-sm">Book a call</a>'
               '<a href="/#contact" class="btn-primary hidden !px-4 !py-2.5 !text-[14px] sm:inline-flex">'
               'Book a Walkthrough</a>')

EVERY_PAGE = [(LIGHT_LINK, LIGHT_LINK + FIXES_LINK), (HDR_CTA, HDR_CTA_NEW)]

PAGE_CHANGES = {
    'index.html': [
        ('<span class="text-brass">from $1,500 a month</span>',
         '<span class="text-brass">from $1,000 a month</span>'),
        ('<li>An Apple Mac Studio computer, yours to keep</li>',
         '<li>An Apple Mac Studio computer, yours to keep</li>'
         '<li>Optional extra memory for large files, billed at cost</li>'),
        ('Your team can draft, summarize and search your own files in seconds, and client information never '
         'goes to ChatGPT or any other outside AI service.',
         'Your team can search your own files in seconds, and draft or summarize even long files in minutes. '
         'Client information never goes to ChatGPT or any other outside AI service.'),
        ('without handing that information to another company. If you already work with an IT company',
         'without handing that information to another company. That includes insurance defense firms '
         'working through claim files, medical records and deposition transcripts. If you already work '
         'with an IT company'),
    ],
    'compare.html': [
        ('<p class="mt-3 text-[13px] text-muted lg:hidden" aria-hidden="true">Scroll sideways',
         '<p class="cmp-hint mt-3 text-[13px] text-muted lg:hidden" aria-hidden="true">Scroll sideways'),
    ],
}

SITEMAP_PATHS = ['/', '/why-it-matters', '/compare', '/security', '/privacy', '/terms']


def fail(msg):
    print('BUILD STOPPED: ' + msg)
    sys.exit(1)


def fetch(path, allow_404=False):
    if LOCAL:
        name = {v: k for k, v in PAGES.items()}.get(path, path.lstrip('/'))
        with open(os.path.join(LOCAL, name), 'rb') as f:
            return f.read()
    req = urllib.request.Request(BASE + path, headers={'User-Agent': 'washborne-build/1.0'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
    except urllib.error.HTTPError as e:
        if allow_404 and e.code == 404:
            data = e.read()
        else:
            fail('%s returned %s' % (path, e.code))
    if not data:
        fail('%s was empty' % path)
    return data


def change(text, old, new, where):
    n = text.count(old)
    if n != 1:
        fail('%s: expected to find this once, found it %d times: %s' % (where, n, old[:90]))
    return text.replace(old, new)


def label_table(html):
    """Adds row and cell roles and a data-label on each answer cell, so the table can show as cards on phones."""
    start, end = html.find('<table'), html.find('</table>')
    if start < 0 or end < 0 or html.count('<table') != 1:
        fail('compare.html: comparison table not found exactly once')
    t = html[start:end]
    labels = re.findall(r'<th scope="col"[^>]*>(.*?)</th>', t)
    labels = [re.sub(r'<[^>]+>', '', x) for x in labels][1:]
    if labels != ['Washborne, in your office', 'Consumer AI (ChatGPT, Claude)',
                  'Legal AI services (such as Harvey, CoCounsel)']:
        fail('compare.html: unexpected column headings %r' % labels)
    rows = t.count('<th scope="row"')
    cells = t.count('<td ')
    if rows < 1 or cells != rows * 3:
        fail('compare.html: %d rows but %d cells' % (rows, cells))
    t = t.replace('<table class="cmp', '<table role="table" class="cmp', 1)
    t = t.replace('<thead>', '<thead role="rowgroup">').replace('<tbody>', '<tbody role="rowgroup">')
    t = t.replace('<tr class=', '<tr role="row" class=')
    t = t.replace('<th scope="col"', '<th role="columnheader" scope="col"')
    t = t.replace('<th scope="row"', '<th role="rowheader" scope="row"')
    i = [0]

    def cell(_m):
        lab = labels[i[0] % 3]
        i[0] += 1
        return '<td role="cell" data-label="%s" ' % lab
    t = re.sub(r'<td ', cell, t)
    print('  compare.html: labeled %d rows, %d cells' % (rows, cells))
    return html[:start] + t + html[end:]


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, 'assets', 'fonts'))
    texts = {}
    for name, path in PAGES.items():
        texts[name] = fetch(path, allow_404=(name == '404.html'))
    assets = set()
    for name, data in texts.items():
        html = data.decode('utf-8')
        for ref in re.findall(r'(?:href|src|content)="((?:https://www\.washborne\.com)?/[^"#?]*)"', html):
            ref = ref.replace('https://www.washborne.com', '')
            if re.search(r'\.(css|js|png|svg|webp|woff2?|jpg|ico)$', ref):
                assets.add(ref.lstrip('/'))
    for css in [a for a in sorted(assets) if a.endswith('.css')]:
        texts[css] = fetch('/' + css)
        for ref in re.findall(r'url\((/[^)"\']+)\)', texts[css].decode('utf-8')):
            assets.add(ref.lstrip('/'))
    for name in sorted(assets) + EXTRA:
        if name not in texts:
            texts[name] = fetch('/' + name)
    for name, digest in EXPECTED.items():
        got = hashlib.sha256(texts[name]).hexdigest()
        if got != digest:
            fail('the live %s changed since these edits were tested (%s). Nothing was published.' % (name, got[:12]))
    print('  downloaded %d files; the live pages match the tested copy' % len(texts))

    for name in PAGES:
        html = texts[name].decode('utf-8')
        for old, new in EVERY_PAGE + PAGE_CHANGES.get(name, []):
            html = change(html, old, new, name)
        if name == 'compare.html':
            html = label_table(html)
        if '\u2014' in html or '\u2013' in html:
            fail('%s contains a long dash' % name)
        texts[name] = html.encode('utf-8')
        print('  %s: changed' % name)

    with open(os.path.join(HERE, FIXES_CSS), 'rb') as f:
        texts[FIXES_CSS] = f.read()
    urls = ''.join('  <url><loc>https://www.washborne.com%s</loc><lastmod>%s</lastmod></url>\n' % (p, TODAY)
                   for p in SITEMAP_PATHS)
    texts['sitemap.xml'] = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/'
                            'schemas/sitemap/0.9">\n%s</urlset>\n' % urls).encode('utf-8')

    for name, data in texts.items():
        dest = os.path.join(OUT, name)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, 'wb') as f:
            f.write(data)
    print('  wrote %d files to %s' % (len(texts), OUT))


if __name__ == '__main__':
    main()
