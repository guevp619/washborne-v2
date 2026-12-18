"""Vercel build for washborne.com, December 18, 2026, third publish.

Copies the live site exactly as it is, then swaps in the changed and new files from the GitHub master copy at
commit fa3cb43413c4aeb754293cdf2a1d8757208e2e52, and writes everything to dist/. The changes are fixes 1 to 4 from the site review:
  1. Every booking button and heading says "Book a call".
  2. On phones the intro, button and price line come before the demo, and the demo opens with its answer showing.
  3. The headline and share image say "Your AI works in-house", and the copy says "no client data" where it said
     "never" or "nothing".
  4. Same business day replies, a written handover, and logins with matter by matter access (FAQ, Packages and
     the security overview).

Safety: the build stops, and nothing is published, if any live file differs from the copy these changes were made
from, if any file from GitHub differs from the tested copy, or if any download fails.
"""
import hashlib
import os
import re
import shutil
import sys
import urllib.error
import urllib.request

BASE = 'https://www.washborne.com'
GH = 'https://raw.githubusercontent.com/guevp619/washborne-v2/fa3cb43413c4aeb754293cdf2a1d8757208e2e52/public/'
OUT = os.environ.get('WB_OUT', 'dist')

PAGES = {'index.html': '/', 'compare.html': '/compare', 'why-it-matters.html': '/why-it-matters',
         'security.html': '/security', 'privacy.html': '/privacy', 'terms.html': '/terms',
         '404.html': '/page-that-does-not-exist'}
EXTRA = ['robots.txt', 'sitemap.xml', 'favicon.svg', 'favicon.png', 'apple-touch-icon.png',
         'paul-guevara.webp', 'og-washborne-private-ai-v2.png', 'og-washborne-private-ai-v1.png']

# The live files as they were when the changes were made (the GitHub copy at commit 6f086d3).
EXPECTED = {
    '404.html': 'dea48a3eccc5ae4a193c6ccabdc8deb0804155e18ea1d97d9ed866803336db98',
    'compare.html': '96dc11e2abc1be4c9008b09a189cb884f6a574b84e5910ef85268d1c9f79f975',
    'index.html': 'fbb48117063befb300e9282490c8b35c57417cc13871047b917b6dd93e72b65c',
    'privacy.html': 'acd4cf5e2c394a7043d845ceaa655cfc57b200d8a89b50c7298e03c00b146bcf',
    'security.html': '1cd2c7e7c4591ceca738af7615c8d9e0ab4aea3139bdec124630999bb07319b3',
    'terms.html': 'e36f2d0d01451ffec40e83734a34b7e0edc293d8db3cafe02a2f74dddfc7d995',
    'why-it-matters.html': '737d44346644c2ba336486c567b692e90ccdde8cce8877ca065b158f8f1d0588',
    'assets/client-wb-20261217.css': '01b6e9d923e7d3528a4fb3a4ee0e8c8b31c5b2156ea0608c81234de641757f32',
    'assets/fixes-20261218.css': '88c647890a8e8feb87c788883d24165277225a8cb748645d4235ec603a3d097d',
    'assets/light-20261217d.css': '41574da43d6d8711104b525e3c7bb988e803af2014dec6a419bd742edfc58bdc',
    'assets/chat-demo-20261217c.js': 'ec4ca391c11773e170aa9075e8e343d9d58a5dfe440a64196c64e09008bdf772',
    'assets/client-DOa4l0hG.js': '008c1f5fa1333cbc8d8f9db9c3de1c0ff537bef625e926446e58b0a6d4394e6b',
    'sitemap.xml': '135876fb1c379b13bfc3618842618c55fc8bbca631ee0f68eb2b6dcb09d796b5',
}

# The changed and new files, as tested.
NEW = {
    'index.html': '07f006113b498b945a7e586170e5511bbdaed84e8fc9776fa0253854ba6723fa',
    'compare.html': 'ef8f962a5d9f4e0e97b7961737db63cc6b2e89ac2225c2ecacb7f9a781e5babe',
    'why-it-matters.html': '0920b1b8d579c4d39497797d5b70dae13c1499213f675187bb40e8bbaac29dbc',
    'security.html': '7533970b6261673f2e26ddb1b66eca81e663704aed6baa37415e9a6fcca91993',
    'privacy.html': 'fe46871fd8e3571d776c42f514b77c87b369be25babd396347f84419b4fea645',
    'terms.html': '5868ae2fb61884d7da5e52edf8747eb38535ad3012de95eecae5d9c7ca19aec8',
    '404.html': '897fd440aedcc58302992749baf2604d7881f5d7c60172951fc0c95f40cdd20a',
    'assets/hero-20261218.css': '4c020a38d8b7c40f5b4d988026c17d95af00ee6e7d2a81c45a63415cc3eb8895',
    'assets/chat-demo-20261218.js': '0240012e4e2ff7b36cbba03b489b99a12552215b4446d9762569938380179bbf',
    'og-washborne-private-ai-v3.png': 'cdba92fdba2caba287f11da605a1f41bc087ab7bde46369b979fd12bfa400359',
}


def fail(msg):
    print('BUILD STOPPED: ' + msg)
    sys.exit(1)


def fetch(url, allow_404=False):
    req = urllib.request.Request(url, headers={'User-Agent': 'washborne-build/1.2'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
    except urllib.error.HTTPError as e:
        if allow_404 and e.code == 404:
            data = e.read()
        else:
            fail('%s returned %s' % (url, e.code))
    if not data:
        fail('%s was empty' % url)
    return data


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    files = {}
    for name, path in PAGES.items():
        files[name] = fetch(BASE + path, allow_404=(name == '404.html'))
    assets = set()
    for name in PAGES:
        for ref in re.findall(r'(?:href|src|content)="((?:https://www\.washborne\.com)?/[^"#?]*)"', files[name].decode('utf-8')):
            ref = ref.replace('https://www.washborne.com', '').lstrip('/')
            if re.search(r'\.(css|js|png|svg|webp|woff2?|jpg|ico)$', ref):
                assets.add(ref)
    for css in sorted(a for a in assets if a.endswith('.css')):
        files[css] = fetch(BASE + '/' + css)
        for ref in re.findall(r'url\((/[^)"\']+)\)', files[css].decode('utf-8')):
            assets.add(ref.lstrip('/'))
    for name in sorted(assets) + EXTRA:
        if name not in files:
            files[name] = fetch(BASE + '/' + name)
    for name, digest in EXPECTED.items():
        if name not in files:
            fail('the live site no longer serves %s. Nothing was published.' % name)
        got = hashlib.sha256(files[name]).hexdigest()
        if got != digest:
            fail('the live %s changed since these edits were made (%s). Nothing was published.' % (name, got[:12]))
    print('  downloaded %d live files; they match the copy the edits were made from' % len(files))
    for name, digest in NEW.items():
        data = fetch(GH + name)
        if hashlib.sha256(data).hexdigest() != digest:
            fail('%s from GitHub does not match the tested copy. Nothing was published.' % name)
        files[name] = data
        print('  %s: from GitHub' % name)
    for name, data in files.items():
        dest = os.path.join(OUT, name)
        os.makedirs(os.path.dirname(dest) or '.', exist_ok=True)
        with open(dest, 'wb') as f:
            f.write(data)
    print('  wrote %d files to %s' % (len(files), OUT))


if __name__ == '__main__':
    main()
