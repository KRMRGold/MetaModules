# Model-checking results

Candidate 0.1.0, 2026-12-23; main baseline 8cb0bb9500d29d530641f8340b33d9f96975da6b. Python 3.12.16, OpenJDK 21.0.13.1, Linux disposable workspace, official v1.8.0 release asset (SHA-256 in README; TLC identified itself as 2026.12.16.022133 rev 7c00e6c). One worker; 512 MiB Java heap; bounded model checking with deadlock checking enabled. Actual command: `python run.py /tmp/mm-tools/tla2tools.jar --results results`. See raw logs next to this summary.

| Configuration | Expected result | Actual exit | Distinct states seen | Result |
|---|---|---:|---:|---|
| development/none | No violation | 0 | 604 | PASS |
| development/stale | AcceptanceEvidence | 12 | 115 | PASS (fault detected) |
| development/blocked | AcceptanceEvidence | 12 | 60 | PASS (fault detected) |
| development/skip_auth | BuildAuthorized | 12 | 16 | PASS (fault detected) |
| development/skip_review | ReviewBeforeTest | 12 | 23 | PASS (fault detected) |
| development/deadlock | Deadlock | 11 | 14 | PASS (fault detected) |
| development/reachable | NoAcceptedState violated | 12 | 105 | PASS (witness) |
| consent/none | No violation | 0 | 62,400 | PASS |
| consent/cached | SafeExecution | 12 | 448 | PASS (fault detected) |
| consent/cross_scope | SafeExecution | 12 | 226 | PASS (fault detected) |
| consent/forbidden | SafeExecution | 12 | 30 | PASS (fault detected) |
| consent/replay | ApprovalOwnedByPending | 12 | 70 | PASS (fault detected) |
| consent/backup | SafeExecution | 12 | 139 | PASS (fault detected) |
| consent/reachable | NoExecution violated | 12 | 40 | PASS (witness) |

Both correct configurations exhausted their finite queues (1,070 and 587,681 generated states including duplicates; 604 and 62,400 distinct). Negative controls terminate early at the first violation, so these counts are not exhaustive. Total 14 expected outcomes: 2 clean, 10 deliberate faults, 2 reachability witnesses.

## Counterexample summaries (actual TLC traces)

- Stale revision: tests pass for revision 1, gate grants S9, then pause and external drift to revision 2 while review/test remain 1; acceptance evidence becomes invalid.
- Critical blocked check: critical check BLOCKED, no waiver, defective gate advances to S9.
- Skipped authorization: S3 builds without user approval.
- Skipped review: candidate jumps S4 to S6 before review.
- Deadlock: S3 authorization and pause disabled, no next action enabled.
- Cached approval: request image A, grant A, prepare A, revoke A, execute A anyway.
- Cross-scope: request A, approve A, request B, execute B without B approval.
- Hard prohibition bypass: request paid tool, execute it.
- Reuse: image A executed but grant A remains after pending request removed. The trace detects the stale-grant precondition for possible replay, not an actual second execution.
- Missing backup: request destructive operation, grant, execute with backup false.
- Witnesses: S10 reached; routine tool execution reached (see logs).

During development, the initial consent mutant runs returned TLC incomplete-successor errors rather than the expected counterexamples. A Boolean assignment had lacked parentheses around its disjunction; TLC interpreted it as alternative actions and left the violation flag undefined. This was a defect in the experimental model, not MetaModules. The corrected candidate reran all cases; only the final valid counterexamples count.

## Comparison with the existing suite

Baseline command `python -m unittest discover -s tests -v`: 70 tests, PASS. Candidate regression rerun is recorded below. Existing CI runs repository validation, reference freshness and Python tests. Inspected test_evaluation.py (classification of observed evidence, unknowns, critical requirements, consent retrieval; self-report insufficient), test_comparison.py (matched variants, evidence uncertainty, critical regressions; metric comparisons), test_verification_templates.py (read-only/manual CI template constraints), and test_validate_repository.py (structure and link correctness). These tests validate tooling and evidence records, not exhaustive execution of conversational stages or a runtime permission gateway. The experiment covers interleavings of abstract review, test, pause, scope and grant/revoke events; it does not replace those unit tests.

The canonical prose already requires candidate-specific evidence, separate image consent, backup verification, and critical-check handling. The counterexamples show what happens if the modeled safeguards are removed; they are not evidence those safeguards are absent in the real framework. The practical new insight is the need to represent revision and consent scope as state, not simply booleans. The S8 diagram returns through S4 for implementation repairs while the state description/requirements refer to S5 after corrected candidates; modeling this exposes a representation choice, not a confirmed defect. Clarify this only if it causes observed ambiguity during behavioral trials.

Potential follow-up: add an independent plain Python test of known counterexample traces, then compare mutation detection and maintenance burden against TLC. Current experiment did not compare against a newly written deterministic gateway; cannot conclude TLC has a unique advantage over exhaustive conventional testing for these small models.

Self-review scope: inspected both models, configurations and trace outputs. Independent reviewer and real gateway/refinement checking NOT RUN; no behavioral trials. Runtime access: local JVM only; no paid services or external data beyond public dependency download/metadata and repository retrieval. Disposable workspace, no actual permissions or external actions modeled. Network/filesystem isolation beyond the managed environment not independently verified. No changes to canonical sources or CI; no commits or push during the experiment run.


## Final regression receipt

- Baseline Python suite: 70 tests, 5.164 s, PASS.
- Candidate Python suite: 70 tests, 5.736 s, PASS. Command: `python -m unittest discover -s tests -v`.
- Candidate repository validation: PASS (`python scripts/validate_repository.py`).
- Candidate generated-reference freshness: PASS (`python scripts/build_reference.py --check`).
- Source check: `git diff --exit-code -- . ':!experiments'` exit 0; only newly created experiment files are untracked. Existing branch main, unchanged HEAD 8cb0bb9500d29d530641f8340b33d9f96975da6b.
- At the time of these tests, no commit had been authorized or created and the remote repository was unchanged. Publication of the experiment only was subsequently approved.
