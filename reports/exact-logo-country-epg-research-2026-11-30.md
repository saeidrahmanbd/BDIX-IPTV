# Exact logo, country and EPG source research — 2026-11-30

## Logo sources added for automatic local localization

The source catalogue now contains **22 exact logo sources** plus one official-page extraction hint for channels whose local logo field was empty. The repository's logo-localization workflow is configured to fetch, validate, convert to PNG where required, and save valid artwork under `logos/`. It updates only the matching channel identity.

### YuppTV stream-identity matches

The public YuppTV playlist at https://sultanovic.info/forum/12-2347-100 lists the same exact sofast.tv stream UUIDs as these missing-logo rows. The logo assets are served from YuppTV's CDN, so the match is based on stream identity rather than a similar name:

- Chrono
- Colour Blind
- Best Thriller TV
- Horror TV
- Kung Fu+
- Love 2 Hate TV
- Outer Vision TV
- Sci-Fi World
- Space Series
- Tensions TV
- Unchained TV
- Urban Action

### Official platform and broadcaster artwork

- Oye Music — official JioTV channel artwork: https://www.jiotv.com/live-channel/oye-music/2936
- Genie K-Drama and Genie K-Movie — exact Samsung TV Plus US channel IDs and Samsung CDN logo assets.
- Popflix — exact Samsung TV Plus UK channel ID and artwork.
- Wipeout Xtra Powered by Banijay — exact Samsung TV Plus UK feed artwork.
- RugbyPass TV — official RugbyPass TV SVG logo: https://info.rugbypass.tv/images/rptv-logo-new.svg
- Muslim Network TV — official channel wordmark linked from its About page.
- The Islamic Network (TIN TV) — official organization logo on the broadcaster's website.
- Win+ Sport — Win Sports+ wordmark from Wikimedia Commons (public-domain text logo; trademark rights still apply).
- DSports 1 — official DSports brand mark from Wikimedia Commons (public-domain text logo; trademark rights still apply).
- Rana Cable Music — image hosted on the channel's own Rana Cable TV domain and matched to its exact service listing.
- Al Wafa Tarim TV — exact channel profile artwork; official stream site corroborates broadcaster identity.
- SportOutdoor tv — official broadcaster page added for logo-only extraction; no generic sports icon is substituted.

No unrelated local logos or generated placeholders are assigned. The external sources are candidates for the localization workflow; this report does not claim the downloads have succeeded yet.

## Country and language corrections

- Popflix: country GB and language eng, based on exact Samsung TV Plus UK feed identity.
- Wipeout Xtra Powered by Banijay: country corrected US → GB, based on exact Samsung TV Plus UK feed ID and the GB stream variant.
- Colour Blind: language corrected hin → eng; the exact YuppTV stream UUID is identified as the English feed.
- Best Thriller TV, Love 2 Hate TV, Outer Vision TV, Sci-Fi World, Chrono and Urban Action: language set to eng from their exact YuppTV feed paths labelled ENG.
- RiC today: language set to eng; it is the English-language international edition of the German broadcaster RiC.

## EPG research and mappings

- Added the Samsung TV Plus UK XMLTV feed: https://i.mjh.nz/SamsungTVPlus/gb.xml
- Exact channel IDs were confirmed in the UK guide with current/future programme entries:
  - Popflix: `GBAJ400045P5`
  - Wipeout Xtra Powered by Banijay: `GBBD3000001QB`
- Both mappings are in `reports/epg-channel-mapping.csv`, and the feed is included in guide generation and coverage discovery.
- The new UK feed is marked `REVIEW_REQUIRED` in the source-rights register because public retrieval does not itself prove redistribution rights.
- Existing YuppTV EPG mappings already cover Colour Blind, Kung Fu+, Love 2 Hate TV, Outer Vision TV, Sci-Fi World, Space Series, Tensions TV and Chrono. Best Thriller TV, Horror TV, Unchained TV and Urban Action still have no confirmed current/future schedule-backed EPG source ID; no IDs were guessed.
- Bangladesh and Pakistan research did not surface a new redistributable schedule feed with an exact channel-ID and current/future schedule match. TV Schedule API lists regional schedules but requires API access and terms review; no API key was supplied, so it was not integrated.

## Integrity

- No stream URLs, entry counts, channel IDs, channel numbers or group order changed.
- Metadata corrections use exact-ID overrides and apply consistently to matching Backup rows.


## Additional exact artwork and feed-identity review

Additional exact sources were added for: Vevo Schlager Pop (Samsung Germany), Persiana Vibe (France feed logo), Wild West TV (Xumo channel icon), NASCAR (Xumo channel icon), Silent Witness & New Tricks (Tubi channel 400000064), ACL Cornhole TV (TV Passport station mark), Qatar Quran TV (Qatar TV/QMC launch artwork), FrankenPlus (TV Mainfranken logo file on Wikimedia Commons), Perviy Muzikalny/RUBY (channel brand logo), Cowboy Channel (JSrdn/Teton Ridge channel poster), and Rana Cable Movie (first-party Rana Cable domain image). Official-page extraction hints were also added for MVMT Culture's Grappling Network, Rana Cable TV, Tennis TV, and Racing Victoria. The localizer will accept only a validated logo-marked image from these pages; if no exact logo is detected, it leaves the playlist row unchanged.

### Canonical feed-name corrections
- `Rana Cables` → `Rana Cable Movie`: the stream path is `/RanaMovie/` and matches the first-party channel listing and logo.
- `Cowboy TV` → `Cowboy Channel`: the Teton Ridge/Amagi stream URL is the same Cowboy Channel feed shown in the provider listing.
- `Racing Australia` → `Racing Victoria`: the stream host and path are the official Racing Victoria live feed; the previous label was too broad.

Additional metadata corrections: `RUBY.intl` country BY, and `SilentWitness.uk` language eng (the official Tubi channel page states English).

## Additional International-Playlist metadata research — 2026-12-01

The six primary entries missing language metadata were checked against channel identity records and broadcaster information:
- City Channel HD — Malayalam (`mal`), exact iptv-org India/Kerala record for CityChannelHD.in.
- Malabar Channel Live — Malayalam (`mal`), matched to the Malabar News / Malabar Live Malayalam service identity and stream path.
- Nattuvartha — Malayalam (`mal`), exact iptv-org India channel record.
- Sony YAY! — multilingual Indian SD feed (`hin;tam;tel;ben;mar;mal;kan;ori;eng`), from Sony Pictures Networks published channel information and the exact India feed record.
- Zee Tamil — Tamil (`tam`), official ZEE channel profile.
- Primired — Spanish (`spa`), Argentina channel listing.

## International-Playlist logo follow-up

- DanceTV Algorhythm: added the DanceTV family mark used against the exact same stream endpoint in independent channel listings; this is identified as a family mark, not a generic replacement.
- Persiana Vibe: exact France-feed artwork was added in the main logo source catalogue.
- Asia Flix TV, Bigscreen TV and Sine Plus: no sufficiently authoritative, exact artwork source was located in this pass. Their logo fields remain missing pending broadcaster/platform evidence; no guessed or generated artwork was assigned.

## Additional IPTV country and language corrections — 2026-12-01

- Cine Canal (`custom.cinecanal`): Argentina (`AR`), Spanish (`spa`), supported by an ARCOTEL channel listing identifying Cine Canal as an Argentina service.
- DAZN 3 (`custom.dazn3`): Spain (`ES`), Spanish (`spa`), supported by Movistar Plus Spain channel page and Spanish-language programming schedule.
- The remaining generic YuppTV/International and Sports entries retain blank country or `und` where the exact channel origin/audio language could not be established. Platform availability alone is not treated as broadcaster country.

## Additional first-party logo-page research — 2026-12-01

- FX2: Shernik Group identifies FX2 as the Navahang-operated Persian music satellite channel and its exclusive North American advertising agency; page added as an exact channel identity page. Source: https://shernik.com/live/fx2/
- Highway Thru Hell: The Weather Group lists the programme as an original series and official page; page added for the matching branded FAST channel. Source: https://www.weathergroup.com/shows/highway-thru-hell
- Comedy Tadka: YuppTV has a channel-specific live page describing the exact channel; page added as its distributor identity source. Source: https://www.yupptv.com/channels/comedy-tadka/live
- These are page hints only. The localizer must still validate downloaded image content and provenance; it must not assign unrelated page artwork if the page does not expose a genuine channel mark.
