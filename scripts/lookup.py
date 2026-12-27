#!/usr/bin/env python3
"""ARL Ontology & Terminology lookup utility.

Usage:
  python3 scripts/lookup.py "Designation"
  python3 scripts/lookup.py "P2P" --json
  python3 scripts/lookup.py --category Role --limit 50
  python3 scripts/lookup.py --stats
  python3 scripts/lookup.py --conflicts "SBU"
  python3 scripts/lookup.py --new --limit 100
"""
import argparse, csv, os, re, sys, json, difflib

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")

def norm(s):
    s = (s or "").lower().replace("’", "'")
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"[^a-z0-9&/+ ]", " ", s)
    s = re.sub(r"\b(the|of|a|an|and|to|for|in|on|by|with|per)\b", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def load_csv(name):
    p = os.path.join(DATA, name)
    if not os.path.exists(p): return []
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def load_all():
    recs = []
    # Primary registry (Drive corpus 1124) includes existing matches
    for r in load_csv("drive_registry.csv"):
        recs.append({
            "term": r.get("term",""), "norm": r.get("normalized_key","") or norm(r.get("term","")),
            "category": r.get("category",""), "status": r.get("status",""),
            "definition": r.get("definition",""), "acronyms": r.get("acronyms",""),
            "sources": r.get("sources",""), "existing_match": r.get("existing_match",""),
            "match_type": r.get("match_type",""), "dataset": "drive_registry"
        })
    # HR glossary entries (canonical existing, full definitions)
    for r in load_csv("hr_glossary.csv"):
        recs.append({
            "term": r.get("Term",""), "norm": norm(r.get("Term","")),
            "category": "HR Glossary", "status": "existing_canonical",
            "definition": r.get("Standard Definition",""), "acronyms": "",
            "sources": f"HR Glossary ({r.get('HR Domain','')}; {r.get('Source / Reference','')})",
            "existing_match": "", "match_type": "", "dataset": "hr_glossary",
            "scope": r.get("Scope / Usage",""), "domain": r.get("HR Domain","")
        })
    # HR inventory with variants
    for r in load_csv("hr_inventory.csv"):
        recs.append({
            "term": r.get("Term",""), "norm": norm(r.get("Term","")),
            "category": f"HR Inventory — {r.get('HR Domain','')}", "status": "existing_inventory",
            "definition": r.get("Notes",""), "acronyms": "",
            "sources": f"HR Inventory (sources: {r.get('Source(s)','')}; variants: {r.get('Variants / Synonyms','')})",
            "existing_match": "", "match_type": "", "dataset": "hr_inventory",
            "variants": r.get("Variants / Synonyms",""), "domain": r.get("HR Domain","")
        })
    # AKIJ inventory
    for r in load_csv("akij_terms.csv"):
        recs.append({
            "term": r.get("Existing term",""), "norm": norm(r.get("Existing term","")),
            "category": f"AKIJ Inventory — {r.get('Domain','')}", "status": "existing_inventory",
            "definition": r.get("Existing definition",""), "acronyms": "",
            "sources": f"AKIJ Inventory ({r.get('Term ID','')}; {r.get('Source document','')} {r.get('Source location','')})",
            "existing_match": "", "match_type": "", "dataset": "akij_terms",
            "domain": r.get("Domain",""), "id": r.get("Term ID","")
        })
    # HR old-new mapping
    for r in load_csv("hr_old_new_mapping.csv"):
        recs.append({
            "term": r.get("Current / Legacy Term",""), "norm": norm(r.get("Current / Legacy Term","")),
            "category": "HR Legacy Mapping", "status": "legacy_mapped",
            "definition": f"Map to standard term: {r.get('Standard Term','')} | Action: {r.get('Action','')} | {r.get('Notes','')}",
            "acronyms": "", "sources": "HR Old vs New Mapping", "existing_match": r.get("Standard Term",""),
            "match_type": "legacy", "dataset": "hr_old_new_mapping", "domain": r.get("HR Domain","")
        })
    return recs

def score(rec, q):
    nq = norm(q)
    keys = [rec["norm"], rec["term"].lower()]
    if rec.get("variants"): keys += [norm(v) for v in rec["variants"].split(";")]
    if rec.get("acronyms"): keys += [a.lower() for a in rec["acronyms"].split(";")]
    best = 0.0
    for k in keys:
        if not k: continue
        if k == nq or k.replace(" ","") == nq.replace(" ",""): return 1.0
        if nq and (nq in k or k in nq):
            best = max(best, 0.90 if len(nq) > 2 else 0.5)
        else:
            best = max(best, difflib.SequenceMatcher(None, nq, k).ratio())
    return best

def print_rec(r):
    print(f"• {r['term']}")
    print(f"  status: {r['status']} | category: {r['category']}")
    if r.get("definition"): print(f"  definition: {r['definition']}")
    if r.get("acronyms"): print(f"  acronyms: {r['acronyms']}")
    if r.get("existing_match"): print(f"  existing match: {r['existing_match']} ({r.get('match_type','')})")
    if r.get("scope"): print(f"  scope/usage: {r['scope']}")
    if r.get("sources"): print(f"  source: {r['sources'][:300]}")
    print()

def main():
    ap = argparse.ArgumentParser(description="Lookup ARL ontology & terminology")
    ap.add_argument("query", nargs="?", default="")
    ap.add_argument("--category", help="filter by category substring")
    ap.add_argument("--status", help="filter by status: existing, new_core, new_review, legacy_mapped ...")
    ap.add_argument("--conflicts", action="store_true", help="search conflict register instead")
    ap.add_argument("--new", action="store_true", help="list new terms")
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--min-score", type=float, default=0.62)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--stats", action="store_true")
    args = ap.parse_args()

    if args.stats:
        reg = load_csv("drive_registry.csv")
        from collections import Counter
        print("Drive registry:", len(reg), "records")
        print("By category:")
        for k,v in Counter(r["category"] for r in reg).most_common():
            print(f"  {k}: {v}")
        print("By status:", dict(Counter(r["status"] for r in reg)))
        print("Workbook data files:", [f for f in sorted(os.listdir(DATA)) if f.endswith('.csv')])
        return

    if args.conflicts:
        rows = load_csv("conflicts.csv")
        q = norm(args.query)
        hits = [r for r in rows if not q or q in norm(" ".join(r.values())) or any(w in norm(" ".join(r.values())) for w in q.split())]
        if args.json: print(json.dumps(hits, indent=2, ensure_ascii=False)); return
        for r in hits[:args.limit]:
            print(f"[{r['id']}] {r['topic']} ({r['severity']}, {r['status']})")
            print(f"  Competing: {r['competing_terms_or_counts']}")
            print(f"  Guidance: {r['current_guidance_or_resolution']}")
            print(f"  Source: {r['source']}\n")
        print(f"{len(hits)} conflict row(s) matched.")
        return

    recs = load_all()
    if args.category:
        cq = args.category.lower()
        recs = [r for r in recs if cq in r["category"].lower()]
    if args.status:
        recs = [r for r in recs if args.status.lower() in r["status"].lower()]
    if args.new:
        recs = [r for r in recs if r["status"].startswith("new")]
        if args.json: print(json.dumps(recs[:args.limit], indent=2, ensure_ascii=False)); return
        for r in recs[:args.limit]: print_rec(r)
        print(f"{len(recs)} new-term row(s); showing {min(args.limit,len(recs))}.")
        return
    if not args.query:
        ap.print_help(); return
    scored = [(score(r, args.query), r) for r in recs]
    scored = [(s,r) for s,r in scored if s >= args.min_score]
    scored.sort(key=lambda x: (-x[0], len(x[1]['term'])))
    # dedupe by (term, status, dataset)
    seen=set(); out=[]
    for s,r in scored:
        k=(r['term'].lower(), r['dataset'], r['status'])
        if k in seen: continue
        seen.add(k); out.append((s,r))
    if args.json:
        print(json.dumps([dict(score=round(s,2), **r) for s,r in out[:args.limit]], indent=2, ensure_ascii=False)); return
    if not out:
        print("No match found. Try a shorter keyword, check spelling, or run --conflicts / --new.")
        return
    for s,r in out[:args.limit]:
        print(f"[score {s:.2f}] {r['term']} — {r['status']} / {r['category']}")
        if r.get("definition"): print(f"  {r['definition'][:350]}")
        if r.get("existing_match"): print(f"  -> existing match: {r['existing_match']}")
        if r.get("sources"): print(f"  source: {r['sources'][:200]}")
        print()
    print(f"Showing {min(len(out),args.limit)} of {len(out)} hit(s).")

if __name__ == "__main__":
    main()
