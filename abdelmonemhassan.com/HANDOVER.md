# Handover: abdelmonemhassan.com (from the cloud chat of 2026-10-19 → 2026-11-28)

Read this first, then `CHANGES.md` (full change log, rounds 1–4 plus Cloudflare) in this folder.

## Who and what
- Owner: Abdelmonem Hassan ("Monem"), freelance media buyer. Personal brand site, **not** AdvanSEM (his agency,
  advansem.com). Keep the two separate in tone and identity: first person, his own prices, no AdvanSEM branding.
- Stack: WordPress, Growth theme + `growth-child` child theme, Elementor 4.3.5, AIOSEO 5.0.3, TranslatePress
  3.2.3 (EN/AR/ES; intentionally NOT updated), WP Rocket, Contact Form 7, WPS Hide Login, Limit Login Attempts.
- Host: GoDaddy cPanel, server IP 198.12.243.34. Domain registered at GoDaddy, DNS now on Cloudflare.

## Monem's rules (always)
1. Nothing may break. Back up before structural writes; regression-test after.
2. Duplicate before editing live pages; never delete; keep hidden elements.
3. Native Elementor/Growth widgets first.
4. No unverified claims on the site (e.g. "Top 3%", "100% Job Success" are unverified).
5. Don't post his Arabic videos on the website.

## How to work on the site
- Connector: **Monem_Website** (Novamira MCP). Abilities: `novamira/execute-php`, `read-file`, `write-file`
  (PHP only in sandbox), `create-upload-link` (then curl PUT), `run-wp-cli`, `skill-write`; AIOSEO
  `aioseo-posts/seo-data-update` (published posts only). Novamira skill "monem-personal-site" holds site notes.
- Custom code lives in the child theme (copies here in `growth-child/`, byte-identical to live):
  `inc/monem-seo.php` (Person/ProfilePage/Service/FAQPage schema, live llms.txt, noindex rules, H1 fixes),
  `inc/monem-perf.php` (missing Font Awesome stylesheet skip, cache purge on Theme Options save),
  template overrides `site-header.php`, `single.php`, `template-parts/monem-author-box.php`.
- Pages built by `build_pages.py` (Elementor JSON generator): 4599 `/media-buying/`, 4600 `/industries/`,
  4601 `/ad-videos/`. Other IDs: home 28, CF7 form 6. Ad video samples: option `monem_ad_video_library`.
- Server backups: `/home/qyh52kbjm5j7/private-backups-moved-from-public_html/` (outside public_html), including
  the full DB dump and render-fingerprint baselines in `db-before-plugin-updates/`.

## Cloudflare (live since 2026-11-28)
- Account `3483c3ffd54f60da3a2405a58ef54bbd`, zone id `e79a768e367f701fe7ece96fa7045aa4`, Free plan, Active.
  Nameservers aurora / piers.ns.cloudflare.com. Universal SSL Active (to 2027-02-26).
- Proxied (orange): A `abdelmonemhassan.com`, CNAME `www` ONLY. Everything mail-related stays DNS only:
  `mail` (A 198.12.243.34), webmail, autodiscover, autoconfig, MX, SRV, DKIM `secureserver1/2._domainkey`,
  `_domainconnect`, TXT records.
- Settings: SSL Full (strict), Brotli, HTTP/3, Early Hints, TLS 1.3 (min 1.2), auto HTTPS rewrites,
  Rocket Loader off, browser cache TTL "respect existing headers".
- Page-cache rules exist but are **disabled** on purpose: enable only after WordPress can purge Cloudflare on
  save (needs a purge-only API token, "Zone → Cache Purge" for this zone).
- Verified through the edge: all key pages 200, Brotli, static HIT, login page and CF7 work, PHP sees the real
  visitor IP (Limit Login Attempts fine). Email to info@abdelmonemhassan.com now works (was broken: missing
  `mail` record).

## Open items (in order)
1. **DMARC: done 2026-11-28.** Live record: `v=DMARC1; p=none; rua=mailto:…@dmarc-reports.cloudflare.net`
   (Cloudflare DMARC Management; reports under Email → DMARC Management). Do NOT add another `_dmarc` record:
   two DMARC records invalidate each other. Review the reports after 2–4 weeks; if only GoDaddy/secureserver
   and other expected senders pass, change `p=none` to `p=quarantine` by editing the existing record.
2. Remind Monem to **delete the Cloudflare API token** he created and showed in a screenshot (My Profile →
   API Tokens), and regenerate the R2 keys shown in the same screenshot if still in use.
3. Optional: purge-only token + purge-on-save integration, then enable the page-cache rules.
4. From earlier rounds: verify "Top 3%" / "100% JSS" on Upwork; make location consistent (LinkedIn says
   Florida, site says remote worldwide); test Stripe "Purchase Now" links; submit sitemap to Google Search
   Console and Bing; decide whether to link his Person schema to AdvanSEM; TranslatePress Business add-on
   update; Akismet inactive (comments are closed).

## Git
Repo `abdelm0nemh/main`, branch `claude/laughing-hopper-nd1wph` (this work). Commit there; never push to
another branch without asking.
