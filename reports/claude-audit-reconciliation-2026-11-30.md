# Claude Audit Reconciliation — IPTV-Playlist.m3u

Date: 2026-11-30
Base: `main` at `971b271a7dc14482b6296f0c8861d955651a21b3`
Playlist blob before repair: `05f2a3643e2ba84631ec6e3ad920c0b582e4afbd`

## Scope and baseline

The independent recount covers 1,230 regular primary entries in 11 active groups. Backup, New Channels, New Backups and Review are excluded. Stream playback/health is explicitly out of scope.

| Check | Before | After this repair | Assessment |
|---|---:|---:|---|
| Regular entries missing a local logo | 55 | 55 | Still unresolved; one official-source lookup hint added for Lucha Plus |
| Regular entries missing country | 47 | 46 | TNT Sports 1 assigned GB from its official UK service identity |
| Regular entries with `tvg-language="und"` | 170 | 167 | Zodiak TV, Takbeer TV UK and TNT Sports 1 corrected from source evidence |
| Bangladesh group entries with non-BD country | 13 | 12 | Biswa Bangla 24 corrected from BD to US; remaining 12 are diaspora feeds |
| Regular identities without usable current/future EPG rows | 673 | 673 | No unsupported mappings invented |

## Verified metadata corrections

- **Biswa Bangla 24** — `tvg-country=US`. The broadcaster is a US-based Bengali-language diaspora service. Its Bangladesh group placement is retained because content/language, not only broadcaster origin, governs this playlist grouping. The same exact-ID Backup entry receives the identical country correction.
- **Zodiak TV** — `tvg-language=ben`. Current Indian channel directories identify it as a Bengali-language service.
- **Takbeer TV UK** — `tvg-language=urd;eng`. Ofcom's historical broadcast finding says the service broadcasts mainly in Urdu; the broadcaster's own description supports English and Urdu. The current iptv-org profile lists Arabic, so this is a documented source conflict; the official/regulatory evidence was preferred for this exact UK service.
- **TNT Sport 1** — canonicalized to **TNT Sports 1**, with `tvg-country=GB` and `tvg-language=eng`, following the UK service's official channel listing. The legacy opaque `tvg-id` is retained to avoid breaking existing guide identity.

The metadata backfill utility now supports exact-ID forced corrections to already-populated attributes, not just filling blanks. Its regression test verifies correction, no duplicate attributes, unchanged URL inventory and unchanged entry count.

## EPG findings — no safe additional mappings

Independent parsing of `reports/epg-channel-mapping.csv` for the 1,230 current primary rows gives:

- 557 identities currently mapped to schedule data.
- 635 identities with `NO_GUIDE_HIT`.
- 38 identities marked `MAPPED_NOT_CURRENTLY_FOUND`.
- Total without usable current/future schedule rows: **673 (54.7%)**.

The generated EPG report shows the Pakistan Free-EPG request returning HTTP 503. The current EPGShare public index and the additional weekly EPG catalogue checked for this pass do not offer Bangladesh or Pakistan country packs. A further check of EPG.PW found an India package and several other country packages, but no Bangladesh or Pakistan packages; the provider says its data is machine-processed without manual intervention. Its India XMLTV feed could not be inspected by the available research interface, so its channel IDs, schedule freshness and title quality remain unverified. It is recorded as a future source candidate, not added to the production pipeline. The repository's strict candidate audit has zero exact schedule-backed candidates across its configured sources for its currently unmapped identities. Accordingly, this repair does **not** add guessed EPG IDs, generic-name matches, static schedules, or unrelated schedules. Existing guide IDs and EPG sources are unchanged.

Bangladesh and Pakistani schedules remain the highest-value EPG research gap. A future improvement needs an identifiable broadcaster/provider schedule feed whose XMLTV IDs demonstrably refer to these exact channels.

## Country versus ID suffix conflicts

The `tvg-id` suffix is a legacy/XMLTV identity convention, not a universal assertion of broadcaster origin, stream-host location, or current feed market. It is unsafe to rewrite all suffix/country mismatches mechanically. The following examples remain intentionally unchanged:

- **Al Wafa Tarim TV** — Indonesian origin/country; legacy `.ye` ID retained.
- **Hadi TV 1 / Hadi TV Dua** — Iraq country metadata; legacy `.pk` IDs retained.
- **The Islamic Network (TIN TV)** — Trinidad and Tobago (`TT`); legacy `.us` ID retained.
- **Eurosport 1 Hungary** — Hungary edition represented by the `@Hungary` qualifier on a legacy `.fr` identity.
- **FashionTV** — France country metadata; legacy `.ru` ID retained.
- **360TuneBox** — Poland (`PL`) is supported by the Canadian regulator's origin-country decision; legacy `.nl` ID retained.
- **Bollywood** — Indian country metadata; legacy `.ru` ID retained.

Likewise, `.uk` versus `GB` is a known territory-code convention. The audit should flag these as review diagnostics, not auto-corrections. Biswa Bangla 24 was corrected because its US broadcast origin is supported independently, not merely inferred from its ID suffix.

## Findings deliberately preserved for owner review

- **Amar Bangla** still has `tvg-chno="1263"`. This is anomalous beside the other Bangladesh entries, but channel numbers are owner-assigned and the existing tests explicitly protect them from inferred sequential renumbering. Number 68 is already assigned to Aakaash Aath in Indian Bangla. No channel numbers, relative order or category placement were changed.
- **Sparkle Movies**, **PTV Sports** and **Red Bull TV** have same-host/path route families where the query string differs. These are not byte-identical URLs. Query parameters may carry ad macros, signed access or expiry information. The repository policy prohibits deleting or changing existing stream rows during metadata maintenance, so all routes remain intact for manual review.
- Mixed-script labels **MMA TV com 格斗**, **Музыка 1 International**, and **Первый Музыкальный RU BY** were retained. The non-Latin and Latin terms may encode service language/territory branding; no stronger canonical broadcaster spelling was established.
- **55 logo gaps** remain. No lookalike or placeholder art was invented. The official [Lucha Plus site](https://luchaplus.com/) is now registered as an exact page hint for the logo-localization engine; the local logo file and playlist logo field were not changed in this pass.

## Integrity guarantees for this change

- No stream URLs changed.
- No playlist rows added or removed.
- No group assignments or ordering changed.
- No channel numbers changed.
- No EPG IDs, aliases, source lists or XMLTV files changed.
- No Review or stream-health state changed.
- The only playlist edits are the Biswa Bangla 24 country correction (primary and exact-ID Backup), Zodiak and Takbeer language corrections, and the TNT Sports 1 name/country/language correction.

## Research references

- [Ofcom broadcast bulletin on Takbeer TV](https://www.ofcom.org.uk/siteassets/resources/documents/about-ofcom/bulletins/content-sanctions-and-adjudications/takbeer.pdf?v=333213)
- [Takbeer TV official channel description](https://www.youtube.com/channel/UC02ye4kymu6nIVRgmu06Qig)
- [Zodiak TV channel listing](https://tvatlas.app/channel/ZodiakTV.in)
- [UK TNT Sports channel numbers](https://www.storefront.btc.digital-cms.bt.com/help/tnt-sports/using-tnt-sports/tnt-sports-channel-numbers)
- [Biswa Bangla 24 official channel](https://www.youtube.com/channel/UCUTNyWUzVsyAhfOSxKvJ0Yw)
- [Lucha Plus official site](https://luchaplus.com/)
- [iptv-org EPG contribution rules](https://iptv-org.github.io/epg/CONTRIBUTING.md)
- [iptv-org API](https://iptv-org.github.io/api/)
- [EPGShare public source index](https://epgshare01.online/epgshare01/)
- [epg.today public EPG packages](https://epg.today/free?lang=en)
- [EPG.PW country-specific XMLTV packages and provider methodology](https://epg.pw/xmltv.html?lang=en)
