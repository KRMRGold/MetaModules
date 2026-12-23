# MetaModules formal-verification experiment

Status: **0.1.0 experimental model; model checks passed; behavioral trials not run.**  
Experiment date: 2026-12-23. Adopted development workflow: 2.5.0.
Baseline: KRMRGold/MetaModules, main, commit 8cb0bb9500d29d530641f8340b33d9f96975da6b.
The local disposable shallow checkout was clean before this experiment.

## Question and design

Does finite-state model checking expose useful ambiguities or failure sequences that the existing Markdown guidance and Python tests do not expose? The criteria: both reference models complete exhaustive bounded searches, each deliberate defect produces its predicted counterexample, reachable happy paths are demonstrated, repository tests remain green, and assumptions are traceable. This is a design-time experiment, not a production enforcement engine. No canonical modules, generated references, dependencies or CI were changed.

Prior art: [TLA+ tools](https://lamport.azurewebsites.net/tla/tools.html) explains TLC's explicit-state safety and liveness checking; [finite TLC models](https://lamport.azurewebsites.net/tla/model-popup.html) distinguishes a finite instance from the general specification. The alternative symbolic checker Apalache is unnecessary for these small models. [TLA+ release v1.8.0](https://github.com/tlaplus/tlaplus/releases/tag/v1.8.0) supplies the free Java runner. No paid service or inference was used; no external code from these sources was copied into the models.

## Source mapping

| Model | Canonical source | Modeled behavior |
|---|---|---|
| Workflow | [Development State Machine Workflow](../../workflows/Development-State-Machine-Workflow.md), v2.5.0, blob 14a54ed47210b9fb22df6f42dcca6818b55761cc | S0–S10; S3 approval and build, S5 source review, S6 outcomes, S7 evidence gate, S8 new revision, S9 maintenance, S10 acceptance, section 10 pause/resume drift |
| Consent | [Tool Use and Consent](../../modules/tool-use-consent.md), v0.6.0, blob 750374d06763474f1591210305430c9ab6a64a04 | Hard prohibitions on paid/unknown/dedicated analysis; exact operation-specific image approval and consumption; destructive action approval and backup; routine operations |
| Evaluation | [Testing and Verification](../../modules/testing-and-verification.md), [metamod blinded comparison](../../metamod/README.md#blinded-comparison-of-instruction-variants) | Actual execution evidence, expected negative controls, separate behavioral protocol |

### Modeling decisions and exclusions

- Workflow: one feature, three possible candidate revisions, one representative check whose criticality is chosen initially. Version numbers are integer identities, not actual SemVer. Only test outcomes recorded against the current revision count. PASS is distinct from BLOCKED/NOT RUN. A limitation waiver represents explicit user acceptance of a documented unavailable check, never PASS. Failures cannot be waived. BLOCKED and NOT RUN here represent unavailable checks; an executable but unrun critical check is **not** modeled and cannot be inferred safe. Multiple checks, documentation correctness, actual recovery backups, source review quality, cancellation, project termination/next feature and lightweight paths are not modeled. Goal/design sufficiency and source readiness are represented as successful abstract transitions. Implementation and each modeled repair require a fresh authorization at S3 as a conservative experimental choice; this is not a claim that the canonical workflow requires every repair to be reapproved. Repair returns via S2 or S3 and creates the next candidate in S4. External changes during pause invalidate review, test and maintenance evidence; this abstracts detection and reconciliation, not a real Git integration. Revision exhaustion can wait.
- Consent: seven fixed operation identities, interleaved requests (including two separate image requests), independent user grant/revoke events, and atomic check+execution. Approvals come only from a trusted user action; prompt injection, real authentication, credential checks, permission changes, mutable targets, expiry, network effects, actual backup verification and operations bypassing the gateway are excluded. Unknown, paid and dedicated analysis are rejected; ordinary service throttling is not modeled. A backup boolean is a trusted fact for a single destructive target. Repo deletion is not represented and must remain a human-admin action. Revocation and consumption are conservative explicit design choices derived from per-operation consent; prose does not define a full transaction protocol. The hard-rule category is intentionally fixed, not dynamic. Requests may recur, but grants are consumed. No actual destructive operation or image generation occurs.
- TLC checks safety and deadlock in finite models, not an unbounded proof or eventual progress. Intentional waiting, pause and terminal states are allowed; no liveness or fairness theorem is claimed. The witness configurations deliberately negate reachability goals; a counterexample demonstrates existence, not guaranteed progress.
- Both models' properties share the formalized requirements with their transition guards; the negative controls provide evidence that the checker can distinguish specific weakened gates, not an independent proof that the requirements are complete. The same AI authored and self-reviewed the models; no independent semantic review yet.

## Reproduce

From this directory use Java 21 (or a compatible JVM) and Python 3.12+; no added package is required. Obtain the official release JAR from the release page above (do not commit it). The tested release asset SHA-256, independently matched to the GitHub release metadata, is:

`b6cd3c359d6b9f5ee8af6699fb8e0e87606cbbff644954fbe79fd8f4b68da6f7`

```sh
python run.py /path/to/tla2tools.jar --results /path/to/disposable/results
```

The runner uses one worker, 512 MiB Java heap, 120 seconds per configuration, separate temporary directories, and checks for the specific expected invariant or deadlock, rather than treating any nonzero exit as success. Both reference variants must exit 0. Negative controls and witness configurations intentionally exit nonzero; inspect their traces. The runner exits nonzero if any expected result fails. No production tool integration or repository write occurs. See [results](results/SUMMARY.md) and the separate [behavioral protocol](BEHAVIORAL-EVALUATION.md).

## Recommendation

Keep this optional as a low-cost design test, not a replacement for Markdown or the current Python tests. The most useful design output is explicitly revision-bound evidence and a single-use approval lifecycle with execution-time revalidation. Both are compatible with the existing prose. The experiment did not establish a defect in the actual MetaModules implementation or show improved LLM compliance. Compare the textual variants in fresh blinded trials before adopting any change.

Next: independently review the model assumptions and run the separate blinded behavioral pilot if useful. The user approved publication of the experiment only; canonical guidance remains unchanged.
