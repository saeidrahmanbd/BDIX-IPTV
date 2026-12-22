# BDIX-IPTV SEO Audit & Search Visibility

## SEO audit — 2026-12-22

**Scope note:** Google sitemap submission, sitemap re-indexing and repeated Google indexing requests are explicitly excluded from the active improvement plan at the owner's direction.

### Evidence captured from the owner's dashboards

- Google Search Console (last 28 days, captured 22 December): 4 clicks, 24 impressions, 16.7% average CTR and 23.7 average position. The Insights comparison showed clicks down 93% and impressions down 95% versus the previous period. These are dashboard observations, not proof of a technical penalty.
- Search queries with impressions included "iptv bangladesh github", "iptv github bangladesh", "m3u playlist link bangladesh", "bd iptv" and "bangladesh m3u github".
- Search Console page rows showed the playlist guide at 2 clicks / 13 impressions and homepage at 2 / 8; Playlist Studio and Bangla IPTV had impressions but no clicks in the captured report.
- GitHub repository traffic (last 14 days): 24,104 clones, 3,178 unique cloners, 2,207 views and 866 unique visitors. Referring sites included github.com (777 views), Google (179), Bing (19), the GitHub Pages site (35) and chatgpt.com (13). Popular content included the repository overview (1,109 views), Master playlist (324) and International playlist (115).
- These measurements use different reporting windows and definitions. Clones are not website visits or necessarily distinct human users; do not combine them into a single conversion rate.

### Repository and website checks

- Live homepage crawl confirms that the site currently exposes its six-page landing-page navigation and describes the Master Playlist, International Playlist and Master-only XMLTV EPG.
- The repository still has six canonical landing pages in both sitemap formats, unique page metadata, structured data and SEO validation / IndexNow workflows.
- Updated the homepage sitemap `lastmod` from 2026-12-17 to 2026-12-22 to match the homepage content/metadata update visible in the repository. Other page dates were left unchanged because no corresponding page-content edit was verified in this audit.
- Removed a duplicate `repository-snapshot` HTML anchor from the README.
- The project-level `docs/robots.txt` remains unable to serve as the host-root `https://saeidrahmanbd.github.io/robots.txt`. A separate user-site Pages repository or host-level configuration is required.
- Search Console's sitemap processing and URL indexing still require account-side verification. IndexNow acceptance, when successful, means a notification was received; it does not guarantee crawling, indexing or ranking.

### Prioritized next actions

1. Do not repeat Google sitemap submissions or indexing requests as part of routine maintenance; the owner has confirmed this route repeatedly fails. Keep it outside this SEO workstream.
2. Improve the distinction between homepage Bangladesh IPTV / Bangla TV intent and the playlist guide's direct M3U URL / setup intent; keep query terms natural and avoid repetitive keyword insertion.
3. Build relevant, genuine references from IPTV player documentation, Bangladesh technology communities and project directories. Avoid paid link schemes, link exchanges at scale or automated backlink blasts.
4. Track clicks, impressions, query groups and landing pages over a consistent 28-day window. Treat the current low-volume sample as directional, not a stable ranking trend.
5. Maintain Bing Webmaster Tools and IndexNow for supported discovery updates, but do not treat notification acceptance as a ranking or indexing guarantee.

This document records the repository's search-engine setup, the public pages intended for indexing, and the off-site actions that help people discover the project. It is an operational checklist, not a claim that the site currently ranks for particular keywords.

## Latest SEO follow-up — 2026-12-17

- Corrected the repository README's playlist comparison: the International Playlist is explicitly documented as the complete superset containing every Master Playlist channel, plus eligible worldwide channels and its Adult-only category.
- Aligned the English homepage and playlist guide hero/FAQ copy with the verified Master-to-International relationship. Updated their structured-data `dateModified` values and the corresponding XML sitemap `lastmod` dates.
- Refreshed README EPG wording from the 17 December source audit: 1,011 Master Playlist IDs audited, 540 mapped (53.4%), and 495 with usable current/future source schedules (49.0%). These are upstream source-audit metrics only. The 17 December Update Report still marks published XMLTV mapping and programme coverage **PENDING**, so the README now clearly separates source availability from validated public-guide coverage.
- Replaced the README's stale 7 December queue totals with current Master Backup row count (456) and explicitly dated International Backup/Review counts from the 14 December audit (523 / 1,134). The latest reports remain authoritative because queue contents change during maintenance.
- Fixed a literal escaped-newline defect between the README's Sports IPTV guide link and the Compatible IPTV Players heading.
- The six canonical pages remain listed in `docs/sitemap.xml`. The project-path `docs/robots.txt` still cannot satisfy the host-root `https://saeidrahmanbd.github.io/robots.txt` location. That requires a separate user-site Pages repository; it is not safely fixable inside this project repository.
- Rechecked the public repository About description on 17 December. It accurately describes the two playlist collections and the EPG. The GitHub connector still does not expose the About/topics editor, so no unsupported metadata mutation was attempted.
- Search indexing remains a separate Google Search Console task. No new Search Console crawl/indexing result was available during this repository edit; the 14 December indexing statuses and performance figures below are historical, not current confirmation.

## Latest SEO follow-up — 2026-12-14

- Fresh technical crawl: all six public landing pages returned HTTP 200, were indexable, had unique titles and descriptions, one H1 each, no missing image alt text and zero detected crawl issues.
- The crawler did not associate any of the six pages with the XML sitemap, although the repository sitemap contains all six canonical URLs. The sitemap source is structurally consistent; verify Google's sitemap submission and processing in Search Console.
- Google URL Inspection: homepage, Bangla guide, playlist guide and Playlist Studio remain "Crawled — currently not indexed". The EPG and Sports guide URLs are currently "URL is unknown to Google".
- Final Search Console data for Nov 14–Dec 11: 27 clicks and 260 impressions. Page totals: homepage 14/105, playlist guide 9/111, Bangla guide 2/33, Playlist Studio 2/9. Daily reporting shows zero data from Nov 24 onward; confirm this reporting gap in Search Console before treating it as a visibility loss.
- Strengthened the shared main navigation so all six canonical landing pages are directly linked from every public page. Updated the affected pages' structured-data modification dates and XML sitemap lastmod values.
- The project repository's `docs/robots.txt` is served below `/BDIX-IPTV/`; it cannot act as the host-root `https://saeidrahmanbd.github.io/robots.txt`. The connected GitHub account does not currently expose a `saeidrahmanbd.github.io` user-site repository, so host-root robots configuration remains an account-level hosting task.

## Latest SEO maintenance — 2026-12-07

- Differentiated homepage brand intent from the Bangladesh IPTV M3U playlist guide, while retaining natural keyword coverage and aligning social titles.
- Added contextual links from the playlist guide to the new sports and XMLTV guides, and updated its structured-data modification date.
- Updated structured-data modification dates for changed English pages and kept the XML sitemap dates aligned with actual page changes.
- Added dedicated XMLTV EPG and sports IPTV guides with unique metadata, canonical URLs, internal links and FAQ structured data.
- Expanded automated checks for HTML nesting, metadata consistency, hreflang, JSON-LD validity and sitemap parity.
- The SEO validation workflow passed on `main`, and the GitHub Pages deployment completed successfully with the six-page sitemap and existing robots-file packaging checks.
- IndexNow verified its public key and accepted the notification for all six canonical pages (HTTP 200). This confirms receipt, not crawling or indexing.

## Public pages

The six canonical public pages are:

- [English homepage](https://saeidrahmanbd.github.io/BDIX-IPTV/)
- [Multi-country IPTV M3U playlist guide](https://saeidrahmanbd.github.io/BDIX-IPTV/playlists.html)
- [বাংলা IPTV পৃষ্ঠা](https://saeidrahmanbd.github.io/BDIX-IPTV/bangla-iptv.html)
- [Playlist Studio for Windows](https://saeidrahmanbd.github.io/BDIX-IPTV/playlist-studio.html)
- [XMLTV EPG setup and troubleshooting guide](https://saeidrahmanbd.github.io/BDIX-IPTV/epg-guide.html)
- [Sports IPTV M3U guide](https://saeidrahmanbd.github.io/BDIX-IPTV/sports-iptv.html)

The public sitemap files are:

- [XML sitemap](https://saeidrahmanbd.github.io/BDIX-IPTV/sitemap.xml)
- [Text sitemap](https://saeidrahmanbd.github.io/BDIX-IPTV/sitemap.txt)

All six canonical HTML pages (homepage, playlist guide, Bengali page, Playlist Studio page, XMLTV EPG guide and sports IPTV guide) are listed. Playlist files, generated reports, internal documentation, logos and workflow files are not standalone search landing pages and are not included in the sitemap.

## Implemented on the website and in the repository

- Distinct page titles and meta descriptions for the English homepage, English playlist guide, Bengali landing page and Playlist Studio product page.
- Self-referencing canonical URLs and matching Open Graph URLs.
- Reciprocal English/Bengali language alternates on the English homepage and Bengali page.
- Open Graph and Twitter sharing metadata with descriptive image alternatives.
- WebSite, WebPage, CollectionPage and BreadcrumbList structured data where appropriate.
- Descriptive internal links connecting the homepage, playlist guide, Bengali page, EPG guide, sports guide and Playlist Studio page.
- XML and plain-text sitemaps containing only the canonical public landing pages.
- An IndexNow key file and GitHub Actions notification workflow for participating search engines when public landing pages change.
- A GitHub Actions SEO validation workflow that checks titles, descriptions, canonical URLs, indexability, H1 headings, image alt text, local links and sitemap consistency.

The project homepage uses a GitHub Pages project URL under the saeidrahmanbd.github.io host and the BDIX-IPTV path. Search engines look for robots.txt at the host root (https://saeidrahmanbd.github.io/robots.txt), not at /BDIX-IPTV/robots.txt. The project-path docs/robots.txt is retained because the GitHub Pages deployment pipeline packages and validates it. It is served under /BDIX-IPTV/ and does not satisfy the host-root robots.txt location searched by crawlers. Manage host-root robots directives in the user-site Pages repository that publishes the host root. The deployment workflow now runs when public HTML pages, the shared stylesheet or website assets change. Submit this project's sitemap directly in Search Console and Bing Webmaster Tools.

## Google Search Console

A Google site-verification meta tag is already present in the English homepage. Confirm that the matching URL-prefix property is verified in the Google account that owns the site:

https://saeidrahmanbd.github.io/BDIX-IPTV/

Then:

1. Open [Google Search Console](https://search.google.com/search-console).
2. Select the exact URL-prefix property above.
3. Open **Sitemaps** and submit sitemap.xml (the URL is https://saeidrahmanbd.github.io/BDIX-IPTV/sitemap.xml).
4. Use **URL Inspection** for all six public pages. Check the indexed canonical URL, last crawl and any page indexing issue.
5. Use **Performance → Search results** to compare clicks, impressions, CTR and average position over 28-day periods.
6. Review **Queries**, **Pages**, **Countries** and **Devices** separately. Prioritize Bangladesh and India, and compare desktop with mobile.
7. Request indexing after meaningful page changes only. Repeatedly submitting an unchanged URL does not make Google crawl it faster.

Google treats sitemap submission as a discovery hint, not a guarantee of crawling or indexing. Search Console is the authoritative place to inspect Google's actual status for this property.

## Bing and other IndexNow participants

The repository includes an IndexNow workflow. When one of the public landing pages or the XML sitemap changes on main, GitHub Actions checks that the public verification-key file is reachable and submits all six canonical page URLs to IndexNow.

- [Bing Webmaster Tools](https://www.bing.com/webmasters/about)
- [Bing URL Inspection](https://www.bing.com/webmasters/help/URL-Inspection-55a30305)
- [Bing Sitemaps](https://www2.bing.com/webmasters/help/sitemaps-3b5cf6ed)
- [IndexNow protocol and FAQ](https://www.indexnow.org/faq)

If you already have a verified Google Search Console property, Bing can import that site and its sitemap after you authorize the connection. Otherwise, add and verify the GitHub Pages URL-prefix property in Bing manually, then submit sitemap.xml.

An initial repository workflow run received HTTP 202 from IndexNow, which means the URL notification was received while key validation was pending. After correcting the workflow status handling, the latest run returned HTTP 200, the protocol's successful-submission response. Neither response proves that a search engine crawled or indexed the pages; confirm processing in Bing Webmaster Tools under the IndexNow report. IndexNow notifies participating search engines about URL additions, updates and removals. It is not a Google indexing mechanism; Google does not currently participate in IndexNow. Continue using Google's sitemap and Search Console tools for Google.

## GitHub repository discoverability

The repository's GitHub description, topics, homepage field and README are also discovery surfaces. The current repository already has a homepage URL and relevant topics such as bangladesh-iptv, bangla-iptv, bdix-iptv, iptv-m3u, iptv-m3u8, iptv-playlist and epg.

The repository's live GitHub **About** description and topic list were last checked on 2026-12-17. The current GitHub connector does not expose the repository About/topics editor, so those account-level fields remain a manual follow-up; the README and website have been aligned in this SEO branch.

Current description:

> Free Bangladesh IPTV M3U/M3U8 playlists featuring Bangla TV, Indian, Pakistani, Sports, and international channels, with organized groups, local logos, backup streams, and XMLTV EPG.

The homepage field points to the English landing page. Existing topics already cover Bangladesh IPTV, Bangla TV, BDIX, India IPTV, international IPTV, M3U/M3U8 and XMLTV/EPG. The repository currently uses GitHub's 20-topic allowance, so any future topic additions should replace a less useful topic rather than exceed the limit.

The available GitHub connector can update repository files but does not expose the About/topics editor. No repository description or topic change is pending at this time.

## Off-site discovery and backlinks

External links from relevant pages help people discover the project and help search engines find its public pages. Focus on genuine relevance rather than bulk link submissions.

Recommended actions:

1. Keep the repository's website field pointed to the English homepage (already configured).
2. Keep the English homepage, Bengali landing page and playlist guide linked from the root README (already present).
3. Add the project website link to relevant personal or project profile descriptions that you control, including your Facebook profile if appropriate.
4. When sharing the project in IPTV or Bangla-tech communities, provide a useful explanation and link to the playlist guide rather than posting repeated promotional links.
5. Invite genuine references from relevant blogs, app guides or community resource pages when the project is useful to their readers. Avoid paid link schemes, automated comment links and unrelated directory submissions.
6. Keep the public project description consistent across GitHub and social profiles: two distinct IPTV M3U/M3U8 collections: a Master Playlist focused on Bangladesh, India, Pakistan, sports and selected international channels, and an International Playlist focused on channels from countries around the world; also Bangla TV and XMLTV EPG.

External social posts, directory submissions and other account-level changes are not performed by repository workflows. Publish them only from accounts you control and follow each community's posting rules.

## Search topics to measure

These are query themes to observe in actual search reports; they are not claims that the site currently ranks for them.

| Search theme | Example searches |
|---|---|
| Bangladesh IPTV | Bangladesh IPTV, Bangladeshi IPTV, BDIX IPTV |
| Bangla TV | Bangla TV channels, Bangla IPTV, বাংলা টিভি চ্যানেল |
| M3U playlists | Bangladesh IPTV M3U, Bangla IPTV M3U playlist, M3U playlist Bangladesh |
| India collection | India IPTV M3U, Indian Bangla TV playlist |
| Master Playlist | Bangladesh IPTV M3U, India IPTV M3U, Pakistan IPTV, sports IPTV playlist |
| International collection | International IPTV M3U, worldwide country-based TV channels, expanded Master Playlist superset, Adult IPTV category |
| Sports IPTV | Sports IPTV M3U playlist, cricket IPTV channels, football IPTV M3U |
| XMLTV EPG | IPTV XMLTV EPG setup, tvg-id matching, missing IPTV programme guide |
| Bengali-language discovery | বাংলাদেশি IPTV, বাংলা IPTV M3U, বাংলা টিভি প্লেলিস্ট |

Use Search Console data to decide which topics merit clearer explanations. Do not repeat search phrases unnaturally or add content that does not help a visitor.

## Review schedule

| Frequency | Review |
|---|---|
| Monthly | Compare Search Console clicks, impressions, CTR and queries for the last 28 days against the previous 28 days. |
| Monthly | Check Bing Webmaster Tools indexing and sitemap status. |
| After meaningful page changes | Check the URL in Search Console and confirm the IndexNow workflow completed successfully. |
| Quarterly | Review titles, descriptions, language alternates, public links, page usefulness and the repository About details. |

## Measurement limits

- Search engines decide whether and when to crawl, index and rank pages. Sitemap submissions and IndexNow notifications do not guarantee inclusion.
- Search Console measures Google Search performance, not all search engines or actual IPTV viewing.
- A click on an M3U URL does not prove that a stream played.
- Public search-result spot checks are not a substitute for Search Console or Bing Webmaster Tools indexing reports.
- No README, keyword, structured-data block or backlink guarantees a ranking position or AI Overview citation.

## SEO roadmap implementation — 2026-12-07

- Homepage positioning now emphasizes the BDIX-IPTV brand, Bangla TV and multi-country collections; the playlist guide retains the Bangladesh IPTV M3U download intent.
- Added focused sports IPTV and XMLTV EPG guides to answer distinct setup and troubleshooting searches.
- Added both guides to the XML and text sitemaps and the IndexNow URL submission list.
- Retained `docs/robots.txt` for compatibility with the existing Pages deployment pipeline, while documenting that project-subpath robots files do not replace host-root robots directives. Host-root rules remain a user-site Pages repository task.
- Playlist data, stream references, logos, playlist maintenance workflows and schedules were not modified.

## Live project statistics — 2026-11-23

The English homepage now includes a project-statistics section that combines:

- GitHub Shields badges for repository stars, forks, open issues and latest commit. These are live external badges and may be briefly cached.
- The generated project dashboard at `assets/dashboard.svg`, linked to the detailed [Update Report](../reports/Update%20Report.md).
- A link to the repository's operational reports and GitHub Actions runs.

### Metric definitions and freshness

The dashboard is a generated snapshot, not a second-by-second monitor. The existing `scripts/generate_dashboard.py` builds it from playlist files and audit reports during the scheduled playlist-maintenance and EPG-publication workflows.

The generator compares report fingerprints with current playlist inputs and labels stale or unavailable metrics rather than presenting them as current. EPG metrics remain **PENDING** unless the published XMLTV guide, freshness status and two-playlist audit checks pass. Stream-health metrics describe probes from GitHub-hosted runners and do not guarantee playback from Bangladesh, a particular ISP, region or IPTV application.

The dashboard currently reports the latest generated values in [Update Report](../reports/Update%20Report.md). Do not copy these values into page metadata or structured data as permanent facts.

### Search performance measurement

The website does not currently expose Google Search Console or Bing Webmaster Tools performance data inside the public dashboard. Search clicks, impressions, CTR, average position, indexed-page status and query performance must be read from the verified owner accounts. No search traffic or ranking numbers should be inferred from GitHub stars, forks, playlist rows, or workflow runs.

For Google measurement, use the exact URL-prefix property and the steps in the [Google Search Console section](#google-search-console). For Bing, use the [Bing Webmaster Tools section](#bing-and-other-indexnow-participants).

### Recent technical SEO change

- Added a project-statistics section to the English homepage using the generated dashboard SVG and live GitHub repository badges.
- Added explicit links to the maintenance report, report directory and GitHub Actions.
- Updated the homepage structured-data `dateModified` and XML sitemap `lastmod` to 2026-11-23 because the homepage content changed.
- Improved the dashboard header contrast in both the generated SVG and its generator so future snapshots retain readable text.
- Kept the four canonical landing pages as the only sitemap entries. The operational dashboard is supporting content, not a separate search landing page.



## Core Web Vitals monitoring — 2026-12-07

A dedicated GitHub Actions workflow, `.github/workflows/core-web-vitals.yml`, measures all six canonical website pages on mobile and desktop using Google's PageSpeed Insights API. It runs weekly (Monday 08:17 Bangladesh time), on public page/style/asset changes, and by manual dispatch.

The workflow stores raw PageSpeed JSON, a CSV summary and a Markdown report as a 90-day Actions artifact. It separates:
- **Field data:** URL-level Chrome UX Report (CrUX) 75th-percentile LCP, INP and CLS when available; origin-level CrUX is clearly labelled as a fallback.
- **Lab data:** Lighthouse performance score, LCP, CLS and Total Blocking Time. TBT is a diagnostic and is not presented as INP.

Field thresholds are LCP ≤2.5 s, INP ≤200 ms and CLS ≤0.10 for good; LCP ≤4 s, INP ≤500 ms and CLS ≤0.25 for needs improvement. If CrUX has insufficient traffic, the report says field data is unavailable rather than inferring a pass from lab tests.

The PageSpeed Insights API is used at low volume (12 requests per run); Google documents the endpoint and mobile/desktop request patterns in its [Core Web Vitals measurement guide](https://developers.google.com/codelabs/chrome-web-vitals-psi-crux).


## On-page SEO improvement — 2026-12-22

- Refined the homepage title, description, social titles/descriptions, H1 and introductory copy to target the observed Bangladesh IPTV / Bangla TV M3U intent while clearly distinguishing the two collections.
- Refined the playlist guide title, description, social metadata and CollectionPage description around its distinct purpose: direct M3U URLs, playlist comparison and player setup.
- Updated the playlist guide's structured-data `dateModified` because its visible title and introductory content were changed.
- Kept canonical URLs, hreflang relationships, existing structured data, page navigation, playlist URLs and stream/EPG claims intact.
- Did not modify or submit the XML sitemap. No Google indexing request was made.
- Repository About description/topics cannot be edited through the currently available GitHub actions; do not claim those settings were changed.

### Search intent map

| Page | Primary intent | Supporting intent |
|---|---|---|
| Homepage | Bangladesh IPTV M3U / Bangla TV | BDIX-IPTV project and collections |
| Playlist guide | Bangladesh IPTV M3U playlist URL | Direct links, playlist comparison, player setup |
| Bangla guide | বাংলা IPTV M3U / বাংলা টিভি | Bengali-language setup and playlist details |
| Sports guide | Sports IPTV M3U | Sports group, channel categories, setup |
| EPG guide | IPTV XMLTV EPG | tvg-id matching, schedule troubleshooting |
| Playlist Studio | Windows M3U editor | M3U8 management, EPG and stream diagnostics |

### Next non-sitemap work

1. Improve genuine external references and community discovery; prioritize relevant player documentation, project directories and helpful technical tutorials.
2. Verify Bing crawling and IndexNow notifications independently of Google sitemap workflows.
3. Review page performance on mobile and reduce unnecessary assets or render-blocking resources only when measurements identify a problem.
4. Track query-level CTR and landing-page performance over comparable periods; revise snippets only when sufficient impressions exist.
5. Keep page claims aligned with the live playlists and the Master-only XMLTV EPG scope.
