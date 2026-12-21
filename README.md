# historical-oceania-id-west-papua-indonesian-occupation

**Track:** `Historical` (Track A) — **Continent:** `OCEANIA` — **Offending nation:** `Indonesia (ID)` — **Region:** `West Papua (formerly Netherlands New Guinea / Irian Jaya / Papua)` — **Event:** Indonesian occupation, annexation, and ongoing oppression of West Papua (1960s–present)

This repository is the **foundation repo for the GRA historical track** — the structural twin of `north-america-us-ia-middletown-lead-azide-detonation-master-litigation` (current-events foundation), adapted for historical human-rights / decolonization litigation. Naming contract v1: see `GlobalRestitutionAlliance/ops-meta-repo-registry`.

**Repository naming convention:** `historical-oceania-id-west-papua-indonesian-occupation` (Track-Continent-OffenderRegion-Event per `GlobalRestitutionAlliance/ops-meta-repo-registry` v1).

## Event (as documented by captured primary sources)

Following the 1962 **New York Agreement**, Indonesia assumed administrative control of **Netherlands New Guinea** under UNTEA supervision. The 1969 **Act of Free Choice (PEPERA)** — conducted under Indonesian military supervision with 1,025 hand-picked electors — ratified integration into Indonesia. The process has been widely documented as **neither free nor fair** (UNGA Resolution 2504 (XXIV) noted "took note" without endorsing; subsequent UN human rights bodies, NGOs, and the 2004 Yale Law School / ELSAM report concluded it failed international standards). Since 1963, Indonesia has maintained a **heavy military presence**, restricted foreign access, and implemented **transmigration programs** shifting demographics. **Human rights violations** — extrajudicial killings, torture, arbitrary detention, suppression of political expression, environmental destruction from resource extraction (Grasberg/Freeport) — are documented by UN Special Rapporteurs, Amnesty International, Human Rights Watch, TAPOL, ELSAM, and the Papuan Peoples' Assembly (MRP). **Resource extraction** (copper/gold at Grasberg, timber, gas) fuels the Indonesian state while Papuans remain impoverished. **Demographic engineering** via transmigration has reduced Papuans from ~96% (1971) to ~66% (2010 census, Elmslie 2017); no published 2020 census share found - later figures are estimates or projections.

Full sourced detail: `00_Master_Knowledge_Base/executive_summary_dossier.md` and `event_chronology.md` (every fact cited to a hashed capture).

## Status

**PENDING_LEGAL_REVIEW.** **0 artifacts captured** (initialization). Evidence will be indexed in `03_Evidentiary_Exhibits/CITATION_INDEX.csv` (ID-WP-XXXX format per GOVERNANCE.md): declassified cables (US/UK/Australia/UN archives), UN documents (UNTEA, UNSG Representative Ortiz-Sanz, GA resolutions, Special Rapporteur reports), Indonesian government documents, Papuan testimony (MRP declarations, OPM/TPNPB statements), NGO reports (Amnesty, HRW, TAPOL, ELSAM, Yale/ELSAM 2004), academic works, Papuan declarations (1971, 2000, 2011, 2017), court filings (Netherlands, Australia, US ATS cases), press archives. Forensic analysis: `00_Master_Knowledge_Base/data_analysis_findings.md`. **Nothing here is `VERIFIED`** — that requires human/legal sign-off per project guardrails. User-reported items remain labeled *user-reported/unverified* in `pipeline/`.

## Structure (Cuba-parallel, adapted for historical decolonization)

```
README.md                              this file
00_Master_Knowledge_Base/              exec summary, chronology, vector matrix, actors registry (all citation-backed)
01_Pleadings_and_Complaints/           drafted pleadings (future work product; court filings are EVIDENCE, not here)
02_Discovery_and_Evidentiary/          discovery_matrix.csv (planned requests) + workups
03_Evidentiary_Exhibits/
  CITATION_INDEX.csv                   evidence index (sha256/bytes/provenance/capture method)
  Immutable_Ledger/                    hashed source artifacts (UN archives, declassified cables, NGO reports, Papuan declarations, court filings)
03_Motions_and_Briefs/                 drafted briefs (future work product)
04_International_Tribunals/            ICJ/ICC/UN human rights bodies / regional bodies jurisprudence
05_Strategic_Doctrines_and_Red_Team/   adversarial/strategy analysis
06_Trial_and_Appellate_Prep/           merits-prep workspace
07_Enforcement_and_Restitution/        enforcement planning (contingent)
09_Archives_and_Manifests/             archives
pipeline/                              source/capture queue (statuses per historical workflow)
VERIFICATION_KEYS/sha256_manifest.txt  repo-wide file hash manifest
Master_Chain_of_Custody_Log.md         custody log (captures; honest statuses - no "Verified Authenticated" claims)
GOVERNANCE.md / LICENSE.md / CONTRIBUTING.md / SECURITY.md
```

Adaptation notes vs. current-events foundation: `04_International_Tribunals/` and `04_Weaponized_Pleadings/` are **INCLUDED** (historical-reparation-specific; this is an international-law / decolonization matter). `pipeline/` is added (historical capture queue defined in `ops-meta-repo-registry` / PIPELINE_PACK historical workflow).

## Key document map (to be populated)

- **UNGA Resolutions:** 1752 (XVII) [1962 NY Agreement endorsement], 2504 (XXIV) [1969 Act of Free Choice "took note"], 31/32 [1976 self-determination], subsequent GA/CHR/HRC resolutions
- **UNTEA / UNSG Representative (Ortiz-Sanz) Records:** 1962-1963 administration; 1969 Act of Free Choice monitoring
- **Act of Free Choice (1969):** UN Secretary-General report (A/7723), Indonesian PEPERA records, UN observer reports
- **Indonesian Military Operations:** Trikora (1961-62), subsequent operations (1977-78, 1984, 1998-99, 2003-04, 2011, 2018-present)
- **Papuan Declarations:** 1971 Papuan People's Declaration, 2000 Papua Congress, 2011 Third Papua Congress, 2017 Petition to UN
- **Human Rights Reports:** UN Special Rapporteur reports (1995-present), Amnesty/HRW/TAPOL/ELSAM reports, Yale/ELSAM 2004 "Indonesian Human Rights Abuses in West Papua"
- **Resource Extraction:** Grasberg/Freeport contracts, environmental impact assessments, revenue flows
- **Transmigration Records:** Indonesian government transmigration data, census records (1971, 1980, 1990, 2000, 2010, 2020)
- **Court Filings:** Netherlands (Kiobel-style), Australia (ATS), US (ATS, TVPA), ICC communications

## Guardrails (project-wide)

- No fabricated citations, document IDs, archive references, casualty figures, or authenticated-evidence claims.
- No `VERIFIED` without a local hashed source artifact + human/legal sign-off.
- Captures default to `PUBLIC_CAPTURE_UNAUTHENTICATED` / `PENDING_LEGAL_REVIEW`.
- **Auth discipline:** pushed with the `GlobalRestitutionAlliance` account only; GRA-only authorship enforced.
- Historical track is separate from the current-events track — no conflation.

## Known capture gaps (tracked in `pipeline/`)

- Dutch National Archives (Nationaal Archief) — New Guinea collections (1945-1963) — access restrictions
- UN Archives (NYC/Geneva) — UNTEA/Ortiz-Sanz/Act of Free Choice records — on-site research needed
- Indonesian National Archives (ANRI) — restricted access
- Australian National Archives — 1960s West Papua cables (partial release)
- US National Archives (NARA) — State Dept / CIA cables (partial FOIA release)
- Papuan oral history collections — community-held, access protocols
- Grasberg/Freeport internal documents — litigation discovery only