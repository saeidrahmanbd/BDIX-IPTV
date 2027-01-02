## Summary
Describe the change and why it is needed.

## Scope
- [ ] Master playlist
- [ ] International playlist
- [ ] Discovery
- [ ] EPG
- [ ] Logos
- [ ] GitHub Actions / automation
- [ ] Website / documentation
- [ ] Worker / application code

## Safety and policy
- [ ] I followed `automation/policy/policy.json` and the independent playlist group registries.
- [ ] I preserved existing Master playlist stream URLs, channel identities, group assignments, numbering and relative order, or documented explicit owner approval for each exception.
- [ ] I did not treat similar names or URLs as proof that two channel identities are duplicates.
- [ ] I did not promote Review/discovery rows or expose Review, New Channels or New Backups in Xtream outputs.
- [ ] I did not commit credentials, tokens or session-specific URLs.
- [ ] Failed or inconclusive probes do not trigger unauthorized deletion.

## Validation evidence
List exact commands and results. Include links to CI runs where possible.

- [ ] Full test suite
- [ ] Relevant focused tests
- [ ] Workflow reference validation / compilation
- [ ] Actionlint (if workflows changed)
- [ ] Playlist structure, policy, identity and group-order checks (if playlists/writers changed)
- [ ] EPG freshness and publication checks (if EPG changed)
- [ ] Logo decode and reference checks (if logos changed)
- [ ] Actual writer and downstream callback verified, not merely a guard/wrapper

## Operational impact
- Expected workflow or publication impact:
- Known limitations / skipped checks:
- Rollback plan:

## Screenshots or reports
Attach evidence for user-visible or generated-output changes.
