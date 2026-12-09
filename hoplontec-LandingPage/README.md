# Hoplontec Inc.

A responsive, static website for Hoplontec Inc. and its brands. Ivory and bottle green, with system fonts. Some existing marketing pages include Google Analytics; the NiviLog feedback and legal pages do not. The Spanish product page adds no analytics.

## Preview

Run `python3 -m http.server 8080` in this directory and open http://localhost:8080.

## Publish with GitHub Pages

1. Authenticate with GitHub using `gh auth login`.
2. Create or choose a public repository and push these files to its `main` branch.
3. In the repository's **Settings → Pages**, select **GitHub Actions** as the source.
4. Run the **Deploy landing page** workflow, or push a change to `main`.

The workflow publishes only the public page files and assets. Relative asset paths work on both project and organization Pages URLs. Review GitHub Pages' current usage limits before publishing a business site: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits

## Content

Edit the homepage in `index.html`, the brands directory in `brands.html`, and company information in `company.html`. Add future brands as additional articles inside the brands page’s `.brand-grid`. Edit text and links in these HTML files; colors and layout are in `styles.css`. The Armur artwork in `assets/armur-brand.png` was supplied by the owner and is displayed unchanged. Hoplontec uses a plain text name; no company logo has been supplied. Company details were supplied by the owner. The product description is based on https://armur.org/ and links to that site. Add a company contact email when available. No product availability or company contact address is assumed.

Company subpages: `mission.html`, `values.html`, `careers.html`, and `contact.html`. Values and approach copy are drafts based on the company mission. General and careers enquiries currently use `the publisher’s confirmed inbox`, as specified by the owner. Do not invent job openings. Shared dropdown behavior is in `navigation.js`.

## Contact form

`contact.html` submits directly to FormSubmit over HTTPS and delivers enquiries to `the publisher’s confirmed inbox`. Native required-field and email validation work without JavaScript; FormSubmit provides its confirmation page and default CAPTCHA. No test submission has been sent. Before launch, submit a message yourself and follow the activation email sent to `the publisher’s confirmed inbox`, then send a second message to verify delivery. The form discloses the external processing provider. No API keys or mail credentials are stored in the website.

The careers form in `careers.html` uses the same FormSubmit recipient with a separate careers subject. It collects name, email, area of interest, an optional LinkedIn URL, and an introduction. No careers test enquiry has been sent.

## Search visibility

All pages have unique titles, descriptions, and HTTPS canonical URLs. The homepage canonical is `https://hoplontec.io/`; home links use `./`. `sitemap.xml` lists the eight canonical pages, and `robots.txt` references it. The shared packaging script copies both files into deployment output. When adding a page, update the sitemap and the workflow’s public-file list. Armur artwork uses responsive WebP assets; the original PNG is retained as source.

After deployment, the owner should verify the `hoplontec.io` Domain property in Google Search Console using its supplied DNS TXT record, submit `https://hoplontec.io/sitemap.xml`, and inspect the homepage and brands page with URL Inspection. No verification code has been invented or added. Google Analytics is separate from Search Console; indexing and rankings are not guaranteed. Review Page indexing and Core Web Vitals reports when data becomes available.

## Armur explainer

The homepage includes the Armur guided tour at `#armur-demo`, linked from the
hero and the Armur card on Our Brands. The 4 minute 15 second English explainer
uses actual Armur screens (version 1.0.13+26), fictional sample records, British
male synthetic narration and on-screen captions. It is a narrated screen-based
tour, not a live-device recording; the page explains that installed versions
may differ.

Assets are in `assets/armur-explainer/`: landscape and portrait H.264/AAC MP4s,
posters, English captions, chapters, transcript, production notes and checksums.
The player selects the portrait edit once on initial phone load (640px or less),
without restarting on resize. Native controls, `playsinline`, `preload="none"`
and no autoplay preserve visitor control. Without JavaScript, the landscape
video still works. Captions are already visible in the video, so the optional
caption track is not enabled by default to avoid duplicated text. The complete
transcript is also available in an expandable section and a text download.

The existing GitHub Pages workflow publishes these assets. No external video
service, new analytics, subscription changes or production account data are
introduced. Production scripts are in the Armorie repository
(`Frontend/test/armur_explainer_capture_test.dart` and
`tools/build_armur_explainer.py`).

## NiviLog

`nivilog.html` and `nivilog-es.html` are the English and Spanish product pages, with reciprocal language links, canonical/hreflang metadata and sitemap entries. Both are copied by `scripts/version-assets.py`; no build framework is required.

The December 9, 2026 refresh adds a versioned guide to configurable meal/water/feeling reminders, the optional invitation after a week away, profile-based nutrition targets and editable maintenance-calorie estimates, and reviewed 7/30/90-day wellbeing PDFs. Reports include current-goal bars, data coverage, feeling/symptom summaries, linked contents, and original meal descriptions/confirmed portions. Saved Apple Health readings are separately optional and off for every new report; reports never fetch the user's full Health record or send automatically to a provider. Shared PDFs are readable outside journal encryption. Reminders have bounded scheduling windows renewed when the app opens; Health prompts are not medical alerts.

**Release status:** Apple's public lookup on December 9 still showed **1.0.2**, while local source is **1.0.3+8**. The new reminders/goals/reports guide is explicitly marked **NiviLog 1.0.3 · Feature preview / Vista previa**. Existing food catalogs, nutrition averages, Health charts and storage features are now described separately from that preview. Remove the 1.0.3 preview qualifier only after verifying public availability. Both App Store and the owner-provided Google Play links are present in both languages and Our Brands. No release date is promised.

The existing screenshot assets use sample data or the owner's previously supplied app images. Older nutrient/Health screenshots are labelled as examples or earlier views, not newly captured 1.0.3 screens. The new feature cards use decorative SVG icons, not fabricated app screens, medical readings or provider endorsements. No personal journal/Health data is added to the website.

The original demo and explainer remain side by side on desktops (at least 64rem wide), stacked on smaller screens, with native video controls, English captions and transcripts, and no autoplay. The English page uses English videos; the Spanish page uses Spanish female narration, app footage, captions, chapters and transcripts. Transcript blocks declare their own language. The December 9 video refresh shows current app screens with fictional data and a visible 1.0.3 preview label; stores may still offer an earlier build.

December 6 validation: both languages checked in Chrome at 320, 390, 768, 1024 and 1440px, plus 200% text at phone width. No horizontal overflow; four automated WCAG A/AA scans reported no violations. Local link/anchor checks, caption availability, both video playback paths and mutual playback pausing passed. Existing update-policy and feedback checks passed. All four published legal Markdown files matched the app's rendered legal previews byte for byte. Automated checks did not submit feedback or send analytics.

## NiviLog legal pages

The English and Spanish legal pages mirror app privacy version **2026-12-08.8** and terms version **2026-12-08.4**, including reminders, optional Health reference prompts, encrypted nutrition profiles, PDF goal comparisons and explicit sharing of saved Health readings and meal descriptions. The applicability notice matches the app: this version applies when accepted in NiviLog. Downloadable rendered Markdown copies are in `assets/legal`. Keep these copies synchronized using `scripts/sync-nivilog-legal.py`; no analytics are added to legal pages.

## NiviLog feedback (English and Spanish)

`nivilog-feedback.html` and `nivilog-feedback-es.html` are the app-linked forms. They collect only a required 1–5 satisfaction rating, optional topic/comment, language/product labels and an optional per-submission reference. There is no name/email input, analytics tag, automatic attachment, browser-content storage or private journal connection. Default FormSubmit CAPTCHA remains enabled. Native HTML validation/POST work without JavaScript; JavaScript adds double-click prevention and a random reference displayed on the matching completion page. The completion page does not claim to verify inbox delivery.

**Activation:** open the FormSubmit activation/confirmation email received by the existing form owner. Confirm the inbox and copy the opaque “invisible email” identifier from the supplied `https://formsubmit.co/<id>` endpoint. Put **only the identifier** in `feedback-config.json` as `formId`. Never put the receiving address, a password or an API key there. Empty configuration leaves both forms disabled with an honest notice; malformed configuration fails packaging. The identifier is a public form handle, not a secret. The packaging script injects it and also replaces plain inbox destinations in packaged contact/careers forms. Once the ID is supplied, replace those destinations in the source templates too so new source revisions do not expose the address; already-published Git history is unaffected.

Run `python3 scripts/test_feedback.py`, `node scripts/test-feedback.cjs`, and the existing Pages packaging command. Both Pages workflows run these checks. Publish through the existing main-branch GitHub Pages workflow; no new hosting service or domain is needed. Verify the two public pages and then have the inbox owner make a test submission and confirm receipt. Automated tests never send an email or solve a CAPTCHA.

Hoplontec should restrict inbox access and remove product-feedback messages within 180 days, including controlled copies/exports. FormSubmit documents a 30-day archive; email retention is managed by the inbox owner. Ratings are responses, not verified unique customers. This email flow does not automatically produce the standalone receiver’s satisfaction reports. See https://formsubmit.co/documentation and https://formsubmit.co/privacy.pdf for provider behavior.

**Legal synchronization:** `python3 scripts/sync-nivilog-legal.py /absolute/path/to/NiviLog/assets/legal` renders the current app sources in both languages, using the public contact form as the privacy contact. Update the version constants in that script when app legal versions change. Current versions and applicability are documented above; the generated pages add no analytics. Do not publish personal data, inbox contents, confirmation emails or API keys in this public repository.

The confirmed opaque FormSubmit handle is now configured for both NiviLog feedback languages and the existing contact/careers forms. Current form templates and deployment artifacts use that handle instead of the receiving inbox address. No live test email was sent by automated validation.

The owner-supplied iPhone screenshots (IMG_9249–IMG_9255, November 25, 2026) remain in assets as WebP files with the `20261125` suffix. The current hero uses two of these; the newest feature previews are documented above.

## NiviLog video demo

The December 9, 2026 refresh provides the 57-second video tour in `assets/nivilog-demo/`, with landscape/portrait MP4s, posters, English captions, transcript, and production credits/licenses. The page selects the portrait edit on initial mobile load, never autoplays, and uses `preload="none"`. All assets are included by the existing assets-copy deployment step.


## NiviLog explainer

The product page also includes the 3 minute 5 second guide at `#explainer`.
Its landscape/mobile MP4s, posters, English captions, chapter track, transcript,
and production credits are in `assets/nivilog-explainer/`. The updated 57-second
demo appears at `#demo`. Both English editions use the same female English synthetic narrator; the Spanish page uses the Spanish editions described below.
Native controls, `preload="none"`, and no autoplay keep playback user initiated.
The shared `assets/nivilog-demo/player.js` selects the portrait edit once on mobile
and pauses the other video when playback starts. Without JavaScript, landscape
videos and captions remain usable. Each video has an expandable text transcript.
No external video service or player dependency is added. The existing Pages
workflow copies these assets automatically; the script URL has a content hash so
visitors receive the updated two-player behavior.


The demo and explainer share a two-column layout from 64rem (1024 CSS pixels),
with aligned player rows. They stack below that width. Each keeps its own native
controls, captions and transcript; opening a transcript does not shift the other
player. Portrait source selection on initial phone load is unchanged.

### December 9 video refresh

Both edits retain the original Kokoro v1.0 `af_heart` American English female
voice, speed 0.98, brand pronunciations, instrumental bed, and NiviLog palette.
They show fresh simulator recordings with fictional journal entries and an
illustrative adult reference profile. No personal journal or Health data is used.

The demo introduces editable profile-based goals, daily goal bars, meal/water/
feeling reminders, patterns, and shareable wellbeing reports. The explainer also
shows where to find each feature, the optional calorie estimate, data-coverage
limits, optional saved Apple Health inclusion, and the food-entry appendix.
Report sharing is user initiated; Health inclusion starts off for every report.

Landscape (1920 × 1080) and portrait (720 × 1560) MP4s use H.264/AAC, fast start,
30 fps, no autoplay, native controls, timed English captions and chapter tracks.
The English page has matching English transcripts; the Spanish page now uses the Spanish editions below.
Asset URLs use `?v=20261209-1` to refresh cached videos, posters and tracks.
Production licenses remain beside the assets; `verification.json` records the
output hashes, dimensions and full-decode results.

Regeneration source is in the NiviLog app repository: the isolated
`integration_test/website_explainer_test.dart`,
`tool/website_video_storyboards.json`, `tool/generate_explainer_voice.py`,
and `tool/export_updated_website_video.py`. See `docs/website-demo.md`.

Validation for this refresh: real simulator capture and Dart analysis passed;
all four MP4s decoded without errors and passed independent codec, dimensions,
duration, fast-start and audio-headroom checks. Every scene was visually reviewed
in both aspect ratios. Local speech recognition recovered the intended script
(with expected brand-name spelling variations); no human listening review is
claimed. Browser checks cover both language pages at 320–1440px, native playback
and seeking in both formats, captions/chapters, mutual pausing, and local links.
Existing update-policy and feedback checks passed.

### Spanish video editions

The Spanish product page uses a 1:00 demo and a 3:24 explainer, each with Spanish
app screens, Spanish editorial copy and female Spanish narration (Kokoro v1.0
`ef_dora`). Both contain fictional sample data and retain the 1.0.3 preview label.
The English page and its video files are unchanged.

Spanish assets sit alongside the English assets using distinct `-es` filenames.
Each video has landscape/portrait MP4s, matching posters, Spanish WebVTT captions
and chapters, a Spanish transcript, credits and `verification-es.json`. Audio
tracks are tagged `spa`. Spanish page URLs use `?v=20261209-es-1`. The existing
responsive player, no-autoplay behavior and mutual pausing apply to both locales.
Regeneration uses `--language es` in the capture and narration tools; see the
app repository's `docs/website-demo.md`.

Spanish-edition validation: the real Spanish simulator walkthrough and Dart
analysis passed. All four Spanish MP4s passed full decoding and independent
codec, dimensions, duration, audio language, fast-start, headroom and hash checks.
All scenes were reviewed in both aspect ratios. Local Spanish speech recognition
checked narration content; no human listening review is claimed. Both language
pages passed 320–1440px layout checks. Spanish desktop/mobile playback, seeking,
caption language, chapters and mutual pausing passed, as did English mobile
playback and unchanged-English-asset hash checks. Existing website checks passed.
