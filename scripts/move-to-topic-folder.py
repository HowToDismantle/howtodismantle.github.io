"""Move blog articles to topic-folder URLs (SEO plan, tab "Sitemap Wunsch").
usage: move.py <repo> <folder> [nr ...] [--apply]
Reads EN/DE target addresses from the editorial plan, then for each article:
rewrites every link in the blog from the old to the new address, adds
permalink + redirect_from, and points the German en_url at the new address."""
import sys, re, pathlib, openpyxl
repo = pathlib.Path(sys.argv[1]); folder = sys.argv[2]
args = [a for a in sys.argv[3:] if not a.startswith("--")]; apply = "--apply" in sys.argv
XL = r"C:/Dropbox/Peakboard/Dismantle/SEO Optimisation Project/Redaktionsplan Blog How to dismantle a Peakboard Box.xlsx"  # editorial plan (local, not in the repo)
BASE = "https://how-to-dismantle-a-peakboard-box.com"
wb = openpyxl.load_workbook(XL, read_only=True)
en_rows = [r for r in list(wb["Sitemap Wunsch"].iter_rows(values_only=True))[1:] if r[1] == "Artikel" and r[2] == folder]
de_by_en = {r[8]: r for r in list(wb["Sitemap Wunsch DE"].iter_rows(values_only=True))[1:] if r[8]}

def fm_split(text):
    nl = "\r\n" if "\r\n" in text else "\n"
    head, body = text.split(nl + "---" + nl, 1)
    return nl, head, body

moves = []  # (old_en, new_en, en_file, old_de, new_de, de_file)
for r in en_rows:
    old_en, new_en = r[6].splitlines()[0].strip(), r[5].replace(BASE, "")  # extra old addresses: merged articles, handled by hand
    key = r[9] or r[5].rstrip("/").rsplit("/",1)[-1]
    if args and (key not in args): continue
    en_file = next(p for p in (repo / "_posts").glob("*.md") if "/" + p.stem[11:] + ".html" == old_en)
    de_file = next((p for p in (repo / "_de").glob("*.md") if re.search(r"^en_url: *" + re.escape(old_en) + r"\s*$", p.read_text(encoding="utf-8"), re.M)), None)
    de = de_by_en.get(r[5])
    new_de = de[5].replace(BASE, "") if de else None
    old_de = "/de/" + de_file.stem[11:] + ".html" if de_file else None
    moves.append((old_en, new_en, en_file, old_de, new_de, de_file, key))
    print(f"{key:5} {old_en}\n      -> {new_en}\n      DE {old_de} -> {new_de}")

# 1) rewrite links everywhere (before redirect_from exists, so those stay untouched)
targets = [p for p in repo.rglob("*") if p.is_file() and p.suffix in (".md", ".html", ".yml", ".txt", ".json")
           and not any(part in ("_site", ".git", "node_modules", "vendor", ".jekyll-cache") for part in p.parts)]
def link_re(old):
    stem = re.escape(old[:-5]) if old.endswith(".html") else re.escape(old)
    return re.compile(r"(?<![\w/.-])(" + re.escape(BASE) + r")?" + stem + r"(?:\.html)?(?=[)\"'\s#?<>\]]|$)", re.M)
pairs = [(m[0], m[1]) for m in moves] + [(m[3], m[4]) for m in moves if m[3] and m[4]]
counts = {}
for p in targets:
    t = p.read_text(encoding="utf-8", errors="strict") if p.suffix != ".json" or "search" not in p.name else None
    if t is None: continue
    # redirect_from blocks list old addresses on purpose: never rewrite them
    parts = re.split(r"(redirect_from:[ \t]*\r?\n(?:[ \t]+-[^\n]*\n)+)", t)
    for i in range(0, len(parts), 2):
        for old, new in pairs:
            parts[i], n = link_re(old).subn(lambda m: (m.group(1) or "") + new, parts[i])
            if n: counts[str(p.relative_to(repo))] = counts.get(str(p.relative_to(repo)), 0) + n
    t2 = "".join(parts)
    if t2 != t and apply: p.write_text(t2, encoding="utf-8", newline="")
print("links rewritten:", sum(counts.values()), "in", len(counts), "files")
for k, v in sorted(counts.items()): print("  ", v, k)

# 2) front matter
def add_fm(path, permalink, redirect, en_url=None):
    t = path.read_text(encoding="utf-8"); nl, head, body = fm_split(t)
    lines = [l for l in head.split(nl) if not l.startswith("permalink:")]
    if en_url:
        lines = [("en_url: " + en_url) if l.startswith("en_url:") else l for l in lines]
    if not any(l.startswith("redirect_from:") for l in lines):
        lines += ["redirect_from:", "  - " + redirect]
    lines += ["permalink: " + permalink]
    if apply: path.write_text(nl.join(lines) + nl + "---" + nl + body, encoding="utf-8", newline="")
for old_en, new_en, en_file, old_de, new_de, de_file, key in moves:
    add_fm(en_file, new_en, old_en)
    if de_file and new_de: add_fm(de_file, new_de, old_de, en_url=new_en)
print("applied" if apply else "dry run")
