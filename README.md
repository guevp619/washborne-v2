# Washborne website

This is the master copy of washborne.com, the private AI site for law firms and financial advisors. Every page and file the live site uses is in the public folder, byte for byte as published on December 18, 2026. The public folder also keeps og-washborne-private-ai-v1.png, an older share image that no page uses anymore.

The public folder holds everything the site serves: the pages, styles, scripts, fonts and images. The vercel.json file holds the site settings: clean page addresses, redirects from old page addresses, and security headers.

Make every change to the site here first, then publish it. The old reputational due diligence site is retired and should not be published again.

This repo is not connected to Vercel. The live site is published from Vercel directly, so changing this repo does not change washborne.com by itself. If you connect the two later, publish a preview first and check it before it goes to washborne.com.

## How the December 18, 2026 version was published

The vercel-build folder holds the exact files sent to Vercel for that publish. Its build copies the live site, checks that every page still matches the copy the changes were tested on, makes the changes listed at the top of build.py, and stops without publishing if anything does not match. It was published as a preview first, checked against the tested files, then built for production.

What changed that day:

* Whole Firm support is now from $1,000 a month.
* The Pilot lists optional extra memory for large files, billed at cost.
* The homepage says the team can search files in seconds and draft or summarize long files in minutes.
* The FAQ answer to "Who is Washborne for?" names insurance defense firms.
* On phones: a Book a call button in the header, larger tap targets, the comparison table shown as labeled cards, no doubled lines between sections, and no text under 12px in the demo. These live in public/assets/fixes-20261218.css, which every page loads after the light theme.
* The sitemap dates are December 18, 2026.
