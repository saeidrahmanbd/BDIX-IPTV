#!/usr/bin/env python3
"""Collect Google PageSpeed Insights lab and Chrome UX Report field data.

No API key is required for the low-volume PageSpeed Insights requests used here.
Field metrics are real-user CrUX data when Google has sufficient traffic; they
are not replaced with Lighthouse lab values when unavailable.
"""
from __future__ import annotations

import csv
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

BASE = "https://saeidrahmanbd.github.io/BDIX-IPTV/"
PAGES = {
    "home": BASE,
    "playlists": BASE + "playlists.html",
    "playlist-studio": BASE + "playlist-studio.html",
    "bangla-iptv": BASE + "bangla-iptv.html",
    "epg-guide": BASE + "epg-guide.html",
    "sports-iptv": BASE + "sports-iptv.html",
}
STRATEGIES = ("mobile", "desktop")
API = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed"
OUT = Path("pagespeed-results")
STAMP = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H-%M-%SZ")

class DailyQuotaExceeded(RuntimeError):
    """The PageSpeed API daily request quota has been exhausted."""


def is_daily_quota_error(message: str) -> bool:
    text = message.lower()
    return (
        "queries per day" in text
        or "quota exceeded for quota metric 'queries'" in text
        or ("pagespeedonline.googleapis.com" in text and "quota" in text)
    )


def request_psi(url: str, strategy: str) -> dict:
    query = urlencode({"url": url, "strategy": strategy, "category": "performance"})
    request = Request(API + "?" + query, headers={"User-Agent": "BDIX-IPTV-PageSpeed-Monitor/1.0"})
    last_error = None
    for attempt in range(4):
        try:
            with urlopen(request, timeout=120) as response:
                return json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            body = exc.read().decode("utf-8", "replace")[:1200]
            last_error = f"HTTP {exc.code}: {body[:600]}"
            if exc.code == 429 and is_daily_quota_error(body):
                raise DailyQuotaExceeded(
                    f"PageSpeed daily API quota exhausted (HTTP 429): {body[:600]}"
                ) from exc
            if exc.code not in (429, 500, 502, 503, 504):
                break
        except (URLError, TimeoutError, json.JSONDecodeError) as exc:
            last_error = str(exc)
        if attempt < 3:
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"PageSpeed request failed for {url} ({strategy}): {last_error}")

def metric(metrics: dict, keys: tuple[str, ...]) -> tuple[str, str]:
    for key in keys:
        item = metrics.get(key)
        if isinstance(item, dict) and "percentile" in item:
            value = item["percentile"]
            unit = item.get("unit", "")
            return str(value), unit
    return "—", ""

def category(metrics: dict, keys: tuple[str, ...], value: str, threshold_good: float, threshold_poor: float) -> str:
    for key in keys:
        item = metrics.get(key)
        if isinstance(item, dict) and item.get("category"):
            return {"FAST": "Good", "GOOD": "Good", "AVERAGE": "Needs improvement", "NEEDS_IMPROVEMENT": "Needs improvement", "SLOW": "Poor", "POOR": "Poor"}.get(item["category"], str(item["category"]))
    try:
        number = float(value)
    except (TypeError, ValueError):
        return "Unavailable"
    if number <= threshold_good:
        return "Good"
    if number <= threshold_poor:
        return "Needs improvement"
    return "Poor"

def fmt(value: str, unit: str) -> str:
    if value == "—":
        return value
    if unit == "millisecond":
        try:
            return f"{float(value):,.0f} ms"
        except ValueError:
            pass
    return value + (f" {unit}" if unit and unit != "score" else "")

def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    failures = []
    quota_exhausted = False
    for slug, url in PAGES.items():
        for strategy in STRATEGIES:
            if quota_exhausted:
                rows.append({"page": slug, "url": url, "device": strategy,
                             "field_source": "Not measured: daily API quota exhausted",
                             "lcp": "—", "inp": "—", "cls": "—",
                             "field_status": "Unavailable: daily API quota exhausted",
                             "lab_performance": "—", "lab_lcp": "—", "lab_cls": "—", "lab_tbt": "—"})
                continue

            print(f"PageSpeed Insights: {slug} / {strategy}", flush=True)
            try:
                data = request_psi(url, strategy)
            except DailyQuotaExceeded as exc:
                quota_exhausted = True
                rows.append({"page": slug, "url": url, "device": strategy,
                             "field_source": "Daily API quota exhausted",
                             "lcp": "—", "inp": "—", "cls": "—",
                             "field_status": "Unavailable: daily API quota exhausted",
                             "lab_performance": "—", "lab_lcp": "—", "lab_cls": "—", "lab_tbt": "—"})
                print(f"Daily PageSpeed quota exhausted; remaining requests will be skipped: {exc}", flush=True)
                continue
            except Exception as exc:
                failures.append(str(exc))
                rows.append({"page": slug, "url": url, "device": strategy, "field_source": "Request failed",
                             "lcp": "—", "inp": "—", "cls": "—", "field_status": "Unavailable",
                             "lab_performance": "—", "lab_lcp": "—", "lab_cls": "—", "lab_tbt": "—"})
                continue

            filename = OUT / f"{STAMP}_{slug}_{strategy}.json"
            filename.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

            url_metrics = data.get("loadingExperience", {}).get("metrics", {})
            origin_metrics = data.get("originLoadingExperience", {}).get("metrics", {})
            if url_metrics:
                field_metrics, source = url_metrics, "URL-level CrUX"
            elif origin_metrics:
                field_metrics, source = origin_metrics, "Origin-level CrUX fallback"
            else:
                field_metrics, source = {}, "No CrUX field data"

            lcp_keys = ("LARGEST_CONTENTFUL_PAINT_MS",)
            inp_keys = ("INTERACTION_TO_NEXT_PAINT", "EXPERIMENTAL_INTERACTION_TO_NEXT_PAINT")
            cls_keys = ("CUMULATIVE_LAYOUT_SHIFT_SCORE",)
            lcp, lcp_unit = metric(field_metrics, lcp_keys)
            inp, inp_unit = metric(field_metrics, inp_keys)
            cls, cls_unit = metric(field_metrics, cls_keys)
            states = [
                category(field_metrics, lcp_keys, lcp, 2500, 4000),
                category(field_metrics, inp_keys, inp, 200, 500),
                category(field_metrics, cls_keys, cls, 0.1, 0.25),
            ]
            available = [state for state in states if state != "Unavailable"]
            if len(available) == 3:
                field_status = "Good" if all(s == "Good" for s in states) else ("Poor" if "Poor" in states else "Needs improvement")
            elif available:
                field_status = "Partial data: " + ", ".join(available)
            else:
                field_status = "No field data"

            audits = data.get("lighthouseResult", {}).get("audits", {})
            categories = data.get("lighthouseResult", {}).get("categories", {})
            score = categories.get("performance", {}).get("score")
            lab = lambda key: audits.get(key, {}).get("displayValue", "—")
            rows.append({
                "page": slug, "url": url, "device": strategy, "field_source": source,
                "lcp": fmt(lcp, lcp_unit), "inp": fmt(inp, inp_unit), "cls": fmt(cls, cls_unit),
                "field_status": field_status,
                "lab_performance": f"{round(score * 100)} / 100" if isinstance(score, (int, float)) else "—",
                "lab_lcp": lab("largest-contentful-paint"),
                "lab_cls": lab("cumulative-layout-shift"),
                "lab_tbt": lab("total-blocking-time"),
            })

    csv_path = OUT / f"{STAMP}_summary.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    lines = [
        "# BDIX-IPTV PageSpeed and Core Web Vitals report",
        "",
        f"Run time: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}",
        "",
        "Field columns are 75th-percentile Chrome UX Report (CrUX) real-user data when available. Origin-level data is explicitly labelled as a fallback; it is not page-specific. Missing field data means Google has insufficient eligible traffic for that URL/device, not that the page passed.",
        "",
        "Good thresholds: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.10. Needs improvement: LCP ≤ 4 s, INP ≤ 500 ms, CLS ≤ 0.25. Poor values exceed those ranges.",
        "",
        "Lighthouse values are lab diagnostics, not field Core Web Vitals. Total Blocking Time (TBT) is a diagnostic related to responsiveness, not a substitute for field INP.",
        "",
        "| Page | Device | Field data source | LCP p75 | INP p75 | CLS p75 | Field status | Lighthouse score | Lab LCP | Lab CLS | Lab TBT |",
        "|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|",
    ]
    for row in rows:
        lines.append("| " + " | ".join(str(row[key]).replace("|", "\\|") for key in (
            "page", "device", "field_source", "lcp", "inp", "cls", "field_status",
            "lab_performance", "lab_lcp", "lab_cls", "lab_tbt"
        )) + " |")
    if quota_exhausted:
        lines.extend([
            "",
            "## Measurement limitation",
            "",
            "The Google PageSpeed Insights API daily request quota was exhausted. The collector stopped issuing requests immediately and marked all remaining page/device combinations as not measured. This is an external measurement limitation, not a website performance result.",
            "No performance score or Core Web Vitals result should be inferred for rows marked unavailable.",
        ])
    if failures:
        lines.extend(["", "## Request errors", ""] + [f"- {item}" for item in failures])
    report = "\n".join(lines) + "\n"
    md_path = OUT / f"{STAMP}_summary.md"
    md_path.write_text(report, encoding="utf-8")
    summary_file = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_file:
        with open(summary_file, "a", encoding="utf-8") as stream:
            stream.write(report)
    print(report)
    if failures:
        raise SystemExit(f"{len(failures)} non-quota PageSpeed request(s) failed; partial report retained as an artifact.")
    if quota_exhausted:
        print("Measurement incomplete because the PageSpeed daily quota is exhausted; partial report retained.", flush=True)

if __name__ == "__main__":
    main()
