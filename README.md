# Washborne website

This is the master copy of washborne.com, the private AI site for law firms and financial advisors. The public folder matches the live site file for file, byte for byte, as published on December 20, 2026.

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

## Fifth publish, December 18, 2026: technical council review changes (live)

Built on master after the fourth publish, which is also not live yet (washborne.com still serves commit fa3cb43).

* Privacy wording made precise: "processed locally", "during normal operation", "outbound connections are blocked by default", instead of absolute promises. The diagram line now reads Outbound blocked by default.
* "Gets better over time" is now "You control AI upgrades", with "We do not use your client documents to train AI models".
* Homepage: new supporting copy, Request a 30-minute consultation, Installed and supported by Paul Guevara, Pilot installations from $9,000, including hardware. The speed promises (seconds, minutes) are gone.
* Demo question now asks for a timeline of the parent's requests and CSE meetings with a cited email. A second, static insurance defense simulation (fictional records) sits under the hero.
* Case study: no exact message counts (36,000: about 30,000 texts and 6,000 emails, confirmed by the owner 2026-12-18), new labels.
* Pricing: $9,000 Pilot installation, flat $1,000 a month support for any package with unlimited users, 12-month minimum then month to month with 30 days' notice, $21,000 first year, hardware and AI keep working if support stops. Packages renamed Firmwide and High-Volume Review. The 3 to 4 year replacement line is gone.
* Bio, FAQ (2 rewritten answers, 7 new questions), consultation contact section, legal page qualifications and source links, comparison fixes, security wording, grammar list.
* New stylesheet public/assets/review-20261218.css (homepage only) for the new elements.

## Sixth publish, December 19, 2026: night shift on the homepage

Published from commit 5d2bd88 on branch sixth-publish-night-shift. Main now includes it.

* The line It stays late so you don't have to sits under the headline.
* An After hours section before Packages lists three night jobs: new files added to search, summaries and timelines, and a second look at dates.
* New stylesheet public/assets/night-20261219.css (homepage only). The sitemap date for the homepage is December 19, 2026.

## Seventh publish, December 19, 2026: tax law demo (live)

Built on the sixth publish and merged into main. Published to washborne.com on December 19, 2026 at about 9:42 PM Eastern, from the build files in vercel-build, pinned to commit 6183e2b. Every page and asset served live was checked byte for byte against the tested copy.

* The demo at the top of the homepage has two tabs. Tax law opens first, with a fictional IRS audit file: 41 sample emails, IRS letters and a 2023 Form 1040. Insurance defense is the second tab, made from the example that sat in its own section under the hero. That section is gone, and old links to #example-insurance open the tab.
* The special education (IEP and CSE) sample is retired. The Rosenberg case study is unchanged.
* Every source under an answer is a button that opens the passage it came from, with the cited words highlighted and labeled Fictional sample record.
* Visitors can still type their own questions. They are matched to answers written in advance for each sample file, and nothing typed leaves the browser.
* New files: public/assets/chat-demo-20261219.js (the homepage now loads it instead of chat-demo-20261218.js), public/assets/demo-20261219.css (homepage only, loads after night-20261219.css) and public/og-washborne-private-ai-v4.png.
* Who it is for: the site says New York City wherever it describes its audience. That covers the label above the headline, page titles, search descriptions, the About bio, the privacy page and the search data, where areaServed is now New York City. The FAQ answer to Who is Washborne for? says law firms of any size and practice area in New York City, names tax, insurance defense, real estate, family law and litigation practices, and keeps independent financial advisors second. References to New York State law and courts, and the office address, are unchanged.
* New share image og-washborne-private-ai-v4.png, the same as v3 but saying NEW YORK CITY, used on every page with matching alt text. The privacy page is effective December 19, 2026. Sitemap dates for the homepage, why-it-matters and privacy are December 19, 2026.
* The tax sample follows real IRS procedure: Form 4564 information document requests, Letter 525 (the 30-day letter) with Form 4549 and Form 886-A, the 20% accuracy-related penalty under IRC 6662, Schedule C line numbers for 2023, and a small case request to Appeals when the tax and penalty for the period are $25,000 or less (Publication 5). Every name, date and amount in it is fictional.

## Council fixes, December 19, 2026 (live, same publish)

From the copy council run the same evening. The Compare page was left as it was, at Paul's request.

* The line It stays late so you don't have to is off the homepage until the night shift is built. The After hours section is marked In development and describes the night shift in the future tense, not yet part of any package.
* Support is from $1,000 a month: $1,000 for a Pilot, and quoted with the hardware for Firmwide and High-Volume Review.
* Plans, not a track record: We plan a Pilot for one to three weeks, and the offline answer describes the firm's two choices.
* Grammar fixes on the privacy and terms pages. Terms is effective December 19, 2026 and also names Apple, Mac Studio, LM Studio, Ollama and AnythingLLM as trademarks.
* Advisors: the FAQ is Questions lawyers and advisors ask, with a new answer for financial advisors. The form asks for Number of attorneys or advisors, and the privacy page covers legal and financial professionals.
* The AI use policy draft is now a template for the firm's lawyers or compliance team to adapt, and says it is not legal advice.
* Remote support: the FAQ, the security page and the IT details say the firm opens outbound access for a session and it is closed afterward.
* The IT details name the models (open-weight, such as Qwen, Gemma and Llama) and the files (Word, PDF, text and exported email, with text recognition for scanned pages).
* Warranty: hardware is repaired under the manufacturer's warranty while it lasts, and quoted after that.
* Heppner links to the court's memorandum on CourtListener. Links checked December 18 and 19, 2026: the court order on nycourts.gov sits behind a bot check and was last opened December 18.
* Every contact button says Request a call, with Request a 30-minute call on the homepage and in the contact headings, except on Compare, which was skipped. The security page has one title, the form button says Compose request email, and its note says to write to office@washborne.com if no email app opens.
* To come: a Calendly booking link.

## Eighth publish, December 20, 2026: accuracy fixes (live)

Built on the seventh publish, on branch eighth-publish-accuracy-fixes, and merged into main. It went out as a preview first, and Paul approved it. Published to washborne.com on December 20, 2026 at about 2:18 AM Eastern, from the build files in vercel-build, pinned to commit fa07779. The live homepage and the new demo script were checked byte for byte against the tested copy.

* Demo: the insurance defense caption now says its answers are written in advance, like the tax law caption, and the caption shown without JavaScript says so too. The homepage loads public/assets/chat-demo-20261220.js instead of chat-demo-20261219.js, because files in assets are cached for a year.
* High-Volume Review says For larger firms, or very large document sets. It no longer says big document sets are reviewed overnight, since the After hours section says overnight work is in development and not part of any package.
* Contact: the intro says the form drafts an email for you to send, and the note about the email draft now sits above the form fields instead of under the button.
* Pricing: the Pilot card adds $21,000 the first year, with the required 12 months of support, and the hero price line adds plus monthly support.
* The sitemap date for the homepage is December 20, 2026.
* Still open: a Calendly booking link for the Request a call buttons, and whether Pilot users each get their own login with access by matter.

## Ninth publish, December 20, 2026: support terms (live)

Built on the eighth publish, on branch ninth-publish-support-terms, and merged into main. It went out as a preview first, and Paul approved it. Published to washborne.com on December 20, 2026 at about 5:45 AM Eastern, from the build files in vercel-build, pinned to commit 105d9ed. The live homepage, security, terms and sitemap were checked byte for byte against the tested copy. Changed: index.html, security.html, terms.html and sitemap.xml.

* Support: only the first month is required, for every package, while the system settles in and the firm's team learns it. After that, support runs month to month and the firm may stop at the end of any month, with no notice period. The 12 month minimum and the 30 days' notice are gone.
* The firm's own IT department or another qualified provider is welcome to take over, using the written documentation handed over at installation. The site recommends staying with Washborne but says the firm is never locked in.
* Pricing: the Pilot card says $10,000 to start: installation and the first month of support. The details row is Cost to start a Pilot, $10,000. The $21,000 first year figure is gone.
* FAQ: Can we keep using the system if we cancel monthly support? is now Are we locked into monthly support?, answered with the terms above.

Council changes, same publish, so firms feel they are not locked into anything. Paul confirmed: the firm holds every administrator password, encryption recovery key and account from installation day; the written support agreement matches the site (or will before going live); a firm stops support with one email to office@washborne.com before the month ends; the 30-minute call is free.

* Hero price line: Pilot installations from $9,000, including hardware. Only the first month of support is required.
* Packages intro adds: After the first month, you choose who supports it. The Firmwide and High-Volume Review cards add: To start: installation and the first month of support, both in your written quote. The Pilot card says installation, plus support at $1,000 a month.
* Support heading: One monthly fee. No annual commitment. The Monthly support row says every package has the same terms, one email to stop, no notice period. If you stop support says the firm keeps every password and key and its provider can take over right away.
* The fee lines under How it works and in Do we own the computer? say month to month after the first month. The ChatGPT FAQ no longer says support comes with every setup. The structured data no longer calls support a retainer.
* Technical details for IT teams has a new Keys and passwords row. What if Paul is unavailable? mentions the passwords and keys. The FAQ Are we locked into monthly support? now sits right after Do we own the computer?
* Contact: The call is free and commits you to nothing, and nothing is ordered until you approve a written quote.
* Security overview (updated December 20, 2026): firm holds the passwords and keys; month to month after the first month. Terms (effective December 20, 2026): the standard agreement uses the support terms on the site. Sitemap dates for security and terms are December 20, 2026.
* Not changed: the Compare page, at Paul's earlier request. Still open from the council: whether a firm can come back after stopping, notice before a price rise, and whether chat history can be exported.

## Tenth publish, December 20, 2026: update wording (live)

Built on the ninth publish, on branch tenth-publish-update-wording, and merged into main. Paul asked for it to go straight to washborne.com without a preview. Published on December 20, 2026 at about 6:15 AM Eastern, from the build files in vercel-build, pinned to commit 1a77420. The live homepage and security page were checked byte for byte against the tested copy.

* The site no longer says the computer can be fully offline or never connects out. Apple's macOS security updates need a short connection to Apple's servers, which the firm opens and closes. AI software and models still update on verified media or through short update windows to approved sources.
* Changed: the Updates row in Technical details for IT teams, the FAQ answer to Does it have to stay offline?, and the Updates section of the security overview. The Washborne support agreement drafted the same day uses the same wording.

## Eleventh publish, December 20, 2026: Calendly booking link (preview only, not live)

Built on the tenth publish, on branch eleventh-publish-calendly. A preview was built from the files in vercel-build, pinned to commit b3f36dc, and checked in a browser at desktop and phone sizes. It is not on washborne.com. It waits for two things: Paul's approval, and his Calendly page working. On December 20, 2026 at about 6:30 PM Eastern, calendly.com/paulguevara/30min showed "This calendar is currently unavailable." Calendly's help center says that means Calendly lost access to the connected calendar, and the fix is to reconnect it in Calendly's calendar settings.

* Every Request a call button says Book a call and opens calendly.com/paulguevara/30min in a new tab. Screen readers also hear "opens Calendly in a new tab." This covers the header, the phone menu, the homepage hero (Book a 30-minute call) and the closing button on why-it-matters, on the homepage, why-it-matters, security, privacy, terms and the 404 page.
* Compare is unchanged, at Paul's earlier request. Its buttons still go to the contact section.
* Contact section: the heading is Book a 30-minute call. A Choose a time button opens Calendly, and the note under it says the form still drafts an email for anyone who prefers that. The form itself is unchanged.
* Privacy (effective December 20, 2026): a new Calls you book item names Calendly and links to its privacy notice. Calendly is listed as the scheduling provider, and the request to leave out confidential details now covers call bookings. Sitemap date for privacy is December 20, 2026.
* The site still loads no outside scripts. Calendly is a plain link, not an embed, so the privacy line about tracking scripts stays true.

The eleventh publish went live on December 20, 2026 at about 6:51 PM Eastern (Vercel production deploy dpl_FFiVUQnc2sYDWemR6xMPvv2YjS2J), with the booking link calendly.com/office-washborne/30min from commit 8d78d8e.

## Twelfth publish, December 21, 2026: website review quick fixes (preview only, not live)

Built on the eleventh publish, on branch review-quick-fixes. The preview is built from the files in vercel-build, pinned to commit f2728c3. Production only after Paul approves.

* Demo: a line above the practice tabs says Interactive example · Fictional files · Prewritten answers, so it is visible before anyone types. The badge in the demo window says Sample workflow instead of Running offline. Source buttons are unchanged.
* FAQ What happens if the computer fails?: no longer promises that documents are not lost. It says the firm keeps its original files, recovery depends on the backups available and when they were last tested, and at setup Washborne and the firm's IT team agree on what is covered and who handles a restore. Confirm this matches the support agreement.
* New page /case-study (case-study.html): How a Manhattan law firm reviewed about 36,000 messages with local AI. Same figures and attribution as the homepage (about 30,000 texts and 6,000 emails; 5 factual corrections and 3 financial discrepancies flagged; work done by Paul Guevara at the Law Offices of Neal H. Rosenberg, shared with the firm's permission), plus a note that the counts describe this engagement only. Linked from the homepage case study (Read the full case study) and from the footer on every page except Compare, which is unchanged at Paul's earlier request.
* Sitemap adds /case-study. Homepage date December 21, 2026.
* Not changed: pricing and support terms, the headline, the booking path.

The twelfth publish went live on December 20, 2026 at about 9:41 PM Eastern (Vercel production deploy dpl_2rc6CyhBw8KYZfoaoizQmQdezUNF), after Paul approved the preview.

## Thirteenth publish, December 21, 2026: pricing page (preview only, not live)

Built on the twelfth publish, on branch pricing-page. The preview is built from the files in vercel-build, pinned to commit e1c0042. Production only after Paul approves.

* New page /pricing (pricing.html), Pricing and the Pilot. It uses only terms already on the site: $10,000 to start a Pilot ($9,000 installation including hardware, plus the first month of support), $1,000 a month support, only the first month required, one email to stop with no notice period, what the firm owns, what support covers, Firmwide and High-Volume Review quotes, the $600 extras, and what is not included.
* What it costs over time: $10,000 to start, $12,000 with three months of support, $21,000 with a year of support. Each counts the first month once and is clearly optional.
* Linked from the homepage Packages section (See full pricing and Pilot details) and the footer on every page except Compare. Sitemap adds /pricing.
* /packages still redirects to the Packages section of the homepage.
* Same publish, added at Paul's request: the header and phone menu link Case study to /case-study and Pricing (was Packages) to /pricing, on every page except Compare. Every Book a call link carries utm_source=washborne.com, utm_medium=website and utm_content naming its page (home, pricing, case-study, security, privacy, terms, why-it-matters, 404), so Calendly's booking records show which page each call came from. No scripts are added. The privacy page says so and is effective December 21, 2026. Build pinned to the commit with these changes.

The thirteenth publish (pricing page, menu, booking tags) went live on December 21, 2026 at about 9:55 AM Eastern (Vercel production deploy dpl_4LYMetNQsySj4y6rrTBgoWAfpbGe), after Paul approved the preview.

## Fourteenth publish, December 21, 2026: Pilot price and consumer AI risks (live)

Built on the thirteenth publish (pricing page, menu and booking tags), on branch fourteenth-publish-price-and-risks. The preview is built from the files in vercel-build, pinned to commit b096fcb. Paul approved it, and it went live on December 21, 2026 (deployment dpl_6nmdK4HJSib1Z4CW2Vwx4gMfXeSh). The previous live version, dpl_4LYMetNQsySj4y6rrTBgoWAfpbGe, stays in Vercel for rollback.

* Restores the firm-buys-hardware changes from the earlier thirteenth publish (branch thirteenth-publish-firm-buys-hardware). The pricing page publish was built on the twelfth publish and overwrote them on the live site. Pilot: $5,500 installation, $6,500 to start, the firm buys the Mac directly from Apple; Pilot spec M5 Max, 64GB, 1TB, with an M5 Ultra 96GB upgrade; footer, terms and security wording.
* The /pricing page now matches: $6,500 to start, totals of $6,500, $8,500 and $17,500 paid to Washborne, the Mac bought separately, and the footer.
* New homepage section after the hero, What has already gone wrong with consumer AI: The New York Times v. OpenAI log orders, United States v. Heppner, Mata v. Avianca, then four points on what changes with private AI, including newer open-weight models when the license and the computer allow.
* Why it matters adds the Mata sanctions, a second row (consumer AI chats in discovery, open-weight models keep improving, what private AI does not change) and four sources.

## Fifteenth publish, December 21, 2026: price cards name the installation fee (live)

Built on the fourteenth publish, same branch. Paul found the Pilot card confusing: it read as if installation were charged on top of the $5,500. The card now says the $5,500 is a one-time installation fee and the computer is not included, then support at $1,000 a month and $6,500 to start. Firmwide and High-Volume Review cards and the pricing page say the same.

Paul approved it, and it went live on December 21, 2026 (deployment dpl_C7JXpmPThtQhoAuXcr8qT7pPxeju). The fourteenth publish, dpl_6nmdK4HJSib1Z4CW2Vwx4gMfXeSh, stays in Vercel for rollback. Start the next publish from this branch, fourteenth-publish-price-and-risks, so these changes are not overwritten.

## Sixteenth publish, December 21, 2026: sales review (live)

Built on the fifteenth publish, on branch sixteenth-publish-sales-review. The preview is built from the files in vercel-build, pinned to commit 0336515. Production only after Paul approves.

* Price: the hero, the Pilot card, the Cost to start row and the pricing page show the all in cost to start, about $10,300: $6,500 to Washborne plus about $3,800 for the standard Mac Studio (M5 Max, 64GB, 1TB). That Mac was $3,799 at Abt, an Apple retailer, on December 21, 2026; Apple's own store page did not show prices when checked. With the M5 Ultra upgrade, from $5,499, the total is about $12,000. The structured data still lists only Washborne's own fees.
* Case study: Neal H. Rosenberg's approved paragraph, word for word, on the homepage and /case-study. Four numbers: 36,000 communications, under 30 hours of Paul's time, 8 items flagged, 0 records sent to outside AI providers. A footnote explains the 150 hour estimate (40 to 60 emails an hour and 6 to 12 seconds per text, about 150 to 250 hours). The line saying the numbers do not measure hours saved is gone, and so is "Shared with the firm's permission." Tool names (LM Studio, Ollama, AnythingLLM) now appear only on /case-study, for IT teams.
* Hero: a proof line under the intro links to the case study. On phones it sits after the intro and before the booking button.
* Compare: the header matches the rest of the site, every button opens Calendly (utm_content=compare), and a new section covers ChatGPT Team or Enterprise, Microsoft 365 Copilot and the firm's own IT company, with a link to OpenAI's explanation of which plans the 2025 preservation order covered.
* Night shift: the After hours section is off the homepage until it is built. It is in git history (fifteenth publish) for when it returns.
* FAQ: Is it a fit for financial advisors? moved to the end.
* Plain English: the demo window says Private AI instead of LM Studio, and visible copy says AI models that run on your own computer instead of open weight models. The IT details keep the technical terms. The About section names Interamerican, the Salesforce move and Neal's approved wording, and says Paul sets up every system himself, in person.
* New stylesheet public/assets/sales-20261221.css, loaded last on the homepage and the case study page.
* Macs: a new FAQ, Do our lawyers have to use a Mac?, says the Mac sits on the office network like a printer and staff use the AI from their own Windows or Mac computers in a web browser. Firms that prefer not to own a Mac can choose a Windows or Linux computer with an NVIDIA graphics card, quoted separately. The Pilot list (homepage and /pricing), the pricing page and the IT details hardware row say the same. Before selling this, each Pilot needs software that staff reach from a browser, such as AnythingLLM's self hosted server version.
* Round two, from a second outside review Paul approved:
  * Booking: every header button says Book a demo (the same length as Book a call, so it still fits beside the logo on a phone), and the hero, contact and closing headings say Book a private demo. The contact and closing intros say visitors see the system work on fictional files, with no client files needed. The Calendly event itself is renamed in Calendly, by Paul.
  * Homepage case study heading leads with the result: 36,000 messages reviewed with private AI in under 30 hours. Neal's approved paragraph is unchanged under it.
  * Softer claims: answers drawn from your documents include source references; no outside AI company holds a copy; the diagram says the AI and its document index run on a computer the firm owns; the M5 Ultra is for heavier workloads; High-Volume Review is a server sized to the workload, not four GPUs; document management connection once we confirm it is supported.
  * Pilot card leads with $10,300, about, all in. The homepage support row says once that only the first month is required and the firm is never locked in, and points to the pricing page. The separate If you stop support row is off the homepage (the FAQ and /pricing keep it).
  * The risk section is titled Why law firms want control over their AI and now sits after the case study. The three cases are unchanged.
  * New section after How it works: Keep the tools you trust. Add private AI. (Westlaw and Lexis, Word and Outlook, the firm's own computers, its document system.)
  * About adds the line Founder led. Personally installed. Professionally supported. The hero adds: so your lawyers spend less time searching through documents and more time practicing law.
* Round three, after the reviewer agreed with Claude's critique:
  * Wording: Demonstrated on a real legal project; 8 factual corrections and financial discrepancies flagged; Keep the legal research and office tools you already use; No privilege for a client's consumer AI chats (Heppner was one client's own consumer AI use).
  * New section after the case study, When does private AI pay for itself?, with a break-even calculator (public/assets/breakeven-20261221.js): first year cost ($5,500 + about $3,800 Mac + $1,000 per month of support) divided by the visitor's hourly figure. Example: $200 an hour, 12 months, about $21,300 and 107 hours. No productivity figure is assumed, and nothing typed leaves the page.
  * FAQ: nine questions on the homepage (the reviewer's eight plus Do our lawyers have to use a Mac?), headed Questions lawyers ask, with a link to the new /faq page (faq.html) holding all nineteen. Sitemap adds /faq.
  * The homepage Cost to start a Pilot row is gone (it repeated the Pilot card). The hardware note under Packages says Mac prices are typical retail prices as of December 2026 and taxes are extra. /pricing keeps the full breakdown.
  * Positioning is now frozen until Paul hears from practicing lawyers.
* Round four, Paul's direction: Washborne means better decisions, and the site does not talk about billing or saving billable hours. The break-even section and calculator are gone (public/assets/breakeven-20261221.js removed). In their place, after the case study: Better decisions from your own files, with four points: find the holes in the other side's case once the discovery is loaded, catch mistakes before you file (the case study's 8 flags), walk in prepared with a timeline, and take on more matters before the next hire. Washborne does not come with a law database, so the section stays with the firm's own files; legal research stays in Westlaw and Lexis.

Paul approved the round four preview, and the sixteenth publish was sent to production on December 21, 2026 (deployment dpl_CUyUWNuZZqA8CXag9QeLrnbqqnBf). The fifteenth publish, dpl_C7JXpmPThtQhoAuXcr8qT7pPxeju, stays in Vercel for rollback. Start the next publish from this branch, sixteenth-publish-sales-review.

## Seventeenth publish, December 21, 2026: phones (live)

Built on the sixteenth publish, on branch seventeenth-publish-mobile. The preview is built from the files in vercel-build, pinned to commit f0df401. Production only after Paul approves.

* Menu fix: once the page had scrolled, the phone menu opened with no height, because the blurred header trapped it. The header is now solid below 1024px and the menu fills the screen from anywhere on the page. This bug was live on every page.
* New stylesheet public/assets/mobile-20261221.css, loaded last on every page. All of its layout rules sit below 1024px. Desktop is unchanged, checked pixel by pixel on all ten pages.
* First screen: headline, intro and a full width Book a private demo button. The longer intro, the proof line and the demo follow.
* Case study numbers are rows with the figure on the left. Lists of points are full width rows instead of boxes. The four setup steps are one per row. FAQ rows are tighter. Footer links are in two columns.
* Packages: separate cards that swipe to the edge of the screen, with the line Swipe to see all three packages.
* Diagram: the upright version is shorter with larger labels, is used up to 1023px, and its caption says top to bottom. Desktop still says left to right.
* About: Founder led. Personally installed. Professionally supported. is now three short lines beside a slightly larger photo on phones. Paul picked this from four options.
* Demo (public/assets/chat-demo-20261221.js): a new answer keeps the question in view on phones, and the keyboard closes after Ask.
* At 390px wide the homepage went from about 19,200px to 16,500px tall. No page scrolls sideways from 320px up.

Paul approved the preview, and the seventeenth publish went live on December 21, 2026 (deployment dpl_7JkYV8TvraCpTWMHG3wV8V6nBbY6, a production redeploy of the preview dpl_HLYgZ7phhh9YhnUWfoTweMPLqsBD). Just before it, the menu fix alone was live for a few minutes (branch sixteenth-publish-menu-fix, deployment dpl_BC3TrNFxR9LfnAP2svA91rWEGGTK), which stays in Vercel for rollback. This version includes that fix. Start the next publish from this branch, seventeenth-publish-mobile.

## Eighteenth publish, December 21, 2026: dark first page on phones (preview only, not live)

Built on the seventeenth publish, on branch eighteenth-publish-dark-first-page. The preview is built from the files in vercel-build, pinned to commit 6211138. Production only after Paul approves.

* Paul picked a mix of two designs: swipe cards on the first page (A) with the dark background and large questions of the one question at a time design (D).
* Phones and tablets only, below 1024px. Desktop is unchanged.
* The homepage first screen is dark: headline, intro, a gold Book a private demo button and the line Free. 30 minutes. No client files needed. Then Six answers in one minute, six cards to swipe or step through with buttons: what it is, whether files leave the office, does it work, what if Paul is unavailable, what it costs, what happens next. Every answer comes from wording already on the site or the FAQ page.
* On phones the longer intro, the proof line, the packages link and the line beside the small photo are hidden from the first screen, because the cards cover them. Desktop still shows them.
* The header and menu are dark on every page below 1024px. The rest of each page stays light.
* New files: public/assets/dark-20261221.css (loaded last on every page) and public/assets/cards-20261221.js (homepage). Swiping works without the script.
* Color, from Paul's question about the old logo: the original Washborne navy, #1A253D, with the logo's cream, #F2EEE3, replaces black and gold on phones and tablets. Navy could not simply replace the gold on black (contrast 1.3 to 1), so navy became the background. White on navy is 14.2 to 1, cream on navy 13.2 to 1. On the light part of each page, buttons, small labels and prices are navy too. Desktop still uses black and brass.

## Nineteenth publish, December 21, 2026: navy, cream and gold (live)

Built on the eighteenth publish, which stayed a preview, on branch nineteenth-publish-navy-rebuild. The preview is built from the files in vercel-build, pinned to commit 5f0adb3. Production only after Paul approves.

* Paul picked option G for the whole site, phones and desktop: navy #1A253D and cream from the original Washborne logo, with gold #E2C48E.
* One new stylesheet, public/assets/brand-20261221.css, loaded last on every page, sets all the colors. It replaces dark-20261221.css from the eighteenth publish, which never went live.
* Navy: the header, menu, homepage first screen, the title band on every inner page, the closing booking section and the footer. Cream: page backgrounds and the six answer cards. Long text is dark navy on cream or white.
* Gold: every booking button on navy, including Book a demo in the header, which Paul asked to have highlighted. Booking buttons on cream are navy, because gold on cream is hard to see.
* The six answers show as a grid of cards on desktop, and one at a time to swipe on phones and tablets.
* New icon (favicon-navy, apple-touch-icon-navy) and share picture (og-washborne-private-ai-v5.png) in the same colors.
* Wording: nothing removed. Added since the seventeenth publish: the six cards and the line Free. 30 minutes. No client files needed.
* Checked on all ten pages at 320, 393, 820, 1024 and 1440px: no sideways scrolling, and all text meets 4.5 to 1 contrast (3 to 1 for large text).
* Price: Paul asked for $10,000 to start in place of $10,300. The installation fee is now $5,200 (was $5,500) so the parts add up: $5,200 + $1,000 first month + about $3,800 for the Mac. Totals paid to Washborne are now $6,200, $8,200 for three months and $17,200 for a year; about $11,700 to start with the M5 Ultra. The pricing page now opens with the all in cost.
* Fixed before going live: the gold Book a demo button now stays in the header on phones narrower than 360px; Back now works from the last card on tablets and phones held sideways; the headline has room to fit on its line in Safari.
* Tested before going live: ten pages at twelve sizes from 320 to 2560px in Chrome; menu, every menu link, six cards, every demo question, sources and booking buttons clicked in Chrome and in WebKit, the engine Safari uses. No failures left.

Paul approved it, and the nineteenth publish went live on December 21, 2026 (deployment dpl_63FbtXozT5x4bcfTP8xiXgD1MpJV, a production redeploy of the preview dpl_3xQtumVGbRTzRCWrJZ89GJeywjZN). To roll back, use the seventeenth publish, dpl_7JkYV8TvraCpTWMHG3wV8V6nBbY6. Start the next publish from this branch, nineteenth-publish-navy-rebuild. Files in /assets are cached for a year, so a changed stylesheet or script needs a new file name from now on.

## Twentieth publish, December 24, 2026: contact form removed (live)

Built on the nineteenth publish, on branch twentieth-publish-remove-contact-form. Production only after Paul approves.

* Paul asked for the contact form at the bottom of the homepage to come out. The Choose a time button, email address and office address stay.
* On desktop the email and office address moved into the space the form left. On phones they follow the button, as before.
* The line Prefer email? now gives office@washborne.com in place of pointing to the form. The request to leave out client names and matter details now sits under the email address.
* Privacy policy: the two mentions of the inquiry form are gone, and it is effective December 24, 2026.
* Sitemap dates updated for the homepage and the privacy policy.

Paul approved the preview, and the twentieth publish went live on December 24, 2026 (deployment dpl_HQrG7jNzfHEJGryNt81fPHrDZ6p9, a production redeploy of the preview dpl_GVEDAZzmZDRuJ1sr5SqokFunVWbT). To roll back, use the nineteenth publish, dpl_63FbtXozT5x4bcfTP8xiXgD1MpJV. Start the next publish from this branch, twentieth-publish-remove-contact-form.
