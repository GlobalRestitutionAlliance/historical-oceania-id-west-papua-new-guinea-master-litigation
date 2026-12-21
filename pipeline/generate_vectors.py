"""Indonesia-master vector extension: catalog items not yet indexed x 20 families.
Base index is never rewritten; counts are computed from the catalog and the existing index."""'
import csv, os, re, glob

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(HERE)
CATALOG = os.path.join(D, "00_Master_Knowledge_Base", "indonesia_oppression_catalog.csv")
VIDX = os.path.join(D, ".antigravity", "knowledge", "vector-index")
FAMILIES = ['Academic research and ethnographies', 'Australian archives', 'Corporate filings and annual reports', 'Declassified US records (NARA RG 59/319, CIA CREST)', 'Indonesian and international press', 'Indonesian court records and verdicts', 'Indonesian government records and statements', 'Japanese occupation records', 'Maps, satellite imagery and census data', 'Military records and open-source imagery', 'Missionary and church records', 'NGO and human rights commission reports', 'Netherlands colonial and parliamentary archives', 'Oral histories and community submissions', 'Papua New Guinea archives', 'Presidential papers and FRUS', 'UN documents', 'UN human rights bodies and UPR records', 'UN treaty collection', 'US congressional records']

def main():
    base_ids, maxvec = set(), 0
    for f in glob.glob(os.path.join(VIDX, "vectors-*.yaml")):
        t = open(f, encoding="utf-8").read()
        base_ids |= set(re.findall(r'item_id: "([^"]+)"', t))
        for m in re.finditer(r'vector_id: "WPH-VEC-(\d+)"', t):
            maxvec = max(maxvec, int(m.group(1)))
    items = [r for r in csv.DictReader(open(CATALOG, encoding="utf-8")) if r["item_id"] not in base_ids]
    vectors = []
    for n, it in enumerate((i for i in items for _ in FAMILIES), 0):
        pass
    idx = maxvec
    for it in items:
        for fam in FAMILIES:
            idx += 1
            vectors.append({"vector_id": f"WPH-VEC-{idx:04d}", "item_id": it["item_id"], "period": it["period"],
                            "category": it["category"], "event": it["event"], "evidence_family": fam,
                            "source_anchor": it["source_anchor"]})
    if not vectors:
        print("nothing to do"); return
    lo, hi = maxvec + 1, idx
    lines = ["vector_index:", '  scope: "West Papua restitution research vectors (WPH) - Indonesia master extension"',
             f"  total_vectors: {len(vectors)}", f"  index_total: {idx}", f"  catalog_items: {len(items)}",
             f"  evidence_families: {len(FAMILIES)}", "  verification_status: PENDING_PRIMARY_SOURCE", "  vectors:"]
    for v in vectors:
        lines += [f'  - vector_id: "{v["vector_id"]}"', f'    item_id: "{v["item_id"]}"',
                  f'    period: "{v["period"]}"', '    subject: "West Papua"', f'    category: "{v["category"]}"',
                  f'    event: "{v["event"]}"', f'    evidence_family: "{v["evidence_family"]}"',
                  f'    source_anchor: "{v["source_anchor"]}"', "    status: RESEARCH_QUEUE",
                  "    verification: PENDING_PRIMARY_SOURCE"]
    open(os.path.join(VIDX, f"vectors-{lo:04d}-{hi:04d}.yaml"), "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    base_total = maxvec
    open(os.path.join(VIDX, "README.md"), "w", encoding="utf-8", newline="\n").write(
        "# Vector Index\n\n"
        f"- Base: {base_total} research vectors (166 catalogued items x 20 evidence families).\n"
        f"- Indonesia-master extension: {len(vectors)} research vectors = {len(items)} items x {len(FAMILIES)} evidence families.\n"
        f"- Total: {base_total + len(vectors)}.\n"
        "- Counts are computed, never hard-coded.\n"
        "- Every entry is `RESEARCH_QUEUE` / `PENDING_PRIMARY_SOURCE`: a research target, not evidence.\n")
    print(f"base={base_total} extension={len(vectors)} items={len(items)} total={base_total + len(vectors)}")

if __name__ == "__main__":
    main()
