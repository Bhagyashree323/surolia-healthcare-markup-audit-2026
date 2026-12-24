#!/usr/bin/env python3
"""
US Healthcare Homepage & Root-Endpoint Technical Markup Snapshot (v2)
Author: Bhagyashree Surolia (Surolia Marketing)

Scope & Sample Selection:
  Exploratory convenience sample of 50 public US healthcare clinic and medical
  group domains across 5 specialties (10 domains per specialty). Non-client
  public domains only. Not a random probability sample of US healthcare sites.

Method:
  Static HTTP GET via Python stdlib (urllib) on three public root endpoints:
    - / (homepage static HTML + HTTP headers)
    - /robots.txt
    - /llms.txt
  No bot challenges or access restrictions are bypassed.

Engineering Guarantees (v2):
  1. Explicit truncation tracking: reads up to max_bytes + 1 bytes (default
     2,000,000 bytes) and sets truncated=True if exceeded. Truncated responses
     are excluded from complete-parse markup denominators and reported separately.
  2. RFC 9309 robots.txt parsing: resets the active user-agent list whenever a
     User-agent line follows one or more rule/directive lines, even without a
     blank line. Reports explicitly named exact agent groups SEPARATELY from
     effective root ("/") crawl permission (including User-agent: * wildcard
     fallback and RFC 9309 longest-match / Allow-wins-ties precedence).

Limitations:
  - Descriptive technical markup snapshot only; does NOT measure rankings,
    AI citations, retrieval, or site-wide E-E-A-T.
  - Homepage-only HTML check; inner clinical/provider pages may carry markup
    absent from "/".
  - Static HTTP fetch does not execute client-side JavaScript-injected JSON-LD.
  - robots.txt reflects declared crawl permission only, not actual AI crawling,
    indexing, retrieval, or citation.
  - /llms.txt is a community proposal, not an established search or AI ranking
    or citation requirement.
"""

import argparse
import csv
import json
import re
import ssl
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta, timezone

DEFAULT_MAX_BYTES = 2_000_000

DOMAINS = [
    # Addiction Treatment (10)
    ("Addiction Treatment", "Hazelden Betty Ford", "https://www.hazeldenbettyford.org"),
    ("Addiction Treatment", "Caron Treatment Centers", "https://www.caron.org"),
    ("Addiction Treatment", "American Addiction Centers", "https://americanaddictioncenters.org"),
    ("Addiction Treatment", "Recovery Centers of America", "https://recoverycentersofamerica.com"),
    ("Addiction Treatment", "The Meadows", "https://www.themeadows.com"),
    ("Addiction Treatment", "Sierra Tucson", "https://www.sierratucson.com"),
    ("Addiction Treatment", "Gateway Foundation", "https://www.gatewayfoundation.org"),
    ("Addiction Treatment", "Ashley Addiction Treatment", "https://www.ashleytreatment.org"),
    ("Addiction Treatment", "Hanley Center", "https://www.hanleycenter.org"),
    ("Addiction Treatment", "Sandstone Care", "https://www.sandstonecare.com"),

    # Plastic Surgery (10)
    ("Plastic Surgery", "Beverly Hills Plastic Surgery Group", "https://www.beverlyhillsplasticsurgerygroup.com"),
    ("Plastic Surgery", "NYBG Plastic Surgery", "https://www.nybgplasticsurgery.com"),
    ("Plastic Surgery", "Beverly Hills Plastic Surgeons (BHPS)", "https://www.bhpsmed.com"),
    ("Plastic Surgery", "New York Plastic Surgical Group", "https://www.nyplasticsurg.com"),
    ("Plastic Surgery", "Miami Plastic Surgery", "https://www.miamiplasticsurgery.com"),
    ("Plastic Surgery", "Austin Plastic Surgery Institute", "https://www.austinpsi.com"),
    ("Plastic Surgery", "Westlake Dermatology & Plastic Surgery", "https://www.westlakedermatology.com"),
    ("Plastic Surgery", "Clevens Face and Body Specialists", "https://www.drclevens.com"),
    ("Plastic Surgery", "RefinedMD", "https://www.refinedmd.com"),
    ("Plastic Surgery", "Dr. K Miami Plastic Surgery", "https://drkmiamiplasticsurgery.com"),

    # Fertility & IVF (10)
    ("Fertility & IVF", "CCRM Fertility", "https://www.ccrmivf.com"),
    ("Fertility & IVF", "Shady Grove Fertility", "https://www.shadygrovefertility.com"),
    ("Fertility & IVF", "RMA of New York", "https://www.rmany.com"),
    ("Fertility & IVF", "RMA Network", "https://rmanetwork.com"),
    ("Fertility & IVF", "Kindbody", "https://kindbody.com"),
    ("Fertility & IVF", "Spring Fertility", "https://springfertility.com"),
    ("Fertility & IVF", "Extend Fertility", "https://extendfertility.com"),
    ("Fertility & IVF", "Boston IVF", "https://www.bostonivf.com"),
    ("Fertility & IVF", "Illume Fertility", "https://www.illumefertility.com"),
    ("Fertility & IVF", "Pacific Fertility Center", "https://www.pacificfertilitycenter.com"),

    # Longevity & Regenerative (10)
    ("Longevity & Regenerative", "Fountain Life", "https://www.fountainlife.com"),
    ("Longevity & Regenerative", "Human Longevity", "https://www.humanlongevity.com"),
    ("Longevity & Regenerative", "Biograph", "https://www.biograph.com"),
    ("Longevity & Regenerative", "Next Health", "https://www.next-health.com"),
    ("Longevity & Regenerative", "Parsley Health", "https://www.parsleyhealth.com"),
    ("Longevity & Regenerative", "Wild Health", "https://www.wildhealth.com"),
    ("Longevity & Regenerative", "Regenexx", "https://regenexx.com"),
    ("Longevity & Regenerative", "Lifeforce", "https://www.mylifeforce.com"),
    ("Longevity & Regenerative", "Prenuvo", "https://www.prenuvo.com"),
    ("Longevity & Regenerative", "Function Health", "https://www.functionhealth.com"),

    # Multi-Location Healthcare Groups (10)
    ("Multi-Location Groups", "One Medical", "https://www.onemedical.com"),
    ("Multi-Location Groups", "Oak Street Health", "https://www.oakstreethealth.com"),
    ("Multi-Location Groups", "Carbon Health", "https://carbonhealth.com"),
    ("Multi-Location Groups", "U.S. Dermatology Partners", "https://www.usdermatologypartners.com"),
    ("Multi-Location Groups", "Rothman Orthopaedics", "https://www.rothmanortho.com"),
    ("Multi-Location Groups", "CityMD", "https://www.citymd.com"),
    ("Multi-Location Groups", "GoHealth Urgent Care", "https://www.gohealthuc.com"),
    ("Multi-Location Groups", "VillageMD", "https://www.villagemd.com"),
    ("Multi-Location Groups", "Forefront Dermatology", "https://forefrontdermatology.com"),
    ("Multi-Location Groups", "Illinois Bone & Joint Institute", "https://www.ibji.com"),
]

AI_BOTS = ["GPTBot", "OAI-SearchBot", "ClaudeBot", "PerplexityBot", "Google-Extended", "CCBot"]

HEALTHCARE_SCHEMA_TYPES = {
    "MedicalOrganization",
    "MedicalClinic",
    "MedicalBusiness",
    "Physician",
    "PhysiciansOffice",
    "PlasticSurgery",
    "MedicalWebPage",
    "MedicalProcedure",
    "SurgicalProcedure",
    "Hospital",
}

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; HealthcareMarkupSnapshot/2.0; +https://suroliamarketing.com/)",
    "Accept": "text/html,application/xhtml+xml,text/plain;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}

CTX = ssl.create_default_context()


def read_bounded(stream, max_bytes: int = DEFAULT_MAX_BYTES):
    """
    Read up to max_bytes + 1 bytes from a binary stream.
    Returns (data_bytes, bytes_read, truncated).
    """
    raw = stream.read(max_bytes + 1)
    truncated = len(raw) > max_bytes
    data = raw[:max_bytes] if truncated else raw
    return data, len(data), truncated


def fetch_url(url: str, timeout: int = 12, max_bytes: int = DEFAULT_MAX_BYTES):
    """
    Perform a static HTTP GET and return:
    (status, content_type, last_modified, text, error, bytes_read, truncated).
    """
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as resp:
            status = getattr(resp, "status", 200)
            ct = resp.headers.get("Content-Type", "") or ""
            lm = resp.headers.get("Last-Modified", "") or ""
            data, bytes_read, truncated = read_bounded(resp, max_bytes=max_bytes)
            text = data.decode("utf-8", errors="replace")
            return status, ct, lm, text, "", bytes_read, truncated
    except urllib.error.HTTPError as e:
        ct = e.headers.get("Content-Type", "") if e.headers else ""
        return e.code, ct, "", "", f"http_{e.code}", 0, False
    except Exception as e:
        return 0, "", "", "", f"err_{type(e).__name__}", 0, False


def _rule_matches_root(pattern: str) -> int:
    """
    Return RFC 9309 match length for path "/" against a robots.txt pattern,
    or -1 if the pattern does not match "/".
    Empty pattern never matches (RFC 9309: Disallow: <empty> means allow all).
    """
    if not pattern:
        return -1
    if pattern in ("/", "/*", "/$"):
        return len(pattern)
    # Wildcard-only patterns like "*" match "/"
    if set(pattern) == {"*"}:
        return len(pattern)
    return -1


def _evaluate_root_permission(rules) -> str:
    """
    Evaluate effective crawl permission for "/" given a list of (directive, pattern)
    tuples from one RFC 9309 group. Longest match wins; Allow wins ties.
    """
    best_len = -1
    best_allow = True  # Default is allow if no rule matches "/"
    for directive, pattern in rules:
        if directive == "disallow" and pattern == "":
            # RFC 9309: empty Disallow means allow all (match length 0)
            mlen = 0
            is_allow = True
        else:
            mlen = _rule_matches_root(pattern)
            if mlen < 0:
                continue
            is_allow = directive == "allow"
        if mlen > best_len or (mlen == best_len and is_allow and not best_allow):
            best_len = mlen
            best_allow = is_allow
    return "effective_allow_root" if best_allow else "effective_disallow_root"


def parse_robots(robots_text: str, bots=None):
    """
    Parse robots.txt per RFC 9309 group rules:
      - Consecutive User-agent lines share directives.
      - Once any directive line (Allow, Disallow, Crawl-delay, etc.) has been seen
        for the current group, the next User-agent line resets the group EVEN IF
        there is no blank line between groups.
      - Returns a dict mapping each bot to:
          {
            "exact": "explicit_allow" | "explicit_disallow_root" | "explicit_partial_disallow" | "not_named",
            "effective_root": "effective_allow_root" | "effective_disallow_root",
            "effective_source": "exact_group" | "wildcard_group" | "default_allow"
          }
    """
    if bots is None:
        bots = AI_BOTS

    groups = {}  # agent_lower -> list of (directive_lower, value)
    current_agents = []
    seen_directive = False

    if robots_text:
        for raw_line in robots_text.splitlines():
            line = raw_line.split("#", 1)[0].strip()
            if not line:
                # Blank line terminates the current group
                current_agents = []
                seen_directive = False
                continue
            if ":" not in line:
                continue
            key, val = [x.strip() for x in line.split(":", 1)]
            kl = key.lower()
            if kl == "user-agent":
                if seen_directive:
                    # RFC 9309: start a new group even without a blank line
                    current_agents = []
                    seen_directive = False
                agent = val.lower()
                if agent:
                    current_agents.append(agent)
                    groups.setdefault(agent, [])
            else:
                if current_agents:
                    seen_directive = True
                    if kl in ("allow", "disallow"):
                        for ag in current_agents:
                            groups.setdefault(ag, []).append((kl, val))

    wildcard_rules = groups.get("*", None)
    output = {}

    for bot in bots:
        bl = bot.lower()
        exact_rules = groups.get(bl, None)

        if exact_rules is None:
            exact_status = "not_named"
            if wildcard_rules is not None:
                eff = _evaluate_root_permission(wildcard_rules)
                eff_src = "wildcard_group"
            else:
                eff = "effective_allow_root"
                eff_src = "default_allow"
        else:
            eff = _evaluate_root_permission(exact_rules)
            eff_src = "exact_group"
            if eff == "effective_disallow_root":
                exact_status = "explicit_disallow_root"
            else:
                has_non_root_disallow = any(
                    d == "disallow" and p != "" and _rule_matches_root(p) < 0
                    for d, p in exact_rules
                )
                if has_non_root_disallow:
                    exact_status = "explicit_partial_disallow"
                else:
                    exact_status = "explicit_allow"

        output[bot] = {
            "exact": exact_status,
            "effective_root": eff,
            "effective_source": eff_src,
        }

    return output


def walk_jsonld(obj, types_set, same_as_list, keys_found):
    if isinstance(obj, list):
        for item in obj:
            walk_jsonld(item, types_set, same_as_list, keys_found)
    elif isinstance(obj, dict):
        t = obj.get("@type")
        if isinstance(t, str):
            types_set.add(t)
        elif isinstance(t, list):
            for x in t:
                if isinstance(x, str):
                    types_set.add(x)
        sa = obj.get("sameAs")
        if isinstance(sa, str) and sa.strip():
            same_as_list.append(sa.strip())
        elif isinstance(sa, list):
            for x in sa:
                if isinstance(x, str) and x.strip():
                    same_as_list.append(x.strip())
        for k in ("dateModified", "datePublished", "reviewedBy", "lastReviewed", "author"):
            if k in obj and obj[k]:
                keys_found.add(k)
        for v in obj.values():
            walk_jsonld(v, types_set, same_as_list, keys_found)


def filter_complete_homepages(rows):
    """Return only non-truncated, cleanly fetched HTTP 200 homepage observations."""
    return [
        r for r in rows
        if r.get("homepage_fetch_state") == "ok" and not r.get("homepage_truncated")
    ]


def audit_domain(entry, max_bytes: int = DEFAULT_MAX_BYTES):
    specialty, name, base_url = entry
    row = {
        "specialty": specialty,
        "provider_name": name,
        "url": base_url,
        "homepage_status": 0,
        "homepage_fetch_state": "",
        "homepage_bytes_read": 0,
        "homepage_truncated": False,
        "robots_status": 0,
        "robots_truncated": False,
        "llms_txt_status": 0,
        "llms_txt_real": False,
        "llms_txt_bytes": 0,
        "llms_truncated": False,
        "has_jsonld": False,
        "jsonld_block_count": 0,
        "jsonld_malformed_blocks": 0,
        "schema_types": "",
        "has_healthcare_schema": False,
        "has_faq_schema": False,
        "same_as_count": 0,
        "same_as_has_wiki": False,
        "same_as_has_linkedin": False,
        "has_date_modified": False,
        "has_date_published": False,
        "has_reviewed_by": False,
        "has_author_markup": False,
        "has_last_modified_header": False,
    }
    for b in AI_BOTS:
        row[f"robots_{b}_exact"] = "unavailable"
        row[f"robots_{b}_effective_root"] = "unavailable"

    # 1. Homepage static HTML
    st, ct, lm, html, err, h_bytes, h_trunc = fetch_url(base_url, max_bytes=max_bytes)
    row["homepage_status"] = st
    row["homepage_bytes_read"] = h_bytes
    row["homepage_truncated"] = h_trunc
    row["has_last_modified_header"] = bool(lm.strip())

    if st == 200 and html:
        lower_head = html[:4000].lower()
        if "just a moment..." in lower_head and ("cloudflare" in lower_head or "cf-browser-verification" in lower_head):
            row["homepage_fetch_state"] = "blocked_challenge"
        elif h_trunc:
            row["homepage_fetch_state"] = "truncated_incomplete"
        else:
            row["homepage_fetch_state"] = "ok"
            blocks = re.findall(
                r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>([\s\S]*?)<\/script>',
                html,
                re.I,
            )
            row["jsonld_block_count"] = len(blocks)
            types_set = set()
            same_as = []
            keys_found = set()
            parsed_any = False
            malformed = 0
            for b in blocks:
                b_clean = b.strip()
                if not b_clean:
                    continue
                try:
                    data = json.loads(b_clean)
                    parsed_any = True
                    walk_jsonld(data, types_set, same_as, keys_found)
                except Exception:
                    malformed += 1
            row["has_jsonld"] = parsed_any
            row["jsonld_malformed_blocks"] = malformed
            row["schema_types"] = ";".join(sorted(types_set))
            row["has_healthcare_schema"] = bool(types_set & HEALTHCARE_SCHEMA_TYPES)
            row["has_faq_schema"] = "FAQPage" in types_set
            uniq_sa = sorted(set(same_as))
            row["same_as_count"] = len(uniq_sa)
            row["same_as_has_wiki"] = any(
                "wikipedia.org" in u.lower() or "wikidata.org" in u.lower() for u in uniq_sa
            )
            row["same_as_has_linkedin"] = any("linkedin.com" in u.lower() for u in uniq_sa)
            row["has_date_modified"] = "dateModified" in keys_found
            row["has_date_published"] = "datePublished" in keys_found
            row["has_reviewed_by"] = bool({"reviewedBy", "lastReviewed"} & keys_found)
            row["has_author_markup"] = "author" in keys_found
    elif st in (401, 403, 429, 503):
        row["homepage_fetch_state"] = f"blocked_{st}"
    else:
        row["homepage_fetch_state"] = err or f"http_{st}"

    # 2. /robots.txt
    rst, rct, _, rtxt, _, _, r_trunc = fetch_url(base_url.rstrip("/") + "/robots.txt", max_bytes=max_bytes)
    row["robots_status"] = rst
    row["robots_truncated"] = r_trunc
    if rst == 200 and rtxt and (not r_trunc) and "<html" not in rtxt[:500].lower():
        rr = parse_robots(rtxt)
        for b in AI_BOTS:
            row[f"robots_{b}_exact"] = rr[b]["exact"]
            row[f"robots_{b}_effective_root"] = rr[b]["effective_root"]

    # 3. /llms.txt
    lst, lct, _, ltxt, _, l_bytes, l_trunc = fetch_url(base_url.rstrip("/") + "/llms.txt", max_bytes=max_bytes)
    row["llms_txt_status"] = lst
    row["llms_truncated"] = l_trunc
    if lst == 200 and ltxt and (not l_trunc):
        sample = ltxt[:600].lower()
        is_html = ("<!doctype html" in sample) or ("<html" in sample) or ("text/html" in lct.lower())
        if (not is_html) and len(ltxt.strip()) > 30:
            row["llms_txt_real"] = True
            row["llms_txt_bytes"] = l_bytes

    return row


def main():
    parser = argparse.ArgumentParser(description="US Healthcare Homepage & Root-Endpoint Technical Markup Snapshot (v2)")
    parser.add_argument("--output", default="healthcare_ai_crawl_entity_audit_v2.csv", help="Output CSV path")
    parser.add_argument("--max-bytes", type=int, default=DEFAULT_MAX_BYTES, help="Max bytes per HTTP fetch before marking truncated")
    args = parser.parse_args()

    now_utc = datetime.now(timezone.utc)
    now_ist = now_utc + timedelta(hours=5, minutes=30)
    print(f"RUN_TIMESTAMP_UTC: {now_utc.strftime('%Y-%m-%d %H:%M:%S UTC')}")
    print(f"RUN_TIMESTAMP_IST: {now_ist.strftime('%Y-%m-%d %H:%M:%S IST')}")
    print(f"MAX_BYTES: {args.max_bytes}")

    results = []
    with ThreadPoolExecutor(max_workers=10) as ex:
        futs = [ex.submit(audit_domain, d, args.max_bytes) for d in DOMAINS]
        for f in as_completed(futs):
            results.append(f.result())

    order = {d[2]: i for i, d in enumerate(DOMAINS)}
    results.sort(key=lambda r: order[r["url"]])

    fieldnames = list(results[0].keys())
    with open(args.output, "w", newline="", encoding="utf-8") as fp:
        w = csv.DictWriter(fp, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(results)

    total = len(results)
    ok_home = filter_complete_homepages(results)
    ok_rob = [r for r in results if r["robots_status"] == 200 and not r["robots_truncated"] and r["robots_GPTBot_exact"] != "unavailable"]
    clean_llms = [r for r in results if r["llms_txt_status"] in (200, 404, 410) and not r["llms_truncated"]]
    real_llms = [r for r in results if r["llms_txt_real"]]

    print(f"TOTAL_ATTEMPTED: {total}")
    print(f"HOMEPAGE_COMPLETE_OK: {len(ok_home)} / {total}")
    print(f"HOMEPAGE_TRUNCATED: {sum(1 for r in results if r['homepage_truncated'])}")
    print(f"HOMEPAGE_OVER_500KB: {[(r['provider_name'], r['homepage_bytes_read']) for r in results if r['homepage_bytes_read'] > 500_000]}")
    print(f"ROBOTS_COMPLETE_OK: {len(ok_rob)} / {total}")
    print(f"LLMS_CLEAN_ENDPOINTS (200/404/410, non-truncated): {len(clean_llms)} / {total}")
    print(f"LLMS_VERIFIED_NON_HTML: {len(real_llms)} / {total} attempted ({100.0*len(real_llms)/total:.1f}%), {len(real_llms)} / {len(clean_llms)} clean ({100.0*len(real_llms)/len(clean_llms):.1f}%)")


if __name__ == "__main__":
    main()
