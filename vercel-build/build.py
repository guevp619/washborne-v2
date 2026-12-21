"""Vercel build for washborne.com, December 21, 2026, fourteenth publish: Pilot price and consumer AI risks. Preview first; production only after Paul approves.

Downloads every file in public/ from the GitHub master copy (guevp619/washborne-v2) at commit b096fcb9eb4aa04d4016e4c0eda47c4a1bb87092
(branch fourteenth-publish-price-and-risks), checks each one against the tested copy, and writes them to dist/. Built on the
thirteenth publish (pricing page, menu and booking tags). Changes from it: restores the firm-buys-hardware changes from the
earlier thirteenth publish (branch thirteenth-publish-firm-buys-hardware), which the pricing page publish overwrote: Pilot
$5,500 installation, $6,500 to start, the firm buys the Mac directly from Apple, M5 Max 64GB 1TB spec with M5 Ultra 96GB
upgrade, footer, terms and security wording. The /pricing page now matches. New homepage section after the hero: three
consumer AI cases (NYT v. OpenAI logs, Heppner, Mata v. Avianca) and what private AI changes. Why it matters adds discovery,
Mata v. Avianca, open-weight models, what private AI does not change, and four sources.
Stops, and nothing is published, if any download fails or any file differs.
"""
import hashlib, os, shutil, sys, urllib.error, urllib.request

GH = 'https://raw.githubusercontent.com/guevp619/washborne-v2/b096fcb9eb4aa04d4016e4c0eda47c4a1bb87092/public/'
OUT = os.environ.get('WB_OUT', 'dist')
FILES = {
 "404.html": "c2d7211c6c4502a9d4d989599e5b5d7bff1450ea15c69bf3d9c9a7124b074681",
 "apple-touch-icon.png": "645efaf78bed4a87b773697afc447dd2381787332b8fe589064e799cde70150d",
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
 "case-study.html": "ff9b2e041c8c3967a4e4e6875f9a02ce3160ae43b93f3ceee2e2d8af61fc29f3",
 "compare.html": "32e632594d7369af4de513ac9aacbd063d80e33c9d8e1b35aa704e0492b07575",
 "favicon.png": "e0831f3ec9bfb93a16e83f6ac355bf6af8e7d02b3744c6f7b16f26ff7b6391e2",
 "favicon.svg": "d4b37c13a64e0739692ccd8a7e02fa202aeba9b8e0e0e22639899813cacbda5b",
 "index.html": "fac6c7f8a31dad30aa2389797fbdc650319e37a4bb788ea3a55b5a00c3359c88",
 "og-washborne-private-ai-v1.png": "9b6a973b95afe2af61babc7f93990beafd909fab4da04e5cd3eee01025abb8b8",
 "og-washborne-private-ai-v2.png": "7222ae1b1fd42de6a810c7f0e33af1278d454cafaf7f70f3ecceae1de0f33912",
 "og-washborne-private-ai-v3.png": "cdba92fdba2caba287f11da605a1f41bc087ab7bde46369b979fd12bfa400359",
 "og-washborne-private-ai-v4.png": "6a7b3f959db0bedee6752f776d3cd2c14a55251e067f4709feef83ed436a660a",
 "paul-guevara.webp": "7af4dc19a307a4bd5e6b5f902d6ebc267d79449808d977f752edc262a2053fc8",
 "pricing.html": "9e17de003b5dfca042e7480052aeb06a7bdc677322ed7be7304ef22ea7890ff6",
 "privacy.html": "cd22b73d139448aae99ef1d70327746d8c9495a65a02f18723d19bbe4dd9bd9a",
 "robots.txt": "9e76a7929f4db7ae6be878e68b2038e2457a1a1c634577d501b8bbce48487363",
 "security.html": "1fd78ab38e64ce87b50692cd620668ae12060618b4e19412e0ab5674d6d7a796",
 "sitemap.xml": "5cdb9ab54bb1f9c126e10e5983b0606cea28294fd165a0d69312c8e2e7fd70dd",
 "terms.html": "cb49e6d527c89715c254ed1659d0c931c598d79e6e87fbc78a8802ce730f38c3",
 "why-it-matters.html": "4355d101b7f0a3d13b3c01034eaac5e17c810f2aca8675c9f4a47e7d665b6c44"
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
