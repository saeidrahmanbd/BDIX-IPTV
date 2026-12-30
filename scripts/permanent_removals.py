"""Single source of truth for owner-authorized permanent channel removals."""

PERMANENTLY_REMOVED_NAMES = (
    "Crime + Investigation",
    "History Hunters",
    "True History",
    "FX 2",
    "Al-Mahdi TV",
    "IBN TV",
    "IBN TV Africa",
    "Safeer TV",
    "AccuWeather",
    "America's Got Talent",
    "American Idol",
    "Baraza Music TV",
    "The Walking Dead Universe",
    "Popflix",
    "60 Days In",
    "Deadly Women",
    "Highway Thru Hell",
    "MINI",
    "Mundial",
    "TVC Arabic Kids",
    "Grace Network",
    "Joshua TV",
    "King TV",
    "Jeremiah TV",
    "CBN TV USA",
    "Dios Te Ve Kids",
    "ZB Bhakti",
    "Aaj Tak",
    "GNT",
    "Good News Today",
    "Network 10",
    "Angel TV",
    "Calvary TV",
    "Hosanna TV",
    "Hosanna TV Hindi",
    "Prarthana TV",
    "Santvani Channel",
    "Sharnam TV",
    # Owner-selected duplicate identities; prevent discovery from reintroducing them.
    "Fight TV",
    "Futbol TV",
    "Movies Now+",
    "MyTime Movie Network (US)",
    "Travel Channel",
    "Friends TV",
    "Friends TV KB",
    "HSTV",
    "4 SiDES TV",
    "DD India",
    "Global Punjab",
    "Jan TV",
    "Kaumudy TV",
    "Nandighosha TV",
    "Odisha TV",
    "Raftaar Media",
    "Tamilan TV",
    "Tehzeeb TV",
    "NKR TV Kannada",
    "Ayush TV",
    "VCV",
    "KCL TV",
    "Jeevan TV",
    "Siri Kannada All Time",
    "Pankh",
    "Starnet",
    "Unique TV",
    "Subin TV",
    "TV BRICS English",
    "Mei Alai TV",
    "Makkal TV",
    "Madhimugam TV",
    "Bangla Jago TV",
    "DD Bharati",
    "Food Food",
    "XXTreme Jobs Hindi",
    "Power Turk",
    "Safari TV Tamil",
    "CVR Health",
    "Vokta TV",
    "Pulari TV",
    "NM Media Channel HD",
    "Zodiak TV",
    "Bhagyam TV",
    "Shri Shyam TV",
    "Nepal 1",
)

# Exact owner-authorized removal of orphan Backup rows. Both channel ID and URL
# must match; a different endpoint for the same identity is not covered.
PERMANENTLY_REMOVED_IDS = {
    "nepal1.in", "jaihindtv.in", "4sidestv.in", "ddindia.in",
    "globalpunjab.in", "jantv.in", "kaumudytv.in", "nandighoshatv.in",
    "odishatv.in", "raftaarmedia.in", "taazatv.in", "tamilantv.in",
    "tehzeebtv.in", "nkrtvkannada.in", "ayushtv.in", "vcv.in",
    "kcltv.in", "jeevantv.in", "sirikannadaalltime.in", "pankh.in",
    "starnet.in", "uniquetv.in", "subintv.in", "tvbricsenglish.in",
    "meialaitv.in", "makkaltv.in", "madhimugamtv.in", "banglajagotv.in",
    "ddbharati.in", "foodfood.in", "xxtremejobshindi.in", "powerturktv.tr",
    "cvrhealth.in", "voktatv.bd", "nmmediachannelhd.in", "zodiaktv.in",
}

AUTHORIZED_ORPHAN_BACKUP_REMOVALS = {
    "bhi.channel.in": "https://server.livelegitpro.in/bhichannel/bhichannel/tracks-v1a1/mono.m3u8",
    "rplus.in@sd": "https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/e5dcc9dc-3a33-4b19-a361-5a5b3aa022f7/index.m3u8",
    # US kids feed is outside the IPTV-Playlist country/genre scope; retain its failed Review candidates.
    "cartoonnetwork.us": "https://vodzong.mjunoon.tv:8087/streamtest/cartoon-network-87/playlist.m3u8",
    # Exact new Indian discovery streams with no active primary identity.
    "colorsbanglacinema.in@sd": "https://livetv.shamon-cable.net:8443/Colors-bangla-cinema/index.m3u8",
    "jalshamovies.in@sd": "https://livetv.shamon-cable.net:8443/Jalsha-Movies/index.m3u8",
}

# Exact redundant Backup copies of streams already present in their primary groups.
# Both the Backup group, channel ID and normalized URL must match.
AUTHORIZED_DUPLICATE_BACKUP_REMOVALS = {
    "ddhimachalpradesh.in@sd": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/afd2e335b0ba40eb9bdf1096118c6ede/index.m3u8",
    "ddjharkhand.in@sd": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/e8c3741f8c154d3185831f4e31777fb2/index.m3u8",
    "ddrajasthan.in@sd": "https://d2lk5u59tns74c.cloudfront.net/out/v1/5b6bbbf682b741ecbe279f75a4a9a3e6/index.m3u8",
}

# Exact discovery-queue removal confirmed dead by three independent probes.
# Both queue group, stable channel ID and exact endpoint must match; this does not
# authorize removal of any other feed for this identity.
AUTHORIZED_DEAD_DISCOVERY_QUEUE_REMOVALS = {
    "steelbirdmusic.in": ("https://cdn2.in/SteelbirdMusicTVhls/live.m3u8", "New Channels"),
}

# Exact owner-authorized primary-channel removals. Each entry requires the
# channel ID, original group, and exact stream URL to match. Each entry requires the
# channel ID, original group, and exact stream URL to match.
AUTHORIZED_PRIMARY_CHANNEL_REMOVALS = {
    "fight.tv.com": (
        "https://streams2.sofast.tv/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/70e45fc8-1f6c-4492-ac26-9868f70f4e02/manifest.m3u8",
        "Sports",
    ),
    "FutbolTV.uz@HD": (
        "http://stream3.cinerama.uz/1010/tracks-v1a1/mono.m3u8",
        "Sports",
    ),
    "MoviesNowPlus.in@HD": (
        "http://116.90.120.149:8000/play/a11k/index.m3u8",
        "International",
    ),
    "MyTimeMovieNetwork.us@SD": (
        "https://mytime-tcl.amagi.tv/1080p-en-cc/index.m3u8",
        "International",
    ),
    "TravelChannel.us@SD": (
        "https://tvsen3.aynaott.com/sFwCR6Fu/index.m3u8",
        "Documentaries",
    ),
}
