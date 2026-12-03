import json, glob, os, importlib.util, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from poeng import points
B = os.path.dirname(os.path.abspath(__file__))
man = json.load(open(f"{B}/manifest.json"))
defs = open(f"{B}/figs/_defs.txt").read().strip()
out = {"parts": man["parts"], "chapters": []}
missing = []
for c in man["chapters"]:
    secs = []
    for i, (title, nid) in enumerate(c["pages"], 1):
        p = f"{B}/data/{c['n']:02d}-{i:02d}.json"
        if os.path.exists(p):
            s = json.load(open(p))
            s.setdefault("title", title)
            for k in ("quiz", "match", "tf", "open", "fill"):
                for it in s.get(k, []):
                    pp = points(it.get("src", ""))
                    if pp: it["pp"] = pp
            secs.append(s)
        else:
            missing.append(f"{c['n']:02d}-{i:02d} {title}")
    out["chapters"].append({k: c[k] for k in ("n", "title", "part", "desc")} | {"sections": secs})
figs = {}
for f in sorted(glob.glob(f"{B}/figs/ch*.py")):
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for k, v in m.FIGS.items():
        figs[k] = v.replace(">", ">" + defs, 1) if "url(#ah)" in v else v
from poeng import RE, MND, expand, P as PT
have = {}
for c in out["chapters"]:
    for s_ in c["sections"]:
        for k in ("quiz", "match", "tf", "open", "fill"):
            for it in s_.get(k, []):
                for m in RE.finditer(it.get("src", "")):
                    if m[3]: have.setdefault(f"{m[2]}-{MND[m[1]]:02d}", set()).update(expand(m[3]))
out["full"] = sorted(k for k, t in PT.items() if t and all(l in have.get(k, ()) for l in t))
os.makedirs(f"{B}/site", exist_ok=True)
json.dump(out, open(f"{B}/site/data.json", "w"), ensure_ascii=False, separators=(",", ":"))
json.dump(figs, open(f"{B}/site/figs.json", "w"), ensure_ascii=False, separators=(",", ":"))
used = {d.get("fig") for c in out["chapters"] for s in c["sections"] for d in s.get("deep", []) if d.get("fig")}
n = lambda k: sum(len(s.get(k, [])) for c in out["chapters"] for s in c["sections"])
print("sections:", sum(len(c["sections"]) for c in out["chapters"]), "flash:", n("flash"), "deep:", n("deep"), "quiz:", n("quiz") + n("match") + n("tf") + n("fill"))
print("figs:", len(figs), "missing figs:", sorted(used - set(figs)))
print("missing pages:", len(missing))
