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

The third publish that day made fixes 1 to 4 from the site review. Its build copies the live site, then swaps in the changed and new files from this repo at commit fa3cb43, checking every file against the tested copy.

* Every booking button and the booking headings say Book a call. It is the one label that fits next to the logo on a phone.
* On phones the intro, the button and the price line come before the demo (public/assets/hero-20261218.css, homepage only), and the demo opens with its sample answer already showing (public/assets/chat-demo-20261218.js).
* The headline says Your AI works in-house, in the page titles too, with a new share image, og-washborne-private-ai-v3.png. The copy says no client data where it said never or nothing.
* Support replies the same business day, every setting is handed over in writing at installation, and setups shared across the office have a login for each person with access by matter. This is in Packages, two new FAQ answers, and the security overview.
* No booking calendar yet: the buttons still lead to the contact form, which drafts an email to office@washborne.com.

The fourth publish that day made the homepage on phones and tablets look closer to desktop, in public/assets/phone-20261218.css, which only the homepage loads. Desktop, 1024px and wider, is unchanged.

* The case study numbers sit in one row, and a small photo sits beside the bio instead of a full width one.
* The four points under How it works and the four setup steps sit two by two (four across on tablets).
* The packages sit side by side in a row you swipe on phones, with the next one peeking in, and three across on tablets.
* Headings, intros and the gaps between sections are smaller, so the page is about a fifth shorter on a phone.
* Every page now tells phones to keep the light design. Without it, Chrome on phones set to dark mode recolored the whole site dark.

## Technical council review changes (branch site-review-toward-10, not yet published)

Built on master after the fourth publish, which is also not live yet (washborne.com still serves commit fa3cb43).

* Privacy wording made precise: "processed locally", "during normal operation", "outbound connections are blocked by default", instead of absolute promises. The diagram line now reads Outbound blocked by default.
* "Gets better over time" is now "You control AI upgrades", with "We do not use your client documents to train AI models".
* Homepage: new supporting copy, Request a 30-minute consultation, Installed and supported by Paul Guevara, Pilot installations from $9,000, including hardware. The speed promises (seconds, minutes) are gone.
* Demo question now asks for a timeline of the parent's requests and CSE meetings with a cited email. A second, static insurance defense simulation (fictional records) sits under the hero.
* Case study: no exact message counts (36,000: about 30,000 texts and 6,000 emails, confirmed by the owner 2026-12-18), new labels.
* Pricing: $9,000 Pilot installation, flat $1,000 a month support for any package with unlimited users, 12-month minimum then month to month with 30 days' notice, $21,000 first year, hardware and AI keep working if support stops. Packages renamed Firmwide and High-Volume Review. The 3 to 4 year replacement line is gone.
* Bio, FAQ (2 rewritten answers, 7 new questions), consultation contact section, legal page qualifications and source links, comparison fixes, security wording, grammar list.
* New stylesheet public/assets/review-20261218.css (homepage only) for the new elements.
