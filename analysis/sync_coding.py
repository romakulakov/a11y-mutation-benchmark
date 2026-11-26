"""Step 4 -> 6: copy authoritative coding.csv decisions into mutants/manifest.yaml
(line-based edit; preserves the generator's formatting)."""
import csv, json, re, sys
from common import ROOT

rows = {r["mutant"]: r for r in csv.DictReader(open(f"{ROOT}/anchoring/coding.csv", encoding="utf-8-sig"))}
path = f"{ROOT}/mutants/manifest.yaml"
out, cur, seen = [], None, set()
for line in open(path, encoding="utf-8").read().split("\n"):
    m = re.match(r"- id: (\S+)", line)
    if m: cur = m.group(1)
    if cur in rows and line.startswith("  coding_decision:"):
        d = rows[cur]["decision"].strip().split(":")[0] or None
        line = f"  coding_decision: {d or 'null'}"; seen.add(cur)
    elif cur in rows and line.startswith("  coding_note:"):
        n = rows[cur]["note"].strip()
        line = f"  coding_note: {json.dumps(n, ensure_ascii=False) if n else 'null'}"
    out.append(line)
open(path, "w", encoding="utf-8").write("\n".join(out))
missing = set(rows) - seen
print(f"synced {len(seen)}/{len(rows)}; missing: {sorted(missing)}")
sys.exit(1 if missing else 0)
