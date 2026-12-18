# Washborne website

This is the master copy of washborne.com, the private AI site for law firms and financial advisors. The public folder matches the live site file for file, byte for byte, as published on December 18, 2026.

The public folder holds everything the site serves: the pages, styles, scripts, fonts and images. The vercel.json file holds the site settings: clean page addresses, redirects from old page addresses, and security headers.

Make every change to the site here first, then publish it. The old reputational due diligence site is retired and should not be published again.

This repo is not connected to Vercel. The live site is published from Vercel directly, so changing this repo does not change washborne.com by itself. If you connect the two later, publish a preview first and check it before it goes to washborne.com.

## How the site was published on December 18, 2026

The vercel-build folder holds the exact files sent to Vercel for the latest publish. Its build copies the live site, checks that every file still matches the copy the change was tested on, makes the change listed at the top of build.py, and stops without publishing if anything does not match. Each publish went out as a preview first, was checked against the tested files, and was then built for production.

The first publish that day changed:

* Whole Firm support is now from $1,000 a month.
* The Pilot lists optional extra memory for large files, billed at cost.
* The homepage says the team can search files in seconds and draft or summarize long files in minutes.
* The FAQ answer to "Who is Washborne for?" names insurance defense firms.
* On phones: a Book a call button in the header, larger tap targets, the comparison table shown as labeled cards, no doubled lines between sections, and no text under 12px in the demo. These live in public/assets/fixes-20261218.css, which every page loads after the light theme.
* The sitemap dates are December 18, 2026.

The second publish that day changed:

* The case study says the private AI ran on a computer inside Neal Rosenberg's office (it said computers before).
* The older share image, og-washborne-private-ai-v1.png, is served again, so the live site and this copy match file for file.
