import json, re
P = json.load(open(__file__.rsplit('/', 1)[0] + '/poeng.json'))
MND = dict(jan=1, feb=2, apr=4, mai=5, jun=6, aug=8, sep=9, okt=10, nov=11, des=12)
RE = re.compile(r'(jan|feb|apr|mai|jun|aug|sep|okt|nov|des)\.?\s+(20\d\d)(?:[^;]*?oppg\.\s*(\d[\d.]*[a-h]?(?:\s*[–-]\s*[\d.]*[a-h]?)?))?')

def expand(lab):
    lab = re.sub(r'\(.*?\)', '', lab).strip().rstrip(',.')
    m = re.match(r'^(\d+)\.(\d+)\s*[–-]\s*(\d+)\.(\d+)$', lab)
    if m: return [f'{m[1]}.{i}' for i in range(int(m[2]), int(m[4]) + 1)]
    m = re.match(r'^(\d+)([a-h])\s*[–-]\s*([a-h])$', lab)
    if m: return [m[1] + chr(c) for c in range(ord(m[2]), ord(m[3]) + 1)]
    m = re.match(r'^(\d+)\s*[–-]\s*(\d+)$', lab)
    if m: return [str(i) for i in range(int(m[1]), int(m[2]) + 1)]
    m = re.match(r'^(\d+(?:\.\d+)?[a-h]?)', lab)
    return [m[1]] if m else []

def points(src):
    out = {}
    for m in RE.finditer(src or ''):
        key = f'{m[2]}-{MND[m[1]]:02d}'
        if key in out or not m[3]: continue
        labs = expand(m[3]); tab = P.get(key, {})
        if labs and all(l in tab for l in labs):
            v = sum(tab[l] for l in labs); out[key] = int(v) if v == int(v) else v
    return out
