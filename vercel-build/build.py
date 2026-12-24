"""Vercel build for washborne.com, December 24, 2026, twentieth publish: contact form removed. Preview first; production only after Paul approves.

Downloads every file in public/ from the GitHub master copy (guevp619/washborne-v2) at commit 28f65a72c2e2becc97233a7276bde8decae8896f
(branch twentieth-publish-remove-contact-form), checks each one against the tested copy, and writes them to dist/.
Stops, and nothing is published, if any download fails or any file differs.
"""
import hashlib, os, shutil, sys, urllib.error, urllib.request

GH = 'https://raw.githubusercontent.com/guevp619/washborne-v2/28f65a72c2e2becc97233a7276bde8decae8896f/public/'
OUT = os.environ.get('WB_OUT', 'dist')
FILES = {
 "404.html": "4e82390e45e7abd93574b646f482895a46b6ce7893b93a2db5ebdc70de3fdd48",
 "apple-touch-icon-navy.png": "d817fce511093fdfdd5d3b54f982eba3bf162b7e613279e89de508f114c80735",
 "apple-touch-icon.png": "645efaf78bed4a87b773697afc447dd2381787332b8fe589064e799cde70150d",
 "assets/brand-20261221.css": "fd06d7b6beb35a634e934ac284fcd6343a281ea2fea8db54df8cfeae6bcb2af1",
 "assets/cards-20261221.js": "b9a4f0478c1fdaf03206a4713869420550633ca6387712dae4b20546eae700fa",
 "assets/chat-demo-20261217c.js": "ec4ca391c11773e170aa9075e8e343d9d58a5dfe440a64196c64e09008bdf772",
 "assets/chat-demo-20261218.js": "0240012e4e2ff7b36cbba03b489b99a12552215b4446d9762569938380179bbf",
 "assets/chat-demo-20261219.js": "7d063c068c1b0613d606096087e9d55e8158b1f1374821c25a49a5661f5ae2be",
 "assets/chat-demo-20261220.js": "a2dca25d0dd0eea3f90484edd09245afb5397488c4fa304a456c1f47552c23bb",
 "assets/chat-demo-20261221.js": "0684189dfbe1aaa41ed14013d2608792d81573b3adfb22ac4db8ab2cf051cc9a",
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
 "assets/mobile-20261221.css": "63246b35d7d37961ee7178bbdc1ef416a691c388c7d81512cafd69997afd257b",
 "assets/night-20261219.css": "4310c2ebe962071c997c49811a50ffad9d8cd77118e8ec48e95b496863d47500",
 "assets/phone-20261218.css": "cf55631fcbf62d5dcbd144d2a17330b07c60b3050e16237f61e780ee2847ce78",
 "assets/review-20261218.css": "7116b8db9dfcc0688830eda8530f560f81f2ce2d57f8ebb6f5d46730c0f01987",
 "assets/sales-20261221.css": "04a82c41fe8fd1ebc19355efd517a406fee60bcd3cf655ac7ed138dd68154d4e",
 "case-study.html": "775e9b2d52a52e674093fffa4227fe26fa109909d6c221e61b668e650710aba5",
 "compare.html": "f30acb948fa7c7f63ed935781685b4914abc09f60b5e8834b9fcf7ee35a8cce6",
 "faq.html": "4eefc12686a40917f5c3412b9707acbb0ac22dc1e09142a0a3396d0442bb472c",
 "favicon-navy.png": "9c0e514045d1d5ba9f27954f88030c65e14e9761f4584078baa6bb7e63553328",
 "favicon-navy.svg": "7127880d2152ba65287fdea57eac504c81f82d6b0f41e4d590a9596b0beb4ecc",
 "favicon.png": "e0831f3ec9bfb93a16e83f6ac355bf6af8e7d02b3744c6f7b16f26ff7b6391e2",
 "favicon.svg": "d4b37c13a64e0739692ccd8a7e02fa202aeba9b8e0e0e22639899813cacbda5b",
 "index.html": "10004ccafd0dba01adb22a173fa2abda6b5e0e4bb64bf565b009c5ae110d4bc0",
 "og-washborne-private-ai-v1.png": "9b6a973b95afe2af61babc7f93990beafd909fab4da04e5cd3eee01025abb8b8",
 "og-washborne-private-ai-v2.png": "7222ae1b1fd42de6a810c7f0e33af1278d454cafaf7f70f3ecceae1de0f33912",
 "og-washborne-private-ai-v3.png": "cdba92fdba2caba287f11da605a1f41bc087ab7bde46369b979fd12bfa400359",
 "og-washborne-private-ai-v4.png": "6a7b3f959db0bedee6752f776d3cd2c14a55251e067f4709feef83ed436a660a",
 "og-washborne-private-ai-v5.png": "acaba618c3b66a8055ef9c933c5e77db50dd6e4323ad5cc5d52905ff9eba8063",
 "paul-guevara.webp": "7af4dc19a307a4bd5e6b5f902d6ebc267d79449808d977f752edc262a2053fc8",
 "pricing.html": "9833891d2a4c544ef9b2b06648574c4e6c10d8ae3297716fd2adb71b3a8231c4",
 "privacy.html": "c5eb229ed417edc35410558d97c64e1291a53e65c719c62ed48a38c16728aa8b",
 "robots.txt": "9e76a7929f4db7ae6be878e68b2038e2457a1a1c634577d501b8bbce48487363",
 "security.html": "1235929937c1e8a256441f277f9a6ad303549954b80f30e73d4c5bef24c3b72c",
 "sitemap.xml": "f0c2ba8021653e0eadd323765d636a69840ffe05fed112896dfe0813d3537dda",
 "terms.html": "a2557f0244e00edcf9b4aeb066aa6a9d50ba208dcdab30f13c01ade4e73302b9",
 "why-it-matters.html": "42baed7344cc8b35c8994991ce26a864897e7ed01179b6c6238c1416bf7e0fc8"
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
