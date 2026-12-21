# Source Discovery Log - West Papua / Papua

**Date:** 2026-12-21
**Status:** discovery only - nothing here has been downloaded, hashed, or registered as evidence.
**Cross-reference:** captured artifacts live in `CITATION_INDEX.csv` (28 entries: UN resolutions and reports, the New York Agreement, NSA Electronic Briefing Book 128, Nationaal Archief finding aids). This log records **new leads** not already captured there.

All leads are `PENDING_CAPTURE`. A lead becomes a citation only after capture, SHA-256 provenance, and review.

| Lead ID | Custodian / Publisher | Type | URL | Why it matters | Status |
|---|---|---|---|---|---|
| WP-DISC-0001 | Reagan Presidential Library | FOIA release | https://www.reaganlibrary.gov/public/2022-11/40-654-6282799-150-006-2022.pdf | WHORM subject file CO122 (Papua New Guinea), including a 1986 letter from Nicholaas Jouwe requesting US support for a putative West Papua government | `PENDING_CAPTURE` |
| WP-DISC-0002 | Associated Press | News lead | https://apnews.com/article/efceacca3aaa481db3b8df77353c6620 | Reports declassified 1960s State Department/Jakarta embassy cables (37 boxes) at NARA on the birth of the independence struggle | `PENDING_CAPTURE` |
| WP-DISC-0003 | Papuan Archive (West Papuan initiative) | Community documentation | http://papuanarchive.org | Documents human rights violations and aims to identify perpetrators | `PENDING_CAPTURE` |
| WP-DISC-0004 | United Liberation Movement for West Papua (ULMWP) | Movement documents | https://www.ulmwp.org/documents | Self-determination, historical documents, and rights claims published by the independence movement | `PENDING_CAPTURE` |
| WP-DISC-0005 | JPIC OFM Papua / WITNESS | NGO annual reports | https://blog.witness.org/2025/07/community-led-documentation-in-west-papua | `Memoria Passionis Di Papua` series documented by a local Franciscan justice office since 1999 | `PENDING_CAPTURE` |
| WP-DISC-0006 | International Center for Transitional Justice | NGO report | https://www.ictj.org/sites/default/files/ICTJ-IDN-Enough-Women_Papua-Report-2010.pdf | "Enough is Enough!" - joint documentation of violence against Papuan women, 1963-2009 | `PENDING_CAPTURE` |
| WP-DISC-0007 | Unrepresented Nations and Peoples Organization | NGO report | https://unpo.org/downloads/1282.pdf | Overview of the OPM's founding (March 1965, Manokwari) and self-determination claims | `PENDING_CAPTURE` |
| WP-DISC-0008 | University of Hawaii at Manoa Library | Web archive | https://archive-it.org/collections/2896 | Archive-It collection "Pacific - Papua and West Papua (Indonesia)", 35 archived sites since 2011 | `PENDING_CAPTURE` |
| WP-DISC-0009 | Stichting Papua Erfgoed (PACE) | Heritage collection | https://papuaerfgoed.org/nl/boeken_documenten | Dutch foundation cataloguing and digitising printed works on West Papua | `PENDING_CAPTURE` |
| WP-DISC-0010 | EngageMedia / fPcN interCultural | Documentary film | https://web.archive.org/web/20200414162934/http://www.engagemedia.org/Members/fPcN_interCultural/videos/Papua_Merdeka_Xvid_720x576-egmed.avi/view | "Papua Merdeka" (2003, 43 min), undercover footage from 1999-2001 plus historical footage | `PENDING_CAPTURE` |
| WP-DISC-0011 | Suara Papua | News archive | https://web.archive.org/web/20230801064453/https://suarapapua.com/2023/07/31/bapak-berjuang-untuk-papua-merdeka | Papuan-run news outlet, archived copy | `PENDING_CAPTURE` |
| WP-DISC-0012 | Yale Law School (via Wayback) | Academic report | http://web.archive.org/web/20060306060818/http://www.law.yale.edu/outside/html/Public_Affairs/426/westpapuahrights.pdf | Historical overview of abuses including the 1977 aerial bombardment and Wamena | `PENDING_CAPTURE` |
| WP-DISC-0013 | West Papua National Parliament | Movement archive | http://www.westpapuaparliament.org/actoffreechoice | John Saltford paper based on classified UN documents on the Act of Free Choice | `PENDING_CAPTURE` |
| WP-DISC-0014 | Republik Maluku Selatan (RMS) | Independence movement | https://www.republikmalukuselatan.nl/geschiedenis-van-de-rms | South Maluku independence movement history after the 1949 transfer of sovereignty | `PENDING_CAPTURE` |
| WP-DISC-0015 | Asian Studies journal (Tandfonline) | Peer-reviewed article | https://www.tandfonline.com/doi/full/10.1080/03086534.2025.2500357 | Analysis of Papuan petitions to the UN (1968-1969) as an archive of decolonisation | `PENDING_CAPTURE` |

## Provenance policy for lead classes

- **Social media (Reddit, Bluesky, X/Twitter):** not captured in this pass. Accepted only as Class C leads: a permalink must be archived and every claim independently corroborated before entering `CITATION_INDEX.csv`.
- **Shadow libraries (Anna's Archive, Library Genesis, etc.):** locate-only. A title found there must be obtained lawfully before capture; the shadow copy is not used as provenance or registered as an artifact.
- **Wayback Machine:** the sidecar must record both the original URL and the capture timestamp (`captured_at` = archive timestamp), plus the archive URL.
- **Community and movement sources (ULMWP, Papuan Archive):** party accounts. Record as attributed claims, not as adjudicated findings.

## Next actions

1. Capture leads in priority order (NARA cable boxes and Reagan FOIA first - government records).
2. Register each capture in `CITATION_INDEX.csv` with SHA-256, sidecar, and `PENDING_LEGAL_REVIEW`.
3. Fold captured leads into the vector index on the next rebuild.
