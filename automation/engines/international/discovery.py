"""International discovery adapter; emit permanent-group primaries and Backup alternates."""
from __future__ import annotations
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
import sys
import re
from urllib.request import Request, urlopen
from automation.engines.iptv.candidate_engine import DiscoveryCandidate

MAX_SOURCE_BYTES=50*1024*1024
DEFAULT_TIMEOUT=90

@dataclass(frozen=True)
class InternationalDiscoveryBatch:
    candidates: tuple[DiscoveryCandidate,...]
    warnings: tuple[str,...]
    rejected_reasons: tuple[tuple[str,int],...]
    source_rows: int

@lru_cache(maxsize=1)
def _policy_module():
    root=Path(__file__).resolve().parents[3]
    scripts=str(root/"scripts")
    added=scripts not in sys.path
    if added:
        sys.path.insert(0,scripts)
    try:
        import discover_international_channels as policy
        return policy
    finally:
        if added:
            try:
                sys.path.remove(scripts)
            except ValueError:
                pass

def fetch_international_source(url: str | None = None, timeout: int = DEFAULT_TIMEOUT) -> str:
    policy=_policy_module()
    source=url or policy.SOURCE_URL
    if source != policy.SOURCE_URL:
        raise ValueError("International discovery source URL is not approved")
    if timeout < 1 or timeout > 180:
        raise ValueError("source timeout must be between 1 and 180 seconds")
    request=Request(source,headers={"User-Agent":"BDIX-IPTV-AutomationV2/1.0"})
    with urlopen(request,timeout=timeout) as response:
        raw=response.read(MAX_SOURCE_BYTES+1)
    if not raw or len(raw)>MAX_SOURCE_BYTES:
        raise ValueError("International source is empty or exceeds the size limit")
    return raw.decode("utf-8-sig","replace")

def _local_logo(root: Path, value: str) -> str:
    """Accept only a real, non-symlink asset physically contained in logos/."""
    if not value.startswith("logos/"):
        return ""
    relative = Path(value)
    if relative.is_absolute() or ".." in relative.parts:
        return ""
    logos_root = root / "logos"
    candidate = root / relative
    # Reject symlinked logo directories, files, and path components rather than
    # trusting a resolved target elsewhere in the repository.
    if logos_root.is_symlink() or candidate.is_symlink():
        return ""
    try:
        resolved_root = logos_root.resolve(strict=True)
        resolved = candidate.resolve(strict=True)
        if not resolved_root.is_dir() or not resolved.is_file():
            return ""
        if not resolved.is_relative_to(resolved_root):
            return ""
    except (OSError, RuntimeError):
        return ""
    if "unused" in resolved.parts:
        return ""
    if resolved.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp", ".svg"}:
        return ""
    return value

def _build_extinf(attrs: dict[str,str], name: str, group: str) -> str:
    fields=[]
    for key in ("tvg-id","tvg-name","tvg-logo","tvg-country","tvg-language","channel-id","tvg-content"):
        value=(attrs.get(key) or "").replace('"',"").strip()
        if value:
            fields.append(f'{key}="{value}"')
    if not attrs.get("tvg-name","").strip():
        fields.append(f'tvg-name="{name.replace(chr(34),"").strip()}"')
    fields.append(f'group-title="{group}"')
    return "#EXTINF:-1 " + " ".join(fields) + "," + name.replace('"',"").strip()

def build_international_discovery_batch(playlist_text: str, source_text: str,
                                        repository_root: str | Path,
                                        max_new_channels: int = 50,
                                        max_new_backups: int = 50) -> InternationalDiscoveryBatch:
    """Build permanent-group primary candidates and represented-identity Backup alternates."""
    policy=_policy_module()
    root=Path(repository_root).resolve()
    _,existing=policy.parse(playlist_text)
    existing_urls={policy.stream_url_key(policy.url_of(row)) for row in existing if policy.url_of(row)}
    existing_primary=policy.existing_primary_index(existing)
    country_primary_ids={}
    for row in existing:
        attrs=policy.attrs(row[0])
        group=(attrs.get("group-title") or "").strip()
        code=policy.country_code(attrs)
        if code in policy.ISO_CODES and policy.counts_toward_country_group(group,code):
            identity=policy.primary_identity(attrs,policy.name_of(row))
            if identity:
                country_primary_ids.setdefault(code,set()).add(identity)

    _,source_rows=policy.parse(source_text)
    rejected={}
    warnings=[]
    candidates=[]
    seen_urls=set(existing_urls)
    planned={key:list(value) for key,value in existing_primary.items()}
    for row in source_rows:
        attrs=policy.attrs(row[0])
        name=policy.name_of(row)
        url=policy.url_of(row)
        if not name or policy.BAD_NAME_RE.search(name):
            rejected["test/VOD/non-TV name"] = rejected.get("test/VOD/non-TV name",0)+1
            continue
        if not policy.safe_url(url):
            rejected["unsafe or tokenized URL"] = rejected.get("unsafe or tokenized URL",0)+1
            continue
        key=policy.stream_url_key(url)
        if key in seen_urls:
            rejected["duplicate stream URL"] = rejected.get("duplicate stream URL",0)+1
            continue
        declared_country=policy.country_code({"tvg-country":attrs.get("tvg-country","")})
        id_country=policy.country_code({"tvg-id":attrs.get("tvg-id",""),"channel-id":attrs.get("channel-id","")})
        country_conflict=declared_country!="ZZ" and id_country!="ZZ" and declared_country!=id_country
        if country_conflict:
            rejected["conflicting country metadata"] = rejected.get("conflicting country metadata",0)+1
            continue
        code=policy.country_code(attrs)
        base,reason,verified_code=policy.discovery_eligibility(attrs,name)
        if reason or base is None or code=="ZZ" or verified_code!=code:
            rejection=reason or "country is unknown or ambiguous"
            rejected[rejection]=rejected.get(rejection,0)+1
            continue

        safe_attrs=dict(attrs)
        inferred_genre=policy.infer_genre(safe_attrs,name)
        if inferred_genre:
            safe_attrs["tvg-content"]=inferred_genre
        original_logo=(safe_attrs.get("tvg-logo") or "").strip()
        logo=_local_logo(root,original_logo)
        if original_logo and not logo:
            warnings.append(f"{name}: external/unavailable logo omitted; no non-local artwork was substituted")
        elif not logo:
            warnings.append(f"{name}: no authentic local logo found; candidate retained without invented artwork")
        if logo:
            safe_attrs["tvg-logo"]=logo
        else:
            safe_attrs.pop("tvg-logo",None)

        identity=policy.norm(policy.primary_identity(safe_attrs,name))
        if not identity:
            rejected["channel identity is missing"] = rejected.get("channel identity is missing",0)+1
            continue
        is_backup=identity in planned
        candidates.append((name,url,safe_attrs,base,code,identity,is_backup))
        seen_urls.add(key)
        if not is_backup:
            planned.setdefault(identity,[]).append(safe_attrs)

    batch_primary_ids={}
    for name,url,attrs,base,code,identity,is_backup in candidates:
        if not is_backup and code in policy.ISO_CODES:
            batch_primary_ids.setdefault(code,set()).add(policy.primary_identity(attrs,name))
    qualified=policy.qualified_country_groups(country_primary_ids,batch_primary_ids)

    new=[]; backups=[]
    for name,url,attrs,base,code,identity,is_backup in candidates:
        if is_backup:
            if len(backups)>=max_new_backups:
                continue
            target="Backup"
        else:
            if len(new)>=max_new_channels:
                continue
            target=policy.primary_target(base,code,qualified)
            if not target or target in {"Review","Adult","New Channels","New Backups"}:
                rejected["candidate has no safe permanent destination"] = rejected.get("candidate has no safe permanent destination",0)+1
                continue
        extinf=_build_extinf(attrs,name,target)
        candidate=DiscoveryCandidate(extinf,url,backup=is_backup)
        (backups if is_backup else new).append(candidate)
    return InternationalDiscoveryBatch(tuple(new+backups),tuple(sorted(set(warnings))),
                                       tuple(sorted(rejected.items())),len(source_rows))
