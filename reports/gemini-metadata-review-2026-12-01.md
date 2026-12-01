# Gemini Metadata Review — 2026-12-01

## Scope

Reviewed the supplied `iptv_metadata_resolved_2026-12-01-v2.csv` against the current `IPTV-Playlist.m3u` entries and available broadcaster, platform, and channel-catalogue evidence. The source CSV contains 32 rows missing `tvg-country` and 40 rows with `tvg-language="und"`.

Country of origin, distribution market, and audio language were evaluated separately. A country suffix, stream host location, content origin, or playlist group was not treated as sufficient evidence by itself.

## Implemented

### Country

- **Unchained TV — US**: filled the missing country. The channel's profile identifies it as a US-founded independent network.
- **Stingray Euro Hits — CA**: corrected the existing `US` value to `CA`. The exact iptv-org channel record identifies Stingray Group Inc., Canada, and English.
- **Vevo Pop Germany — DE**: corrected the country to `DE` only for the exact Germany Rakuten/Amagi feed URL. The same feed is tagged German-language. The feed-specific override avoids changing other Vevo feeds.

### Language

- **Best Action TV — eng**: retained the exact YuppTV channel-language override.
- **Genie K-Drama — eng** and **Genie K-Movie — eng**: the playlist uses the US Samsung TV Plus feed IDs; available feed listings describe English audio/presentation. The Gemini suggestion `kor` was rejected because the channel's Korean subject matter does not establish Korean audio.
- **Metaleitor TV — spa**: exact US feed is identified as Spanish-language.
- **Stingray Euro Hits — eng**: exact iptv-org channel/feed record identifies English.
- **Vevo Pop Germany — deu**: exact Germany feed is identified as German-language.
- **WeatherSpy (India) — hin**: corrected Gemini's `eng` proposal to Hindi, supported by channel-directory records for the India feed.
- **Red Apple 21 — eng**: Fairfax County Public Schools identifies Red Apple 21 as its elementary instructional channel; English is the primary feed language, although some FCPS programming is available in other languages.
- **Rana Cable Music — ben**: retained the exact channel-specific Bangla evidence already encoded in the maintenance override.
- **ESPN S2 — spa**: consistent with the Spanish-language Latin America ESPN feed family.
- **MMA TV — eng**: supported by the channel's English-language app listing and channel directory.
- **NBA AntenaPlay — ron**: exact Romanian AntenaPlay feed is listed as Romanian-language.
- **Pickle TV — eng**: the exact Pickle TV feed listing reports English audio.
- **Escape TV — eng**: YuppTV/SoFast channel-language records explicitly list Escape TV as English.
- **Poker Night In America — eng**: retained the exact US channel-language override.

The playlist stream URLs, channel numbering, groups, and names were preserved.

## Not applied / left unresolved

### Country

Only one of Gemini's 32 missing-country proposals was accepted. The other proposals remain blank until the exact channel origin or feed market is established. In particular:
- The generic YuppTV/SoFast channel set cannot be assigned `US` solely because the distribution provider or stream infrastructure is US-linked.
- **Rakuten TV Viki = ES** was not accepted; the service's corporate and content footprint is international, and the CSV does not establish Spain as the exact channel origin.
- The **ESPN 3–7** proposals of `AR` conflict with existing same-ID Backup metadata and were not copied onto primary entries.
- Regional sports brands and event feeds (including DIRECTV Sports, DSports 1, CONCACAF qualifiers, TUDN, and Sky Sports GT) need exact feed-level country evidence rather than a broad brand or event association.

### Language

The following Gemini values were not accepted because available evidence was absent, multilingual, conflicting, or did not describe the exact stream's audio: Rana Cable Movie, SGCN Music, Citi Channel Online, Baraza Music TV, DanceHits80, Music Reload, Music Time, Rakuten TV Viki, FILMBOX+ Emotion Bulgaria, FILMBOX+ Festival, Escape TV, ACE TV Sports, HOOP TV, Eurosport 1, Eurosport 2, Islam TV, and the other ambiguous feeds retained as `und`.

Additional corrections to Gemini's suggestions:
- **WeatherSpy (India)** is `hin`, not `eng`.
- **Genie K-Drama / Genie K-Movie** are `eng` on the US FAST feeds, not `kor`.
- **MadeinBO TV**, **Setanta Sport Moldova**, **Setanta Sport Premium UA**, **Setanta Sports**, **Sky Sports GT**, **Eliminatorias CONCACAF**, and **Tennis TV Classics** remain `und` until the language of the exact feed is verified. Channel country or a programme/brand name is not enough to infer its audio language.

## Maintenance changes

- Added exact-ID language and country overrides to `scripts/iptv_metadata_backfill.py` so future metadata maintenance preserves the verified values and the intentionally unresolved `und` values.
- Added regression assertions in `tests/test_google_metadata_overrides.py`.
- No stream URLs were changed.

## Evidence references

- Stingray Euro Hits exact catalogue record: https://iptv-org.github.io/channels/ca/StingrayEuroHits
- Vevo Pop Germany feed listing: https://zasstv.com/tv/germany/vevo-pop-germany
- Genie K-Drama / K-Movie English-feed listings: https://tvivu.com/watch/genie-k-drama-gb and https://tvivu.com/watch/genie-k-movie-us
- WeatherSpy India language evidence: https://tvchannel.world/channel/weatherspy-in/
- Metaleitor TV exact US/Spanish feed: https://broadcastatlas.com/channels/metaleitor-tv-2744f0b3
- Red Apple 21 official FCPS channel description: https://www.fcps.edu/cable-tv
- ESPN Latin America feed/language overview: https://latinamerica.espnpressroom.com/espn-international-fact-sheet-2-2/
- YuppTV/SoFast English-language channel listing (including Escape TV and Best Action TV): https://dmca.yupptv.com/DMCA/BossIPTV/YuppTV_USA_Complaint%2822-May-2025%29.pdf
- MMA TV English-language app listing: https://apps.apple.com/us/app/mma-tv/id6478870270
- NBA AntenaPlay Romanian feed: https://tvchannel.world/channel/nba-antenaplay-ro/
- Pickle TV English audio listing: https://channelpeek.com/watch/kdcnlc-pickle-tv
- MadeinBO TV conflicting language records (reason left unresolved): https://tvchannel.world/channel/madeinbo-tv-it/ and https://watchnonstop.com/channel/madeinbo-tv/
- Setanta provider note that commentary language may vary by provider: https://support.setantasports.com/en/articles/8446610-tv-channels
