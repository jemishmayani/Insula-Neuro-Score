"""Insula Neuro Score — the Library: app/assets/content/library.json from pages/*.txt.
Same page format and checks as the exam notes (content_src/article.py, content_src/exam/build_exam.py). Each page starts with
`=== id`, then title, area, summary, keywords, links (scores, drugs, protocols, consent, exam, library) and specs (the
specialties it belongs to in search: ns, nl, cc, an), then --- and the body. `{figure:id}` is a drawing from js/figures.js.
Run after the drug, consent and exam builds:  python3 content_src/library/build_library.py"""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, "..", ".."); C = os.path.join(ROOT, "app", "assets", "content")
sys.path[:0] = [H, os.path.join(H, "..", "exam"), os.path.join(H, "..", "drugs"), os.path.join(H, "..")]
import article, build_exam, importlib, protocol_pages
VERSION = "2026-12-30"
DISCLAIMER = "Reference and teaching text from the cited sources. A sentence without a reference number is standard teaching. Follow current guidelines and your hospital's policy. Pending independent clinical review."
#  id, name, icon, glyph, noun, blurb, files, areas, specs
COLLECTIONS = [
    ("examination", "Clinical examination", "exam", "exam", "page", "How to test, what is normal, and what each abnormal sign means, from higher functions to coma.", ["examination"], ["Higher mental functions", "Cranial nerves", "Motor system", "Sensory system", "Cerebellum", "Spine", "Peripheral nerves", "Neuro-ophthalmology", "Comatose patient"], "ns nl cc"),
    ("evidence", "Landmark trials and guidelines", "library", "compass", "page", "Who was studied, what was found, what it did not show, and what to do with it.", ["trials", "guidelines"], ["Neurotrauma", "Ischaemic stroke", "Intracerebral haemorrhage", "Subarachnoid haemorrhage", "Neuro-oncology", "Spine", "Neurocritical care", "Guidelines"], "ns nl cc"),
    ("compare", "Side by side", "list", "list", "comparison", "Diseases, drugs and scans that are easily confused.", ["compare"], ["Signs", "Weakness", "Spine", "Seizures", "Neurocritical care", "Imaging"], "ns nl cc"),
    ("bench", "Laboratory and antibiotics", "flask", "flask", "page", "Antibiotic cover, normal values, a unit converter and cerebrospinal fluid.", ["reference:lab-"], ["Antibiotics", "Laboratory"], "ns nl cc an"),
    ("tests", "Neurophysiology and histopathology", "target", "neurology", "page", "EEG, nerve conduction, evoked potentials, tumour histology and markers.", ["reference:np-,hp-"], ["Neurophysiology", "Histopathology"], "ns nl"),
    ("theatre", "Instruments and implants", "skull", "skull", "page", "What it is called, what it is for, and how it goes wrong.", ["reference:th-"], ["Theatre"], "ns"),
    ("neurotech", "Brain and spine implants", "target", "neurology", "page", "Brain-spine and brain-computer interfaces and spinal stimulation: how they work, what was shown, and for whom.", ["neurotech"], ["Brain and spine implants"], "ns nl"),
    ("neurobladder", "Bladder and nerves", "flask", "neurology", "page", "How the bladder works, neurogenic bladder by level and disease, assessment and urodynamics.", ["bladder"], ["Bladder and nerves"], "ns nl"),
    ("patients", "For patients and families", "consent", "consent", "leaflet", "Plain explanations in English, Hindi, Marathi and Gujarati.", ["patient"], ["Leaflets"], "ns nl"),
]
SOURCES = {
    "lib_aha_sp": "Kleindorfer DO, Towfighi A, Chaturvedi S, et al. 2021 Guideline for the prevention of stroke in patients with stroke and transient ischemic attack: a guideline from the American Heart Association/American Stroke Association. Stroke. 2021;52(7):e364-e467.",
    "lib_dejong": "Campbell WW, Barohn RJ. DeJong's The Neurologic Examination. 8th ed. Philadelphia: Wolters Kluwer; 2020.",
    "lib_aids": "O'Brien M. Aids to the Examination of the Peripheral Nervous System. 5th ed. Edinburgh: Saunders Elsevier, for the Guarantors of Brain; 2010.",
    "lib_liu": "Liu GT, Volpe NJ, Galetta SL. Liu, Volpe, and Galetta's Neuro-Ophthalmology: Diagnosis and Management. 3rd ed. Philadelphia: Elsevier; 2019.",
    "lib_posner": "Posner JB, Saper CB, Schiff ND, Claassen J. Plum and Posner's Diagnosis and Treatment of Stupor and Coma. 5th ed. New York: Oxford University Press; 2019.",
    "lib_slr": "van der Windt DA, Simons E, Riphagen II, et al. Physical examination for lumbar radiculopathy due to disc herniation in patients with low-back pain. Cochrane Database Syst Rev. 2010;(2):CD007431.",
    "lib_stich": "Mendelow AD, Gregson BA, Fernandes HM, et al. Early surgery versus initial conservative treatment in patients with spontaneous supratentorial intracerebral haematomas in the International Surgical Trial in Intracerebral Haemorrhage (STICH): a randomised trial. Lancet. 2005;365(9457):387-397.",
    "lib_stich2": "Mendelow AD, Gregson BA, Rowan EN, et al. Early surgery versus initial conservative treatment in patients with spontaneous supratentorial lobar intracerebral haematomas (STICH II): a randomised trial. Lancet. 2013;382(9890):397-408.",
    "lib_switch": "Beck J, Fung C, Strbian D, et al. Decompressive craniectomy plus best medical treatment versus best medical treatment alone for spontaneous severe deep supratentorial intracerebral haemorrhage (SWITCH): a randomised controlled clinical trial. Lancet. 2024;403(10442):2395-2404.",
    "lib_isat2009": "Molyneux AJ, Kerr RS, Birks J, et al. Risk of recurrent subarachnoid haemorrhage, death, or dependence and standardised mortality ratios after clipping or coiling of an intracranial aneurysm in the International Subarachnoid Aneurysm Trial (ISAT): long-term follow-up. Lancet Neurol. 2009;8(5):427-433.",
    "lib_icmr": "Indian Council of Medical Research. Treatment Guidelines for Antimicrobial Use in Common Syndromes. 2nd ed. New Delhi: ICMR; 2019.",
    "lib_idsa_amr": "Tamma PD, Heil EL, Justo JA, et al. Infectious Diseases Society of America 2024 guidance on the treatment of antimicrobial-resistant Gram-negative infections. Clin Infect Dis. 2024.",
    "lib_harrison": "Loscalzo J, Fauci AS, Kasper DL, et al. Harrison's Principles of Internal Medicine. 21st ed. New York: McGraw Hill; 2022.",
    "lib_si": "AMA Manual of Style Committee. AMA Manual of Style. 11th ed. New York: Oxford University Press; 2020. Units of measure: conversion to SI units.",
    "lib_connolly": "Connolly ES Jr, McKhann GM 2nd, Huang J, et al. Fundamentals of Operative Techniques in Neurosurgery. 2nd ed. New York: Thieme; 2010.",
    "lib_acns": "Hirsch LJ, Fong MWK, Leitinger M, et al. American Clinical Neurophysiology Society's Standardized Critical Care EEG Terminology: 2021 version. J Clin Neurophysiol. 2021;38(1):1-29.",
    "lib_mep": "Macdonald DB, Skinner S, Shils J, Yingling C. Intraoperative motor evoked potential monitoring: a position statement by the American Society of Neurophysiological Monitoring. Clin Neurophysiol. 2013;124(12):2291-2316.",
}
LINKS = ("scores", "drugs", "protocols", "consent", "exam", "library")
need = build_exam.need


def pages(spec):
    name, _, pre = spec.partition(":"); pre = tuple(pre.split(",")) if pre else ("",)
    parts = re.split(r"^=== (\S+)\n", open(os.path.join(H, "pages", name + ".txt"), encoding="utf-8").read(), flags=re.M)
    for tid, body in zip(parts[1::2], parts[2::2]):
        if tid.startswith(pre): yield (tid,) + article.parse(body, f"{name}/{tid}")


def build():
    src = dict(protocol_pages.SOURCES)
    for m in build_exam.MODULES: src.update(importlib.import_module(m).SOURCES)
    for k, v in SOURCES.items(): need(k not in src, f"source id {k} is taken"); src[k] = v
    K = build_exam.known_ids(); K["exam"] = {t["id"] for t in json.load(open(os.path.join(C, "exam.json"), encoding="utf-8"))["topics"]}
    figs = set(re.findall(r'(?:add|sheet)\("([a-z-]+)"', open(os.path.join(ROOT, "app", "assets", "js", "figures.js"), encoding="utf-8").read()))
    specs, topics, links = [], [], []
    for cid, name, icon, glyph, noun, blurb, files, areas, sp in COLLECTIONS:
        seen = []
        for f in files:
            for tid, meta, body, verify, used in pages(f):
                w = f"{cid}/{tid}"
                need(build_exam.ID.match(tid) and tid not in {t["id"] for t in topics}, f"{w}: bad or repeated id")
                need(set(meta) <= {"title", "area", "summary", "keywords", "specs"} | set(LINKS), f"{w}: unknown header {set(meta)}")
                for k in ("title", "area", "summary"): build_exam.text_ok(meta.get(k), f"{w}.{k}", 3)
                need(meta.get("area") in areas, f"{w}: area {meta.get('area')} is not in the list"); seen.append(meta.get("area"))
                need(used, f"{w}: no source")
                for s in used: need(s in src, f"{w}: unknown source {s}")
                for x in article.words(body): need("\u2014" not in x, f"{w}: use no em dash")
                for b in body:
                    if "fig" in b: need(b["fig"] in figs, f"{w}: no drawing {b['fig']}")
                    if "t" in b: need(all(len(r) == len(b["t"]["cols"]) for r in b["t"]["rows"]), f"{w}: table '{b['t']['title']}' has uneven rows")
                t = {"id": tid, "specialty": cid, "area": meta["area"], "title": meta["title"], "summary": meta["summary"], "keywords": [k.strip() for k in meta.get("keywords", "").split(",") if k.strip()],
                     "specs": meta.get("specs", sp), "body": body, "src": used}
                if verify: t["verify"] = verify
                rel = {k: [x.strip() for x in meta[k].split(",") if x.strip()] for k in LINKS if meta.get(k)}
                for k, ids in rel.items():
                    for x in ids:
                        if k == "library": links.append((w, x))
                        else: need(x in K[k], f"{w}: related {k} id '{x}' is not in the app")
                if rel: t["related"] = rel
                topics.append(t)
        specs.append({"id": cid, "name": name, "icon": icon, "glyph": glyph, "noun": noun, "blurb": blurb, "areas": [a for a in areas if a in seen]})
    ids = {t["id"] for t in topics}
    for w, x in links: need(x in ids, f"{w}: related library id '{x}' does not exist")
    used = {s for t in topics for s in t["src"]}
    return {"version": VERSION, "disclaimer": DISCLAIMER, "specialties": specs, "sources": {k: v for k, v in src.items() if k in used}, "topics": topics}


if __name__ == "__main__":
    d = build()
    if build_exam.errors: print("\n".join(build_exam.errors)); sys.exit(1)
    json.dump(d, open(os.path.join(C, "library.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(f"library.json: {len(d['topics'])} pages in {len(d['specialties'])} sections, {len(d['sources'])} sources")
