# abdelmonemhassan.com: SEO, AI visibility and repair pass (2026-10-19)

The AdvanSEM playbook, adapted for a personal brand: one person, not an agency.
Everything below is live unless marked **draft**. Backups of everything changed are on the server in
`/home/qyh52kbjm5j7/private-backups-moved-from-public_html/` (outside the public web folder).

## Security (fixed first)
- `APP-DATA.SQL`, a full 6 MB database dump from May 2024, was publicly downloadable from the site root,
  together with `APP-META.INI` and an old `.htaccess` copy. All three were moved out of `public_html` (kept, not deleted).
- `.htaccess` now refuses `.sql/.bak/.ini/.log/.env` files, `error_log`, `readme.html`, `license.txt`, and directory listings.
- The public REST user list (`/wp-json/wp/v2/users`) is hidden from logged-out visitors.

## Search and AI visibility (`growth-child/inc/monem-seo.php`)
- One `Person` entity for Abdelmonem Hassan: real photo (was a Gravatar placeholder), alternate names
  (Monem, Abdelmonem H., عبدالمنعم حسن), job title, skills, languages, education, 11 certificates, and profile links.
  AIOSEO's duplicate author `Person` is folded into it, so every post and page points at the same person.
- Website name fixed (AIOSEO printed "Abdelmonem Hassan - Abdelmonem Hassan").
- About page is a `ProfilePage`; the home page is `about` the person.
- `Service` + `OfferCatalog` (USD prices) on the three media buying package pages, read live from the pricing widgets.
- `FAQPage` from any visible Elementor accordion/toggle, or from a post's `_monem_faq` meta.
- `/llms.txt` is now generated live: who he is, key facts, every package and price, case studies, all articles.
- AIOSEO: explicit Facebook, Instagram and LinkedIn URLs (it was guessing X, TikTok and Pinterest URLs from one username);
  sitemap limited to posts, pages, portfolio and categories (attachments, 447 thin tag archives and old product types removed);
  tag archives set to noindex.
- noindex: Meeting Schedule (duplicate of /consultation/) and the older Media Buying Packages page (duplicate tiers and old Stripe links).

## Headings, content and media
- Every page now has one H1: the theme printed page and post titles as H3, and the home hero name as H2.
  Pages whose content already has its own H1 keep the title as H3.
- Blog heading "News Feeds" is now "Media Buying & Marketing Blog".
- 70 of 72 posts were "Uncategorized". They now sit in 8 topic categories with descriptions.
- One post that missed its schedule a year ago (Unlock the Secrets to Driving Organic Traffic) is published, with a featured image.
- Alt text: 117 images had none; 110 in-post images and their media items carried full AI image prompts (up to 600+ characters).
- Meta titles and descriptions rewritten for Home, About, Services, the 3 package pages, Portfolio, Contact and Blog.
  "100% job success rate" was dropped from the home description until it is re-checked on Upwork.
- Author box under every post (photo, bio from Users > Profile, consultation button).

## Repairs
- Elementor warning logged ~940 times a day ("display_name on false"): 135 items belonged to a deleted user; reassigned.
- Contact form: the message box was raw HTML, not a form field, so it was never validated; now a real field.
  Duplicate "Email Marketing" option removed, "FBA" is "Amazon FBA", budget asks for a monthly ad budget.

## Drafts for you to review (not live)
- **Home – FAQ v1** (page 4531): the live home page plus an 11-question FAQ section (price, platforms, ad spend,
  minimum budget, timeline, reporting, account ownership, location, consultation, Upwork) and a consultation button.
- **3 articles** written from the topics you post about in Arabic (ideas only, no videos):
  4532 reading competitor ads in Meta Ad Library / TikTok Creative Center / Google Ads Transparency Center,
  4533 creative fatigue, 4534 cheap vs quality leads. Each has a meta description, category, image and FAQ schema.

## Round 2 (same day, on Monem's go-ahead)
- FAQ section (11 questions) added to the live home page (page 28) rather than swapping the front page,
  so the menu link, SEO settings and translations stay attached. Previous layout saved in the
  `_monem_elementor_backup_20261019` meta and the server backup folder; the draft copy (4531) is now private.
- The 3 articles are published.
- Arabic: the machine translation spelled the name "مونيم"; it is now "منعم". The home title, FAQ heading and
  questions, bio and About description now use "ميديا باير", marked as reviewed in TranslatePress.
- Comments: all 67 ever received were spam waiting in moderation. They are in the spam folder, and comments
  and pingbacks are closed on posts and pages.
- Plugin updates, one at a time with a folder backup and an automatic rollback check: Limit Login Attempts 3.3.10,
  MC4WP 4.14.1, Koalendar 1.0.6, Setmore 12.8, Site Kit 1.189.0, Redux 4.5.16 (theme options verified
  unchanged), CMB2 2.13.4. Backups: `private-backups-moved-from-public_html/plugins-before-update/`.
- Left for a supervised update: Elementor 4.1.4 → 4.3.5, AIOSEO 4.9.10 → 5.0.3, TranslatePress 3.2.3 → 3.3.8
  (larger changes that can affect layout or settings), and WPS Hide Login (controls the login URL).

## Round 3: remaining plugin updates (TranslatePress deliberately left alone)
Safety net taken first: full database dump (`private-backups-moved-from-public_html/db-before-plugin-updates/`),
a separate dump of the AIOSEO tables and options, a copy of each plugin folder, and a rendered snapshot of
19 pages (EN/AR/ES): headings, every Elementor widget, images, links, forms, iframes, Stripe links, schema,
title, description, canonical, robots and all visible text. Two snapshots in a row matched exactly.
- Elementor 4.1.4 → 4.3.5: `wp elementor update db` ran only its per-version step (no data migration), CSS regenerated.
  Elementor settings unchanged; all 15 Growth theme widgets still registered.
- AIOSEO 4.9.10 → 5.0.3: all 591 per-page SEO rows, all settings, robots.txt, sitemaps and llms.txt identical;
  the child theme's schema, robots and sitemap filters still apply.
- WPS Hide Login 1.9.19 (custom login URL verified before and after), Akismet 5.7.2 and Disabled Source 1.8.3 (both inactive).
- Result against the original snapshot: no difference on any page except that Elementor now labels its
  heading/image/divider stylesheets as separate files (the same files were loaded before).
- Log entries during the update window: one AIOSEO fatal and two warnings at the moment its files were being
  replaced, and one Elementor cron notice during its DB step; none recur.
- Elementor 4.3 bundles the WordPress MCP Adapter, whose default server logged 3 errors on every REST request.
  Turned off with `add_filter( 'mcp_adapter_create_default_server', '__return_false' );` in growth-child/functions.php;
  Elementor's own MCP server and the Novamira connector are unaffected. Log is clean since.

## Round 4 (2026-11-28): speed, Media Buying, Industries, Ad Videos
Measured with Lighthouse (mobile) from a real browser before and after each change.
- Speed. The title banner on every inner page and post is `uploads/2024/02/Abdelmonem-Hassan-Picture.webp`
  (set in Theme Options, under a 90% dark overlay). It was 483 KB; recompressed in place to 34 KB (original kept in
  `private-backups-moved-from-public_html/images-before-recompress/`). About 77 → 86, package page 78 → 94,
  Portfolio 76 → 89, about 450 KB less per page. Homepage stayed in the 90s, articles 99.
- Growth Core requested `growth/assets/css/font-awesome-5-pro.css`, which does not exist, on every page (a failing
  stylesheet request). `inc/monem-perf.php` skips it while the file is missing; pages are pixel-identical.
- Theme Options (Redux) changes now clear the WP Rocket cache (`inc/monem-perf.php`).
- New pages, built with the site's own Elementor/Growth widgets and editable in Elementor:
  `/media-buying/` (4599), `/industries/` (4600), `/ad-videos/` (4601). First person, Monem's own pricing
  (media buying links to the existing Focused/Expansion/Growth package pages, not AdvanSEM's agency prices).
  Each has an FAQ (FAQPage schema), meta title/description; Media Buying and Ad Videos carry Service + Offer schema
  read from the visible prices; all three are in llms.txt and the sitemap. Lighthouse mobile 99 / 99 / 97.
- 26 ad video samples copied from AdvanSEM's media into this site as `monem-ad-video-sample-*.mp4` (+ posters).
  They are fictional-brand samples with no AdvanSEM branding inside (checked frame by frame); 20 are shown,
  click-to-play, nothing downloads until play. The page says plainly they are samples for fictional brands.
- Menu: Services › Media Buying now opens the new page (budget sub-items unchanged); Ad Videos and Industries added.
- Contact form: "Ad Videos" option; `/contact/?service=Ad%20Videos` pre-selects it (used by the order buttons).
- Arabic: name fixed again to "منعم" where machine translation wrote "مونيم"; "Media Buying" → "ميديا باينج".
- Page generator kept at `build_pages.py` (the content of the three pages lives there).

### Cloudflare (set up 2026-11-28, waiting for the nameserver switch)
- Zone `abdelmonemhassan.com` created in Monem's Cloudflare account (Free plan, status pending).
  Nameservers to set at GoDaddy: `aurora.ns.cloudflare.com`, `piers.ns.cloudflare.com` (same as advansem.com).
- 15 DNS records: the 14 found at GoDaddy copied exactly (A @, CNAME www/webmail/autodiscover/autoconfig/_domainconnect,
  DKIM secureserver1/2, MX, SRV _autodiscover._tcp, TXT SPF ×2, Google and OpenAI verification) plus the missing
  `A mail → 198.12.243.34`, which fixes email delivery to info@abdelmonemhassan.com.
- Every record is DNS only for now, so the switch changes nothing for visitors. The origin has a valid Let's Encrypt
  certificate; once Cloudflare reports the zone active and its edge certificate issued, turn the orange cloud on for
  `abdelmonemhassan.com` and `www` only (never for mail records).
- Settings mirror advansem.com: SSL Full (strict), Brotli, HTTP/3, Early Hints, TLS 1.3 (minimum 1.2), automatic HTTPS
  rewrites, Rocket Loader off, browser cache TTL "respect existing headers".
- Page-cache rules (request + response phase, adapted from advansem.com, excluding wp-admin, .php, sitemaps, feeds,
  llms.txt, booking pages, previews and logged-in visitors) are created **disabled**: enable them only once
  WordPress can clear Cloudflare on every edit (needs a purge-only API token), or edits could stay hidden up to 4 hours.
- The API token shared in the chat screenshot should be deleted in Cloudflare once the proxy is on.

### Found, needs you
- **Email to info@abdelmonemhassan.com cannot be delivered.** The MX record points to `mail.abdelmonemhassan.com`,
  which has no DNS record. The mailbox exists on the hosting server (198.12.243.34). The fix (A `mail` → `198.12.243.34`)
  is already in the Cloudflare zone and takes effect when the nameservers are switched.
- **Nameservers switched (2026-11-28), verified:** the .com registry and Google/Cloudflare resolvers return
  `aurora`/`piers.ns.cloudflare.com`; no DNSSEC DS record; all records resolve as before (A, www, webmail,
  autodiscover, MX, SPF, DKIM, SRV, verification TXT); `mail.abdelmonemhassan.com` now resolves to 198.12.243.34 and its
  mail server answers on port 25, so email delivery is fixed. Site still served directly by Apache (DNS only): 200 on
  home, /ad-videos/, /ar/, /llms.txt; www redirects 301.
- **Proxy on (2026-11-28).** Universal edge certificate Active (Let's Encrypt, to 2027-02-26); Monem switched the
  `abdelmonemhassan.com` A record and `www` CNAME to Proxied; every mail-related record stays DNS only.
  Verified through the Cloudflare edge (104.21.44.206): home, Ad Videos, Media Buying, Industries, /ar/, /es/,
  Contact, About, Portfolio, Blog, llms.txt, sitemap.xml, robots.txt, theme CSS and an ad video all 200 from
  `server: cloudflare`, HTML compressed with Brotli, no PHP fatals; static files cached at the edge (HIT); www → apex
  and http → https 301; the custom login page and the CF7 REST endpoint work; `APP-DATA.SQL` still 403.
  PHP sees the real visitor IP (REMOTE_ADDR equals CF-Connecting-IP), so Limit Login Attempts keeps working per visitor.
  Public resolvers return Cloudflare IPs for @ and www, 198.12.243.34 for mail.
- Cloudflare's "origin IP partially exposed" note is expected: mail/webmail/autodiscover share the server IP and must
  stay DNS only for email to work.
- DMARC added 2026-11-28 (p=none, reports to Cloudflare DMARC Management).
- Still open: delete the API token shown in the chat screenshot; page-cache rules stay disabled until a purge-only
  token is connected to WordPress.

## Needs your decision or input
1. Confirm these FAQ answers before publishing: campaigns run in the client's own ad accounts; ad spend is paid
   to the platform, not included in the fee; first 2–4 weeks are testing; you audit tracking before spending.
2. Re-check "Top 3%" and "100% Job Success" on Upwork; a public listing for "Monem H." shows 4.9 stars from 36 reviews.
3. Location: LinkedIn says Florida, United States; the site says remote, worldwide. Pick one and use it everywhere.
4. Update the TranslatePress Business add-on (1.6.3 against core 3.2.3); it logs warnings from its language popup.
5. Test the Stripe "Purchase Now" links; they cannot be checked from the server.
6. Submit `sitemap.xml` in Google Search Console and Bing Webmaster Tools.
7. Comments are open on posts with no spam filter (Akismet is inactive).
8. Optional: link your Person entity to AdvanSEM as founder, or keep the two fully separate.

## 2026-12-02: email client, hero particles, clean-up
- **Email in Apple Mail stopped after the Cloudflare proxy went on**: the account used `abdelmonemhassan.com` as its
  IMAP/SMTP server, which now points to Cloudflare (web traffic only). Fixed by using `mail.abdelmonemhassan.com`
  (IMAP 993 SSL, SMTP 465 SSL); its certificate covers mail/webmail/autodiscover/autoconfig. Confirmed working.
- **Hero particles only started after a mouse move/tap.** Cause: WP Rocket "Delay JavaScript execution" holds every
  script, and Growth Core starts the particles from Elementor's front-end scripts. `inc/monem-perf.php` now excludes
  only the particle library (`growthcore/assets/js/particle-min.js`) and a tiny starter script from the delay, starts
  each particle section on page load, then removes `particle-active` so Growth Core does not start it twice.
  Verified in a real browser (desktop + mobile, EN/AR/ES): particles run before any interaction, still one canvas
  after interaction, no errors. Previous file: `private-backups-moved-from-public_html/child-theme-before-particles-20261202/`.
- **Clean-up** (snapshot of 16 pages before/after: identical text and structure, no new log entries):
  - Deactivated (not deleted) **Unyson** (abandoned framework; nothing on the site uses it; logged deprecation
    warnings) and **Mailchimp for WP** (no API key, its one form is not placed anywhere).
  - Theme Options custom CSS: the `.subs-box` background image URL changed from `http://` to `https://`.
  - Checked and kept: Element Ready Lite (it builds the site footer, template 2754), Endurance Page Cache mu-plugin
    (host plugin, cache level 0, so no double caching with WP Rocket), the Customizer CSS that hides the
    TranslatePress language popup (the popup's add-on still logs warnings; fixing it needs the TranslatePress
    Business update), Duplicate Page, CMB2, Classic Editor, Setmore/Koalendar (used on Consultation/Meeting pages).

## 2026-12-04: Consultation page switched to the free Koalendar booking
- `/consultation/` (page 2361) now shows the free Koalendar booking widget (`[koalendar link="https://koalendar.com/e/meet-with-monem"]`,
  the same one as `/meeting/`). The widget was already on the page but hidden; it is now visible on desktop, tablet and mobile.
  The paid Setmore iframe (`https://monem.setmore.com/monem`) was taken off the page.
- The paid version is kept as a **draft page 4611 "Consultation – Paid (Setmore) – saved copy"** (exact copy of the old layout,
  noindex), plus the old layout in the `_monem_elementor_backup_20261204` meta on page 2361. To bring it back: open page 4611
  in Elementor, copy the HTML widget into /consultation/ (or publish 4611 under a new address).
- Verified: /consultation/, /ar/consultation/, /es/consultation/ load the Koalendar booking at full width on desktop and
  mobile, no script waits for interaction, no errors; Koalendar's booking page loads and allows embedding.
