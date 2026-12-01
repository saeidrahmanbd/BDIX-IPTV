# 📚 BDIX-IPTV Documentation

**Published website:** [English homepage](https://saeidrahmanbd.github.io/BDIX-IPTV/) · [Bangladeshi IPTV M3U guide](https://saeidrahmanbd.github.io/BDIX-IPTV/playlists.html) · [বাংলা IPTV](https://saeidrahmanbd.github.io/BDIX-IPTV/bangla-iptv.html)

## Project Overview

- **[Repository Structure](REPOSITORY-STRUCTURE.md)** — directory responsibilities, production paths and safe-change rules

- **[Multi-Country IPTV Playlist Guide](PLAYLISTS.md)** — main multi-country M3U collection, channel eligibility and player setup
- **[Search Visibility & SEO Tracking](SEO-TRACKING.md)** — Google Search Console, Bing Webmaster Tools, query groups and review cadence
- **[Project Overview](PROJECT-README.md)** — repository overview, playlists, maintenance and policies
- **[Playlist Studio 5.1](PLAYLIST-STUDIO.md)** — v5.1 features, downloads and build instructions
- **[Playlist Studio v5.1 Release Integrity](PLAYLIST-STUDIO-INTEGRITY.md)** — SHA-256 values from the published v5.1 release assets

## Playlist Project

**Playlist roles:** `IPTV-Playlist.m3u` is the **Master Playlist**, primarily for Bangladeshi, Indian, Pakistani, sports and selected international channels; religious, kids and documentary channels are complementary, and adult channels are excluded. `International-Playlist.m3u` is the expanded **International Playlist**: it contains every channel in the Master Playlist, adds eligible channels from multiple countries worldwide, and includes an Adult category exclusive to this playlist. It is the complete superset, not an alternative that omits the Master Playlist's channels.

### Main Resources

- [Master IPTV Playlist](https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/IPTV-Playlist.m3u)
- [International Playlist](https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/International-Playlist.m3u)
- [Xtream Documentation](../xtream/README.md)
- [Xtream Main Worker](../xtream-main/)
- [IPTV Playlist Audit](../reports/iptv-playlist-audit.md)
- [Stream Health](../reports/stream-health.md)
- [Backup Independence Audit](../reports/backup-independence-audit.md)
- [Stream Risk Review](../reports/stream-risk-review.md)
- [EPG Publication Status](../reports/epg-coverage.md)
- [IPTV Channel Discovery](../reports/iptv-channel-discovery.md)
- [Update Report](../reports/Update%20Report.md)

## Project Documentation

- [Repository Structure](REPOSITORY-STRUCTURE.md)
- [Reports Index](../reports/README.md)

- [Repository-wide cleanup audit (24 November 2026)](REPOSITORY-CLEANUP-AUDIT-2026-11-24.md) — verified cleanup decisions, retained components and follow-up risks

- [Download Center](DOWNLOADS.md)
- [Changelog](CHANGELOG.md)
- [Playlist Studio 5.1](PLAYLIST-STUDIO.md)
- [Playlist Studio v5.1 release integrity](PLAYLIST-STUDIO-INTEGRITY.md)
- [Wiki Reference](WIKI.md)
- [Project Overview](PROJECT-README.md)

## Repository Policies

- [Contributing](CONTRIBUTING.md)
- [Security Policy](SECURITY.md)
- [License](LICENSE)
- [Python requirements](requirements.txt)

## Releases

The latest Playlist Studio release is **[v5.1](https://github.com/saeidrahmanbd/BDIX-IPTV/releases/tag/v5.1)**. It includes the portable Windows application and the r2 Windows Build Kit. See the [Download Center](DOWNLOADS.md) for direct downloads and build requirements.
