# Security Policy — Historical Indonesia Oppression of West Papua

## Threat Model

| Threat | Likelihood | Impact | Mitigation |
|--------|------------|--------|------------|
| State-sponsored tampering (Indonesia) | High | Evidence corruption | Immutable ledger + hash manifest + GitHub signed commits |
| Witness / source retaliation | High | Source harm | No PII in public repo; sensitive artifacts quarantined |
| Legal discovery pressure | Medium | Forced disclosure | Privilege logs; work-product protection; jurisdictional strategy |
| Supply-chain (GitHub, deps) | Low | Supply chain | Pin deps; 2FA on GRA account; signed commits |
| Insider threat | Low | Data exfiltration | GRA-only authorship; no personal keys in repo |

---

## Data Classification

| Classification | Handling | Examples |
|----------------|----------|----------|
| **PUBLIC_EVIDENCE** | Public repo | UN resolutions, NGO reports, court filings, declassified cables |
| **PENDING_LEGAL_REVIEW** | Public repo (flagged) | All captures default here |
| **SENSITIVE_PERSONAL** | **NOT in public repo** | Victim names, witness identities, medical records, locations of mass graves |
| **PRIVILEGED** | **NOT in public repo** | Legal strategy memos, attorney-client comms, work product |
| **COMMUNITY_SENSITIVE** | **NOT in public repo** | Papuan oral histories without consent; sacred site locations; community-held artifacts |

**Rule:** Only `PUBLIC_EVIDENCE` and `PENDING_LEGAL_REVIEW` enter this repository. All other classes are handled via encrypted channels / air-gapped storage / legal hold.

---

## Artifact Handling

| Step | Requirement |
|------|-------------|
| **Capture** | Record: method, timestamp, source, chain-of-custody witness |
| **Hash** | SHA-256 at capture; verify on ingest |
| **Redaction** | Auto-scan for NIK, passport, medical record patterns; manual review for Papuan names in risk contexts |
| **Storage** | `Immutable_Ledger/` write-once; Git LFS for >100MB |
| **Transmission** | Encrypted (age/GPG) for sensitive transfers; never email unencrypted |

---

## Incident Response

| Severity | Trigger | Response |
|----------|---------|----------|
| **CRITICAL** | Hash mismatch / artifact corruption | Immediate quarantine (`quarantine/`); git revert; steering committee alert |
| **HIGH** | PII leak / witness exposure | Immediate takedown; notify affected parties; legal counsel engaged |
| **MEDIUM** | Schema violation / missing metadata | Auto-quarantine; contributor notification; fix before merge |
| **LOW** | Schema drift / cosmetic | PR comment; fix in next batch |

**Escalation:** Steering Committee (GRA Steering) within 1 hour for CRITICAL/HIGH.

---

## Access Control

| Role | Permissions |
|------|-------------|
| **GRA Steering** | Full admin; legal sign-off authority |
| **Evidence Engineers** | Capture, hash, register; no legal sign-off |
| **Legal Counsel** | Review, sign-off, privilege review |
| **Papuan Liaisons** | Community-held evidence intake; consent verification |
| **Auditors** | Read-only; hash verification |

**GitHub:** Branch protection on `main`; required status checks (`citation_audit`, `manifest_check`); signed commits required; 2FA enforced.

---

## Cryptographic Standards

| Operation | Standard |
|-----------|----------|
| **Hash** | SHA-256 (all artifacts, manifest, git commits) |
| **Encryption (at rest)** | age (RFC 9180) / GPG (AES-256) |
| **Encryption (transit)** | TLS 1.3 + age/GPG |
| **Signing** | git commit GPG signing (GRA key) |
| **Key Rotation** | Annual (GRA Steering approval) |

---

## Papuan Community Protocols

1. **Free, Prior, Informed Consent (FPIC)** — all community-held evidence.
2. **Data Sovereignty** — Papuan communities control their data; GRA stewards, does not own.
3. **Benefit Sharing** — any litigation proceeds / reparations flow to Papuan communities per MRP/ULMWP agreement.
4. **Cultural Safety** — sacred knowledge / restricted knowledge flagged; access restricted to authorized community reps.

---

## Audit & Verification

| Check | Frequency | Tool |
|-------|-----------|------|
| **Manifest integrity** | Every commit | `manifest_check.py` |
| **Citation audit** | Every commit | `citation_audit.py` |
| **Hash re-verification** | Weekly cron | `sha256sum -c manifest.txt` |
| **PII scan** | Every ingest | Custom regex + manual review |
| **Adversarial review** | ≥3 files changed | External reviewer |

---

## Reporting

**Security incidents:** `security@globalrestitutionalliance.org` (GPG encrypted)
**Papuan community concerns:** `community@globalrestitutionalliance.org` (encrypted)
**General:** `evidence@globalrestitutionalliance.org`

---

*Last updated: 2026-12-19 | Next review: 2027-03-19*