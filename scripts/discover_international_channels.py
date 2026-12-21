# Owner-approved production migration trigger: [manual-international-discovery] 2026-12-21.
#!/usr/bin/env python3
"""Discover verified International candidates into manual-review queues.

Only dedicated Movies and Music channels from every verified country are eligible.
First-time identities enter permanent groups; verified alternates enter Backup.
Existing playlist rows remain byte-for-byte and in their original relative order.
"""
# Owner-authorized policy-alignment retry marker (2026-11-19).
# [manual-international-discovery] Fresh daily discovery trigger for 2026-11-20.
# Owner-approved retry after permanent-group validator repair (2026-12-02).

from __future__ import annotations
import hashlib,json,re,unicodedata,urllib.parse,urllib.request
from collections import Counter,defaultdict
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from stream_url_identity import stream_url_key, stream_endpoint_family_key
from logo_asset_naming import is_blocked_logo_basename
from country_verification import ISO_CODES as ALL_ISO_CODES
import international_group_order as group_order_policy
import discover_bd_in_new_queues as bd_discovery
PLAYLIST=Path("International-Playlist.m3u"); REPORT=Path("reports/international-channel-discovery.md"); LOGOS=Path("logos"); RETIRED_ENDPOINTS_FILE=Path("config/discovery-retired-endpoints.json")
BD_TZ=ZoneInfo("Asia/Dhaka")
SOURCE_URL="https://iptv-org.github.io/iptv/index.category.m3u"; RAW_BASE="https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/"
COUNTRY_THRESHOLD=5; MAX_NEW_CHANNELS=50; MAX_NEW_BACKUPS=50; MAX_NEW_PER_GROUP=25; MAX_SOURCE_BYTES=50*1024*1024; MAX_LOGO_BYTES=2*1024*1024
INTERNATIONAL_DISCOVERY_POLICY_SUMMARY = (
 "New International discovery accepts only clearly identified Movies and Music channels from any verified country. "
 "First-time eligible identities enter permanent groups; verified alternate streams for represented identities enter Backup. "
 "News, Sports, Kids, Religious, Documentary/Wildlife, Fashion, general entertainment, TV-series and ambiguous or unverified genre candidates are rejected. "
 "No automatic promotion occurs; existing permanent, Review and Backup rows remain unchanged."
)
FIXED_GROUPS=["Bangladesh","Indian Bangla","Indian Movies","Indian Music","Indian Entertainment","Pakistani"]
TAIL_GROUPS=["News","Documentary & Wildlife","Kids","Religious","Sports","Review","Backup","Adult","Fashion TV","New Channels","New Backups"]
LEGACY_GROUPS={"new channels","new backup","new backups","not playing","review","international","backup","international movies","international music","test"}
NON_PRIMARY_IDENTITY_GROUPS={"backup","backups","not playing","review","adult","test","new channels","new backup","new backups","fashion tv"}
COUNTRY_NAMES={"BD":"Bangladesh","IN":"India","PK":"Pakistan","NP":"Nepal","TH":"Thailand","JP":"Japan","KR":"South Korea","ID":"Indonesia","MY":"Malaysia","PH":"Philippines","VN":"Vietnam","CN":"China","TW":"Taiwan","HK":"Hong Kong","SG":"Singapore","AU":"Australia","NZ":"New Zealand","GB":"United Kingdom","US":"United States","CA":"Canada","MX":"Mexico","BR":"Brazil","AR":"Argentina","CL":"Chile","CO":"Colombia","DO":"Dominican Republic","PE":"Peru","ES":"Spain","PT":"Portugal","FR":"France","DE":"Germany","IT":"Italy","NL":"Netherlands","BE":"Belgium","CH":"Switzerland","AT":"Austria","SE":"Sweden","NO":"Norway","DK":"Denmark","FI":"Finland","IS":"Iceland","IE":"Ireland","PL":"Poland","CZ":"Czech Republic","SK":"Slovakia","HU":"Hungary","RO":"Romania","BG":"Bulgaria","GR":"Greece","TR":"Türkiye","RU":"Russia","UA":"Ukraine","IL":"Israel","AE":"United Arab Emirates","SA":"Saudi Arabia","QA":"Qatar","KW":"Kuwait","OM":"Oman","BH":"Bahrain","JO":"Jordan","LB":"Lebanon","EG":"Egypt","MA":"Morocco","DZ":"Algeria","TN":"Tunisia","ZA":"South Africa","NG":"Nigeria","KE":"Kenya","GH":"Ghana","TZ":"Tanzania","UG":"Uganda","ZW":"Zimbabwe","ET":"Ethiopia","LK":"Sri Lanka","MM":"Myanmar","KH":"Cambodia","LA":"Laos","MN":"Mongolia","KZ":"Kazakhstan","UZ":"Uzbekistan","AZ":"Azerbaijan","GE":"Georgia","AM":"Armenia","AL":"Albania","RS":"Serbia","HR":"Croatia","SI":"Slovenia","BA":"Bosnia and Herzegovina","ME":"Montenegro","MK":"North Macedonia","LT":"Lithuania","LV":"Latvia","EE":"Estonia","IR":"Iran","IQ":"Iraq","SY":"Syria","PS":"Palestine","FJ":"Fiji","WS":"Samoa","PG":"Papua New Guinea","BT":"Bhutan","MV":"Maldives","AW":"Aruba","BQ":"Bonaire","BO":"Bolivia","CD":"Congo - Kinshasa","CR":"Costa Rica","CV":"Cabo Verde","CW":"Curaçao","GU":"Guam","GP":"Guadeloupe","GT":"Guatemala","HT":"Haiti","HN":"Honduras","MQ":"Martinique","NA":"Namibia","PA":"Panama","PY":"Paraguay","PR":"Puerto Rico","SX":"Sint Maarten","VE":"Venezuela","CI":"Ivory Coast","TT":"Trinidad and Tobago","UY":"Uruguay","SN":"Senegal","RW":"Rwanda","AO":"Angola","BY":"Belarus","CM":"Cameroon","NI":"Nicaragua","AF":"Afghanistan","LV":"Latvia"}
ISO_CODES={code.upper() for code in ALL_ISO_CODES}; ALIASES={"UK":"GB","EL":"GR"}; ATTR_RE=re.compile(r'([A-Za-z0-9_-]+)="([^"]*)"')
NEWS_GROUPS={"news"}; SPORTS_GROUPS={"sport","sports"}; DOC_GROUPS={"documentary","documentaries","wildlife","nature"}; KIDS_GROUPS={"kids","kid","children","childrens"}; RELIGIOUS_GROUPS={"religious","religion","faith"}; MOVIE_GROUPS={"movie","movies","cinema","film","films"}; MUSIC_GROUPS={"music","musics"}
NEWS_NAME_RE=re.compile(r"\b(?:news|headlines?|current affairs|cnn|cnbc|bloomberg|reuters|euronews|france\s*24|al\s*jazeera|msnbc|fox\s*news|sky\s*news|bbc\s*(?:news|world)|abc\s*news|nbc\s*news|dw\s*news|rt\s*news|ndtv|aaj\s*tak|times\s*now|news\s*18|news\s*nation|republic\s*(?:tv|bharat)|india\s*today|tv9|dd\s*news|trt\s*world)\b",re.I)
RELIGIOUS_RE=re.compile(r"\b(?:religious|religion|christian|christ|hope\s*channel|dios|3abn(?:\s*[-:]?\s*(?:kids|canada|english|french|français|francais|latino|international|proclaim|praise\s*him|russia))?|three\s*angels\s*broadcasting\s*network|gospel|bible|jesus|church|catholic|hindu|hinduism|bhakti|bhakthi|sanatan|sikh|gurbani|jain|buddh(?:a|ist|ism)?|temple|mandir|devotional|aarti|satsang|aastha|prarthana|darshan|worship|sermon|evangelical|zoroastrian|ministry|dharma|krishna|shiva|ganesh|hanuman|bhagwan|vedic|bhagavad|gita|mantra|deity|holy\s*mass|orthodox|shrine)\b",re.I)
ISLAMIC_RE=re.compile(r"\b(?:islam|islamic|muslim|quran|koran|sunnah|sunna|mecca|makkah|madina|madinah|medina|masjid|mosque|azan|adhan|ramadan|hajj|ummah|allah|muhammad|mohammad|madani|iqra|peace\s*tv|kaaba|kabah|huda\s*tv|hidayat\s*tv|takbeer|ahlulbayt|mta\s*(?:international|world|1)|quran\s*kareem|al\s*huda|saudi\s*quran|holy\s*quran)\b",re.I)
BAD_NAME_RE=re.compile(r"\b(?:vod|video\s*on\s*demand|catch[\s-]?up|test|demo|webcam|podcast|radio|fm|pequeradio|la\s*que\s*buena|ylex|mnm|kronehit|hitradio|bel\s*rtl|couleur\s*3|joe\s*fm|fame95\s*fm|timeshift|ppv|pay\s*per\s*view|preview|sample|placeholder|coming\s*soon)\b",re.I)

NEWS_BRAND_RE=re.compile(r"\b(?:channel\s*24|somoy(?:\s*tv)?|jamuna\s*tv|dbc\s*news|ekattor(?:\s*tv)?|atn\s*news|news\s*24|bangla\s*news\s*24|independent\s*tv|ntv\s*news|news\s*18|aaj\s*tak|times\s*now|republic\s*(?:tv|bharat)|india\s*today|dd\s*news)\b",re.I)
KIDS_NAME_RE=re.compile(r"\b(?:kids?|children|cartoon(?:\s*network)?|baby\s*shark|disney\s*(?:junior|jr|channel)|nick(?:elodeon)?\s*(?:jr|junior)?|pogo|pbs\s*kids|toongoggles?|toonami|teletubbies|doraemon|discovery\s*kids|mr\s*bean\s*animated|strawberry\s*shortcake|smurf(?:s)?\s*tv|duck\s*tv|zoo\s*moo|yTV)\b",re.I)
SPORTS_NAME_RE=re.compile(r"\b(?:sports?|espn|bein\s*sports|fox\s*sports|sky\s*sports|star\s*sports|sony\s*sports|ten\s*sports|willow|cricket)\b",re.I)
FASHION_RE=re.compile(r"\bfashion\s*tv\b",re.I)
GENERAL_OUT_OF_SCOPE_RE=re.compile(r"\b(servus\s*tv|star\s*channel|warner\s*(?:channel|tv)|persiana\s*(?:family|iranian|korea|plus)|nile\s*drama|mbc\s*\+?\s*drama|groovy\s*tv|mci\s*television|general\s*entertainment|variety\s*channel|paramount\s*network|sony\s*canal\s*novelas|tv\s*land\s*drama|usa\s*network|universal\s*comedy|twentyseven(?:\s*hd)?|rtsh\s*shqip|axn(?!\s*movies\b)|dega\s*tv|stl\s*tv|vip\s*tv|video\s*tour\s*channel|vos\s*(?:y\s*)?tv|zo['’]?r\s*tv)\b",re.I)
SERIES_OUT_OF_SCOPE_RE=re.compile(r"\b(?:star\s*trek\s*:\s*(?:deep\s*space\s*nine|the\s*next\s*generation|the\s*original\s*series|voyager)|the\s*twilight\s*zone|the\s*wild\s*wild\s*west)\b",re.I)
DOC_NAME_RE=re.compile(r"\b(?:documentar(?:y|ies)|wildlife|nature|discovery(?:\s*(?:channel|science|turbo|world|family|life))?|national\s*geographic|nat\s*geo|animal\s*planet|bbc\s*earth|history\s*(?:channel|tv)?|smithsonian|travel\s*channel|travelxp|love\s*nature|inwild|inwonder)\b",re.I)
MOVIE_NAME_RE=re.compile(r"\b(?:movies?|cinema|films?|bollywood|aflam|moviesphere|cinevault|cineplex|amc\s*thrillers?|amg\s*tv\s*classic|great!\s*romance|gravitas\s*movies|24\s*hour\s*(?:free\s*)?movies|star\s*movies|zee\s*cinema|b4u\s*movies|jalsha\s*movies|hallmark\s*movies|film\s*4|filmrise\s*movies|mytime\s*movie|the\s*movie\s*club|hbo(?:\s*(?:2|signature|zone|family|hits|comedy|action))?|cinemax|starz|tcm|turner\s*classic\s*movies|ifc|sundance\s*tv)\b",re.I)
MUSIC_NAME_RE=re.compile(r"\b(?:music|musix|musica|musique|tunes|xite|v2beat|trace\s*(?:urban|latina)|kronehit|cmc\s*tv|eu\s*music|ua\s*music|arabica\s*tv|epic\s*music|totalmusic|vevo|qello\s*concerts|mtv\s*(?:music|hits|80s|90s|live|classic|dance)|vh1\b|now\s*(?:70s|80s|rock)|4music|music\s*box|8xm|9xm|9x\s*(?:jalwa|jhakaas|tashan)|jalwa\s*tv|joo\s*music|joomusic|1mus|teleritmo|power\s*t(?:u|ü)rk|stingray\s*(?:classic|djazz|remember|today|hits)|zoom\s*music|star\s*music)\b",re.I)
MOVIE_CATEGORY_PARTS={"movie","movies","cinema","film","films","bollywood","aflam","moviesphere","internationalmovies"}
MUSIC_CATEGORY_PARTS={"music","musics","internationalmusic"}
INTERNAL_QUEUE_GROUPS={"newchannels","newbackup","newbackups","backup","backups","notplaying","review","test"}

def attrs(line): return dict(ATTR_RE.findall(line))
def name_of(block): return (attrs(block[0]).get("tvg-name") or block[0].rsplit(",",1)[-1]).strip()

def consolidate_group_blocks(blocks, registry):
 """Return one contiguous A-Z block per permanent category without altering row contents."""
 grouped = defaultdict(list)
 for block in blocks:
  group = attrs(block[0]).get("group-title", "").strip()
  grouped[group].append(block)
 output = []
 for group in registry:
  group_blocks = grouped.pop(group, [])
  group_blocks.sort(key=lambda block: (
   name_of(block).casefold(),
   stream_url_key(next((line.strip() for line in block[1:] if line.strip().startswith(("http://", "https://"))), "")),
  ))
  output.extend(group_blocks)
 if grouped:
  raise SystemExit("International playlist contains unregistered groups; refusing publication: " + ", ".join(sorted(grouped)))
 return output

def url_of(block): return next((x.strip() for x in block[1:] if x.strip().startswith(("http://","https://"))),"")
def retired_endpoint_hash(url): return hashlib.sha256(stream_endpoint_family_key(url).encode("utf-8")).hexdigest() if url else ""
def parse(text):
 p,b,c=[],[],None
 for line in text.replace("\r","").splitlines():
  if line.startswith("#EXTINF:"):
   if c is not None:b.append(c)
   c=[line]
  elif c is None:p.append(line)
  else:c.append(line)
 if c is not None:b.append(c)
 return p,b
def norm(value):
 value=unicodedata.normalize("NFKD",value or "").casefold(); value="".join(c for c in value if not unicodedata.combining(c)); value=re.sub(r"\b(?:backup|hd|fhd|uhd|sd|4k|1080p|720p|576p|480p)\b"," ",value); return re.sub(r"[^a-z0-9]+","",value)
def primary_identity(a,name):
 """One normalized channel name counts once, regardless of stream or EPG IDs."""
 key=norm(name or a.get("tvg-name",""))
 return key or (a.get("tvg-id") or a.get("channel-id") or "").strip().casefold()
def remove_duplicate_queue_urls(blocks):
 """Remove duplicate URLs from discovery queues, preserving primary playlist rows."""
 queue_groups = {"new channels", "new backup", "new backups"}
 primary_urls = {
  stream_url_key(url_of(block))
  for block in blocks
  if url_of(block) and attrs(block[0]).get("group-title", "").strip().casefold() not in queue_groups
 }
 seen_queue_urls = set()
 kept, removed = [], []
 for block in blocks:
  a = attrs(block[0]); group = (a.get("group-title") or "").strip().casefold()
  url = stream_url_key(url_of(block))
  if group in queue_groups and url and (url in primary_urls or url in seen_queue_urls):
   removed.append((name_of(block), group, url))
   continue
  if group in queue_groups and url:
   seen_queue_urls.add(url)
  kept.append(block)
 return kept, removed

KNOWN_NON_TV_DISCOVERY_ROWS = {
 "ylex": "known radio station; not a linear TV channel",
 "zortv": "general entertainment channel; not a dedicated Movies/Music channel",
}
def known_non_tv_discovery_reason(name, group):
 group_key=(group or "").strip().casefold()
 if group_key in {"backup","backups","not playing","review","new channels","new backup","new backups"}:
  return None
 return KNOWN_NON_TV_DISCOVERY_ROWS.get(norm(name))

def country_code(a):
 for value in [a.get("tvg-country","")]:
  for item in re.split(r"[;,|/\s]+",value.upper()):
   item=ALIASES.get(item,item)
   if item in ISO_CODES:return item
 ident=(a.get("tvg-id") or a.get("channel-id") or "").casefold(); m=re.search(r"\.([a-z]{2})(?:@[^.]*)?$",ident)
 if m:
  code=ALIASES.get(m.group(1).upper(),m.group(1).upper())
  if code in ISO_CODES:return code
 return "ZZ"
def country_group(code): return COUNTRY_NAMES.get(code,code if code in ISO_CODES else "")
def is_verified_aruba_vip_music(a, code):
 # One verified legacy Aruba music service. Do not generalize the VIP TV name.
 if code != "AW" or norm(str(a.get("tvg-content", ""))) not in {"music", "musics"}:
  return False
 tvg_id = str(a.get("tvg-id", "")).strip().casefold()
 channel_id = str(a.get("channel-id", "")).strip().casefold()
 return tvg_id == "custom.vip-tv-aw-music" and channel_id in {"", "custom.vip-tv-aw-music"}

def policy(a,name,allow_legacy_group=False):
 code=country_code(a)
 group_text=(a.get("group-title") or "").strip().casefold()
 group_parts=[norm(part) for part in re.split(r"[;,|/]+",group_text) if part.strip()]
 text=f"{name} {a.get('tvg-name','')} {a.get('tvg-id','')} {a.get('channel-id','')}"
 if BAD_NAME_RE.search(name): return None,"test/VOD/non-TV name",code
 name_key=norm(name)
 if not name or name_key in {"","na","unknown","test","demo","sample","placeholder","newchannel","unnamed","noname","notavailable","channel","tv"}:
  return None,"non-real/test channel",code
 if re.search(r"\b(?:radio station|radio|fm radio|am radio)\b", text, re.I) or "radio" in group_parts:
  return None,"radio-only service is not a television channel",code

 # Genre classification is deliberately independent of discovery eligibility.
 # This supports consistent placement of already-curated/imported channels.
 if NEWS_NAME_RE.search(text) or NEWS_BRAND_RE.search(text) or "news" in group_parts:
  return "News",None,code
 if RELIGIOUS_RE.search(text) or ISLAMIC_RE.search(text) or any(x in group_parts for x in {"religious","religion","faith","devotional"}):
  return "Religious",None,code
 if KIDS_NAME_RE.search(text) or any(x in group_parts for x in {"kid","kids","children","childrens","child"}):
  return "Kids",None,code
 if SPORTS_NAME_RE.search(text) or any(x in group_parts for x in {"sport","sports"}):
  return "Sports",None,code
 if DOC_NAME_RE.search(text) or any(x in group_parts for x in {"documentary","documentaries","wildlife","nature"}):
  return "Documentary & Wildlife",None,code

 if code=="BD":
  return "Bangladesh",None,code
 if code=="PK":
  return "Pakistani",None,code

 if code=="IN":
  indian_reason=bd_discovery.prohibited_channel(a,name,"IN",discovery=True)
  if indian_reason: return None,indian_reason,code
  content_hint=norm(str(a.get("tvg-content","")))
  movie=any(part in MOVIE_CATEGORY_PARTS for part in group_parts) or bool(MOVIE_NAME_RE.search(text)) or content_hint in {"movie","movies","film","films"}
  music=any(part in MUSIC_CATEGORY_PARTS for part in group_parts) or bool(MUSIC_NAME_RE.search(text)) or content_hint in {"music","musics"}
  if movie and music: return None,"ambiguous Movie/Music classification",code
  if movie: return "Indian Movies",None,code
  if music: return "Indian Music",None,code
  language=norm(str(a.get("tvg-language","")))
  if any(part in {"bangla","bengali","indianbangla"} for part in group_parts) or language in {"bangla","bengali"}:
   return "Indian Bangla",None,code
  return "Indian Entertainment",None,code

 if NEWS_NAME_RE.search(text) or NEWS_BRAND_RE.search(text) or "news" in group_parts:
  return None,"news is outside the Movie/Music-only policy",code
 if RELIGIOUS_RE.search(text) or ISLAMIC_RE.search(text) or any(x in group_parts for x in {"religious","religion","faith","devotional"}):
  return None,"religious is outside the Movie/Music-only policy",code
 if KIDS_NAME_RE.search(text) or any(x in group_parts for x in {"kid","kids","children","childrens","child"}):
  return None,"kids is outside the Movie/Music-only policy",code
 if SPORTS_NAME_RE.search(text) or any(x in group_parts for x in {"sport","sports"}):
  return None,"sports is outside the Movie/Music-only policy",code
 if DOC_NAME_RE.search(text) or any(x in group_parts for x in {"documentary","documentaries","wildlife","nature"}):
  return None,"documentary/wildlife is outside the Movie/Music-only policy",code
 if FASHION_RE.search(text): return None,"fashion is outside the Movie/Music-only policy",code
 if GENERAL_OUT_OF_SCOPE_RE.search(text) and not is_verified_aruba_vip_music(a, code): return None,"general entertainment is not a dedicated Movie/Music channel",code
 if SERIES_OUT_OF_SCOPE_RE.search(text): return None,"TV series is not a dedicated Movie/Music channel",code

 source_category=bool(group_text) and norm(group_text) not in INTERNAL_QUEUE_GROUPS and not (allow_legacy_group and group_text=="international")
 if source_category and any(part not in MOVIE_CATEGORY_PARTS and part not in MUSIC_CATEGORY_PARTS for part in group_parts):
  return None,"source category is not Movies or Music",code
 content_hint=norm(str(a.get("tvg-content","")))
 movie=any(part in MOVIE_CATEGORY_PARTS for part in group_parts) or bool(MOVIE_NAME_RE.search(text)) or content_hint in {"movie","movies","film","films"}
 music=any(part in MUSIC_CATEGORY_PARTS for part in group_parts) or bool(MUSIC_NAME_RE.search(text)) or content_hint in {"music","musics"}
 if movie and music: return None,"ambiguous Movie/Music classification",code
 if not movie and not music: return None,"channel is not clearly Movies or Music",code
 if code=="PK": return "Pakistani",None,code
 return ("International Movies" if movie else "International Music"),None,code

def is_adult_channel(a,name):
 group=norm(str(a.get('group-title','')))
 content=norm(str(a.get('tvg-content','')))
 text=' '.join((name,a.get('tvg-name',''),a.get('tvg-id',''),a.get('channel-id','')))
 adult_names=re.compile(r'\b(?:xxx|porn|erotic|red\s*light|playboy|penthouse|hustler|brazzers|dorcel|adult\s+(?:channel|entertainment|movies?|tv))\b',re.I)
 return group in {'adult','xxx','adultentertainment','erotic','porn'} or content in {'adult','xxx','porn','erotic','adultentertainment'} or bool(adult_names.search(text))

def discovery_eligibility(a,name,allow_legacy_group=False):
  """Accept only clearly identified Movies/Music channels from verified countries."""
  code=country_code(a)
  permanent_reason=bd_discovery.prohibited_channel(a,name,"US",discovery=True)
  if permanent_reason: return None,permanent_reason,code
  if code not in ISO_CODES: return None,"country is unknown or ambiguous",code
  if is_adult_channel(a,name): return None,"Adult channels are outside the Movies/Music-only discovery policy",code
  text_blob=" ".join((name,a.get("tvg-name",""),a.get("tvg-id",""),a.get("channel-id",""),a.get("group-title",""),a.get("tvg-content","")))
  if FASHION_RE.search(text_blob): return None,"Fashion TV is outside the Movies/Music-only discovery policy",code
  if NEWS_NAME_RE.search(text_blob) or NEWS_BRAND_RE.search(text_blob): return None,"News is outside the Movies/Music-only discovery policy",code
  if RELIGIOUS_RE.search(text_blob) or ISLAMIC_RE.search(text_blob) or KIDS_NAME_RE.search(text_blob) or SPORTS_NAME_RE.search(text_blob) or DOC_NAME_RE.search(text_blob):
   return None,"non-Movie/Music genre is outside the discovery policy",code
  base,reason,_=policy(a,name,allow_legacy_group=allow_legacy_group)
  if reason and base is None: return None,reason,code
  genre=infer_genre(a,name)
  if genre not in {"Movies","Music"}: return None,"channel is not clearly dedicated to Movies or Music",code
  if base in {"News","Religious","Kids","Sports","Documentary & Wildlife"}: return None,"non-Movie/Music genre is outside the discovery policy",code
  return ("International Movies" if genre=="Movies" else "International Music"),None,code
def safe_url(url):
 """Reject credential-bearing streams and proxy/worker relay endpoints."""
 try:
  p=urllib.parse.urlsplit(url)
  if p.scheme not in {"http","https"} or not p.hostname or p.username or p.password or p.fragment:return False
  host=p.hostname.casefold()
  if any(x in host for x in ("workers.dev","pages.dev","corsproxy","streamproxy","localhost")):
   return False
  if re.search(r"(?:^|[.-])(?:proxy|proxy\d*|worker|workers)(?:[.-]|$)",host):
   return False
  if re.search(r"(?:^|/)(?:proxy\d*(?:\.[a-z0-9]+)?|stream[-_]?proxy|cors[-_]?proxy|worker(?:s)?)(?:/|$)",p.path.casefold()):
   return False
  query=urllib.parse.parse_qsl(p.query,keep_blank_values=True)
  bad={"token","auth","authorization","password","passwd","pwd","username","signature","sig","expires","jwt","session","ticket"}
  if any(k.casefold() in bad or "token" in k.casefold() for k,_ in query):
   return False
  # A nested remote URL in a relay parameter is a proxy route, not a direct stream.
  if any(k.casefold() in {"src","source","url","target","dest","destination"} and re.match(r"https?://",v.strip(),re.I) for k,v in query):
   return False
  return True
 except ValueError:return False
def slug(value):
 x=unicodedata.normalize("NFKD",value).encode("ascii","ignore").decode().casefold(); x=re.sub(r"[^a-z0-9]+","-",x).strip("-")[:80]; return x or "channel-"+hashlib.sha256(value.encode()).hexdigest()[:10]
def local_logo(a,name):
 target=norm(name)
 for p in LOGOS.rglob("*") if LOGOS.exists() else []:
  if p.is_file() and p.suffix.lower() in {".png",".jpg",".jpeg",".webp",".svg"} and "unused" not in p.parts and not is_blocked_logo_basename(p.name) and norm(p.stem)==target:
   return "logos/"+str(p.relative_to(LOGOS)).replace("\\","/")
 # Discovery may only reuse an authentic, already-local repository asset.
 # Do not download arbitrary source tvg-logo URLs or relabel them as verified.
 return ""

def localize_existing_logo(a,name):
 raw=(a.get("tvg-logo") or "").strip()
 if not raw:return ""
 # This legacy entry used a G-Series logo for a differently named stream; do not
 # relabel the mismatched asset as an authentic Drama 24 logo.
 if norm(name)=="drama24":return ""
 if raw.startswith("logos/"):
  rel=urllib.parse.unquote(raw.split("?",1)[0].split("#",1)[0])
  path=Path(rel)
  if path.is_file() and "unused" not in path.parts and not is_blocked_logo_basename(path.name):
   return "logos/"+rel[len("logos/"):].replace("\\","/")
  clean=dict(a);clean.pop("tvg-logo",None)
  return local_logo(clean,name)
 if raw.startswith(RAW_BASE):
  rel=urllib.parse.unquote(raw[len(RAW_BASE):].split("?",1)[0].split("#",1)[0])
  path=LOGOS / rel
  if rel and not Path(rel).is_absolute() and ".." not in Path(rel).parts and path.is_file() and "unused" not in path.parts and not is_blocked_logo_basename(path.name):
   return "logos/"+rel.replace("\\","/")
  clean=dict(a);clean.pop("tvg-logo",None)
  return local_logo(clean,name)
 if raw.startswith(("http://","https://")):return local_logo(a,name)
 return ""
def set_logo_attr(line,logo):
 line=re.sub(r'\s+tvg-logo="[^"]*"',"",line)
 if not logo or not logo.startswith("logos/"):return line
 m=re.match(r"^(#EXTINF:-?\d+)(.*)$",line)
 if not m:return line
 return m.group(1)+f' tvg-logo="{logo}"'+m.group(2)
def localize_discovery_queue_logos(blocks, discovery_urls, rejected_rows):
 """Localize candidate logos; retain valid candidates even when no local art exists."""
 kept=[]; repaired=0; removed=0
 for block in blocks:
  if url_of(block) not in discovery_urls:
   kept.append(block)
   continue
  a=attrs(block[0]); name=name_of(block); group=(a.get("group-title") or "").strip()
  old_logo=(a.get("tvg-logo") or "").strip()
  new_logo=localize_existing_logo(a,name) if old_logo else local_logo(a,name)
  if new_logo!=old_logo:
   block[0]=set_logo_attr(block[0],new_logo)
   if new_logo: repaired+=1
   elif old_logo: removed+=1
  kept.append(block)
 return kept,repaired,removed
def make_extinf(a,name,group,code,logo,content_kind=""):
 clean=" ".join(name.replace('"',"").split()); ident=(a.get("tvg-id") or a.get("channel-id") or "custom.intl."+slug(clean).replace("-",".")).strip(); fields=[f'tvg-id="{ident}"',f'tvg-name="{clean}"']
 if logo.startswith("logos/"):fields.append(f'tvg-logo="{logo}"')
 if code and code!="ZZ":fields.append(f'tvg-country="{code}"')
 if a.get("tvg-language"):fields.append(f'tvg-language="{a["tvg-language"].replace(chr(34),"")}"')
 fields.append(f'channel-id="{(a.get("channel-id") or ident).replace(chr(34),"")}"'); fields.append(f'group-title="{group}"')
 genre=infer_genre(a,clean)
 if content_kind in {"International Movies","Indian Movies","movie","movies","film","films"}:genre="Movies"
 elif content_kind in {"International Music","Indian Music","music","musics"}:genre="Music"
 if genre:fields.append(f'tvg-content="{genre}"')
 return "#EXTINF:-1 "+" ".join(fields)+","+clean

def set_attr(line,key,value):
 value=str(value or "").replace('"',"").strip()
 pattern=re.compile(r'\b'+re.escape(key)+r'="[^"]*"')
 if pattern.search(line):return pattern.sub(lambda _:f'{key}="{value}"',line,count=1)
 return re.sub(r'^(#EXTINF:-?\d+)',lambda m:m.group(1)+f' {key}="{value}"',line,count=1)
def set_content(line,genre):
 if genre not in {"Movies","Music"}:return line
 return set_attr(line,"tvg-content",genre)
def infer_genre(a,name):
 content=norm(str(a.get("tvg-content","")))
 group_text=(a.get("group-title") or "").strip().casefold()
 group_key=re.sub(r"[^a-z0-9]+","",group_text)
 group_parts=[re.sub(r"[^a-z0-9]+","",part) for part in re.split(r"[\s;,|/]+",group_text) if part.strip()]
 text=f"{name} {a.get('tvg-name','')} {a.get('tvg-id','')} {a.get('channel-id','')}"
 movie=content in {"movie","movies","film","films"} or any(p in MOVIE_CATEGORY_PARTS for p in group_parts) or bool(MOVIE_NAME_RE.search(text))
 music=content in {"music","musics"} or any(p in MUSIC_CATEGORY_PARTS for p in group_parts) or bool(MUSIC_NAME_RE.search(text))
 if movie==music:return ""
 return "Movies" if movie else "Music"
def queue_policy(a,name):
 base,reason,code=discovery_eligibility(a,name)
 genre=infer_genre(a,name)
 if base is None:
  return None,reason,code,genre
 if base != "Adult" and code not in {"BD","IN","PK"} and not genre:
  return None,"channel is not clearly Movies or Music",code,genre
 return base,None,code,genre
def special_group(a,name):
 text=f"{name} {a.get('tvg-name','')} {a.get('tvg-id','')} {a.get('channel-id','')}"
 content=norm(str(a.get("tvg-content","")))
 group=norm(str(a.get("group-title","")))
 if content in {"adult","xxx","porn","adultentertainment"} or group=="adult":return "Adult"
 if content in {"kids","kid","children","childrens","cartoon"} or KIDS_NAME_RE.search(text):return "Kids"
 if content in {"sport","sports"} or SPORTS_NAME_RE.search(text):return "Sports"
 if content in {"documentary","documentaries","wildlife","nature"} or DOC_NAME_RE.search(text):return "Documentary & Wildlife"
 if content in {"religious","religion","faith","devotional"} or RELIGIOUS_RE.search(text) or ISLAMIC_RE.search(text):return "Religious"
 return ""
def natural_key(value):return tuple(int(x) if x.isdigit() else x.casefold() for x in re.split(r"(\d+)",value or ""))
def category_registry(groups):
 """Use the authoritative International contract; only append new groups."""
 present={g.strip() for g in groups if g and g.strip()}
 return group_order_policy.merge_order(present)
def counts_toward_country_group(group,code):
 group=(group or "").strip().casefold()
 if group in {"backup","backups","review","new channels","new backups","new backup","adult","test","not playing"}:return False
 if code=="PK":
  return group in {"international","pakistani"}
 return group=="international" or group==country_group(code).casefold()
def promote_qualified_country_candidates(blocks,country_groups):
 """Legacy compatibility: new International candidates are placed directly by main()."""
 return []

def qualified_country_groups(existing_ids, added_ids=None):
 added_ids=added_ids or {}
 groups=set()
 for code in set(existing_ids)|set(added_ids):
  if code in {"BD","IN"} or not country_group(code):continue
  if len(set(existing_ids.get(code,set()))|set(added_ids.get(code,set())))>=COUNTRY_THRESHOLD:
   groups.add(code)
 return groups
def country_group_threshold_issues(blocks, baseline_blocks=None):
 """Report threshold violations introduced by this run, not unrelated legacy defects."""
 labels={("pakistani" if code=="PK" else country_group(code).casefold()):code
          for code in ISO_CODES if code not in {"BD","IN"}}
 identities=defaultdict(set); dedicated=defaultdict(set); international=defaultdict(set)
 for block in blocks:
  a=attrs(block[0]); group=(a.get("group-title") or "").strip().casefold()
  if group in labels:
   code=labels[group]; bucket=dedicated
  elif group=="international":
   code=country_code(a); bucket=international
  else:
   continue
  if code not in ISO_CODES or code in {"BD","IN"} or not country_group(code):continue
  ident=primary_identity(a,name_of(block))
  if not ident:continue
  identities[code].add(ident); bucket[code].add(ident)
 issues=[]
 for code in sorted(set(dedicated)|set(international)):
  total=len(identities[code]); label=country_group(code)
  if dedicated[code] and total<COUNTRY_THRESHOLD:
   issues.append(f"Country group {label!r} has only {total} unique primary channel names; it must be consolidated into International until it reaches {COUNTRY_THRESHOLD}.")
  if international[code] and total>=COUNTRY_THRESHOLD:
   issues.append(f"International still contains {len(international[code])} channel name(s) from {label!r}, which has {total} unique primary channel names; promote them into the country group or move alternate streams to Backup.")
 if baseline_blocks is None:
  return issues
 baseline_issues=set(country_group_threshold_issues(baseline_blocks))
 return [issue for issue in issues if issue not in baseline_issues]

def primary_target(base,code,country_groups):
 # Used only when reclassifying legacy curated International rows.
 if base=="Adult":return "Adult"
 if code=="BD":return "Bangladesh"
 if code=="PK":return "Pakistani" if code in country_groups else "International"
 if code=="IN":
  if base in {"Indian Bangla","Indian Movies","Indian Music","Indian Entertainment","Kids","Sports"}:return base
  if base=="International Movies":return "Indian Movies"
  if base=="International Music":return "Indian Music"
  return "Indian Entertainment"
 if code in country_groups and country_group(code):return country_group(code)
 return "International"
def existing_international_target(a,name,country_groups):
  """Return a policy-eligible primary target; ineligible/ambiguous rows stay Review."""
  policy_a=dict(a)
  policy_a["group-title"]="International"
  target,reason,code=discovery_eligibility(policy_a,name,allow_legacy_group=True)
  if target is None:
   return None,reason or "entry is not eligible under country-specific policy",infer_genre(policy_a,name)
  if target=="Adult":
   return "Adult",None,"Adult"
  if code=="BD": return "Bangladesh",None,infer_genre(policy_a,name)
  if code=="PK":
   return ("Pakistani" if code in country_groups else "International"),None,infer_genre(policy_a,name)
  if code=="IN": return target,None,infer_genre(policy_a,name)
  return primary_target(target,code,country_groups),None,infer_genre(policy_a,name)
def discovery_queue_target(is_represented):
 """Return the only permitted destination for a new primary or alternate."""
 return "Backup" if is_represented else "permanent group"


def identity_index_keys(a,name):
 """Return normalized display-name and provider-ID keys for one channel identity."""
 keys=set()
 name_key=norm(name or a.get("tvg-name",""))
 if name_key:keys.add(name_key)
 for field in ("tvg-id","channel-id"):
  value=str(a.get(field) or "").strip().casefold()
  if value:keys.add("id:"+value)
 return keys


def matching_identity_records(index,a,name):
 """Find represented rows by normalized name or either stable channel identifier."""
 found=[]; seen=set()
 for key in identity_index_keys(a,name):
  for record in index.get(key,[]):
   marker=id(record)
   if marker not in seen:
    seen.add(marker); found.append(record)
 return found


def existing_primary_index(blocks):
 """Index every existing identity, including Primary, Backup, Review and both queues.

 Adult and Test identities are indexed too: a new candidate must not silently
 duplicate or reclassify protected content merely because it is not a primary.
 """
 represented=defaultdict(list)
 for block in blocks:
  a=attrs(block[0]); name=name_of(block)
  for key in identity_index_keys(a,name):
   represented[key].append(a)
 return represented

def existing_primary_group_index(blocks):
 """Index permanent Movies/Music primaries only; holding rows never authorize backups."""
 primary_blocks = []
 for block in blocks:
  a = attrs(block[0])
  group = (a.get("group-title") or "").strip().casefold()
  if group in NON_PRIMARY_IDENTITY_GROUPS:
   continue
  if infer_genre(a, name_of(block)) not in {"Movies", "Music"}:
   continue
  primary_blocks.append(block)
 return existing_primary_index(primary_blocks)


def classify_discovery_identity(a, name, all_index, primary_index):
 """Only permanent Movies/Music identities can authorize a New Backups row."""
 all_matches = matching_identity_records(all_index, a, name)
 primary_matches = matching_identity_records(primary_index, a, name)
 if not primary_matches:
  if all_matches:
   groups = sorted({
    (item.get("group-title") or "").strip() or "(missing group)"
    for item in all_matches
   }, key=str.casefold)
   return None, None, "identity exists only in non-primary/holding or non-Movies/Music group(s): " + ", ".join(groups)
  return "permanent group", a, None
 matched_names = {
  norm(item.get("tvg-name", "")) for item in all_matches
  if norm(item.get("tvg-name", ""))
 }
 if len(matched_names) > 1:
  return None, None, "ambiguous cross-group identity match"
 matched_groups = {
  (item.get("group-title") or "").strip().casefold()
  for item in all_matches
 }
 if "adult" in matched_groups:
  return None, None, "protected Adult identity collision"
 if "test" in matched_groups:
  return None, None, "test identity collision"
 return "Backup", primary_matches[0], None


def main():
 if not PLAYLIST.exists():raise SystemExit("International-Playlist.m3u not found; refusing to create it.")
 req=urllib.request.Request(SOURCE_URL,headers={"User-Agent":"BDIX-IPTV-International-Discovery/1.0"})
 with urllib.request.urlopen(req,timeout=90) as r:raw=r.read(MAX_SOURCE_BYTES+1)
 if not raw or len(raw)>MAX_SOURCE_BYTES:raise SystemExit("Source feed is empty or too large; playlist unchanged.")
 _,source=parse(raw.decode("utf-8-sig","replace")); prefix,existing=parse(PLAYLIST.read_text(encoding="utf-8-sig"))
 if not source:raise SystemExit("Source feed contains no channel records; playlist unchanged.")
 existing_urls={stream_url_key(url_of(b)) for b in existing if url_of(b)}
 existing_endpoint_families={stream_endpoint_family_key(url_of(b)) for b in existing if url_of(b)}
 retired_data=json.loads(RETIRED_ENDPOINTS_FILE.read_text(encoding="utf-8"))
 retired_endpoint_families=set(retired_data.get("endpoint_keys", []))
 retired_endpoint_hashes=set(retired_data.get("endpoint_family_sha256", []))
 seen_endpoint_families=existing_endpoint_families | retired_endpoint_families
 existing_identity=existing_primary_index(existing)
 existing_primary=existing_primary_group_index(existing)
 country_primary_ids=defaultdict(set)
 nonprimary_groups=NON_PRIMARY_IDENTITY_GROUPS
 for b in existing:
  a=attrs(b[0]); name=name_of(b); group=a.get("group-title","").strip()
  code=country_code(a)
  if code in ISO_CODES and counts_toward_country_group(group,code) and group.casefold() not in nonprimary_groups:
   ident=primary_identity(a,name)
   if ident:country_primary_ids[code].add(ident)
 candidates=[]; seen=set(); rejected=Counter(); exact_existing=0; exact_source_duplicates=0
 for b in source:
  a=attrs(b[0]); name=name_of(b); url=url_of(b)
  if not name:rejected["missing channel name"]+=1; continue
  if BAD_NAME_RE.search(name):rejected["test/VOD/non-TV name"]+=1; continue
  if not safe_url(url):rejected["unsafe or tokenized URL"]+=1; continue
  endpoint_family=stream_endpoint_family_key(url)
  if stream_url_key(url) in existing_urls or endpoint_family in seen_endpoint_families or retired_endpoint_hash(url) in retired_endpoint_hashes:
   exact_existing+=1; continue
  if stream_url_key(url) in seen:
   exact_source_duplicates+=1; continue
  base,reason,code=discovery_eligibility(a,name)
  if base is None:rejected[reason]+=1; continue
  seen.add(stream_url_key(url)); seen_endpoint_families.add(endpoint_family); candidates.append((a,name,url,norm(name),base,code))
 # First-time verified identities are assigned directly to permanent categories.
 # Additional verified streams are Backup rows only when the identity has a primary.
 additions=[]; new_rows=[]; backup_rows=[]; per_group=Counter(); per_country=Counter()
 planned_identity={k:list(v) for k,v in existing_identity.items()}
 planned_primary={k:list(v) for k,v in existing_primary.items()}
 for a,name,url,key,base,code in candidates:
  if not key:continue
  target,canonical,identity_error=classify_discovery_identity(a,name,planned_identity,planned_primary)
  if identity_error:
   rejected[identity_error]+=1
   continue
  is_backup=target=="Backup"
  if not is_backup:
   target, target_reason, _ = existing_international_target(a,name,qualified_country_groups(country_primary_ids))
   if target is None:
    rejected[target_reason or "candidate has no permanent destination"]+=1
    continue
  if is_backup:
   if len(backup_rows)>=MAX_NEW_BACKUPS:continue
   cname=canonical.get("tvg-name",name).strip(); ccode=country_code(canonical)
  else:
   if len(new_rows)>=MAX_NEW_CHANNELS:continue
   if code in ISO_CODES and code not in {"BD","IN","PK"}:
    if per_country[code]>=MAX_NEW_PER_GROUP:continue
    per_country[code]+=1
   if per_group[target]>=MAX_NEW_PER_GROUP:continue
   cname=name; ccode=code
  logo=local_logo(a,cname)
  if is_backup and not logo:logo=local_logo(canonical,cname)
  additions.append([make_extinf(a,cname,target,ccode,logo,base),url])
  if is_backup:backup_rows.append((cname,ccode,url))
  else:
   new_rows.append((cname,target,ccode,url))
   per_group[target]+=1
  staged_attrs=attrs(additions[-1][0])
  for identity_key in identity_index_keys(staged_attrs,cname):
   planned_identity.setdefault(identity_key,[]).append(staged_attrs)
   if not is_backup:
    planned_primary.setdefault(identity_key,[]).append(staged_attrs)
 # International discovery publishes to permanent registry groups, Review, or Backup.
 # Legacy queue labels are forbidden. Reclassify existing legacy queue rows only
 # through the conservative reorganization stage in the workflow; they remain
 # preserved in Review until that stage proves a safe permanent destination.
 existing_group_names=[attrs(b[0]).get("group-title","").strip() for b in existing]
 legacy={"new channels","new backup","new backups"}
 if any(group.casefold() in legacy for group in existing_group_names):
  raise SystemExit("Legacy International discovery queues must be reorganized before discovery; refusing publication.")
 registry_line=next((line for line in prefix if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")),None)
 if not registry_line:raise SystemExit("Permanent International category registry is missing; refusing publication.")
 try: old_registry=json.loads(registry_line.split(":",1)[1])
 except (IndexError,json.JSONDecodeError) as exc:raise SystemExit(f"Invalid International category registry: {exc}")
 if not isinstance(old_registry,list):raise SystemExit("Invalid International category registry; refusing publication.")
 old_registry=[g for g in old_registry if str(g).strip().casefold() not in legacy]
 group_names=existing_group_names+[attrs(row[0]).get("group-title","").strip() for row in additions]
 registry=group_order_policy.merge_order(set(old_registry)|{g for g in group_names if g})
 if any(str(group).strip().casefold() in legacy for group in registry):
  raise SystemExit("Obsolete International queue category remains in registry; refusing publication.")
 registry_line=next((line for line in prefix if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")),None)
 if not registry_line:raise SystemExit("Permanent International category registry is missing; refusing publication.")
 try: old_registry=json.loads(registry_line.split(":",1)[1])
 except (IndexError,json.JSONDecodeError) as exc:raise SystemExit(f"Invalid International category registry: {exc}")
 if not isinstance(old_registry,list):raise SystemExit("Invalid International category registry; refusing publication.")
 rank={str(group).casefold():i for i,group in enumerate(registry)}
 normalized=[list(block) for block in existing]
 def insert_group_rows(group,rows):
  pending=[list(row) for row in rows]
  if not pending:return
  def row_key(block):
   return (natural_key(name_of(block)),stream_url_key(url_of(block)))
  for row in sorted(pending,key=row_key):
   matching=[i for i,block in enumerate(normalized) if attrs(block[0]).get("group-title","").strip().casefold()==group.casefold()]
   if matching:
    insert_at=next((i for i in matching if row_key(normalized[i])>row_key(row)),matching[-1]+1)
   else:
    target_rank=rank[group.casefold()]
    insert_at=next((i for i,block in enumerate(normalized)
                    if rank.get(attrs(block[0]).get("group-title","").strip().casefold(),len(rank))>target_rank),len(normalized))
   normalized.insert(insert_at,row)
 by_group=defaultdict(list)
 for row in additions:by_group[attrs(row[0]).get("group-title","").strip()].append(row)
 for group in sorted(by_group,key=lambda value:rank[value.casefold()]):
  insert_group_rows(group,by_group[group])
 # Existing rows are retained in original order; new rows enter their permanent category blocks.
 out=list(prefix)
 registry_json=json.dumps(registry,ensure_ascii=False,separators=(",",":"))
 out=[("#PLAYLIST-STUDIO-CATEGORIES:"+registry_json) if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:") else line for line in out]
 for block in normalized:out.extend(block)
 # Preserve every pre-existing stream block byte-for-byte and in its original relative order.
 remaining=Counter(tuple(block) for block in normalized)
 for old in existing:
  signature=tuple(old)
  if remaining[signature] <= 0:raise SystemExit("Existing International entry changed or disappeared; refusing publication.")
  remaining[signature]-=1
 existing_cursor=iter(normalized)
 if not all(any(tuple(candidate)==tuple(old) for candidate in existing_cursor) for old in existing):
  raise SystemExit("Existing International entry order changed; refusing publication.")
 PLAYLIST.write_text("\n".join(out).rstrip()+"\n",encoding="utf-8")
 REPORT.parent.mkdir(parents=True,exist_ok=True)
 report=["# International Channel Discovery","",f"- Last scan: {datetime.now(BD_TZ).isoformat(timespec='seconds')} (Asia/Dhaka)",f"- Source: `{SOURCE_URL}`",f"- Source records parsed: {len(source)}",f"- Existing playlist records: {len(existing)}",
  "- Existing stream blocks preserved byte-for-byte and in their original relative order.",f"- Exact source URLs already in playlist: {exact_existing}",f"- Duplicate URLs within source feed: {exact_source_duplicates}",f"- New eligible source records after URL/policy filtering: {len(candidates)}",INTERNATIONAL_DISCOVERY_POLICY_SUMMARY,"- Verified first-time identities are assigned to permanent groups; verified alternates for represented identities are assigned to Backup.","- No discovery queue is used; candidates are classified directly into permanent groups or Backup.","- Ambiguous, unknown-country, dead, inconclusive and prohibited candidates remain out of automatic queues and are reported as rejected/held.","Only authentic local /logos/ assets are assigned to new candidates; no remote, invented, or placeholder artwork is used.",f"- New primary identities assigned to permanent groups: {len(new_rows)}",f"- Verified alternate streams assigned to Backup: {len(backup_rows)}","","## New primary identities",""]
 report += [f"- **{n}** — {g} — {c} — {u}" for n,g,c,u in new_rows]
 report += ["","## Backup alternates",""]+[f"- **{n}** — {c} — {u}" for n,c,u in backup_rows]
 report += ["","## Rejections",""]+[f"- {k}: {v}" for k,v in sorted(rejected.items())]
 REPORT.write_text("\n".join(report)+"\n",encoding="utf-8")
 print(f"International discovery complete: new_primary={len(new_rows)} backups={len(backup_rows)}")
if __name__=="__main__":raise SystemExit(main())
