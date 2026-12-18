"""Vercel build for washborne.com, December 18, 2026, second publish.

Copies the live site exactly as it is and writes it to dist/, with one change:
  - Case study: "on the computers inside" becomes "on a computer inside", and
    "ran on those computers" becomes "ran on that computer".
It also puts back og-washborne-private-ai-v1.png, the older share image, taken from the
GitHub master copy, so the live site matches that copy file for file.

Safety: the build stops, and nothing is published, if any live file differs from the copy
this change was tested on, if any download fails, or if the change does not apply exactly once.
"""
import hashlib
import os
import re
import shutil
import sys
import urllib.error
import urllib.request

BASE = 'https://www.washborne.com'
V1_URL = 'https://raw.githubusercontent.com/guevp619/washborne-v2/main/public/og-washborne-private-ai-v1.png'
V1_MD5 = '8bbe62b9596c3cb5dfd0750945e933e6'
LOCAL = os.environ.get('WB_LOCAL_DIR')  # local test: read the live copy from this folder
OUT = os.environ.get('WB_OUT', 'dist')

PAGES = {'index.html': '/', 'compare.html': '/compare', 'why-it-matters.html': '/why-it-matters',
         'security.html': '/security', 'privacy.html': '/privacy', 'terms.html': '/terms',
         '404.html': '/page-that-does-not-exist'}
EXTRA = ['robots.txt', 'sitemap.xml', 'favicon.svg', 'favicon.png', 'apple-touch-icon.png',
         'paul-guevara.webp', 'og-washborne-private-ai-v2.png']

EXPECTED = {
    'index.html': 'c3444848e9672a9668cd28e0490664df573eb6597cc90392a0b69f5070389626',
    'compare.html': '96dc11e2abc1be4c9008b09a189cb884f6a574b84e5910ef85268d1c9f79f975',
    'why-it-matters.html': '737d44346644c2ba336486c567b692e90ccdde8cce8877ca065b158f8f1d0588',
    'security.html': '1cd2c7e7c4591ceca738af7615c8d9e0ab4aea3139bdec124630999bb07319b3',
    'privacy.html': 'acd4cf5e2c394a7043d845ceaa655cfc57b200d8a89b50c7298e03c00b146bcf',
    'terms.html': 'e36f2d0d01451ffec40e83734a34b7e0edc293d8db3cafe02a2f74dddfc7d995',
    '404.html': 'dea48a3eccc5ae4a193c6ccabdc8deb0804155e18ea1d97d9ed866803336db98',
    'assets/client-wb-20261217.css': '01b6e9d923e7d3528a4fb3a4ee0e8c8b31c5b2156ea0608c81234de641757f32',
    'assets/light-20261217d.css': '41574da43d6d8711104b525e3c7bb988e803af2014dec6a419bd742edfc58bdc',
    'assets/fixes-20261218.css': '88c647890a8e8feb87c788883d24165277225a8cb748645d4235ec603a3d097d',
    'assets/client-DOa4l0hG.js': '008c1f5fa1333cbc8d8f9db9c3de1c0ff537bef625e926446e58b0a6d4394e6b',
    'assets/chat-demo-20261217c.js': 'ec4ca391c11773e170aa9075e8e343d9d58a5dfe440a64196c64e09008bdf772',
    'sitemap.xml': '135876fb1c379b13bfc3618842618c55fc8bbca631ee0f68eb2b6dcb09d796b5',
}

CHANGES = {'index.html': [
    ('Paul set up private AI on the computers inside Neal Rosenberg\u2019s boutique education law office in '
     'Manhattan. The models ran on those computers, and every answer',
     'Paul set up private AI on a computer inside Neal Rosenberg\u2019s boutique education law office in '
     'Manhattan. The models ran on that computer, and every answer'),
]}


def fail(msg):
    print('BUILD STOPPED: ' + msg)
    sys.exit(1)


def fetch(path, allow_404=False, url=None):
    if LOCAL:
        name = {v: k for k, v in PAGES.items()}.get(path, path.lstrip('/'))
        with open(os.path.join(LOCAL, name), 'rb') as f:
            return f.read()
    req = urllib.request.Request(url or BASE + path, headers={'User-Agent': 'washborne-build/1.1'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
    except urllib.error.HTTPError as e:
        if allow_404 and e.code == 404:
            data = e.read()
        else:
            fail('%s returned %s' % (url or path, e.code))
    if not data:
        fail('%s was empty' % (url or path))
    return data


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    files = {}
    for name, path in PAGES.items():
        files[name] = fetch(path, allow_404=(name == '404.html'))
    assets = set()
    for name in PAGES:
        for ref in re.findall(r'(?:href|src|content)="((?:https://www\.washborne\.com)?/[^"#?]*)"', files[name].decode('utf-8')):
            ref = ref.replace('https://www.washborne.com', '').lstrip('/')
            if re.search(r'\.(css|js|png|svg|webp|woff2?|jpg|ico)$', ref):
                assets.add(ref)
    for css in sorted(a for a in assets if a.endswith('.css')):
        files[css] = fetch('/' + css)
        for ref in re.findall(r'url\((/[^)"\']+)\)', files[css].decode('utf-8')):
            assets.add(ref.lstrip('/'))
    for name in sorted(assets) + EXTRA:
        if name not in files:
            files[name] = fetch('/' + name)
    for name, digest in EXPECTED.items():
        got = hashlib.sha256(files[name]).hexdigest()
        if got != digest:
            fail('the live %s changed since this edit was tested (%s). Nothing was published.' % (name, got[:12]))
    v1 = fetch('/og-washborne-private-ai-v1.png', url=V1_URL)
    if hashlib.md5(v1).hexdigest() != V1_MD5:
        fail('og-washborne-private-ai-v1.png from GitHub did not match')
    files['og-washborne-private-ai-v1.png'] = v1
    print('  downloaded %d files; the live files match the tested copy' % len(files))
    for name, changes in CHANGES.items():
        html = files[name].decode('utf-8')
        for old, new in changes:
            if html.count(old) != 1:
                fail('%s: expected to find the text once, found it %d times' % (name, html.count(old)))
            html = html.replace(old, new)
        files[name] = html.encode('utf-8')
        print('  %s: changed' % name)
    for name, data in files.items():
        dest = os.path.join(OUT, name)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, 'wb') as f:
            f.write(data)
    print('  wrote %d files to %s' % (len(files), OUT))


if __name__ == '__main__':
    main()
