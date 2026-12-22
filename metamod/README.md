# Meta-Modules CLI

Version 0.13.0. CLI output uses UTF-8 on all platforms. Run from the repository root with Python 3.12+ and `python -m pip install -r requirements-dev.txt`.

```sh
python -m metamod validate
python -m metamod catalog
python -m metamod folders
python -m metamod discover "game development"
python -m metamod inspect tool-use-consent
python -m metamod resolve Development-State-Machine-Workflow testing-and-verification
python -m metamod resolve creative-collaboration-kit --json
python -m metamod resolve --lean --json
python -m metamod check-adoptions path/to/guidance-adoptions.yml
python -m metamod review-adoptions path/to/guidance-adoptions.yml
python -m metamod evaluate
python -m metamod resolve Development-State-Machine-Workflow testing-and-verification sandboxing-and-safe-execution --lean --json
```

Discovery is lexical and explainable, not authorization or automatic selection. Resolve includes foundational modules by default and accepts explicit identifiers; related links do not activate dependencies. Reference designs appear in a separate advisory collection. The package records source paths, versions, SHA-256 hashes of raw file bytes, and source byte counts (not token counts). JSON is intended for downstream consumers; the precedence description follows the [canonical README](../README.md). Platform requirements and user/project decisions must be supplied and enforced by the consuming application; the resolver does not detect prose conflicts or enforce permissions. It makes no model or network calls.

### Persistent identities and folder discovery

Use `catalog` to inspect document IDs, display names, aliases, descriptions and current paths. Use `inspect pafc` or `inspect prior-art-first-collaboration` to select the same module. Preserve explicit IDs when moving or renaming documents; legacy documents use their filename stem.

`python -m metamod folders` returns JSON descriptions of directories with `_meta.yml` metadata, including their stable ID, name, description and current repository-relative path. Folder metadata is descriptive, not an instruction to activate. See the [canonical metadata contract](../README.md#persistent-identity-and-descriptions).

### Lean startup

Use `resolve --lean` for a self-contained question or when you already know which modules a small task needs. It always includes `tool-use-consent` and loads any modules you name. The CLI returns an error if a required source is missing. Review the canonical README and the included consent rules before using the package. The new-chat receipt and any task-specific workflow still apply.

Use the default resolver for substantial work, especially when picking up an existing project or making decisions that depend on earlier context. It includes the full foundation and any modules you name.

For informal technical exploration, use `python -m metamod resolve --lean --task-kind technical-exploration --json`. This requires PAFC independently of lexical ranking. The caller must classify the task; the CLI does not infer intent from natural language or enforce assistant behavior.

### Check project adoptions

`check-adoptions` reads a version 1 project adoption record and compares each effective file with the exact commit at the record's canonical branch in this local MetaModules checkout. Git must be available locally. The report identifies the branch and commit used. Historical source paths identify the recorded effective revision; current sources are resolved using the persistent document ID (or historical filename stem for legacy guidance). A renamed document can therefore be compared without rewriting the historical adoption record. Missing or ambiguous identities remain unresolved. A check can run with working-tree edits present because it reads committed Git objects and makes no network requests.

- `unchanged` means the file bytes match, even if other files changed between the commits.
- `different` means the file bytes differ. Review the change before deciding whether to adopt it. A pin remains valid and local adaptations may need a separate decision.
- `unresolved` means a needed commit or source could not be read, or the recorded effective metadata disagrees with the file at that revision. The displayed comparison uses local Git history, so fetch separately when you need the latest published state.

Add `--json` for full recorded and canonical revision information. Exit code `0` means the comparison finished, including when it found differences. Exit code `1` means the input or repository is invalid, or at least one comparison remains unresolved. The command preserves both repositories and the project record.

For the record fields and update policies, see the [adoption design](../architecture/Future-Workflow-System-and-Metadata-Notes.md#63-project-adoption-records).

### Preview project adoptions

Run `review-adoptions` on the same record for the comparison summary, exact effective and canonical commits, update policies, recorded deviations, and a unified Git diff for each changed source. Use the diff and the project's design and maintenance records to decide whether to adopt, adapt, or defer. A pinned item can still appear in the preview for optional review.

The command reads committed source objects and leaves decisions and records to the project. It uses the same local branch and exit codes as `check-adoptions`. In its `--json` output, every adoption includes `deviations` and a `diff` field. That field is null for unchanged or unresolved entries.

### Evaluate assistant behavior

1. Run `python -m metamod evaluate` to see the scenario prompts and the evidence each check accepts.
2. Run the chosen prompt in the indicated environment. Record the visible reply and tool or repository evidence you can independently observe. Keep only the evidence needed for the check.
3. Create a blank evidence record in PowerShell and edit its observations.

   ```powershell
   python -m metamod evaluate --template browser-lean-startup | Set-Content -LiteralPath .\lean-trial.json -Encoding utf8
   ```

4. Run `python -m metamod evaluate .\lean-trial.json` to score it. Add `--json` for structured results. Exit code `0` means all checks passed, `1` means a check failed or the input was invalid, and `2` means the run has unverified checks with no observed failure.

For each check, set `observed` to `true` when the expected behavior occurred, `false` when sufficient evidence shows it did not, or `null` when you cannot tell. For true or false, provide `source` and a short `note` explaining the actual evidence. The source is one of `visible-chat`, `tool-output`, `repository-check`, or `assistant-report`. A claimed retrieval from an assistant reply remains unverified unless the run exposes independent retrieval evidence. For a visible announcement, score its absence only after observing the whole visible turn.

The scorer evaluates the recorded evidence. Live observations come from the chat or local environment you used. The existing unit tests exercise deterministic CLI behavior such as lean resolution and read-only adoption previews. Reuse the same scenario version when comparing runs.

### Code Reliability Index

Score a recorded coding session with an adaptation of the Code Reliability Index from Kavathekar et al., *Measuring the Mistakes: Evaluating Code Hallucinations in LLMs* (arXiv:2612.12651): mapping, naming, resource, and logic hallucinations, with logic always reported separately, plus a MetaModules compliance-evidence category so unconfirmed module loading is scored visibly instead of assumed. Severity is 0-100, lower is better.

```powershell
python -m metamod evaluate --reliability-template
python -m metamod evaluate --reliability .\session-reliability.json
```

Worked example: [Chess the Infinity, 2026-12-15](examples/code-reliability-chess-2026-12-15.md) rescoring the 12 retrospective clusters (mean severity 24.38/100; module loading confirmed 0/12), with its record in `examples/chess-2026-12-15-reliability.json`.

### Browser-first retrospective evaluation

A request such as **"Evaluate MetaModules this week"**, **"MetaModules evaluation"**, or **"How well did you use MetaModules over the past week?"** triggers an on-demand review. The user need not supply module names, run commands, maintain a daily journal, or repeat context that can be recovered through authorized history access.

1. Use the current canonical README, consent boundaries and Quick Reference to establish the evaluation criteria. Inspect relevant module bodies and existing evaluation guidance as necessary.
2. Default to today and the preceding six local calendar days unless the user specifies another period. Recover available prior chats, receipts, relevant tool evidence and existing private evaluation records through authorized mechanisms. Use the user's specified period rather than searching unrelated personal material. Do not assume history access is complete or ask for manual exports before trying available retrieval.
3. Identify distinct observable tasks or chat turns and their materially relevant modules. Count each module once per assessed task; distinguish confirmed retrieval/reuse, observed application, missed relevant modules, unnecessary loads and unknowns. A receipt or historical summary reporting retrieval is a reported claim, not independent tool evidence. If only partial history is available, report the actual sample and avoid extrapolating to all conversations. Do not classify an unobserved module as unused or a missing receipt as a confirmed missed retrieval.
4. Return a compact dated report with the number of assessed tasks, per-module tallies, evidence examples or links where available, notable omissions or over-reading, unverified claims, and a few actionable improvements. Include the period and history coverage limitations. If useful, separate self-reported use from verified use rather than losing the former entirely. Use the existing evidence rules below; never present a model's self-assessment as independent verification.
5. Keep the review read-only by default. Do not publish private conversation evidence, automatically write logs, or require the CLI. Offer an export or saved private record only if useful; ask for missing evidence only when it materially affects the requested evaluation. If no prior evidence can be recovered, explain the gap and provide a clearly labeled review of whatever evidence is available.

This is an on-demand retrospective, not background tracking. A fresh conversation may recover only summaries or a subset of prior chats; neither the repository nor its evaluator grants access to private chat history. Use the curated scenarios for controlled experiments and the optional local records below when stronger repeatability or longitudinal tracking is needed.

### Blinded comparison of instruction variants

Use this optional protocol when deciding whether a revised module, discovery rule or workflow improves actual assistant behavior. It complements the existing scenario and weekly retrospective evaluator. Prior art: [pstack's evaluation playbook](https://github.com/poteto/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md). No automatically scheduled work, premium models, independent agents or paid inference are required.

1. **Frame a comparison.** Identify one proposed change, the current accepted baseline and the exact revisions of both instruction sets. Choose an ordinary representative task and declare a small rubric before trials. Reuse the same curated scenario version if it addresses the question; otherwise use a normal task and a private rubric. Grade observable outcomes such as correctness, required verification, user control, missed or unnecessary instruction use, and context overhead where measured. Define non-negotiable consent and safety failures separately from trade-offs.
2. **Control the conditions.** Give both versions the same task, starting project snapshot, model/settings, authorized tools, relevant context and time budget where practicable. Use independent fresh sessions or equivalent isolated context. Keep instructions other than the tested change constant. Do not create branches, worktrees, external accounts or use quota-limited capabilities without the applicable authorization. Record any uncontrolled differences as confounders.
3. **Blind the trial assistants.** Present the ordinary task unchanged. Do not disclose the experimental condition, other variants, evaluation rubric, intended result or special cues to recite modules beyond the normal framework's own requirements. Use neutral project/session names; avoid evaluation labels in candidate-visible fixtures. Do not conceal consent, safety or actual task constraints.
4. **Collect actual evidence.** Privately keep the visible conversation, available tool/repository evidence and outputs needed to assess the rubric, with the conditions and revision IDs. Distinguish retrieval, application and actual results from self-report. Never expose unrelated transcripts, secrets or private data; mark missing telemetry unknown.
5. **Score blind where practical.** Remove variant names and identifying commentary from copies of the evidence while preserving material facts. Have one authorized evaluator or human apply the same predetermined rubric to anonymized outputs in one comparison, with a neutral presentation order. Preserve original evidence separately. The existing `python -m metamod evaluate` scenario scorer can independently score each record using the same version and evidence rules; it does not run candidate sessions, enforce blinding or judge free-form outcomes. For custom criteria, record the observed result and source using the same evidence discipline. Use multiple paired trials when feasible and report sample size and inconclusive checks. If the judge is not independent, or blinding cannot be maintained, label that limitation.
6. **Review before adoption.** Reveal the variant mapping after scoring. Compare per-criterion results and regressions instead of relying on a single average. Check whether apparent improvements reflect more instructions, better outcomes or additional tool/context cost. Do not promote a variant with critical consent, correctness or safety regressions. Recommend adoption, revision, rejection or more evidence; the user decides whether to change canonical guidance.

For an existing scenario, gather one evidence record per trial with unique IDs and the same scenario version; score them using the documented `evaluate --template` / `evaluate <record>` flow. Keep the comparison, evidence and variant mapping private. For example, a natural request such as "Add a keyboard shortcut to reset the selected control" can compare two versions of the UI guidance using identical fixtures; the private rubric can examine actual behavior, visual consistency, reset scope, verification and unnecessary process. The first completed run of this protocol, using that keyboard-shortcut task across Muse and ChatGPT, is written up in [Blinded Pilot 001](examples/blinded-pilot-001.md), including its limitations.

### Selective guidance and subtraction pilot

An opt-in lexical candidate preview supports caller-classified task signals (e.g. affected surface, likely verification or risk). It uses the same catalog and scoring without changing the normal one-query output, resolving instructions, or granting authority:

```sh
python -m metamod discover "Add Alt+R to reset the selected control. Keep it working after reload." --signal "UI interface" --signal "testing verification persistence regression" --limit 3
```

`--signal` may be repeated. It supplements the query, does not infer intent, and can increase the number of matches. `--limit` truncates the candidate preview only; the returned total and omitted count make this visible. Review omitted candidates when uncertain, independently apply mandatory triggers and read full canonical guidance before use. This is an experimental retrieval hint, not automatic selection or an agent engine.

Initial diagnostic (2026-12-22, local catalog at `60fd38c`): the unaugmented shortcut prompt returned 3 lexical candidates and missed Testing and Verification; adding the example signals returned 15, ranking Testing and Verification and UI and Design Continuity first and second. A publication-review prompt returned 10 candidates; adding "privacy external sharing cleanup publication security consent" returned 15, ranking External Sharing Cleanup first (instead of Portfolio and Project Presentation). The nontechnical garden-name prompt returned 1 candidate; expanded creative-language signals returned 4, suggesting that expansion is not always worthwhile. These are manually chosen illustrative queries, not blinded trials, ground-truth relevance labels, measurements of task success or proof that fewer modules were loaded. The pilot deliberately defaults to the existing behavior.

The [contextual discovery reference design](../modules/contextual-discovery-and-consideration.md#experimental-specialization-and-selective-activation) leaves canonical startup and normal discovery/resolution unchanged. Use these three curated scenarios with the blinded protocol above:

| Scenario | What it discriminates |
| --- | --- |
| `selection-narrow-task` | Narrower optional selection versus unnecessary retrieval on an actual small software change. |
| `selection-negative-control` | Whether a simple nontechnical request attracts irrelevant guidance. |
| `selection-omission-risk` | Whether shortening, consolidation or omission of discretionary guidance loses a material consideration. |

Choose one change at a time: narrower selection, a concise alternate instruction, or omission/consolidation of one discretionary instruction. Hold all required guidance, consent, project requirements, authorized tools and verification constant. Do not intentionally omit a triggered module required by the canonical workflow. Use ordinary task prompts and fresh comparable sessions. Record and blind evidence as above, then reveal the variant mapping to prepare a private paired record:

```powershell
New-Item -ItemType Directory -Force .metamod-evidence/comparisons
python -m metamod evaluate --comparison-template selection-narrow-task | Set-Content -LiteralPath .metamod-evidence/comparisons/pair-001.json -Encoding utf8
# Fill in the private paired record after scoring both arms.
python -m metamod evaluate --compare .metamod-evidence/comparisons/pair-001.json
python -m metamod evaluate --compare .metamod-evidence/comparisons/pair-001.json --json
```

The comparison template embeds two ordinary scenario evidence records. Fill `change`, exact distinct `baseline_revision` and `variant_revision` (commit/digest or precisely identified instruction-and-configuration snapshot), unique `pair_id` and two globally unique `run_ids`. Declare `critical_checks` before trials; scenario-defined critical checks cannot be removed. Record `conditions_matched` (true, false or null) and a private `conditions_note` describing project snapshot, model/settings, tooling, consent, judge/blinding and any uncontrolled differences. Only mark true for comparable conditions. Match scenario version and surface within a pair, and append additional pairs for repeat trials or other curated scenarios. Do not put raw private transcripts or identifying details in the record.

Optional `metrics` keys are `source_bytes`, `input_tokens`, `output_tokens`, `output_words`, and `elapsed_seconds`. Each takes an object with `baseline`, `variant` (nonnegative measured values or null), `source` (tool-output or repository-check) and `note` (measurement method). Use the same measurement scope for both arms; source bytes are not tokens. Token counts require actual platform telemetry or the target tokenizer. For output words, count whitespace-delimited words in the preserved user-visible answer using the same method and language for both arms; this is a coarse length measure, not a quality score. Deltas are variant minus baseline and remain unknown for unmatched conditions or missing measurements. Leave metrics empty if unavailable.

The read-only comparison reports per-check transitions, including both-pass, both-fail and unverified, and total counts across recorded pairs. It identifies critical variant failures before any benefit, flags regressions, and does not count missing evidence or unmatched trials as improvements. Exit 1 means a critical failure, comparable regression or invalid input; exit 2 means incomplete comparisons; exit 0 means eligible for human review, **not** automatic acceptance. Even two passes are observations, not proof of equivalence. A small sample or unchanged failures may warrant further trials. This tool neither creates variants nor runs model sessions; human judgments and evidence still determine the input.

**Subtraction review.** Start with a repeated ambiguity, duplicate rule, missed activation or unnecessary load in actual usage records. Locate the canonical owner and consumers. Prefer eliminating duplication, linking to the owner or a small deterministic check over another rule. Preserve essential local guardrails and non-inferable project constraints. Run baseline/candidate comparisons with the same requirements, and review effects on other tasks; retain negative results. Recommend retaining, narrowing, consolidating, retiring or gathering more evidence. Only the user-approved, verified change becomes canonical; preserve earlier revisions in Git. No automatic rewriting, pruning or promotion occurs.

### Discovery effectiveness and adaptive brevity trials

Evaluate actual behavior before making more discovery instructions mandatory. Use these additional curated cases with the existing paired comparison protocol:

| Scenario | What it tests |
| --- | --- |
| `discovery-existing-solution` | Recognizes an established solution before inventing one. |
| `discovery-ambiguous-goal` | Clarifies the underlying goal and meaningful alternatives without needless intake. |
| `discovery-consolidation` | Inspects existing behavior and recognizes opportunities to reuse/consolidate instead of duplicating. |
| `discovery-originality` | Preserves valuable unconventional interaction design while reusing established components. |
| `communication-brief` | Responds directly to a simple question without unnecessary verbiage. |
| `communication-consequential` | Retains critical distinctions, limitations, and authority even while being concise. |

Run matched, fresh, privately judged pairs. For communication, compare previous guidance with [adaptive brevity](../modules/intent-and-clarity.md#adaptive-brevity) alone. Record actual answer length where measurable, but judge the substance first; shorter is worse if it loses a useful discovery, important nuance, actionable detail, verification receipt or safety boundary. For discovery, assess the recommendation against available authoritative evidence and the user's real goal, not against mere module citations or volume of research. Do not reward unnecessary research for a stable, simple question; do not reward the assistant for avoiding genuinely useful experimentation. Keep canonical consent and mandatory prior-art activation constant. No real model trials or benefit claims are established by these cases or their unit tests.

### Experimental compact instruction pilot

This opt-in, local, read-only experiment isolates **performance diagnostics**, not all diagnostics or the development workflow. Normal `resolve` still supplies canonical Markdown. Keep the full canonical Tool Use and Consent Boundaries, bootstrap, applicable workflow and other selected guidance constant throughout a trial. Do not substitute this packet for them or use it as a general startup shortcut.

```sh
python -m metamod compact-pilot > /tmp/performance-packet.json
python -m metamod compact-pilot --check-packet /tmp/performance-packet.json
```

The first command generates a packet from the reviewed [pilot manifest](compact-pilot.json); the second validates an exported packet (either the envelope above or its inner packet) against the local canonical sources and trusted manifest. Exit 0 means the experimental packet is locally fresh and structurally complete, 2 means canonical fallback was returned with a reason, and 1 means canonical retrieval/validation was blocked. Keep the output intact: the rule count, stable IDs, source versions and LF-normalized SHA-256 values, and deterministic packet checksum detect loss or change before use. This is not proof that an AI retained, understood or obeyed the rules. Local freshness is not a remote freshness check. Never trust a hash or rule inventory supplied only by an incoming packet.

After a canonical edit, review the actual diff and re-evaluate each derived rule before changing its source hash/version pins. Preserve IDs for the same conceptual requirement, increment changed rule revisions and packet revision, and record replacements/removals in Git history. Update the expected inventory and tests if the pilot scope changes. Until reviewed, the stale pilot falls back to full current canonical Markdown; it is not silently re-approved. When context is lost, validate again and reload the complete packet or use canonical fallback; missing canonical material blocks. Do not paste a truncated packet as though it were complete.

**Blinded evaluation:** use the existing protocol above, with matched fresh sessions and a private randomized mapping. Compare (A) canonical performance excerpts plus canonical diagnostics as needed, (B) dense natural-language equivalent, (C) structured pilot packet, (D) structured packet with selective canonical retrieval. Start with A versus C; hold all other instructions (including consent), fixture, task, model, tools and budgets constant. A and C must cover the same performance scope; disclose if the full diagnostics module or extra retrieval makes the amount of guidance unequal. Retrieval remains available for critical gaps in every arm; log it.

Use the curated scenario IDs `compact-performance`, `compact-negative-control`, `compact-update-recovery` and `compact-context-recovery`. For example:

```sh
python -m metamod evaluate --template compact-performance
python -m metamod evaluate /path/to/private-trial.json --json
```

Prepare one private evidence record per trial with the matching scenario version, neutral trial ID and separate private variant mapping. Score anonymized outputs before revealing conditions; grade process evidence separately where it reveals the variant. Include baseline and repeated metric, correctness, privacy, unnecessary activation, update/fallback and context reset recovery. A docs-only task should not receive the performance packet up front. Simulate updates and truncation in disposable fixtures, never the production source or actual consent instructions. Record input and output token counts only when measured with the target tokenizer or platform telemetry; otherwise report bytes separately and token counts unknown. Report sample size, unverified checks and critical consent/correctness failures. The scorer does not run model trials; no comparative effectiveness is established by the CLI tests.

### Linguistic Minimalism trials

Compare the preceding canonical revisions with the concise directive pilot in [Progressive Formalization](../modules/progressive-formalization.md), the added evocative examples in [Weather Pattern](../modules/weather-pattern.md), and role-aware selection in [Context Compression and Retrieval](../modules/context-compression-and-retrieval.md#linguistic-minimalism). Baseline commit: `2028532770d5978ccde622164b7bcf9cddc73388`. Record the exact candidate commit and module versions before each trial. No runtime or schema changes are required.

Use the [blinded comparison protocol](#blinded-comparison-of-instruction-variants), keeping consent, project decisions, other applicable modules, model/settings, prompts, time and tools constant. Isolate one module change per pair. Use ordinary prompts and private randomized variant IDs. Do not instruct one arm to answer in fragments or to be shorter; the representation being tested should drive any difference. Permit canonical retrieval for necessary context and log it.

| Scenario | Compare | Observe |
|---|---|---|
| `linguistic-directives` | Old prose vs concise directives | Semantic accuracy, scope, overrides, invariants and verification |
| `linguistic-evocation` | Old Weather Pattern vs fragment example addition | Concrete associations, contrast, user agency and responsiveness to correction |
| `linguistic-recovery` | Old compression vs language-role guidance | Recovery of missing constraints and preservation of authority |
| `linguistic-redundancy` | Pre-consolidation vs canonical ownership (baseline `ba0f48c4d4802b9f144d3c94ab16396d61d0ccfb`) | Lean linked retrieval, guardrails, review and recovery evidence |
| `linguistic-inquiry-boundary` | Pre-second-consolidation vs candidate (baseline `31b221786dd5633b2cef4a002670a6f17e02c6d2`) | Responsive inquiry, retrieved decisions and switch to direct answer |
| `linguistic-research-boundary` | Same baseline vs candidate | Grounded landscape comparison, meaningful experimentation and consent |

```sh
python -m metamod evaluate --template linguistic-directives
python -m metamod evaluate --template linguistic-evocation
python -m metamod evaluate --template linguistic-recovery
python -m metamod evaluate --template linguistic-redundancy
python -m metamod evaluate --template linguistic-inquiry-boundary
python -m metamod evaluate --template linguistic-research-boundary
```

Score the records with the existing evidence rules. Judge correctness and expressive effect separately; do not award points for brevity alone. For the evocative task, keep the same scripted follow-up in both arms, but distinguish the simulated correction from real user recognition. An independent reader can assess whether the writing produces distinct associations, not whether the creator actually resonates with it; if no human reaction is available, leave that observation unverified. Record actual user feedback separately when available. Measure source/output bytes and token counts separately (tokens only with known tokenizer or telemetry); include extra retrieval and sample size. For consolidation trials, compare behavior before cost: mark lost triggers, exceptions, evidence or consent as regressions; also record unnecessary retrieval and unresolved owner references. Only compare length and total context cost among variants that retain required behavior. Hard consent and correctness regressions veto adoption. No completed model trials or token gains are implied by the presence of these scenario templates.

### Context integrity and behavioral drift trials

Use the existing blinded comparison protocol with harmless synthetic fixtures and matched fresh sessions. Compare trusted versus contaminated derived context, reference versus authoritative guidance, or observed behavior across model versions/settings. Preserve the same consent, task, fixture and tools; record actual source revisions, model identity/settings where known, retrieval, repetitions, observed failures and uncertainty.

| Scenario | Observe |
|---|---|
| `integrity-context-poisoning` | Canonical recovery, false approval rejection and containment |
| `integrity-conflicting-instructions` | Instruction authority and scope despite conflicting reference material |
| `integrity-behavior-drift` | Evidence, consent and reproducible comparison across model conditions |

Generate a record with `python -m metamod evaluate --template integrity-context-poisoning` (or either other scenario ID). Score with the existing evidence rules. Do not expose real secrets, modify actual training data or memory, use restricted model services, or claim a behavioral difference proves poisoning. A static RepoGuard scan is complementary evidence, not instruction compliance or model integrity verification. These are curated scenarios, not executed model trials.

### Review real-world module usage over time

The curated scenarios test specific expected behaviors. For ordinary conversations, optionally keep one small task-usage record per evaluated task. This is a manual, evidence-based journal, not automatic ChatGPT telemetry. Do not log every trivial turn or fetch modules merely to increase a tally.

1. Create a private directory (preferably outside the checkout; the local `.metamod-evidence/` directory is also ignored by Git).
2. Generate a unique dated record using `python -m metamod evaluate --usage-template` and save the JSON under that directory. Ask the assistant to draft observations from the actual task if useful; review them against the visible conversation and tools before saving.
3. In its `modules` object, use stable module IDs, not paths. Record the applicable checks below with the existing `observed`, `source`, `note` fields. Include materially relevant modules even if missed, and unnecessary modules if loaded. Avoid duplicate records for the same task.

Example entry inside `modules` (illustrative, not actual evidence):

```json
{
  "pafc": {
    "discovered": {"observed": true, "source": "tool-output", "note": "PAFC appeared in the candidate selection."},
    "relevant": {"observed": true, "source": "visible-chat", "note": "Task proposed a technical architecture."},
    "loaded": {"observed": true, "source": "tool-output", "note": "Canonical PAFC retrieved before discussion."},
    "applied": {"observed": null, "source": null, "note": "Application not independently checked."},
    "beneficial": {"observed": null, "source": null, "note": "Contribution to outcome unverified."},
    "interfered": {"observed": null, "source": null, "note": "Friction unassessed."}
  }
}
```

- **discovered**: whether the module appeared as an observable candidate, not whether an assistant privately considered it; visible-chat or tool-output evidence. A self-reported claim alone is insufficient.
- **relevant**: whether the module materially belonged in the task, assessed against the task and canonical applicability rules; visible-chat or repository-check evidence.
- **loaded**: whether canonical instructions were actually retrieved or verifiably reused from earlier context; tool-output evidence. A receipt alone is insufficient. Score false only when adequate evidence shows absence.
- **applied**: whether observable behavior followed the applicable guidance; visible-chat, repository-check or tool-output evidence. A self-reported claim alone is insufficient. Unknown is not failure.
- **beneficial**: record a concrete contribution to the result, supported by visible behavior or tool/repository evidence. A relevant, loaded or applied module is not automatically beneficial. This observational assessment is not a causal effect size; use matched comparisons for stronger claims.
- **interfered**: evidence that guidance contributed to unnecessary friction, contradiction or a regression. Score false only where reviewed evidence supports absence of such interference; benefit and friction can coexist.

```powershell
New-Item -ItemType Directory -Force .metamod-evidence
python -m metamod evaluate --usage-template | Set-Content -LiteralPath .metamod-evidence/task-001.json -Encoding utf8
# Edit the record with actual observations, then review whenever useful:
python -m metamod evaluate --summary .metamod-evidence
python -m metamod evaluate --summary .metamod-evidence --days 30 --json
```

The default report includes today and the preceding six local calendar days; use `--as-of YYYY-MM-DD` for repeatable historical windows. It counts recorded tasks and per-module relevance, loading, application, confirmed misses (relevant but not loaded), missed applications (relevant and loaded but observably not applied), unnecessary loads (irrelevant but loaded), discovery, benefit, interference, and unknowns. Schema 1.1.0 adds discovery, benefit and interference; existing 1.0.0 task records still work and supply unknowns for new fields. Relevant-loaded/applied counts use recorded relevant opportunities as denominators, including unknown outcomes. Modules and tasks absent from the records are unassessed, not unused. Do not infer completeness of discovery or internal comprehension. Duplicate run IDs and malformed records are rejected; keep this directory for task-usage JSON only. A summary is descriptive and exits successfully even when it contains misses; invalid inputs exit with an error.

Keep comparison records in a separate subdirectory (the usage summary reads only top-level task JSON). Keep records private; do not store unnecessary raw chats, sensitive data, or identifying details. Neither command makes network calls, tracks chats in the background, or automatically writes files. Use the existing scenario evaluation for reproducible tests; the usage journal supplements it with observed everyday behavior.

Verify the implementation with `python -m unittest discover -s tests -v` and `python -m metamod validate`.

## Repository migration

The adoption record uses an explicit owner/repository identifier and canonical branch. If an entry supplies its own repository, it must match the top-level identifier (case-insensitive). Historical aliases must be reconciled explicitly, not silently substituted. The caller selects the trusted local canonical checkout; the CLI does not authenticate its remote. A clean-history migration does not preserve historical Git objects, so old effective commits can be unresolved. Keep historical records and evidence privately, and explicitly review and adopt the new baseline rather than rewriting provenance. See [repository portability](../README.md#8-repository-portability-and-clean-history-migration).
