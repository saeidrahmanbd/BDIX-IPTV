# International Playlist Organization Audit

- Entries before: 3329
- Entries after: 3329
- Channel names normalized: 0
- Malformed HTTP options moved into VLC directives: 0
- Invalid/external logo references removed: 0
- Exact duplicate URLs omitted: 0
- Additional same-channel streams moved to Backup: 2
- Original Backup/Backups and protected queue rows examined: 1235
- Matching alternate streams retained in Backup: 309
- True orphan Backup rows evaluated: 3
- Eligible orphan Backup rows promoted to primary: 1
- Clearly identified Adult orphans restored to Adult: 0
- Ineligible/unclassified orphan Backup rows retained: 2
- Genre groups (News, Sports, Kids, Religious, Documentary & Wildlife, Fashion TV and Adult) take precedence over country groups for every country; country groups contain only eligible non-genre Movies/Music/region-specific channels.
- Outside the dedicated genre groups, countries other than Bangladesh, India and Pakistan use Movies/Music-only country groups.
- Every country except Bangladesh and India, including Pakistan, requires five unique primary channel identities before a dedicated country group is used.
- Eligible orphan Backup rows without a matching primary identity are migrated to their country/genre primary group; matching alternates remain in Backup. Unclassifiable orphans are retained for manual review.
- Adult rows are preserved in Adult; clearly identified Adult orphans are restored to Adult rather than filtered by foreign genre rules.
- New Channels and New Backups remain manual-review queues; candidates are never automatically promoted.
- Retained stream URLs are preserved; playback/availability was not tested.

## Removal summary

- duplicate channel stream moved to Backup: 2

## Protected Backup/Review/Not Playing entries preserved (policy would have removed them)

- test/VOD/non-TV name: 1

## Category counts

- Bangladesh: 57
- Indian Bangla: 31
- Indian Movies: 67
- Indian Music: 56
- Indian Entertainment: 159
- Pakistani: 25
- Argentina: 11
- Brazil: 13
- Bulgaria: 21
- Canada: 30
- Chile: 10
- China: 7
- Colombia: 9
- Costa Rica: 8
- Czech Republic: 22
- DO: 11
- Estonia: 6
- France: 24
- Germany: 71
- Greece: 8
- Hungary: 15
- Iran: 11
- Italy: 21
- Lebanon: 6
- Mexico: 13
- Netherlands: 13
- North Macedonia: 5
- Panama: 5
- Peru: 7
- Poland: 20
- Romania: 29
- Russia: 51
- Saudi Arabia: 9
- Spain: 14
- Sweden: 49
- Turkey: 13
- Ukraine: 12
- United Kingdom: 17
- United States: 154
- Uzbekistan: 5
- Vietnam: 6
- International: 102
- Fashion TV: 5
- Kids: 9
- Sports: 5
- Adult: 366
- Review: 1365
- New Channels: 30
- New Backups: 15
- Backup: 311
