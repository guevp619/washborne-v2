"""Vercel build for washborne.com, December 21, 2026, sixteenth publish: sales review. Preview first; production only after Paul approves.

Downloads every file in public/ from the GitHub master copy (guevp619/washborne-v2) at commit 19f085770356b3cb58271f7a79a74cbc66169c2b
(branch sixteenth-publish-sales-review), checks each one against the tested copy, and writes them to dist/. Built on the fifteenth
publish (installation fee wording). Changes: index.html, case-study.html, pricing.html, compare.html and the new assets/sales-20261221.css, plus the Mac FAQ, Windows option and the round two sales edits; booking labels on every page; round three adds /faq and the break-even calculator.
Stops, and nothing is published, if any download fails or any file differs.
"""
import hashlib, os, shutil, sys, urllib.error, urllib.request

GH = 'https://raw.githubusercontent.com/guevp619/washborne-v2/19f085770356b3cb58271f7a79a74cbc66169c2b/public/'
OUT = os.environ.get('WB_OUT', 'dist')
FILES = {
 "404.html": "0e53131c5eb2fa49514d690d4d1e87badda97258c9075b546bf235c3067e583b",
 "apple-touch-icon.png": "645efaf78bed4a87b773697afc447dd2381787332b8fe589064e799cde70150d",
 "assets/breakeven-20261221.js": "77bee7209ecc101b27777fcebf7aee214b0290de363f1ad80e8e408a65be1160",
 "assets/chat-demo-20261217c.js": "ec4ca391c11773e170aa9075e8e343d9d58a5dfe440a64196c64e09008bdf772",
 "assets/chat-demo-20261218.js": "0240012e4e2ff7b36cbba03b489b99a12552215b4446d9762569938380179bbf",
 "assets/chat-demo-20261219.js": "7d063c068c1b0613d606096087e9d55e8158b1f1374821c25a49a5661f5ae2be",
 "assets/chat-demo-20261220.js": "a2dca25d0dd0eea3f90484edd09245afb5397488c4fa304a456c1f47552c23bb",
 "assets/client-DOa4l0hG.js": "008c1f5fa1333cbc8d8f9db9c3de1c0ff537bef625e926446e58b0a6d4394e6b",
 "assets/client-wb-20261217.css": "01b6e9d923e7d3528a4fb3a4ee0e8c8b31c5b2156ea0608c81234de641757f32",
 "assets/demo-20261219.css": "ab82d893ed80732f3edb8179107b19a889e3001c2f558296eab55a215a00250b",
 "assets/fixes-20261218.css": "88c647890a8e8feb87c788883d24165277225a8cb748645d4235ec603a3d097d",
 "assets/fonts/ibm-plex-mono-latin-400-normal.woff": "57650dc92f3665d38e6090ee3bd94d083add53a2e8f54eb7d7c89bad63b2c578",
 "assets/fonts/ibm-plex-mono-latin-400-normal.woff2": "7ced53420784c93cecccb7c27237594f0e41e5a7990581565f0aef8eda9e9d2f",
 "assets/fonts/ibm-plex-mono-latin-500-normal.woff": "5a90daec44ba4c0fe4577115fcfcd480a4fee8c9f19945db8fca7d11217d9ce6",
 "assets/fonts/ibm-plex-mono-latin-500-normal.woff2": "6e618344335cc436ffd25deba4f4cb5a60ca6c3a4832e67f236ca43922f74eea",
 "assets/fonts/inter-cyrillic-ext-wght-normal.woff2": "3dbdfc81234bd786067d769931f1d0906c68d28680f642b5a3f2de7b46abb0fe",
 "assets/fonts/inter-cyrillic-wght-normal.woff2": "1edcfd00add24ab7d3d5615c581ebcfcb05f18490679092d25ed39551dba086c",
 "assets/fonts/inter-greek-ext-wght-normal.woff2": "9f4d457df581f97116a801ebbb317f42fd18c15362ac63622dcd783d757de798",
 "assets/fonts/inter-greek-wght-normal.woff2": "3200c2fa36ae1ea9bf3090889e9c3fb97cab4422df551400eb46c2dca3c93ae3",
 "assets/fonts/inter-latin-ext-wght-normal.woff2": "8bfb02595f5ea5b0869793008207c2b3cd9f8bebb4760c53f761c23c5d80b110",
 "assets/fonts/inter-latin-wght-normal.woff2": "7607354f1c7c3affaa83d5efbc70b35528d5f4a9d2976f5537c21a5ffc9caa90",
 "assets/fonts/inter-vietnamese-wght-normal.woff2": "b3d4ae8f6a279afbc6693def1554dfdd725aa35e3fef0ded09e227c644a858be",
 "assets/fonts/newsreader-latin-ext-wght-normal.woff2": "ac6fa9ed533278f4c8fd3ae44a1fc78c7df736040237ab86fc1160d020af0af2",
 "assets/fonts/newsreader-latin-wght-normal.woff2": "62981321d9a3cc7a61a73792729043703fd6112da86e8ec848bb57f088578757",
 "assets/fonts/newsreader-vietnamese-wght-normal.woff2": "f0dcc9795666850cc4cd8d50d55c44d48d9103cc86f552b4a12f0793eb915840",
 "assets/hero-20261218.css": "4c020a38d8b7c40f5b4d988026c17d95af00ee6e7d2a81c45a63415cc3eb8895",
 "assets/light-20261217d.css": "41574da43d6d8711104b525e3c7bb988e803af2014dec6a419bd742edfc58bdc",
 "assets/night-20261219.css": "4310c2ebe962071c997c49811a50ffad9d8cd77118e8ec48e95b496863d47500",
 "assets/phone-20261218.css": "cf55631fcbf62d5dcbd144d2a17330b07c60b3050e16237f61e780ee2847ce78",
 "assets/review-20261218.css": "7116b8db9dfcc0688830eda8530f560f81f2ce2d57f8ebb6f5d46730c0f01987",
 "assets/sales-20261221.css": "06810c069b8a8b4c3ae1a46fbc258a8e71f10862a1983ec9e50a3e58103320aa",
 "case-study.html": "68ed154a7f86db5d6415bd87a639018b020c5a6d38dd4f3b780f836cd990d2c8",
 "compare.html": "07be5d5f9326e3150baa5b8020dff950e97135d3b2e0292a797efaabb5586bea",
 "faq.html": "5d7610ba55bad478a483498b20e64877acdf51e99d9eb0205ce062008e990032",
 "favicon.png": "e0831f3ec9bfb93a16e83f6ac355bf6af8e7d02b3744c6f7b16f26ff7b6391e2",
 "favicon.svg": "d4b37c13a64e0739692ccd8a7e02fa202aeba9b8e0e0e22639899813cacbda5b",
 "index.html": "0b59118e03547ef48c32b16f1fb404c5736161f78396f33cb193189449ccc5a1",
 "og-washborne-private-ai-v1.png": "9b6a973b95afe2af61babc7f93990beafd909fab4da04e5cd3eee01025abb8b8",
 "og-washborne-private-ai-v2.png": "7222ae1b1fd42de6a810c7f0e33af1278d454cafaf7f70f3ecceae1de0f33912",
 "og-washborne-private-ai-v3.png": "cdba92fdba2caba287f11da605a1f41bc087ab7bde46369b979fd12bfa400359",
 "og-washborne-private-ai-v4.png": "6a7b3f959db0bedee6752f776d3cd2c14a55251e067f4709feef83ed436a660a",
 "paul-guevara.webp": "7af4dc19a307a4bd5e6b5f902d6ebc267d79449808d977f752edc262a2053fc8",
 "pricing.html": "d675b283b2bdf39fb2483d017d26c2e60a8306f22aa4c5867a68ae513ec5a8ef",
 "privacy.html": "2ed384d03e83c6e61d06a45e63926b1a653044366749e3ace01a80a2eeeb835b",
 "robots.txt": "9e76a7929f4db7ae6be878e68b2038e2457a1a1c634577d501b8bbce48487363",
 "security.html": "4cf97b0f2e3c39bdb1ee3cc1be1485414165efbc6740e679f609b98cbde0eaf0",
 "sitemap.xml": "0d0526d3c86e62795a3cc727fa928590a73d34fb77b590133b588d5a9538ffb9",
 "terms.html": "cde288e912d858281b042983d9bc341afd9a54f31fbcdda1b35bbb91c02d9b19",
 "why-it-matters.html": "a0c8d800df839dc156b9a3ad57bc80e137f7bca997b2c032a1070b51558cd9c5"
}


def fail(msg):
    print('BUILD STOPPED: ' + msg)
    sys.exit(1)


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    for name, digest in sorted(FILES.items()):
        url = GH + urllib.request.quote(name)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'washborne-build/2.0'}), timeout=60) as r:
                data = r.read()
        except urllib.error.URLError as e:
            fail('%s: %s' % (url, e))
        if hashlib.sha256(data).hexdigest() != digest:
            fail('%s from GitHub does not match the tested copy. Nothing was published.' % name)
        dest = os.path.join(OUT, name)
        os.makedirs(os.path.dirname(dest) or '.', exist_ok=True)
        with open(dest, 'wb') as f:
            f.write(data)
    print('  wrote %d files to %s, all matching the tested copy' % (len(FILES), OUT))


if __name__ == '__main__':
    main()
