# Contributing — Historical Indonesia Oppression of West Papua (GRA Track A)

## Evidence Submission Standards

1. **Primary sources only** in `Immutable_Ledger/`. Secondary analysis goes in `00_Master_Knowledge_Base/` or `05_Strategic_Doctrines_and_Red_Team/`.
2. **Every artifact** must have: SHA-256, byte count, capture timestamp (UTC), source URL, authoring body, capture method.
3. **No unverified claims** in `CITATION_INDEX.csv` — excerpt must match artifact content exactly.
4. **Press = leads only** — never primary evidence. Tag `PRESS_SECONDARY` or `PRESS_PRIMARY_WIRE`.

## Capture Workflow

1. **Queue** in `pipeline/historical_west_papua_capture_queue.csv` with `status=QUEUED`.
2. **Capture** using approved methods (archive visit, FOIA, declassification request, web archive, direct download). Record method in `capture_access`.
3. **Hash & Store** in `03_Evidentiary_Exhibits/Immutable_Ledger/` with `ID-WP-XXXX` filename.
4. **Register** in `CITATION_INDEX.csv` with all required fields.
5. **Pipeline** entry with `status=CAPTURED_PENDING_REVIEW`.
4. **Legal Review** → `VERIFIED` only with sign-off.

## Vector Updates

When adding evidence, update relevant vectors in `00_Master_Knowledge_Base/vector_matrix.csv`:
- Add `citation_id` to `evidence_citations` (semicolon-separated)
- Update `notes` with dated entry: ` | YYYY-MM-DD: <summary>`
- Update `status` if threshold met (e.g., `PRIMARY_EVIDENCE_CAPTURED`)

## Actor Updates

Add/update actors in `00_Master_Knowledge_Base/actors_registry.csv` with:
- `actor_id` (sequential `A-XX`)
- `source_citations` linking to `citation_id`s
- `verification_note` explaining role

## Git Discipline

- **Author/Committer:** `GlobalRestitutionAlliance <350351838+GlobalRestitutionAlliance@users.noreply.github.com>` only
- **LF line endings** on all text files
- **No binary blobs** >100MB without LFS (split per IAAAP precedent)
- **Pre-push:** `citation_audit` + `manifest_check` must PASS

## Prohibited

- Fabricated citations, archive refs, casualty figures, dates
- `VERIFIED` without legal sign-off
- Personal emails / non-GRA accounts
- Binary blobs in `Immutable_Ledger/` without hash registration

## Issue Reporting

Hash mismatch → immediate quarantine + `SECURITY.md` incident record.