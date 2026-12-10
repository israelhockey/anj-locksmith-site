# anjlocksmith.com

Static website for ANJ Locksmith, Brooklyn. Built to rank for Brooklyn locksmith searches and to turn visits into calls.

## Build

    python3 build.py

Python 3 only, no dependencies. Output:

| Folder | What it is |
| --- | --- |
| `out/site` | Production: indexable, sitemap, robots.txt, forwarding pages for old WordPress URLs |
| `out/staging` | Same pages hidden from search engines, for review |
| `out/preview` | Relative links, for the Claude preview |

## Editing

- `build.py` top: phone, address, hours, rating and review count, Google links, Tag Manager ID, Search Console tag, form endpoint.
- `content_core.py`: home page, "What happened?" picker, emergency page, services hub.
- `content_services.py`: the ten service pages.
- `content_areas.py`: Brooklyn neighborhood pages and the areas hub.
- `content_pages.py`: pricing (how it works, no prices), reviews, about, FAQ, contact, guides, privacy, 404.
- `[[path/|text]]` links to another page. `[CAPITALS IN BRACKETS]` marks a fact to confirm and renders highlighted.
- `assets/site.css`, `assets/site.js`: design, menu, open-now badge, picker, callback form, call tracking (dataLayer events `call_click`, `picker_select`, `callback_submit`).

## Deploy (GitHub Pages)

Push to `main`. `.github/workflows/pages.yml` builds and publishes `out/site` with a CNAME for anjlocksmith.com.
In the repo: Settings > Pages > Source: GitHub Actions. Then Settings > Pages > Custom domain: anjlocksmith.com, and Enforce HTTPS.

GoDaddy DNS for anjlocksmith.com:
- A records for `@`: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
- CNAME for `www`: `<github-user>.github.io`
- Delete any old A record pointing at the WordPress host.

## Before launch

- Callback form posts to the Supabase edge function `anj-lead` (project "24 Hour Website"), which emails every lead via Resend to anjlocksmith@gmail.com AND israelhockey2021@gmail.com.
- Add the Search Console verification code (`GSC_TAG`) and submit `/sitemap.xml`. Request removal of any spam URLs from the hacked WordPress site.
- Add a Tag Manager / GA4 container (`GTM_ID`) to count calls.
- Swap in real job photos as they come in.
