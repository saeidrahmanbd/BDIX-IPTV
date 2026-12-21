# Playlist Automation Policy

This policy is mandatory for every scheduled workflow, maintenance script, discovery job, repair utility and future automation change.

## Current owner eligibility policy — 2026-12-06

This is the authoritative policy for **IPTV-Playlist.m3u**. It supersedes all older dated rules below wherever they conflict. The separate `International-Playlist.m3u` retains its own policy.

- **Bangladesh:** all channel genres are eligible, except religious channels must be positively verified as Islamic.
- **Indian Bangla:** all Indian Bengali-language channels are eligible except news channels. Bengali-language channels are not accepted through diaspora status alone; they need channel-level India or Bangladesh evidence.
- **Indian Movies, Indian Music and Indian Entertainment:** all Indian languages are eligible.
- **Pakistani:** music, movies and entertainment are eligible.
- **Sports, Kids and Documentaries:** prominent channels are eligible, including Indian and Pakistani channels. Indian Kids and Sports are not prohibited categories. Documentary includes established nature, wildlife, history, science and documentary services.
- **Religious:** Islamic channels only. Require positive Islamic identity/programming evidence. Non-Islamic or unverified religious channels must not be placed in the primary Religious group; preserve uncertain entries in Review pending verification.
- **International:** notable news, movies and music are eligible. All Fashion channels are allowed and belong in International. The four exact owner-approved international news IDs remain exceptions to the Indian/Pakistani news exclusion.
- **Country evidence:** country-coded channel IDs are authoritative unless IDs conflict; foreign-country IDs override misleading `tvg-country` labels. Bangladesh candidates may use their own `tvg-country=BD` metadata and remain eligible across genres, subject to the existing non-Islamic religious restriction. India/Pakistan candidates without a matching country-coded ID require the exact stream URL and normalized name to carry the same country claim on at least two distinct source hosts, with no conflict. Feed labels, language, diaspora/community identity and genre never establish country. Foreign-country, unknown and conflicting candidates are excluded.
- **Backup:** only alternate streams for an existing primary channel identity. Unpaired or unclassified streams belong in Review until their identity and eligibility are confirmed.
- **Review, New Channels and New Backups:** remain unnumbered and excluded from Xtream publication. Review is a preservation queue, not a primary category.

The older dated entries below are historical change records. Do not reactivate a superseded restriction (for example, Indian Kids/Sports/Documentary exclusions) unless the owner explicitly changes this current policy.


## IPTV-Playlist.m3u — owner-curated, manually reviewed by the owner

Daily automation may:
- Correct channel names, IDs, country/language metadata and other metadata when supported by reliable evidence.
- Replace invalid/external logo references only with verified authentic repository-local assets.
- Improve EPG identity mappings and report schedule gaps; the dedicated EPG workflow owns XMLTV generation/publication.
- Discover eligible Bangladesh/India/Pakistan channels with channel-level country evidence, plus alternate streams, into the manual `New Channels` / `New Backups` queues.
- Keep streamable new candidates in those queues when country/language/name metadata or an authentic local logo is unresolved. These are warning-only manual-review items and must not stop discovery or block other valid candidates. Never invent metadata or use a placeholder logo.
- Diagnose broken, blocked, restricted, fragile and inconclusive endpoints. Use reliable evidence to correct metadata or queue a discovered alternate in `New Backups`; stream access failures never authorize URL replacement.
- Routine maintenance preserves existing `group-title`, `tvg-chno`, category position and relative row order. Only exact owner-approved Backup migrations and duplicate-feed moves to Backup declared in `restore_protected_review.py` are permitted. New discoveries may be appended only to the manual `New Channels` / `New Backups` queues.

Automation must never:
- Delete an existing stream row or replace/change its stream URL.
- Automatically retire a channel after stream-probe failures. The owner manually reviews stream health.
- Make unapproved changes to `Backup` or `Review`. Exact owner-approved orphan Backup promotions and duplicate-feed moves to Backup are permitted by explicit migration rules. Never promote entries from `Review`, `New Channels` or `New Backups` automatically.
- Alter `Adult` entries or guess country/genre metadata when evidence is ambiguous.
- Treat an HTTP block, regional restriction, transient outage or inconclusive probe as authorization to remove a channel.

### Explicit owner-approved manual exception — 2026-11-26

The owner explicitly authorized a one-time migration of five already-retained Backup entries in PR #391:
- `CartoonNetwork.in@SD`, `Pogo.in@SD`, and `SonyYay.in@SD` -> `Kids`.
- `custom.discoverybangla` -> `Documentaries`.
- `MatribhumiTV.bd` -> `Bangladesh`.

This is a narrowly scoped manual curation exception, not a discovery-policy change. The Indian Kids discovery exclusion remains active for all other Indian Kids candidates. Discovery must continue rejecting those candidates unless the owner gives a new explicit approval. The three named Indian Kids rows must not be used as precedent to automatically admit further Indian Kids channels.

### Explicit owner-directed removals and discovery exclusions — 2026-11-26

The owner explicitly instructed removal of these two India-origin candidates from the maintained IPTV playlist because they do not fit the permitted Indian channel categories:
- `MetroTV.in@SD` — Metro TV (India), Telugu news; classified as Indian News.
- `AyushNextCommunicationNetwork.in@SD` — Ayush Next Communication Network; classified as Indian Knowledge/health-information content.

Both rows were removed from `New Channels`. Their exact identities are now explicit Indian discovery exclusions, so future scheduled discovery must reject them rather than re-adding them. This is a narrow owner-directed exception to the normal protected-queue/no-delete rule, not a general authorization to delete other queue entries.

Disney Channel India (`DisneyChannel.in@HD`) was already present in the primary `Kids` group; no additional promotion was needed. Its separate alternate stream remains in `Backup`.


### Owner clarification: Indian groups are programme-based, not origin-based — 2026-11-26

The owner clarified that broadcaster headquarters, incorporation, uplink or country of origin do not determine eligibility for the four Indian groups. Classification is based on the actual channel programming and the four group definitions:
- Indian Bangla: Bengali-language programming.
- Indian Movies: movie programming, any language or region.
- Indian Music: music programming, any language or region.
- Indian Entertainment: entertainment programming, any language or region.

Do not reject a channel solely because its metadata country is PK, CA, US, AE or another country. Do not classify a channel as Indian solely because its metadata country is IN. Inspect the actual channel programming and classify by content genre. News-only channels do not qualify for these four groups.

Owner-directed corrections:
- Jalwa TV (`JalwaTV.pk@SD`) belongs in `Pakistani`: it is a Pakistani music channel, not an Indian music channel. Preserve its PK/Urdu metadata.
- Wayanad Vision Movies belongs in Indian Movies.
- Movies Now, Sony Movies, and Star Movies belong in International per the owner's explicit instruction; rename `Star Movies (India) HD` to `Star Movies`.
- MBC Bollywood is an Arabic-language service for this playlist's classification; move it to International and rename it `MBC`. Preserve its channel ID and EPG identity.
- KCM India remains in Indian Entertainment because its programming comprises English-language dramas, movies and factual entertainment; its non-Indian operator/origin alone is not grounds for exclusion.
- Nepal 1 (`Nepal1.in@SD`) is prohibited non-Bangladeshi news content; remove it from every playlist group and permanently block its identity from rediscovery.

- Non-Bangladeshi news channels are prohibited from every playlist, including `International`, `Backup` and `Review`, except the four owner-approved International news exceptions: Al Jazeera (`AlJazeera.qa`), BBC World (`custom.bbcworld`), CNN (`CNN.us`) and DW News (`DWNews.de`). Keep these four in `International`; their exact identities are exempt from automatic foreign-news exclusion. Bangladeshi news channels remain allowed.
- The classification is based on the actual programme genre/content, not the broadcaster's headquarters, distribution market, uplink, or country metadata. For example, a Pakistani music channel is not an Indian Music channel merely because it broadcasts music.
- Recheck corrections: Alankar TV -> Indian Entertainment (Jatra/drama-led Odia entertainment); Tabbar Hits -> Indian Music (Punjabi music channel); Mahua Play -> Indian Movies (Bhojpuri movie service); TamilVision-TV -> Indian Entertainment (mixed Tamil-language entertainment, not a dedicated movie channel); NTC TV language metadata -> `tam`.
- Jaihind TV (`JaihindTV.in@SD`) is non-Bangladeshi news and remains permanently excluded from the playlist and automatic rediscovery. Al Jazeera, BBC World, CNN and DW News are explicit owner-approved exceptions and must remain in `International`.

The main-playlist publication gate verifies that every pre-existing stream URL occurrence remains present. Routine automation may repair metadata and authentic local-logo references only. It must preserve existing row order, group assignments, channel numbers and stream URLs. It must not promote, demote, migrate, renumber, regroup or reassemble existing IPTV rows. New discoveries remain in the manual `New Channels` / `New Backups` queues for owner review.

The former one-time owner-requested migration authorization was revoked on 2026-11-14 and its automatic workflow path has been retired. The revoked marker remains in the repository as an audit record; it is not read by production automation. Any future structural exception requires a new, explicit owner decision and a separately reviewed change; the retired queue-promotion mechanism must not be reactivated.

`Review` holds temporarily unavailable streams and policy-ineligible or ambiguous rows retained for manual review/rechecks. A missing logo alone is not a reason to move a row into Review.

## International-Playlist.m3u — automation-controlled

Daily automation must:
- Maintain channel metadata, authentic local logos and correct country/genre grouping. EPG mappings are outside the International playlist's scope.
- Probe all streams and maintain consecutive Bangladesh-calendar-day failure history.
- Never retire an exact stream URL while it remains in the Master playlist primary inventory. After three definitive failed days, keep that Master-owned stream in `Review`; normal three-day retirement resumes only after the owner removes the URL from the Master primary playlist.
- Move a first-day definitive failure to `Review`; remove a stream only after three consecutive definitive failed days. A missed day restarts the streak; an inconclusive/authentication/rate-limit/geo-block result is not a definitive failure and cannot authorize deletion.
- Re-test `Review` entries. When a row is confirmed working and still satisfies the country/genre policy, migrate it to its correct primary group; if the channel identity already has a primary stream, place the working alternate in `Backup`. Keep policy-ineligible or ambiguous rows in `Review` for manual review; never auto-promote them. `Review` also holds temporarily unavailable streams pending rechecks.
- Create a dedicated country group only when there are at least five unique primary channel identities for that country. Backup/alternate streams and Review rows do not count. Bangladesh and India retain their established fixed groups; Pakistan and all other country-specific groups follow the five-identity threshold.
- For new International discovery, accept only clearly dedicated Movies and Music channels from any verified country. Apply the same positive Movies/Music genre gate to Bangladesh, India, Pakistan and every other country; there are no country-based genre exemptions. Reject channels that are not clearly dedicated to Movies or Music, including News, Sports, Kids, Religious, Documentary/Wildlife, Fashion, Adult, general entertainment, TV-series and ambiguous or unverified genre candidates. Do not discover or copy new Adult or Fashion TV channels. Existing legacy/protected rows remain subject to the preservation rules and the permanent International group-order contract; they are not discovery exceptions.
- A missing authentic local logo is a non-blocking metadata gap: retain an otherwise policy-eligible, stream-verified candidate in its prescribed destination with `tvg-logo` omitted, report the missing artwork for follow-up, and never assign a placeholder, unrelated or unverified logo. An invalid/external logo reference must be removed rather than used to reject the stream.
- Add each newly discovered, verified first-time channel directly to its permanent country/category group. Bangladesh candidates go to Bangladesh; India Movies/Music candidates go to Indian Movies/Indian Music; Pakistan and other countries use their dedicated country group only after the five-primary-identity threshold, otherwise International.
- Add a newly discovered alternate stream directly to `Backup` only when its channel identity is already represented by a primary. Preserve backup identity checks; an unrepresented eligible orphan must be classified as a primary before it can count toward a country threshold.
- Do not create or publish `New Channels`, `New Backups` or `New Backup` groups in International-Playlist.m3u. Unknown/ineligible candidates remain in `Review`; missing authentic artwork is never invented.
- Discovery must not broadly reclassify, reorder or delete unrelated existing entries. Preserve existing stream URLs and metadata except for targeted, validated policy migrations; publish only after the independent International group-order and protected-stream gates pass.

A stream URL must not be deleted because of a single failure, an inconclusive probe, or a runner-wide connectivity incident. The batch safety gate must stop publication when the probe results indicate a global network/reachability anomaly.

### Permanent International group-order contract

The International playlist has its own independent permanent group-order contract, stored in `config/international-group-order.json`. This file records the exact current category titles and order (including currently empty categories). It is authoritative for `International-Playlist.m3u` only and must never be replaced with or inferred from the IPTV playlist's separate 15-group order.

- Every organizer, discovery job, health/recovery job, import, logo/metadata repair, Automation V2 candidate and publication workflow must preserve every existing International category title and its relative order.
- New approved International categories may be appended after all existing contract categories. Existing categories may not be renamed, removed, merged, split, or moved.
- Playlist rows must be contiguous by group and follow the order in the International category registry. Preserve the order of rows within each group unless a separately approved content operation explicitly requires otherwise.
- `scripts/international_group_order.py` is the shared enforcement module. The organizer uses its order when writing; the validator and Automation V2 publication gate reject violations.
- A failed order check is a hard publication blocker. Do not publish the playlist, and report the exact group-order mismatch.
- The International contract is independent of the permanent IPTV contract. Never copy the IPTV group order into International or vice versa.

## Shared engineering requirements

- Every mutating script must identify its target playlist explicitly; avoid ambiguous all-playlist mutation defaults.
- International reorganization and health/removal authority must never be applied to the owner-curated IPTV playlist.
- Public XMLTV generation/publication remains in `.github/workflows/epg-refresh.yml`, with freshness, quality and last-known-good publication guards.
- Logo repair must use authentic, validated local assets; never invent or substitute unrelated artwork.
- All playlist writers must use the common serialized writer queue.
- Regression tests must cover URL preservation, protected queues, grouping thresholds, Review recovery, three-day retirement and regional policy.

### Explicit owner-directed manual curation — 2026-11-26 (additional)

The owner explicitly instructed these one-time changes to the owner-curated IPTV playlist:
- Remove RetroCrush (`RetroCrush.us`) and RACING | Hagerty (`racing.hagerty.com`) from the playlist.
- Promote Biswa Bangla 24 (`BiswaBangla24.us@SD`) from `Review` to `Bangladesh`; correct `tvg-country` to `BD` and retain Bengali language metadata and its existing EPG/channel identity.
- Promote Unite8 Sports 1 HD (`Unite8Sports1.in@HD`) from `Review` to `Sports`; retain its Indian country and English-language metadata.
- Sort channel entries alphabetically (A–Z) by displayed channel name within each group after these changes. Preserve stream URLs, channel IDs, EPG IDs, logos and channel numbers for retained entries.

This is a narrowly scoped owner-directed curation exception. It does not authorize automatic regrouping or removal of other existing entries.


### Owner clarification — Review queue for IPTV-Playlist.m3u (2026-11-26)

The owner confirms that `Review` is the holding group for any channel that is currently not working. Keep those entries in `Review` for future testing; do not treat their presence as a duplicate or automatically delete them. Re-test them in future checks and only promote a confirmed-working stream to its correct primary group (or `Backup` when an identity already has a primary stream), subject to the owner's playlist curation rules. This clarification explicitly applies to `IPTV-Playlist.m3u`. The current `Sangeet Bangla` entry in `Review` is intentional because its stream is presently unavailable.


## Owner clarification — new-channel discovery policy (2026-12-01)

This latest owner instruction supersedes older discovery-policy descriptions above wherever they conflict. It applies to new candidates and discovery queues; it is not blanket authorization to delete or reclassify existing playlist rows.

- **IPTV-Playlist.m3u:** eligible countries are Bangladesh, India and Pakistan. Bangladesh live TV channels of any genre are eligible. Indian and Pakistani candidates must be dedicated Music, Movies or Entertainment channels. Reject Indian/Pakistani News, Sports, Kids, Religious, Education/Knowledge, Business/Finance, Farming/Agriculture, Documentary/Wildlife, lifestyle and all other genres. Country and genre must be positively supported by evidence; conflicting or unknown candidates stay out of automatic queues.
- **International-Playlist.m3u:** only dedicated Movies and Music channels from any verified country are eligible, including Bangladesh, India and Pakistan. Reject Entertainment, News, Sports, Kids, Religious, Education/Knowledge, Business/Finance, Farming/Agriculture, Documentary/Wildlife, Fashion TV, Adult and every other non-Movie/non-Music genre. No country-specific genre exceptions.
- First-time channel identities are staged only in New Channels; verified alternate streams are staged only in New Backups. Do not auto-promote either queue. Preserve each playlist's independent permanent group order and all pre-existing rows.


## Owner clarification — International discovery destination policy (2026-12-02)

This clarification applies **only** to `International-Playlist.m3u` and supersedes the 2026-12-01 generic statement that both playlists stage discovery in queues.

- **International-Playlist.m3u:** no `New Channels`, `New Backups` or `New Backup` groups. New eligible primary channels are placed directly into their permanent country/category group; eligible alternate streams for an already represented identity go directly into `Backup`. Unverified or ineligible rows remain in `Review`.
- **IPTV-Playlist.m3u:** unchanged. Keep `New Channels` and `New Backups` as manual-review queues. Never apply the International direct-placement rule to the Master Playlist.

These policies must remain separate in discovery writers, maintenance, health/recovery, validators, Xtream-facing views, tests and documentation.


## Owner clarification — International Adult discovery (2026-12-02)

This owner-approved clarification supersedes older International discovery text that excluded Adult channels. It applies only to `International-Playlist.m3u`.

- Clearly identified Adult channels with verified country identity are eligible for discovery and must be placed directly in the permanent `Adult` group.
- Adult entries must never be copied into `IPTV-Playlist.m3u`.
- All other new International channels remain subject to the dedicated Movies/Music policy. News, Sports, Kids, Religious, Documentary/Wildlife, Fashion TV, general entertainment, TV-series and ambiguous identities remain ineligible.
- Existing Adult rows and protected Backup/Review identities remain preserved; this clarification does not authorize broad deletion or relabelling.


## Owner-directed manual curation — 2026-12-10

The owner explicitly authorized this one-time curation of the current `IPTV-Playlist.m3u`. These exact retained stream rows are approved exceptions to the normal discovery eligibility rules; this does not relax those rules for future candidates.

- Promote the ten existing `New Channels` rows to their reviewed primary groups: Channel WIN → `Religious` (Islamic programming verified); Citi Channel Online → `Indian Entertainment`; CTV → `Indian Music`; Epic Kids → `Kids`; Kasargod Vision → `Indian Entertainment`; Malabar Channel Live → `Indian Entertainment`; Malappuram Cable Vision → `Indian Entertainment`; N Vision → `Indian Entertainment`; NAN TV → `Bangladesh`; The Jungle Book → `Kids`.
- Of the seven `New Backups` rows, Balle Balle is an unpaired identity and is promoted to `Indian Music`. Bhojpuri Cinema, FGN Channel, Minimax, Oli TV, Safari TV and The Movie Club are exact alternate feeds for existing primary identities and are moved to `Backup`.
- Promote one existing orphan Backup feed for each of these 20 Bangladesh identities to `Bangladesh`: Ananda TV, Asian TV, ATN Bangla, Bangla TV, Bijoy TV, Boishakhi TV, Channel I, Desh Bangla TV, Ekattor TV, Ekhon TV, Ekushey TV, Global TV, Jamuna TV, Mohona TV, My TV, News 24, Nexus TV, NTV, Somoy TV and T Sports. Retain every additional alternate feed in `Backup`.
- Remove resolution, availability and country qualifiers from the promoted display names. Set channel identity, country, language and primary channel-number metadata from the reviewed source data. The new primary channel numbers are 1024–1054.
- Preserve every original stream URL occurrence. Do not remove or replace endpoints. Keep all groups contiguous in the canonical order. The discovery queues are empty after this one-time migration.
- The religious entries promoted or touched in this curation (Channel WIN, FGN Channel and Amozhgary TV) have positive Islamic programming evidence. Salam Bangla is verified as an Islamic channel and remains in `Religious` with its primary channel number. Non-Islamic religious channels remain prohibited; uncertain religious identities must stay out of the primary `Religious` group pending verification.

The exact URL and group migrations are allowlisted in `scripts/restore_protected_review.py` and enforced by `scripts/protect_main_playlist.py`. The exception is limited to the exact identities and URLs above; future discoveries remain subject to the current owner eligibility policy.


## Owner clarification — IPTV discovery allowlist and manual queues (2026-12-20)

This is the current authoritative policy for new candidates in `IPTV-Playlist.m3u`
and supersedes older conflicting descriptions above.

- **Bangladesh:** all positively identified live-TV genres are eligible, including
  news, sports, kids and documentary channels. Religious channels are eligible only when
  positively verified as Islamic; non-Islamic religious channels are rejected. Do not apply
  India/Pakistan genre exclusions to Bangladesh.
  Existing source, identity, URL and stream-quality safeguards remain active.
- **India and Pakistan:** only positively verified, dedicated Movies, Music and
  Entertainment channels are eligible. Reject News, Sports, Kids, Religious,
  Education/Knowledge, Business/Finance, Farming/Agriculture, Documentary/Wildlife,
  Lifestyle/Fashion, Adult and all other non-allowlisted or ambiguous genres.
- **All other countries:** reject from automatic IPTV discovery. Regional/language
  feeds are candidate indexes only and cannot establish country.
- **Destinations:** first-time channel identities go only to `New Channels`;
  alternate streams for already represented identities go only to `New Backups`.
  Never auto-promote either queue. Newly discovered eligible candidates do not go
  to `Review`; preserve existing `Review` entries and order.
- Preserve existing primary, `Backup` and `Review` rows and every existing stream
  URL. The owner manually tests queue candidates and decides any later promotion.


## Owner clarification — strict country provenance for IPTV discovery (2026-12-21)

The owner reaffirmed the allowlist: Bangladesh (all live-TV genres, retaining the existing non-Islamic religious-channel restriction), India (Movies, Music and Entertainment only), Pakistan (Movies, Music and Entertainment only), and no other countries. Foreign country-coded IDs cannot be overridden by incorrect `tvg-country` metadata. For India/Pakistan discovery, a bare country metadata claim is insufficient: candidates need a matching country-coded ID or the exact stream URL and normalized name carrying the same country claim on at least two distinct source hosts. Bangladesh does not require an ID suffix or cross-source corroboration, so legitimate Bangladeshi channels across genres are not blocked. Country-specific `tvg-country` metadata remains necessary; feed labels alone never establish country. Existing Indian/Pakistani queue rows without country-coded IDs are purged during queue cleanup because fresh cross-source evidence is not available in the stored playlist. Existing primary, Backup and Review rows are not blanket-deleted or reclassified.
