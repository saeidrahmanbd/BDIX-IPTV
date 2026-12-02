#!/usr/bin/env python3
"""Reconcile International primary/Backup entries without contaminating primary groups."""
from pathlib import Path
import re, unicodedata, subprocess
PLAYLIST=Path('International-Playlist.m3u')
import international_group_order as group_order_policy
ATTR_RE=re.compile(r'([A-Za-z0-9_-]+)=(?:"([^"]*)"|\'([^\']*)\'|([^\s,]+))')
GROUP_RE=re.compile(r'\s+group-title\s*=\s*(?:"[^"]*"|\'[^\']*\'|[^\s,]+)',re.I)
BASELINE_REF='68b3f7cd'
INDIAN={'tv','andexplorer','andtv','asiansonymax2','colors','ddindia','history18telugu','ktvindia','mazhavilmanorama','mtvplus','setmax','sonysab','stargoldselect','starmaagold','starmaamovies','udaya','zeemarathi','zetalkies'}
BANGLA={'atnbanglausa','channel24','ntv','madanitvbangla'}
KIDS={'babytv','babytvhdi','discoveryfamily','disneyjr','disneyxd','nick','nickjreast','nickplus','nickelodeon','sonyyay'}
RELIGIOUS={'saudisunnah','takbeer'}
DOCUMENTARY={'nationalgeographic','tlc','tlceast','tlcworld'}
INTERNATIONAL={'vh1','hbo','hboeast','ktntv'}
ID_GROUP={'natgeo.us':'International','nationalgeographicchannelhd.in':'Indian','tlc.us':'International','babytvhd.in':'Kids','discoveryfamilia.us':'Kids','disneyjunior.us':'Kids','disneychannel.us':'Kids','nick.in':'Kids','nickjr.us':'Kids','nickhdplus.in':'Kids','nickelodeon.ca':'Kids','sonyyay.in':'Kids','ntv-in':'Bangla','vh1.us':'International'}
def attrs(s):
 out={}
 for m in ATTR_RE.finditer(s):out[m.group(1)]=next(v for v in m.groups()[1:] if v is not None)
 return out
def set_group(s,value):
 s=GROUP_RE.sub('',s); return s.replace('#EXTINF:-1 ',f'#EXTINF:-1 group-title="{value}" ',1)
def norm(s):
 s=unicodedata.normalize('NFKD',str(s or '')).casefold(); s=''.join(c for c in s if not unicodedata.combining(c)); s=re.sub(r'\b(?:backup|hd|fhd|uhd|sd|4k|1080p|720p|576p|480p)\b',' ',s); return re.sub(r'[^a-z0-9]+','',s)
def name_of(info):
 a=attrs(info); return (a.get('tvg-name') or info.rsplit(',',1)[-1]).strip()
def url_of(block): return next((x.strip() for x in block[1:] if x.strip().startswith(('http://','https://'))),'')
def group_of(info): return attrs(info).get('group-title','').strip()
def is_backup(info): return group_of(info).casefold() in {'backup','backups'}
def channel_key(info):
 n=norm(name_of(info))
 if n:return ('name',n)
 a=attrs(info); ident=(a.get('tvg-id') or a.get('channel-id') or '').strip().casefold(); return ('id',ident) if ident else ('empty','')
def parse(text):
 pre=[]; blocks=[]; cur=None
 for line in text.replace('\r','').splitlines():
  if line.startswith('#EXTINF:'):
   if cur is not None:blocks.append(cur)
   cur=[line]
  elif cur is None:pre.append(line)
  else:cur.append(line)
 if cur is not None:blocks.append(cur)
 return pre,blocks
def baseline_backup_urls():
 try:text=subprocess.check_output(['git','show',f'{BASELINE_REF}:International-Playlist.m3u'],text=True,stderr=subprocess.DEVNULL)
 except Exception:return set()
 _,blocks=parse(text); return {url_of(b).casefold() for b in blocks if url_of(b) and is_backup(b[0])}
def main():
 pre,blocks=parse(PLAYLIST.read_text(encoding='utf-8-sig')); baseline=baseline_backup_urls(); restored=moved_duplicate=0
 for b in blocks:
  group=group_of(b[0]).casefold()
  if group=='backup': b[0]=set_group(b[0],'Backup')
  elif group in {'new backup','new backups'}: b[0]=set_group(b[0],'Backup')
  if url_of(b).casefold() in baseline and not is_backup(b[0]): b[0]=set_group(b[0],'Backup'); restored+=1
 by_key={}
 for b in blocks:
  grp=attrs(b[0]).get('group-title','').strip().casefold()
  if not is_backup(b[0]) and grp not in {'adult','new channels','new backup','new backups','not playing'}: by_key.setdefault(channel_key(b[0]),[]).append(b)
 for key,group in by_key.items():
  if len(group)<2:continue
  ordered=sorted(group,key=lambda b:(bool(attrs(b[0]).get('tvg-id') or attrs(b[0]).get('channel-id')),url_of(b).casefold()),reverse=True)
  for extra in ordered[1:]:extra[0]=set_group(extra[0],'Backup'); moved_duplicate+=1
 present_groups={group_of(b[0]) for b in blocks if group_of(b[0])}
 order=group_order_policy.merge_order(present_groups)
 rank={x:i for i,x in enumerate(order)}
 def natural(s):return tuple(int(x) if x.isdigit() else x for x in re.split(r'(\d+)',s.casefold()))
 blocks.sort(key=lambda b:(rank.get(group_of(b[0]),len(rank)),natural(name_of(b[0])),url_of(b).casefold()))
 lines=[line for line in pre if not line.startswith('#PLAYLIST-STUDIO-CATEGORIES:')]
 category_line='#PLAYLIST-STUDIO-CATEGORIES:'+__import__('json').dumps(order,ensure_ascii=False)
 name_index=next((i for i,line in enumerate(lines) if line.startswith('#PLAYLIST-STUDIO-NAME:')),None)
 if name_index is not None: lines.insert(name_index+1,category_line)
 else:
  extm3u_index=next((i for i,line in enumerate(lines) if line.startswith('#EXTM3U')), -1)
  lines.insert(extm3u_index+1,category_line)
 for b in blocks:lines.extend(b)
 PLAYLIST.write_text('\n'.join(lines).rstrip()+'\n',encoding='utf-8')
 report=Path('reports/international-playlist-audit.md')
 with report.open('a',encoding='utf-8') as f:
  f.write('\n\n## Backup preservation\n'); f.write(f'- Historical Backup URLs restored to Backups: {restored}\n'); f.write('- International discovery has no New Backups queue; all eligible alternates are consolidated into Backup.\n'); f.write(f'- Duplicate primary copies moved to Backups for uniqueness: {moved_duplicate}\n')
 print(f'Backup preservation: restored={restored} primary_duplicates_to_backups={moved_duplicate}; International alternates consolidated in Backup')
if __name__=='__main__':main()
