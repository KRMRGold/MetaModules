# Code Reliability Index — Chess the Infinity, 2026-12-15

Rescoring the 12 task clusters from the 2026-12-15 MetaModules retrospective (Chess work through PR #46) with the repeatable check in `metamod/reliability.py`.

**Basis.** Adapted from Kavathekar et al., *Measuring the Mistakes: Evaluating Code Hallucinations in LLMs* (arXiv:2612.12651, accepted EACL 2027), which classifies code hallucinations as **mapping, naming, resource, and logic** (CodeHalu taxonomy) and combines executability, functional correctness, structural quality, and resource efficiency into a 0–100 severity score, lower better. Logic hallucinations dominated its results (up to 76.4% of failures; other types at most 20%), so logic is weighted heaviest here and always reported separately. This session-level adaptation converts recorded failure counts to transparent penalty points (each failure = half its category weight, capped at the weight); it is not the paper's benchmark formula. **Compliance evidence** is a MetaModules addition, not from the paper.

**Module loading was confirmed in 0/12 clusters.** Every cluster below is `unconfirmed`: no MetaModules files were confirmed loaded during the Chess work, so each cluster carries a compliance-evidence penalty. Unconfirmed loading is scored visibly, never assumed compliant.

**Headline:** mean severity **24.38/100**, mean reliability **75.62/100**. Logic hallucinations: **7** (reported separately). Category totals: logic 7, mapping 2, naming 1, resource 0, compliance_evidence 13.

| # | Cluster | Severity | Reliability | Logic | Mapping | Naming | Resource | Compliance | Loading |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| 01 | Initial inspection and fixes | 10 | 90 | 0 | 0 | 0 | 0 | 1 | unconfirmed |
| 02 | Playable node boards | 10 | 90 | 0 | 0 | 0 | 0 | 1 | unconfirmed |
| 03 | Target position and pin cleanup | 30 | 70 | 1 | 0 | 0 | 0 | 1 | unconfirmed |
| 04 | UI consistency pass | 30 | 70 | 1 | 0 | 0 | 0 | 1 | unconfirmed |
| 05 | PGN import/export, undo/redo, promote | 17.5 | 82.5 | 0 | 0 | 1 | 0 | 1 | unconfirmed |
| 06 | Milestone document update | 10 | 90 | 0 | 0 | 0 | 0 | 1 | unconfirmed |
| 07 | Cards and premove experimentation | 30 | 70 | 1 | 0 | 0 | 0 | 1 | unconfirmed |
| 08 | Removing Cards/Goal, keeping their useful parts | 10 | 90 | 0 | 0 | 0 | 0 | 1 | unconfirmed |
| 09 | Openings presets and check badges | 10 | 90 | 0 | 0 | 0 | 0 | 1 | unconfirmed |
| 10 | Deployment problems | 57.5 | 42.5 | 2 | 1 | 0 | 0 | 1 | unconfirmed |
| 11 | Favicon and README video | 57.5 | 42.5 | 2 | 1 | 0 | 0 | 1 | unconfirmed |
| 12 | Docs refresh and virtualization | 20 | 80 | 0 | 0 | 0 | 0 | 2 | unconfirmed |

## Evidence notes

- **01 Initial inspection and fixes** (severity 10): Tree-integrity, import repair, keyboard access; tests added. No recorded hallucination failures.
- **02 Playable node boards** (severity 10): Playable Tree nodes, orientation, sizing; deployed acceptance passed.
- **03 Target position and pin cleanup** (severity 30): Logic: focus buttons centered the context box instead of the node; fixed in the target work.
- **04 UI consistency pass** (severity 30): Logic: status text placement shifted buttons until reordered; reload zoom flash needed a fix.
- **05 PGN import/export, undo/redo, promote** (severity 17.5): Naming: preview text said '1 variations' until pluralization was fixed. Import/export logic verified live and by tests.
- **06 Milestone document update** (severity 10): Master 2.0 frozen to the then-current version; docs later went stale (counted in cluster 12).
- **07 Cards and premove experimentation** (severity 30): Logic: scroll-snap fought wheel scrolling in Cards until removed; card scroll position did not survive reload until fixed.
- **08 Removing Cards/Goal, keeping their useful parts** (severity 10): Premove queue, Replay, branch navigation, last-move arrows and MAIN LINE badge transplanted to Tree; no recorded failures.
- **09 Openings presets and check badges** (severity 10): Five opening trees verified importing; one shared CHECK/CHECKMATE badge component.
- **10 Deployment problems** (severity 57.5): Logic: stale service-worker cache served old builds; first deployment diagnosis (Pages lagging) was wrong. Mapping: parallel branches left version labels/cache at v1.49.1 while newer features were live.
- **11 Favicon and README video** (severity 57.5): Logic: favicon insertion produced a malformed service-worker URL so the worker never registered; acceptance missed reload persistence. Mapping: README video pointed at a file that was never in the repo.
- **12 Docs refresh and virtualization** (severity 20): Compliance: living docs had accumulated stale Card/Goal descriptions until this cleanup; virtualization and the favicon fix were bundled in one candidate (weaker isolation). Virtualization itself verified (511-node tree).

## Reading

Behavioral reliability was strong in most clusters (five at severity 10, which is exactly the unconfirmed-loading penalty and nothing else). The damage concentrates where the retrospective said it would: deployment problems and favicon/README (57.5 each) — stale-cache/version-identity logic failures, a wrong first diagnosis, a malformed service-worker URL, and acceptance that missed reload persistence. That matches the paper's pattern in miniature: when this session failed, it mostly failed on logic, not naming or resources. The uniform compliance penalty is the formal-compliance gap made numeric: strong behavior, no confirmed module loading, no start receipts.

Reproduce: `python -m metamod evaluate --reliability metamod/examples/chess-2026-12-15-reliability.json` (add `--json` for structured output; `--reliability-template` prints a blank record for a new session).
