# Insula Neuro Score — Calculator & Guide

Offline-first clinical calculation and reference app for Neurology, Neurosurgery, Neurocritical Care, Stroke and Spine clinicians. Part of the Insula Neurosciences product family.

> Not a diagnostic or treatment tool. The app calculates validated scores, explains them, and shows their limitations.

## Status: v0.51.0. **Not clinically ready**

106 scores and grades are implemented, with a consent guide for 127 procedures, an **Infusions** calculator (36 drugs), a **Library** (109 pages: numbers at a glance in two unit systems, examination, trials, comparisons, laboratory, instruments, brain and spine implants, the bladder, patient leaflets), 25 **document templates**, a **Protocols** section (149 protocols in 16 themes, 7 dose calculators), a **Drugs** section (405 drugs, each with a full page in folding sections: adult and children's dosing by indication and route, kidney and liver, pregnancy and breastfeeding, how it works, side effects, interactions, contraindications and warnings, how to give it, monitoring and sources; every drug has a dose calculator panel by age, weight, height and kidney function that stores nothing), and **Exam & viva** (for each of neurology, neurosurgery, neuro anaesthesia and neurocritical care, ranked lists of the protocols, medicines and scores most asked in vivas, plus 161 revision notes with sources). One search on Home and Guide finds scores, drugs, protocols, consent procedures and exam topics. Drug content is built from `content_src/drugs/` by `build_drugs.py` and exam topics from `content_src/exam/` by `build_exam.py`; every drug page is **pending pharmacist review** and every exam topic **pending clinician review**. Each score was checked against its cited sources before implementation and is pending independent clinician review. Unresolved issues are listed in the [medical content audit](docs/MEDICAL-CONTENT-AUDIT.md).

- **What changed:** [CHANGELOG.md](CHANGELOG.md)
- **Latest release notes:** [docs/releases/v0.51.0.md](docs/releases/v0.51.0.md)
- **Download:** the APK is attached to each GitHub release. Releases from v0.10.0 onwards install as updates; uninstall versions before 0.10.0 first (new signing key from 0.10.0).

## Scores & Grades

Every item has a type: **Score** (points or a model give a total), **Grade** (one ordinal level, e.g. MRC 0–5, House-Brackmann), **Classification** (a category, e.g. Fisher, Cognard, Engel), **Measurement** (e.g. ICH volume, CPP, Modified Tardieu angles) or **Decision rule** (Canadian CT Head, NEXUS, Canadian C-spine). Grades and classifications are findings or categories, not prognostic scores.

**Quick groups** (on Home by default): **Quick Clinical Examination** (GCS, MRC power, House-Brackmann, reflex grade, Modified Ashworth) · **Neurotrauma** (GCS, GCS-P, Marshall, Rotterdam, ISS) · **Vascular** (Hunt & Hess, WFNS, Modified Fisher, Spetzler-Martin, Borden, Cognard).


| Group | Implemented |
|---|---|
| Consciousness | GCS, GCS-P, GOS, GOSE |
| Stroke | NIHSS, RACE, LAMS, FAST-ED · TOAST, Oxfordshire · ASPECTS, pc-ASPECTS, Fazekas · mTICI, ASITN/SIR collaterals · ABCD², CHA₂DS₂-VASc, CHA₂DS₂-VA, HAS-BLED |
| Intracerebral haemorrhage | ICH Score, FUNC, Graeb, ICH volume (ABC/2), BAT score |
| Subarachnoid haemorrhage | Hunt & Hess, WFNS, Fisher, Modified Fisher |
| Traumatic brain injury | Marshall, Rotterdam, RTS, ISS, TRISS, Canadian CT Head Rule, Markwalder |
| Spine and spinal cord | NEXUS, Canadian C-spine Rule, SLIC, TLICS, Anderson-D'Alonzo, Levine-Edwards · Frankel, Nurick, mJOA · Pfirrmann, Modic, Meyerding, Schizas · SINS · Chiari |
| Neuro-oncology | Koos, Simpson, Knosp, Hardy · KPS, ECOG, Lansky · Revised Tokuhashi, Tomita · GPA |
| Functional and disability | mRS |
| Neurocritical care | SOFA (original), STESS, CPP, calculated osmolality |
| General neurology | Hoehn & Yahr, GBS disability scale, EGOS, MGFA |
| **Neurosurgical Examination & Grades** | **Motor:** MRC power, MRC sum score · **Reflexes:** reflex grade, clonus, plantar · **Tone:** Modified Ashworth, Modified Tardieu · **Facial nerve:** House-Brackmann · **Hearing/CPA:** Gardner-Robertson, Koos · **Vascular:** Spetzler-Martin, Lawton-Young, Borden, Cognard, Suzuki, Raymond-Roy · **Neurotrauma:** Markwalder · **Hydrocephalus:** Evans index, FOHR · **Functional:** KPS, ECOG · **Epilepsy surgery:** Engel, ILAE · **Peripheral nerve:** Seddon, Sunderland |

Only implemented scores appear in the app.

**Withheld** (recorded in `catalog.json` with the reason; no JSON ships, no links, not shown): licensing (FOUR, RASS, ODI, ASIA/AIS, AO Spine, EDSS, ALSFRS-R, CAM-ICU), version (JOA, DS-GPA, Paediatric GCS, RANO), verification (Modified Graeb, Tokuhashi 1990, SOFA-2, Sunnybrook, EMSE), scope (McDonald 2017, WHO CNS5, brain death checklist). RASS's verified content is kept only in `content_src/withheld.py`, which is never built.

**Planned** (IDs reserved, not implemented): Helsinki CT, Stockholm CT, IMPACT, CRASH, SCIM III, WISCI II, RPA.

## Consent guide

A **Consent** tab (v0.13) for residents taking consent for neurosurgical procedures: 12 sub-specialties, 124 procedures (including critical care and diagnostic neurology procedures). Each procedure shows what to explain (purpose, the operation in simple words), the complications in **English, Hindi, Marathi or Gujarati**, procedure-specific points, a "Don't forget" checklist, and **How to put this on paper**: the full sentence pattern in the chosen language, with placeholders, signature block (1–4 relatives), Copy text and Print / PDF on an A4 consent-addendum sheet, plus a **Refusal of treatment / LAMA** record in the same four languages. Content: `content_src/consent/` → `app/assets/content/consent.json`. Languages come from a registry, so adding one is a content change. All non-English wording needs review by native-speaking clinicians; it is a teaching aid, not a consent form. See [docs/CONSENT.md](docs/CONSENT.md).

## Principles

- Calculates, explains and shows limitations. It never turns a threshold into a treatment instruction.
- Never invents criteria or combines versions. Uncertain items are flagged or withheld.
- Fully offline. Patient details and calculator inputs are never stored; only page IDs, names and times are kept for recent items. Personal notes and changed document templates are saved on the phone, and both screens say to keep patient details out. The one network request is the optional **Check for updates** in Settings → About, which reads the latest release number from this repository's public GitHub releases.

## Documentation

[Architecture](docs/ARCHITECTURE.md) · [Score model](docs/SCORE-MODEL.md) · [Content audit](docs/CONTENT-AUDIT.md) · [Calculation audit](docs/CALCULATION-AUDIT.md) · [Medical content audit](docs/MEDICAL-CONTENT-AUDIT.md) · [Performance](docs/PERFORMANCE.md) · [Consent guide](docs/CONSENT.md) · Fonts: SIL Open Font License, [docs/fonts](docs/fonts) · v0.10 notes: [docs/V0.10.md](docs/V0.10.md) · Phase reports: [1](docs/PHASE-1.md) [2](docs/PHASE-2.md) [3](docs/PHASE-3.md) [4](docs/PHASE-4.md) [5](docs/PHASE-5.md) [6](docs/PHASE-6.md) [7](docs/PHASE-7.md) [8](docs/PHASE-8.md)

## Repository layout

```
app/
  AndroidManifest.xml
  src/com/insula/neuroscore/MainActivity.java  native shell (local origin; network only for Check for updates; theme-aware system bars)
  res/                                         launcher + adaptive icons
  assets/
    index.html
    css/tokens.css        design tokens: the ONLY place colour values live (light, dark, high contrast)
    css/components.css    component and layout styles (tokens only)
    js/ui.js              design-system components
    js/store.js           versioned local persistence (+ migration from v0.1.0)
    js/engine/            score engine (expr.js, inputs.js, insights.js, engine.js); pure, also runs in Node
    js/calculator.js      renders inputs from definitions and the engine's result model
    js/app.js             router and screens (Home, search, Settings, About and the update check)
    js/consent.js         consent guide and printable forms
    js/infusion.js        Infusions (arithmetic in js/engine/infusion.js, limits in content/infusions.json)
    js/documents.js       document templates; js/timers.js timers; js/exam.js Exam & viva and the Library; js/figures.js drawings
    js/engine/find.js     search help shared by every section: synonyms, spelling, word order
    js/drugs.js           Drugs: protocols, calculators and monographs
    js/exam.js            Exam & viva lists and revision notes
    js/diagrams.js        score diagrams
    content/scores/       implemented scores (generated from content_src/)
    content/dev/          non-clinical input-types demo
    content/catalog.json  catalogue: implemented scores (shown), withheld and planned entries (not shown), group sub-sections
    content/consent.json  consent guide (generated from content_src/consent/)
    content/drugs.json    drug index, protocols and calculators; content/drug-pages/ one full page per drug (from content_src/drugs/)
    content/exam.json     Exam & viva (generated from content_src/exam/)
  build.sh                Gradle-free APK build
tests/engine/             engine unit tests + per-score fixtures (node --test)
tests/calculator.test.py  calculator UI tests (Playwright)
tests/home.test.py        personalization + performance tests (Playwright)
tests/shell.test.py       shell regression tests (Playwright); tests/run_ui.sh runs every screen suite
tests/perf.test.py        speed test with budgets (Playwright, 4x CPU throttle); writes docs/PERFORMANCE.md
tests/device/smoke.sh     runs the APK on an Android emulator or phone (adb); CI runs it on API 26 and 36 for every push
content_src/              score content source (library.py … library8.py; itemtypes.py types + quick groups; related.py; withheld.py never built)
content_src/consent/      consent guide source (build_consent.py)
content_src/drugs/        drugs source (build_drugs.py; calc_extra.py weight-based helpers; detail/ full pages)
content_src/exam/         Exam & viva source (build_exam.py)
tools/                    calculation, content and medical audits; evidence ledger
brand/                    app icon sources (SVG). Current logo: Insula_Neuro_Score_Full_Better.svg
docs/                     architecture and phase reports
```

## Build and test

```bash
# Ubuntu 24.04
apt-get install android-sdk-platform-23 aapt apksigner zipalign dalvik-exchange openjdk-21-jdk-headless
pip install playwright && playwright install chromium

python3 content_src/build_scores.py      # score JSON from source
python3 content_src/exam/build_exam.py   # exam revision notes and most-asked viva lists (content_src/exam/viva_lists.py)
python3 content_src/consent/build_consent.py  # consent guide JSON (fails on missing language strings or names from the drafts)
python3 tools/consistency_check.py       # catalogue, JSON, links, fixtures and audit evidence agree
node --test tests/engine/*.test.js      # engine unit + fixture tests (and settings storage)
tests/run_ui.sh                         # every screen test suite below (what CI runs)
python3 tests/calculator.test.py        # calculator UI tests
python3 tests/shell.test.py             # shell regression
python3 tests/home.test.py              # personalization + performance
python3 tests/library.test.py           # every calculator and guide in the UI
python3 tests/guide.test.py             # guide structure, navigation, all related links, search
python3 tests/journey.test.py           # full user journey (phone + tablet), errors, reduced motion
python3 tests/consent.test.py           # consent guide: every procedure in every language, paper pattern, search
python3 tests/perf.test.py              # performance under 4x CPU throttle (also runs on GitHub on every push)
python3 tests/audit.py                  # 585-render responsiveness/accessibility/contrast audit
node tools/calc_audit.js                # calculation audit (all combinations)
python3 tools/medical_audit.py          # regenerate docs/MEDICAL-CONTENT-AUDIT.md
python3 tools/content_audit.py          # regenerate docs/CONTENT-AUDIT.md
cd app && KEYSTORE=/path/to/release.keystore KS_PASS=... ./build.sh
```

### Releasing

`.github/workflows/release.yml` builds, tests, signs and publishes the APK as a GitHub release. To release:

1. Bump `versionCode` and `versionName` in `app/AndroidManifest.xml`.
2. Add `docs/releases/vX.Y.Z.md`, a CHANGELOG entry, and set `APP_VERSION` in `app/assets/js/app.js` and the README's Status and release-notes lines to the new version (`tools/consistency_check.py` fails until they match).
3. Push to `main`.
4. When the release is up, do the five-minute phone check in [docs/RELEASE-CHECKLIST.md](docs/RELEASE-CHECKLIST.md).

When no release exists yet for that version, the workflow runs every test, builds and signs the APK, runs it on an Android 15 emulator (tests/device/smoke.sh: start, rotate, dark mode, Back, restart, no crash), then creates the tag and the release with the APK attached. Pushes that don't change the version are skipped. Pushing a `v*` tag, or Actions → release → Run workflow, also works. Signing uses three repository secrets: `ANDROID_KEYSTORE_B64` (base64 of the keystore), `ANDROID_KS_PASS` and `ANDROID_KEY_ALIAS`.

Without `KEYSTORE`, `build.sh` generates `keystore/local.keystore`. **Never commit keystores.** Updates must be signed with the same key.

Minimum Android 7.0 (API 24), target API 36 (Android 16, as Google Play requires from 31 August 2026). The app is drawn edge to edge on Android 15 and later, and back gestures use the Android 13+ back callback on Android 16. Settings are not included in Android backups.
