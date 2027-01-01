# -*- coding: utf-8 -*-
"""Articles: the plain-text source format of the protocol pages and the exam notes.

A file is a header of `key: value` lines, a line with `---`, and the body:

    Paragraphs of text, separated by blank lines. [source_id] or [one,two] after a sentence cites it.
    # Heading
    - bullet            1. numbered step
    ! a warning, set apart on the page
    Table: Title [source_id]
    | Column | Column |
    | cell   | cell   |
    Note: a line under the table
    {figure:id}         a drawing from js/diagrams.js or js/figures.js
    {live:id}           a working part built by the page (a converter)
    {tool}              where the page's calculator goes (default: at the end)
    verify: something the reader should check for themselves (collected in one folded list at the end)

parse() returns (meta, body, verify, sources used in reading order). Body blocks, as shipped in the JSON:
    {"h": text}  {"p": segments}  {"ul": [segments]}  {"ol": [segments], "n": first number if not 1}  {"w": segments}
    {"t": {title, cols, rows, src, note}}  {"tool": true}
where segments is a list of [text, [source ids]]."""
import re

CITE = re.compile(r"\s*\[([a-z][a-z0-9_]*(?:\s*,\s*[a-z][a-z0-9_]*)*)\]")


def segments(text):
    out, last = [], 0
    for m in CITE.finditer(text):
        out.append([text[last:m.start()].strip(), [x.strip() for x in m.group(1).split(",")]]); last = m.end()
    rest = text[last:].strip()
    if rest: out.append([rest, []])
    return out


def plain(segs): return " ".join(s[0] for s in segs)


def parse(raw, where=""):
    if "\n---\n" not in raw: raise SystemExit(f"{where}: no --- line after the header")
    head, body = raw.split("\n---\n", 1)
    meta = {}
    for ln in head.strip().split("\n"):
        if ":" not in ln: raise SystemExit(f"{where}: header line without a colon: {ln[:60]}")
        k, v = ln.split(":", 1); meta[k.strip()] = v.strip()
    blocks, verify, used = [], [], []
    lines = body.strip("\n").split("\n"); i = 0

    def add(kind, segs):
        for _, s in segs:
            for x in s:
                if x not in used: used.append(x)
        if kind in ("ul", "ol"):
            if blocks and kind in blocks[-1] and not gap: blocks[-1][kind].append(segs)
            else: blocks.append({kind: [segs]})
        else: blocks.append({kind: segs})
    gap = True
    while i < len(lines):
        ln = lines[i].rstrip(); i += 1
        if not ln: gap = True; continue
        if ln.startswith("# "): blocks.append({"h": ln[2:].strip()})
        elif ln.startswith("- "): add("ul", segments(ln[2:]))
        elif re.match(r"\d+\. ", ln):
            had = len(blocks); add("ol", segments(ln.split(". ", 1)[1])); n = int(ln.split(".", 1)[0])
            if len(blocks) > had and n > 1: blocks[-1]["n"] = n   # the list goes on after a table or bullets: keep its number
        elif ln.startswith("! "): add("w", segments(ln[2:]))
        elif ln.startswith("verify: "): verify.append(ln[8:].strip())
        elif re.match(r"\{(figure|live):[a-z0-9-]+\}$", ln): blocks.append({"fig" if ln[1] == "f" else "live": ln[1:-1].split(":")[1]})
        elif ln == "{tool}": blocks.append({"tool": True})
        elif ln.startswith("Table: "):
            segs = segments(ln[7:]); src = [x for _, s in segs for x in s]
            for x in src:
                if x not in used: used.append(x)
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]) if not lines[i].startswith("| |") else rows.append([""] + [c.strip() for c in lines[i].strip()[3:].strip("|").split("|")])
                i += 1
            if len(rows) < 2: raise SystemExit(f"{where}: table '{plain(segs)}' has no rows")
            t = {"title": plain(segs), "cols": rows[0], "rows": rows[1:], "src": src}
            for r in t["rows"]:
                if len(r) != len(t["cols"]): raise SystemExit(f"{where}: row length in '{t['title']}': {r}")
            if i < len(lines) and lines[i].startswith("Note: "): t["note"] = lines[i][6:].strip(); i += 1
            blocks.append({"t": t})
        elif ln[0] in "|{" or ln.startswith("Note:"): raise SystemExit(f"{where}: stray line: {ln[:70]}")
        else: add("p", segments(ln))
        gap = False
    return meta, blocks, verify, used


def words(blocks):
    """All reader text of an article, for search and the audits."""
    out = []
    for b in blocks:
        for k, v in b.items():
            if k == "h": out.append(v)
            elif k in ("p", "w"): out.append(plain(v))
            elif k in ("ul", "ol"): out += [plain(x) for x in v]
            elif k == "t": out += [v["title"]] + [" | ".join(r) for r in [v["cols"]] + v["rows"]] + ([v["note"]] if v.get("note") else [])
    return out
