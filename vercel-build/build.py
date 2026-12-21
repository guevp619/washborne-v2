"""Vercel build for washborne.com, December 21, 2026, eighteenth publish: navy first page on phones. Preview first; production only after Paul approves.

Downloads every file in public/ from the GitHub master copy (guevp619/washborne-v2) at commit 621113891bd1444b6a1459c41703f64c6de303ca
(branch eighteenth-publish-dark-first-page), checks each one against the tested copy, and writes them to dist/.
Built on the seventeenth publish. Changes: assets/dark-20261221.css on every page, assets/cards-20261221.js and six cards in index.html.
Stops, and nothing is published, if any download fails or any file differs.
"""
import hashlib, os, shutil, sys, urllib.error, urllib.request

GH = 'https://raw.githubusercontent.com/guevp619/washborne-v2/621113891bd1444b6a1459c41703f64c6de303ca/public/'
OUT = os.environ.get('WB_OUT', 'dist')
FILES = {
 "404.html": "63c9ec747c038f6e8849fcd71d55152e18db65f847a4125cca668f4395f2e08d",
 "apple-touch-icon.png": "645efaf78bed4a87b773697afc447dd2381787332b8fe589064e799cde70150d",
 "assets/cards-20261221.js": "9c22d7bda2ceaa86641e84c87587743732b9909e488a9f01d52b9ddaca5d5f7e",
 "assets/chat-demo-20261217c.js": "ec4ca391c11773e170aa9075e8e343d9d58a5dfe440a64196c64e09008bdf772",
 "assets/chat-demo-20261218.js": "0240012e4e2ff7b36cbba03b489b99a12552215b4446d9762569938380179bbf",
 "assets/chat-demo-20261219.js": "7d063c068c1b0613d606096087e9d55e8158b1f1374821c25a49a5661f5ae2be",
 "assets/chat-demo-20261220.js": "a2dca25d0dd0eea3f90484edd09245afb5397488c4fa304a456c1f47552c23bb",
 "assets/chat-demo-20261221.js": "0684189dfbe1aaa41ed14013d2608792d81573b3adfb22ac4db8ab2cf051cc9a",
 "assets/client-DOa4l0hG.js": "008c1f5fa1333cbc8d8f9db9c3de1c0ff537bef625e926446e58b0a6d4394e6b",
 "assets/client-wb-20261217.css": "01b6e9d923e7d3528a4fb3a4ee0e8c8b31c5b2156ea0608c81234de641757f32",
 "assets/dark-20261221.css": "63355ad31d4f911f7d8355979b2bdf4f5254df0bf4b9f44ef4e7c575b46ae42b",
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
 "assets/mobile-20261221.css": "63246b35d7d37961ee7178bbdc1ef416a691c388c7d81512cafd69997afd257b",
 "assets/night-20261219.css": "4310c2ebe962071c997c49811a50ffad9d8cd77118e8ec48e95b496863d47500",
 "assets/phone-20261218.css": "cf55631fcbf62d5dcbd144d2a17330b07c60b3050e16237f61e780ee2847ce78",
 "assets/review-20261218.css": "7116b8db9dfcc0688830eda8530f560f81f2ce2d57f8ebb6f5d46730c0f01987",
 "assets/sales-20261221.css": "04a82c41fe8fd1ebc19355efd517a406fee60bcd3cf655ac7ed138dd68154d4e",
 "case-study.html": "7b84baf65447f38993935ef165628206194c6da329e214522d1fd321c0ae692f",
 "compare.html": "780d30284a8b4a9ef8c35ca48ee481e76f29f2d2bc969fcf2be271cdd134ba0f",
 "faq.html": "6d8956cb2ca1ca92bb32acfb5c529a3d8bd7da5beb6278a4ba36628a10e0f814",
 "favicon.png": "e0831f3ec9bfb93a16e83f6ac355bf6af8e7d02b3744c6f7b16f26ff7b6391e2",
 "favicon.svg": "d4b37c13a64e0739692ccd8a7e02fa202aeba9b8e0e0e22639899813cacbda5b",
 "index.html": "243de81f4806635601449fcd5a009ce4435273ec57db06a1ef202b0ff3b4e32b",
 "og-washborne-private-ai-v1.png": "9b6a973b95afe2af61babc7f93990beafd909fab4da04e5cd3eee01025abb8b8",
 "og-washborne-private-ai-v2.png": "7222ae1b1fd42de6a810c7f0e33af1278d454cafaf7f70f3ecceae1de0f33912",
 "og-washborne-private-ai-v3.png": "cdba92fdba2caba287f11da605a1f41bc087ab7bde46369b979fd12bfa400359",
 "og-washborne-private-ai-v4.png": "6a7b3f959db0bedee6752f776d3cd2c14a55251e067f4709feef83ed436a660a",
 "paul-guevara.webp": "7af4dc19a307a4bd5e6b5f902d6ebc267d79449808d977f752edc262a2053fc8",
 "pricing.html": "76a2b727c1a6a89cb87fea4ebfce82d3ee0198f7d3eb73261a3cebb5460535fb",
 "privacy.html": "3634f5c009abd7d16c2bfdc85dbd0effeb97be699ae2d7ad0805661a89540416",
 "robots.txt": "9e76a7929f4db7ae6be878e68b2038e2457a1a1c634577d501b8bbce48487363",
 "security.html": "14125bff9543e2765a9afc3b0787f266e1acfcf0402bf7ce2766e8bdc9e9cbbf",
 "sitemap.xml": "0d0526d3c86e62795a3cc727fa928590a73d34fb77b590133b588d5a9538ffb9",
 "terms.html": "aa78b5d33a093b2e9f629835e46d3066612afe1e73a54a61623b5daadad681d3",
 "why-it-matters.html": "9e0c43d6914f3522f6e2da9decf4747eadaa65e20ef6398c289f3ba16e06e55b"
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
