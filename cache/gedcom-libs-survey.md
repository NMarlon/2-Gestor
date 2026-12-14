# GEDCOM parsing libraries — JS/TS and Rust survey

Access date for every URL below: **2026-12-06**. Registry/API values captured the same day
(npm registry API, api.npmjs.org downloads point `last-month` window = 2026-11-06..2026-12-05,
crates.io API v1, ungh.cc GitHub proxy). Where a claim is README-only or could not be executed
it is marked.

## 1. The specification itself (verified)

- **The FamilySearch GEDCOM Specification, version 7.0.18**, prepared by the Family History
  Department, dated **17 February 2026**, Apache-2.0, "Copyright 1984–2026 Intellectual Reserve".
  https://gedcom.io/specifications/FamilySearchGEDCOMv7.html (~452 KB HTML, fetched OK).
- Spec intro states 7.0 "was released in 2021"; 5.5.1 was "released in draft status in
  November 1999 and re-released as a standard in October 2019". Same page.
- **7.1 is not released.** https://gedcom.io/specs/ lists only "Version 7.0 PDF / 7.0 HTML" as
  current (5.5.1 and 5.5 are kept because "both currently in use in the marketplace").
  `changelog.md` on `main` contains only post-7.0.18 copy edits and clarifications — no 7.1 entry:
  https://raw.githubusercontent.com/FamilySearch/GEDCOM/main/changelog.md
- Normative test files: https://gedcom.io/testfiles/gedcom70/maximal70.ged (15,610 B, 5 INDI,
  2 FAM) and https://gedcom.io/testfiles/gedcom70/maximal70.gdz (83,064 B).

### GEDZIP — the premise in the brief is wrong

There is **no manifest** in GEDZIP. GEDCOM 7 chapter 4 defines a GEDZIP file as a plain zip
archive (ISO/IEC 21320-1:2015) containing exactly:

1. an entry named `gedcom.ged` (the dataset), and
2. one entry per local file referenced by a `FILE` path, with the same name as the path.

Quoting the spec: *"Many other zip-based file formats (such as jar, epub, docx, GEDCOM-X) assign
special meaning to the zip directory META-INF and the zip file names MANIFEST.MF and
META-INF/MANIFEST.MF. These have no special meaning in GEDZIP and it is recommended that they not
be used."* Extension is `.gdz`; the archive may be zip-encrypted (contents only, not names/sizes);
the GEDZIP version number equals the contained dataset's version. Source:
https://gedcom.io/specifications/FamilySearchGEDCOMv7.html (chapter 4) and
https://gedcom.io/gedzip/.

Practical consequence for your app: `.gdz` support = "unzip, read `gedcom.ged`, resolve `FILE`
paths against archive entries". No parser needs manifest logic; any library that only accepts a
text buffer needs a ~30-line unzip wrapper (or the browser's `DecompressionStream`/fflate).

Also note `FILE` payloads are percent-escaped, while **zip entry names are not** — the two
namespaces differ; libraries that share the string between them break on non-ASCII names.

## 2. JS/TS libraries

Star counts are from ungh.cc (`/repos/{owner}/{repo}`), which mirrors the GitHub API; the GitHub
API itself was rate-limited during the survey.

| Package | Version / published | Licence | dl/month | Types | GEDCOM 5.5 / 5.5.1 / 7.0 | GEDZIP | Model | State |
|---|---|---|---|---|---|---|---|---|
| `read-gedcom` | 0.3.2, 2022-06-26 | MIT | 11,868 | yes (bundled `.d.ts`) | 5.5→**5.5.5**, no 7.0 | **no** | whole-file tree + selector API, progress callback | maintained-ish, 28★ |
| `gedcom-js` | 0.3.0, 2018-11-25 | MIT | 443 | **no** | 5.5 era | no | thin wrapper over `parse-gedcom` | dead |
| `parse-gedcom` | 2.0.1, 2021-01-17 | ISC | 7,751 | **no** (`@types/parse-gedcom` 404) | 5.5.1 only, no ANSEL | no | flat line list → JSON | dead-ish |
| `gedcom` (tmcw, successor of parse-gedcom) | 3.0.9, 2025-12-14 | ISC | 1,178 | no | 5.5.1 only | no | same JSON shape + CLI | low activity, 189★ |
| `gedcom-stream` | 1.0.2, 2020-05-05 | MIT | 63 | no | 5.5 | no | Node stream | dead |
| `gedcomx-js` | 2.8.0, 2017-03-29 | MIT | 281 | no | **GEDCOM X**, not GEDCOM | n/a (GEDCOM X zip is a different container) | JSON object model | dead, 10★ |
| `@treeviz/gedcom-parser` | 2.1.46, 2026-11-26 | MIT | 2,935 | yes | 5.5, 5.5.1, **7.0** (export 5.5.1/7.0) | **yes, both ways** | DOM tree (`GedcomTree.parse`) | active, 1★ |
| `@kleiobase/gedcom-converter` | 0.5.1, 2026-09-25 | MIT | 772 | yes | 5.5, 5.5.1, **7.0.18**, converts | **yes, read+write** | lazy/streaming parse to document | active, 1★ |
| `gedcom-ts` | 2026.9.0, 2026-09-26 | "SEE LICENSE IN LICENSE" | 264 | yes | 7.0 model, imports 5.5.x | yes (`.zip`/`.gdz`) | browser-first typed JSON model + edit API | unclear, **no repo field** |
| `lignee` | 0.2.0, 2026-04-17 | MIT | 31 | yes | 5.5 and 7.0+ (version-independent) | no | streaming bytes, immutable records | new, 0★ |
| `@domorium/validator` | 2.3.0, 2026-11-12 | MIT | 2,176 | yes | 5.5.1 + 7.0 | no | AST + schema validation | active (part of Domorium editor), 9★ |
| `gedcomkit` (WASM of Rust crate) | 0.1.20, 2026-11-09 | **GPL-3.0-or-later** | 371 | yes | 5.5–7.x | yes | byte-preserving document | active |
| `gedcom7code/js-gedcom`, `js-parser` | GitHub only | Unlicense/MIT dual; public domain | — | no | 7.0 | no | DOM, full validation (js-gedcom) | listed by FamilySearch |

Detail that matters for correctness:

- **`read-gedcom` does not support GEDCOM 7.0 and fails silently.** Its README claims "Mostly
  Gedcom 5.5.5 compliant while being as much backward compatible as possible"
  (https://github.com/arbre-app/read-gedcom). GEDCOM **5.5.5** is Tamura Jones' 2019 third-party
  tightening of 5.5.1 — not 7.0. Measured (see §4): on `maximal70.ged` it returned **6 INDI
  records where the file has 5**, the sixth having `pointer: null`, and it folded 7.0 `NAME.TYPE`
  values (`Maiden Name`, `Married Name`, `Professional Name`) into the *names* array. On `.gdz`
  bytes it throws `ErrorInvalidFileType: Probably not a Gedcom file`. It is still the most-used
  package (11.9k/month) because it is the parser behind arbre.app and is genuinely good on 5.5.x
  (encoding detection, any-calendar dates, zero deps, typed).
- `gedcomx-js` is **not** a GEDCOM parser. GEDCOM X is a separate FamilySearch standard
  (JSON/XML, person-based, the wire format behind FamilySearch Family Tree). The spec itself says
  7.0 and GEDCOM X "have similar expressive power" but different roles — 7.0 for file exchange,
  GEDCOM X for bulk/API. Do not put GEDCOM X in the same column as 5.5/7.0.
- `@treeviz/gedcom-parser` and `@kleiobase/gedcom-converter` are the only two npm packages I
  **executed successfully** on the official `maximal70.gdz`, extracting 5 media entries each
  (18.1 ms and 8.2 ms respectively). Both are 2026-era, one-maintainer, ≤1 star, low download
  volume — functionally ahead, socially unproven.
- `gedcom-ts` has **no `repository` field** and a non-SPDX licence string; the source cannot be
  audited from npm metadata. Do not ship it without reading the tarball's LICENSE.
- FamilySearch's own tools page (https://gedcom.io/tools/) lists as JS parsers only
  `gedcom7code/js-parser` (public domain, DOM-style, no validation) and
  `gedcom7code/js-gedcom` (Unlicense/MIT, DOM-style, full validation, SCHMA + extension-registry
  handling). Neither `read-gedcom` nor `gedcom-js` appears there. npm presence of the two
  gedcom7code packages was **not verified**.

## 3. Rust crates (metadata verified; not executed — no cargo toolchain on this machine)

| Crate | Version / published | Licence | downloads (total / recent) | Stars | Versions | GEDZIP | API | State |
|---|---|---|---|---|---|---|---|---|
| `oxidged` | 0.3.8, 2026-12-01 | MIT | 1,483 / 1,483 | 2 | 5.5.1, **7.0 (to 7.0.18)**, 7.1 draft; read+write | yes, optional feature | streaming, record-at-a-time, serde, ANSEL/CP1252/UTF-16 | very active, very new (repo created 2026-10-14) |
| `ged_io` | 0.17.0, 2026-10-05 | MIT | 7,016 / 1,486 | 9 | 5.5.1 + 7.0 | yes, `gedzip` feature | builder (DOM) **and** streaming iterator; encoding detection | **archived per its own README**, points users to oxidged |
| `gedcom` (pirtleshell) | 0.2.2, 2021-02-14 | MIT | 7,053 / 21 | 8 | 5.5.1 | no | DOM (nested structs) | dead: last commit 2023-01-05 |
| `gedcom-rs` | 0.1.0, 2023-12-24 | **"non-standard"** | 1,498 / 6 | 2 | unclear | no | — | one release, unclear licence → avoid |
| `gedcomkit` | 0.1.20, 2026-11-09 | **GPL-3.0-or-later** | 621 / 621 | — (GitLab) | 5.5 → 7.x, byte-preserving round-trip | yes | document model, WASM/Python bindings | active, copyleft |
| `gedcom-core` | 0.0.2, 2026-02-03 | Apache-2.0 | 1,695 / 5 | — (GitLab) | 5.5-era | no | — | dormant since v0.0.2 |
| `gedcomx` | 0.1.8, 2026-06-19 | MIT | 20,284 / 425 | — | **GEDCOM X** | — | serde structs | maintained, wrong standard |

- crates.io search `q=gedcom` returns **16** crates total (2026-12-06); the four above plus
  `gedcomx_date`, `gedcomx_file`, `gedlint` (linter), `geneweb`, `oxidged-cli`, `axgf-rs`,
  `laminate`, `suricate`, `gedcli` make up the rest.
- **No Rust crate appears on FamilySearch's official tools page** (I read the full parser table:
  C, Java, TypeScript, Go, Python, C#, Dart — no Rust). Rust support is entirely community.
- Licence traps: `gedcomkit` is GPL-3.0-or-later (viral for a closed-source desktop app, and the
  WASM npm package inherits it); `gedcom-rs` publishes `license = "non-standard"`.
- `ged_io` is the paradox: the most downloaded real GEDCOM crate and the only one with both DOM
  and streaming APIs and GEDZIP, but its repo README now opens with *"This project is archived
  and no longer actively maintained. Development has moved to oxidged"* — yet crates.io shows a
  release on 2026-10-05, after the archive notice. Treat as "frozen but functional".

## 4. Measurements I ran (not README claims)

Environment: Node v26.12.1, npm 12.2.2, Windows 11, packages installed from npm at the versions
in §2, single run each, wall clock inside the script.

```
read-gedcom / maximal70.ged (7.0)        3.8 ms -> INDI=6   (file has 5; 6th has pointer null)
treeviz     / maximal70.ged (7.0)       21.8 ms -> INDI=5   correct
read-gedcom / 10,000-person 5.5.1      131.8 ms -> INDI=10000   (1,182,414 B, 85,006 lines)
treeviz     / 10,000-person 5.5.1      873.5 ms -> INDI=10000
treeviz extractGedzip(maximal70.gdz)    18.1 ms -> 16,489 B text, 5 media entries
kleiobase parseGedcomZip(maximal70.gdz)  8.2 ms -> 5 files, 0 diagnostics
kleiobase parseGedcom(maximal70.ged)     2.2 ms
read-gedcom on .gdz bytes -> throws ErrorInvalidFileType
```

The 10k-person synthetic file is ~1.2 MB; both parsers are fast enough that parse time is not a
design constraint at your target size (1000–10000 people ≈ 0.1–1 MB). Memory is the real axis:
DOM parsers hold the whole tree (roughly 2–4× the file in JS objects); streaming matters only if
you later ingest 100k+ or want progress UI on slow disks.

## 5. GEDCOM 7.0 vs 5.5.1 in 2026 — state of adoption

- 7.0 is 5 years old and still on 7.0.x patches (7.0.18, Feb 2026); **7.1 has not shipped**
  (verified above). FamilySearch keeps editing `main` without cutting 7.1.
- FamilySearch's own guidance (https://gedcom.io/community/): "A growing list of companies around
  the world are adopting … In Germany alone, more than a dozen companies and organizations have
  adopted it", pointing at a self-reported tracker at
  https://www.familysearch.org/en/GEDCOM/implementation-progress. That page is a JS app and
  returned HTTP 403 to a plain fetch — **I could not verify its current count**.
- Third-party snapshots (both dated 2026, both secondary — treat as indicative, not authoritative):
  - treeily.com "Which Genealogy Programs Support GEDCOM 7?", last updated **October 2026**:
    Family Historian 7, Reunion 14, MacFamilyTree 11, Ancestris 12 read+write+GEDZIP; Heredis
    2023+ reads (import only) and reads `.gdz`; Gramps "partial"; RootsMagic "partial, unofficial";
    Family Tree Maker and Legacy "no". Sites: FamilySearch import-limited, Ancestry import-only
    (exports still 5.5.1), MyHeritage import-only, WikiTree/Geni 5.5.1 exports.
    https://treeily.com/guides/which-programs-support-gedcom-7
  - gedcomfix.com, updated **2026-08-26**, says the same with the caveat that FamilySearch's
    tracker is vendor-self-reported; notes a March 2026 target date listed for Ancestry.com that
    had not shipped as 7.0 export. https://gedcomfix.com/gedcom-format/does-my-software-support-gedcom-7
  - Gramps wiki (page stamped Monday, 2 March 2026) still calls 7.0 import "experimental" and
    says "the new version cannot be recommended as a transfer tool".
    https://www.gramps-project.org/wiki/index.php?title=GEDCOM_7_support
  - Note the conflicts: treeily says Gramps 6.0 "opens GEDCOM 7 files"; Gramps' own wiki says
    experimental. Believe the project's own wiki.
- FamilySearch's April 2026 annual-update discussion notes "some large companies have not made a
  public commitment to support 7.0" while Ancestry can already import it:
  https://github.com/FamilySearch/GEDCOM/discussions/747
- Practical read for your app: **5.5.1 is still the universal export format; 7.0 is the format
  you must be able to read, and increasingly the one you can offer as an export option.** GEDZIP
  is rare in the wild — Heredis and a handful of desktop programs produce it; most web importers
  still demand a plain `.ged`, so a `.gdz` upload path is a small differentiator, not table stakes.

## 6. What this means for a SvelteKit + SQLite (+ optional Tauri/Rust) app

- If parsing stays in JS (SvelteKit, browser or Node sidecar), the honest options are:
  `read-gedcom` for 5.5.x quality, plus a real 7.0 parser — `@treeviz/gedcom-parser` (widest
  feature set, verified GEDZIP, MIT) or `@kleiobase/gedcom-converter` (verified 7.0.18 + GEDZIP,
  version conversion, MIT). Both are single-maintainer 2026 packages with ~1 GitHub star: budget
  for vendoring or a fork, and pin exact versions.
- If a Rust backend is on the table, `oxidged` (MIT, streaming, 5.5.1/7.0/7.1, GEDZIP, ANSEL) is
  the only crate that is both current and permissively licensed — but it is 7 weeks old at v0.3.8
  with 2 stars. `ged_io` (MIT, DOM+streaming, GEDZIP) is the safer older choice despite being
  archived. Avoid `gedcomkit` (GPL) and `gedcom-rs` (non-standard licence).
- Because the source libraries are thin on 7.0 coverage and thick on 5.5.x, the lowest-risk
  architecture is: parse into your own neutral model on import, store in SQLite, and treat the
  library as a swappable adapter — never let a library's DOM become the persisted schema.

## 7. Unverified / open

- GitHub star counts came via ungh.cc, not api.github.com (rate-limited until ~14:15 UTC).
- Rust crates were read from crates.io metadata and READMEs; **no crate was compiled or run**.
- `@domorium/validator`, `lignee`, `gedcom-stream`, `gedcom7code/*` npm presence/behaviour not
  executed.
- familysearch.org implementation-progress page content (403) — program count not confirmed.
- Download counts are a point-in-time `last-month` window ending 2026-12-05.
