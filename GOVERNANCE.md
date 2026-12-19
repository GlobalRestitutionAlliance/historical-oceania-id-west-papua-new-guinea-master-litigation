# Governance — Historical Indonesia Oppression of West Papua (GRA Track A)

**Version:** 1.0 | **Effective:** 2026-12-19 | **Authority:** GlobalRestitutionAlliance Steering Committee

---

## 1. Purpose & Scope

This repository is the **canonical evidentiary foundation** for the Global Restitution Alliance's historical track on **Indonesia's occupation and oppression of West Papua (1960s–present)**. It implements the Cuba-template historical-track architecture with zero US-centric assumptions.

**Scope:** Indonesian annexation (1962 NY Agreement), 1969 Act of Free Choice, military occupation (1963–present), human rights violations, resource extraction (Grasberg/Freeport), transmigration/demographic engineering, Papuan self-determination claims — under international law (decolonization, self-determination, human rights, IHL).

**Excluded:** Current-events capture (separate track), US-centric litigation (separate track), speculative claims without documentary anchor.

---

## 2. Evidence Standards

| Standard | Requirement |
|----------|-------------|
| **Primary Source Primacy** | UN documents, declassified cables, Indonesian gov't records, Papuan declarations, court filings, NGO reports with primary-source citations > secondary commentary |
| **Hash Integrity** | Every artifact SHA-256 hashed at capture; stored in `Immutable_Ledger/`; recorded in `CITATION_INDEX.csv` + `sha256_manifest.txt` |
| **Provenance Chain** | `captured_at` (UTC), `capture_access` (method), `source_url`, `final_url`, `authoring_body` required for every row |
| **Verification Status** | `PENDING_LEGAL_REVIEW` default; `VERIFIED` **only** with local hashed artifact + human/legal sign-off (recorded in `legal_review_status`) |
| **No Fabrication** | Zero tolerance for invented citations, archive refs, casualty figures, dates, or "verified" claims without artifact |
| **Press = Lead Only** | News articles, social media, blogs = `PRESS_SECONDARY` / `PRESS_PRIMARY_WIRE` (wire services); never primary evidence |

---

## 3. Citation ID Schema

**Format:** `US-ID-WP-YYYYMMDD-XXXX` (legacy-compat) → **NEW:** `ID-WP-XXXX` (sequential, zero-padded 4-digit)

**Examples:**
- `ID-WP-0001` — UNGA Resolution 1752 (XVII) 1962
- `ID-WP-0002` — New York Agreement 1962 (full text)
- `ID-WP-0003` — Act of Free Choice UN Secretary-General Report (A/7723)
- `ID-WP-0004` — Yale/ELSAM 2004 Report (full PDF)

**Prefix rationale:** `ID` = Indonesia (offending nation), `WP` = West Papua (region). No US prefix.

---

## 4. Capture Workflow (Pipeline Stages)

| Stage | Code | Description |
|-------|------|-------------|
| `QUEUED` | `Q` | Identified, not yet attempted |
| `ATTEMPTED` | `A` | Capture attempted, blocked/partial |
| `CAPTURED_PENDING_REVIEW` | `C` | Artifact on disk, hash recorded, awaiting legal review |
| `INDEXED_PENDING_REVIEW` | `I` | Registered in CI, pipeline, vectors; awaiting legal review |
| `VERIFIED` | `V` | Human/legal sign-off recorded in `legal_review_status` |

**Transition rules:** `Q → A → C → I → V` (no skipping). Regressions require incident record.

---

## 5. Artifact Classification (quality_flag)

| Flag | Meaning |
|------|---------|
| `UN_DOCUMENT` | UN official document (resolution, report, treaty) |
| `GOV_DOCUMENT` | Government document (Indonesia, Netherlands, Australia, etc.) |
| `COURT_FILING` | Court filing / judgment / pleading |
| `NGO_REPORT` | NGO report with primary-source citations |
| `ACADEMIC_PAPER` | Peer-reviewed / university publication |
| `PAPUAN_DECLARATION` | Papuan political body / MRP / Congress declaration |
| `DECLASSIFIED_CABLE` | Declassified diplomatic / intelligence cable |
| `COURT_RECORD` | Court judgment / transcript / evidence exhibit |
| `PRESS_PRIMARY_WIRE` | Wire service (AP, Reuters, AFP) — lead only |
| `PRESS_SECONDARY` | Other press — lead only |
| `ORAL_HISTORY` | Recorded oral testimony (with consent metadata) |
| `ARCHIVE_RECORD` | Archive catalog entry / finding aid |

---

## 6. Vector Matrix (Legal Theories)

Each vector = a distinct legal theory / cause of action / evidentiary thread.

**Required fields:** `vector_id`, `legal_theory`, `statute_or_rule`, `status`, `evidence_citations`, `notes`

**Initial vectors (to be populated):**
- `V-01` — Right to Self-Determination (UN Charter Art. 1, ICCPR Art. 1, ICESCR Art. 1, UNGA 1514/1541)
- `V-02` — Invalid Act of Free Choice (fraud, coercion, non-compliance with NY Agreement Art. 18)
- `V-03` — Crimes Against Humanity (Rome Statute Art. 7; widespread/systematic attack on Papuan civilians)
- `V-04` — War Crimes (Rome Statute Art. 8; IHL violations in non-international armed conflict)
- `V-05` — Genocide (Genocide Convention Art. II; intent to destroy Papuans as a group)
- `V-06` — Illegal Resource Exploitation (permanent sovereignty over natural resources; UNDRIP Art. 26)
- `V-07` — Environmental Destruction (ENMOD, ILC Draft Articles, right to healthy environment)
- `V-08` — Transmigration / Demographic Engineering (ICCPR Art. 12, CERD, UNDRIP Art. 8)
- `V-09` — Suppression of Political Expression (ICCPR Art. 19, 21, 22)
- `V-10` — Torture / Extrajudicial Killing (CAT, ICCPR Art. 6, 7)
- `V-11` — Arbitrary Detention / Enforced Disappearance (ICCPR Art. 9, ICPPED)
- `V-12` — Cultural Rights Violations (ICESCR Art. 15, UNDRIP Art. 11-13)
- `V-13` — State Responsibility / Reparations (ARSIWA, Chorzów Factory)
- `V-14` — Corporate Complicity (Freeport/Grasberg; UNGPs, ATS, OECD Guidelines)
- `V-15` — UN Responsibility / Failure to Protect (UN Charter, Articles on Responsibility of IOs)

---

## 7. Actor Registry

**Required fields:** `actor_id`, `name`, `role_org`, `role_in_event`, `source_citations`, `verification_note`

**Categories:** State (Indonesia, Netherlands, Australia, US, UN), Military (TNI, Kopassus, Kodam), Corporate (Freeport, Rio Tinto, BP), Papuan Political (MRP, OPM, TPNPB, KNPB, ULMWP), UN Bodies (GA, SC, HRC, OHCHR, Special Rapporteurs), NGOs (Amnesty, HRW, TAPOL, ELSAM, Yale), Courts (ICJ, ICC, national courts), Individuals (Suharto, Habibie, SBY, Jokowi, Papuan leaders).

---

## 8. Custody & Integrity

- **Immutable Ledger:** `03_Evidentiary_Exhibits/Immutable_Ledger/` — write-once, read-many
- **Citation Index:** `03_Evidentiary_Exhibits/CITATION_INDEX.csv` — 1 row per artifact
- **Manifest:** `VERIFICATION_KEYS/sha256_manifest.txt` — all repo files (excl. `.git/`, manifest itself)
- **Custody Log:** `Master_Chain_of_Custody_Log.md` — append-only, 1:1 with CI rows
- **LF Normalization:** All text files LF-only before manifest generation
- **Re-read Discipline:** Every write must be followed by re-read + row-count verification (F-33 lesson)

---

## 9. Auth & Attribution

- **Git Author/Committer:** `GlobalRestitutionAlliance <350351838+GlobalRestitutionAlliance@users.noreply.github.com>` **only**
- **Contributors:** `['GlobalRestitutionAlliance']` only — enforced by pre-push gate
- **No personal emails, no R03LV1S, no MonolithBeta, no malformed noreply**

---

## 10. Review & Sign-Off

| Gate | Trigger | Required |
|------|---------|----------|
| `citation_audit` | Every commit | PASS (0 hard findings) |
| `manifest_check` | Every commit | PASS |
| `adversarial_review` | ≥3 files changed or critical logic | External reviewer report |
| `legal_sign_off` | Any `VERIFIED` status change | Human/legal sign-off recorded |

---

## 11. Incident Reporting

Any hash mismatch, missing artifact, schema violation, or fabrication attempt → immediate quarantine + `SECURITY.md` incident record → steering committee notification.

---

## 12. Amendment

Changes require Steering Committee approval + git history preservation. This document lives at `GOVERNANCE.md`; amendments are append-only entries below.

---

## Amendment Log

| Date | Author | Description |
|------|--------|-------------|
| 2026-12-19 | GRA | Initial version (v1.0) — adapted from IAAAP GOVERNANCE.md for historical Indonesia/WP track |