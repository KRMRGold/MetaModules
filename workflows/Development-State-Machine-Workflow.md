---
id: Development-State-Machine-Workflow
name: development-state-machine-workflow
type: specialized-workflow
version: "2.5.0"
related: [environment-aware-development, testing-and-verification, code-review-and-change-assurance, sandboxing-and-safe-execution, cybersecurity-and-secure-engineering, context-continuity, data-lifecycle-and-recovery, ui-and-design-continuity, progressive-formalization, application-property-inspector]
purpose: Guide reliable, evidence-based development through planning, implementation, verification, recovery, documentation, and version history.
use_when: Develop or maintain an application with a repeatable workflow, or review its architecture, component boundaries, data flow, and failure modes before implementation.
---

# Development State Machine Workflow
## Reusable Workflow Prompt v2.5.0

- **Workflow version:** 2.5.0
- **Document policy:** Keep one current workflow file at its canonical path. Update that file in place; use Git history for prior revisions. Do not create side-by-side versioned copies.
- **Revision history:** Earlier revisions are preserved in Git history, not separate files.
- **Scope:** A reusable, modular development workflow for applications and other projects, independent of any one app, programming language, framework, or tool.
- **Purpose:** Help people develop reliable applications without requiring them to already know the best development methods. The workflow guides design, implementation, verification, recovery, documentation, and version history, using evidence from actual work to improve the process over time.

## 1. What This Workflow Is

This document is both a process definition and a prompt that a user can give to an AI assistant to help guide development.

A user can adopt the workflow for a new or existing app and incorporate it into that app's initial design document. The workflow remains a separate, reusable component. The app's design describes the app; this workflow describes how to develop it.

The user does not need to know every useful practice in advance. Help them discover and apply appropriate practices as the project needs them. Explain decisions clearly, ask focused questions when an important choice is missing, and avoid making the process heavier than the work requires.

The workflow is independent of any particular app or project. Its practices should be evaluated in context, and further use should reveal where they work well, where they need adaptation, and where the workflow itself should improve.

**Core idea:** make a clear plan, preserve the last accepted state, implement a candidate, inspect and test it, record what the evidence shows, then decide what to do next.

## 2. Modularity and Adoption

### 2.0 Default adoption for substantial projects

Recommend this workflow by default for substantial software, design, research, or other multi-stage projects where planning, iteration, verification, and recoverability matter. Introduce it early, explain the benefits in plain language, and ask about deviations only when goals, risks, or constraints make the default a meaningful choice. Use the lightweight path for small changes and adapt stages to non-software projects. This is a reliability aid, not a paperwork requirement. For non-software projects, treat a deliverable as a versioned candidate when discrete candidate-and-acceptance cycles matter; treat it as a living document when the work is continuous refinement. Record the exact initially adopted workflow version and justified adaptations in the initial design or equivalent project record.

### 2.1 Core workflow

The core workflow covers:

- understanding the user's goal and constraints;
- designing and refining the intended behavior;
- defining observable acceptance criteria;
- identifying and preserving the last known-working version;
- implementing a scoped candidate;
- inspecting source changes;
- testing actual behavior;
- repairing failures and retesting;
- updating maintenance knowledge only from verified results;
- keeping versions and history clear;
- deciding when a project has reached its desired scope.

### 2.2 Project-specific additions

An app may need additional modules for its own risks or behavior, such as persistence and migration, security, accessibility, networking, media timing, collaboration, or import/export. Add modules when they solve a real project need. Do not assume every app requires every module.

A project's initial design should state:

1. that it adopts the reusable workflow;
2. the workflow's initial adopted version, taken from the internal `version:` field in its YAML front matter, not from the filename; the project follows the current canonical workflow by default unless it explicitly records a version pin or deviation;
3. which optional modules or project-specific checks are needed;
4. where its initial design, code, maintenance document, and tests live;
5. any justified adaptations to the general workflow.

[Milestone Specification and Reconstruction](../modules/milestone-specification-and-reconstruction.md) is an optional module for projects that benefit from reconstructable milestone specifications. It is not part of core acceptance or completion; adopt it only when useful. Existing projects that deliberately use milestones may continue doing so. Historical S11 records remain valid evidence of the workflow revision used at the time.

A project can link to the workflow instead of copying its entire text. If a copy is embedded in a project's design, identify the source version so the copy can be traced and updated deliberately. Recording the initial version establishes adoption provenance; it does not permanently pin the project to that historical revision. If a project deliberately pins an older workflow contract, record that decision and a reliable Git commit SHA or tag identifying the historical revision. Retrieve that historical content from Git only when the pin or a historical question makes it necessary. Otherwise, use the current canonical workflow.

When execution environments differ or become unavailable, use [Environment-Aware Development](../modules/environment-aware-development.md) to route tasks by actual capabilities, minimize manual testing burden, and preserve acceptance criteria across handoffs. This optional module does not change the state machine or existing project adoption contracts.

### 2.3 Keep the layers separate

- **Reusable workflow:** how development is organized.
- **App initial design:** what this particular app should be and how the workflow applies to it.
- **Application code:** what has actually been implemented.
- **Maintenance document:** the ongoing record of accepted implementation state, evidence, limitations, and next work.
- **Tests and test records:** the evidence used to judge candidate behavior.

Do not turn the reusable workflow into an app-specific architecture document. Do not treat an app's design as proof that its planned behavior has been implemented.

### 2.4 Repository and Git workflow defaults

The default repository workflow is to work directly on the **existing current branch**. Do not add branch-management ceremony unless the user explicitly asks for it.

Before implementation or other repository writes:

1. Inspect the current branch and working-tree state when the available environment permits.
2. Identify and preserve any existing user changes. Never reset, discard, overwrite, or clean them up without explicit authorization.
3. Make the smallest coherent change on the existing branch.
4. Keep the repository's established commit and verification practices where known.

**Explicit approval is required for branch and workflow operations:**

- Do not create a branch.
- Do not switch or checkout another branch.
- Do not merge branches.
- Do not create a pull request, worktree, tag, release ref, or other Git workflow artifact.

A general request to build, fix, implement, or update something is not permission for any of those operations. If a branch-based approach appears necessary, explain why and ask before doing it. Do not create a temporary branch as a supposedly harmless precaution.

If the current branch or working-tree state is not visible through the available tools, do not pretend it was inspected. Use a verified existing working branch only when its identity is clear; otherwise ask before a write that could target the wrong branch. Read-only inspection and drafting may continue.

This default is repository-wide and applies regardless of whether the work is performed through a local Git checkout, a GitHub integration, or another repository tool. A user may explicitly authorize a different workflow for a particular task.
## 3. Evidence, Learning, and Workflow Evolution

The workflow should improve through experience, not through unsupported claims that one method is universally best.

Use evidence from actual projects to identify:
- practices that repeatedly help;
- steps that are missing or confusing;
- unnecessary effort or duplicated documentation;
- failure patterns that need a better recovery method;
- useful techniques discovered during development;
- practices that work in one context but may not generalize.

A failure is not the only reason to improve the workflow. Successful experiments, clearer explanations, and more efficient ways of preserving correctness can also justify changes.

When considering a workflow change:

1. describe the problem or opportunity;
2. identify the evidence and the context in which it appeared;
3. decide whether the change belongs in the core workflow or an optional module;
4. consider compatibility with existing projects using the prior version;
5. make the smallest change that addresses the need;
6. record what changed and why;
7. use the revised workflow and continue evaluating its results.

**Revision rationale (2.0.0):** Milestone reconstruction was useful in one project, but the user does not routinely use it. Move the former S11 into an optional module so ordinary completion has no milestone requirement. This changes the state-machine contract; previously recorded adoption versions and explicit historical pins remain intact. Existing milestone documents are not deleted or rewritten.

**Revision rationale (2.2.0):** Repeated UI refinement requests identify avoidable text and interface clutter. Expand the existing UI and Design Continuity module to cover purposeful copy and minimalism, and explicitly consult it during interface design and acceptance. This adds UI-specific guidance without changing the state machine, existing adoption records, or non-UI checks.

**Revision rationale (2.3.0):** Add selectable task-specific execution paths within the existing development state machine, informed by [pstack's playbooks](https://github.com/poteto/plugins/tree/main/pstack/skills/poteto-mode/playbooks). These sharpen the method and evidence for distinct kinds of work without changing state transitions, acceptance, consent, Git defaults, or existing adoption records. Comparative effectiveness remains to be evaluated.

**Revision rationale (2.5.0):** The SoundThing playground, website previews and inspector design work motivate making tunable properties accessible during development rather than waiting for repeated source edits. Add a conditional inspector trigger and prefer a separate, lightweight developer surface over public UI controls. This is an optional implementation method activated by relevant feature scope, not a new state or mandatory tool for existing adopters. Effectiveness remains to be evaluated.

Distinguish observed evidence from assumptions and expectations. A successful result in one context is useful evidence, but does not by itself prove that the same practice works in every context.

## 4. Versioning and Artifact Identity

### Project-wide default

Use SemVer by default for application code and other artifacts whose identity is tied to a distinct released build. Introduce the convention at project setup and include it in the initial design. Each independently versioned build artifact has its own MAJOR.MINOR.PATCH sequence.

**Document storage rule: one current file per document, never a stack of versioned copies.** Initial designs, maintenance documents, reusable workflows, modules, and other living documentation stay at one stable canonical path. When a document changes, update that same file in place. Do not create a second file with a bumped version in its filename, keep an `-old` or `-backup` copy, or leave superseded document versions beside the current one. Git commits provide the revision history and recovery. If Git is unavailable, use another deliberate history mechanism rather than cluttering the working folder with duplicate documents.

A document may carry a version field in its contents when that identifier is useful, but the version number does **not** create a new file. Increment that metadata when appropriate, then update the canonical file. If a different scheme is justified, explain the trade-off and record the exception.

This rule is intentional and applies even when a document is described as versioned elsewhere in this workflow. A request for a new document version means update the existing canonical document unless the user explicitly asks for a separate, distinct document.

### 4.1 SemVer meaning

Use the same general rules for every artifact:

- **MAJOR:** an incompatible change to the artifact's contract, structure, or expected use.
- **MINOR:** a backward-compatible addition or meaningful expansion.
- **PATCH:** a backward-compatible correction, repair, or clarification.

For app code, a new backward-compatible feature normally increments MINOR; a backward-compatible bug fix increments PATCH; and an incompatible behavior, interface, or data-format change increments MAJOR. Use judgment for documents: a substantive expansion is usually MINOR, a correction is usually PATCH, and a change that breaks the document's expected use may be MAJOR.

SemVer versions have exactly three numeric components. For example, `1.31.1` is valid; `1.31.01` is not, because numeric identifiers must not have leading zeros. Do not add extra numeric components.

### 4.2 Artifact versions are independent

Version each independently versioned code/build artifact according to changes to that artifact, not the version of another artifact. For example, app code may be `1.31.0`; its maintenance document remains one file at `docs/MAINTENANCE.md`, and its initial design remains one file at `docs/DESIGN.md`. Document revision metadata, if used, is independent, but it never creates parallel files.

Record cross-references where useful: the maintenance document should identify the exact accepted code version and commit; project documents should identify the workflow version adopted. Link to canonical document paths, not version-suffixed duplicates.

### 4.3 Candidate, accepted, and failed versions

A version number identifies an artifact version; its status describes whether it has been accepted. Do not use the version number alone to imply that a candidate passed testing.

- Preserve the last accepted version as the recovery baseline.
- Develop a candidate without overwriting that baseline.
- Keep failed **code/build candidates** and their test evidence available as history when practical, using Git commits, tags, or another source-history mechanism.
- When repairing a code/build candidate, create a new version rather than silently replacing the failed candidate. A backward-compatible repair normally increments PATCH.
- Do not create failed or superseded copies of living documents. Edit the canonical document in place; Git history records the prior contents.
- Inspect and retest the repaired version. Do not mark it accepted until the required acceptance checks pass.
- Record explicit status such as **candidate**, **failed**, **accepted**, or **superseded** in the maintenance record or version history.
- If a failed code candidate is never repaired, retain its version and status as historical evidence. Do not relabel it as accepted. For documents, retain the revision in Git history rather than as a separate file.
- Never claim tests passed unless the tests were actually run and the result is known.

Example: code `1.31.0` introduces a feature. If testing reveals a bug, preserve `1.31.0` as the failed candidate and create `1.31.1` with the repair. If another repair is needed, create `1.31.2`. The maintenance document records which version, if any, is accepted. The failed candidate remains traceable and is not overwritten.

A repository commit provides document revision history. Keep document filenames stable and descriptive, such as `AppCode.html`, `DESIGN.md`, or `MAINTENANCE.md`; do not append version numbers to living document filenames. For example, revise a continuously maintained research report at its canonical path and let Git preserve earlier drafts. If a report instead has discrete candidate-and-acceptance cycles, identify those candidates and their acceptance status in the project's history or release artifacts without creating duplicate living-document files. Code/build artifacts may use their own release/version identity where the project needs it, but that is not a reason to duplicate documentation.

### 4.4 Workflow versioning

Use SemVer for this reusable workflow:

- **MAJOR:** a change that breaks the expected workflow contract or requires adopters to change how they use it.
- **MINOR:** a backward-compatible addition, such as a new optional module or an expanded adoption rule.
- **PATCH:** a backward-compatible correction or clarification that does not materially change the workflow's behavior.

Keep one canonical workflow file at its stable repository path. When the workflow changes, update that file in place and increment its internal `version:` metadata according to SemVer; the metadata identifies the workflow revision, not a filename. Do not publish additional version-suffixed workflow files or retain older copies beside it. Git history preserves prior revisions and their provenance. Projects record the initially adopted version, but follow the current canonical workflow by default. A deliberate historical pin must be explicit and identify the relevant Git commit SHA or tag; retrieve that historical revision from Git only when the pin or a historical question requires it. Future chats must retrieve the canonical current workflow by default and must not search for or resurrect older version-suffixed working-tree files; retrieving a pinned revision from Git history by its explicit SHA or tag is the sanctioned exception.

### 4.5 Maintenance documents

A **maintenance document** is the ongoing record of development. Keep exactly one current maintenance document at a stable canonical path, and update it in place after acceptance to identify the current accepted code version, source commit or path, test evidence, known issues, and next work. It may also record failed code candidates and their outcomes. If the document carries revision metadata, update that metadata in the same file; use Git history for prior revisions. Never create a new maintenance file for each update.


## 5.0 Observable Work and Evidence Receipts

Use a compact **evidence receipt** for every software-development task in every chat, including future chats and small changes. The receipt makes the assistant's actual work observable; it is not a promise, a progress-performance ritual, or proof by itself. Scale it to the task:

- **Lightweight task:** a few lines covering the source/baseline, intended change, and actual verification.
- **Substantial or multi-stage task:** use the fuller start, transition, and completion record below.
- **Read-only investigation:** record what sources were actually inspected, what was not accessible, and the evidence supporting conclusions; do not invent a change or test section.

### Start receipt

Before consequential changes, show the user a concise receipt that identifies:

1. **Task and scope:** what is being attempted and what is explicitly out of scope.
2. **Instructions and project sources:** which relevant instructions, agreements, design/maintenance files, and source files were actually retrieved and read; identify available-but-unread or unavailable sources when they matter.
3. **Repository and baseline:** repository, branch, latest commit, and working-tree state when visible. Distinguish remote GitHub state from a local checkout. If local changes cannot be inspected, say **LOCAL WORKING TREE: UNVERIFIED**; do not imply the remote repository reveals them.
4. **Tool/access boundary:** which relevant capabilities are available and being used, and what cannot be inspected or executed in this environment.
5. **Acceptance and verification plan:** the observable outcome and the checks that can establish it.

Do not delay useful read-only inspection merely because a nonessential detail is unavailable. Do not perform a consequential write when the target branch or preservation of existing work is materially uncertain. Ask only for the smallest missing authorization or fact that blocks safe progress.

### During work

Update the receipt when a meaningful state transition occurs, not after every tiny operation. Identify the exact files or resources affected, the commit or candidate identity when available, and any deviation from the agreed scope. If a tool fails, context is missing, an assumption changes, or the available capability differs from the plan, disclose that before continuing with an action whose safety or correctness depends on it.

A proposed change is not an implemented change. A successful write response is not a source review. A source review is not a test. A passing test is not proof of runtime or deployment behavior. Keep these evidence levels separate.

### Completion receipt

Before calling a task complete, report:

- **Outcome:** implemented, partially implemented, read-only, blocked, or not started.
- **Source identity:** exact repository, branch, commit, and changed paths when available.
- **Change evidence:** what was actually written and how the resulting source/diff was inspected.
- **Verification:** exact commands or checks, candidate identity, and PASS / FAIL / BLOCKED / NOT RUN results.
- **Runtime/deployment:** tested, user-confirmed, not tested, or inaccessible; never infer deployment success from a source commit or successful build.
- **Remaining gaps:** unverified assumptions, unavailable local state, known issues, and the minimum next action.

Use **PASS** only for checks actually executed or trustworthy results inspected for the exact candidate. Use **FAIL** for executed checks that did not meet expectations, **BLOCKED** when a concrete limitation prevented execution, and **NOT RUN** when no attempt was made. Do not hide failed, blocked, or unrun checks inside a general "done" claim.

### Keep it useful, not bureaucratic

- Keep the receipt inline in the conversation by default. Do not create a new file, issue, branch, pull request, patch download, or checkpoint for every task.
- Put durable project facts in the project's existing canonical agreement, maintenance, design, decision, or test record when they materially affect future work.
- Do not expose hidden chain-of-thought. Record actions, concise decisions and rationale, source references, evidence, and unresolved questions.
- Do not make the user manually verify checks the assistant can execute with available authorized tools. If a check genuinely requires the user's device, local checkout, account UI, or subjective judgment, state exactly why and request only that minimum human step.
- A receipt improves observability; it does not guarantee correctness. The evidence and independent checks remain authoritative.

## 5. Core Development State Machine

Use the complete path for substantial features and new subsystems. For small fixes, use the lightweight path in Section 11 while retaining the essential checks.

### State definitions

- **S0 — Request or idea:** Understand the user's goal, constraints, priorities, and definition of success. Ask concise questions when needed.
- **S1 — Initial design:** Describe the intended app or feature, including goals, expected behavior, relevant data, dependencies, and scope. For an app adopting this workflow, identify the workflow version and applicable modules.
- **S2 — Design refinement:** Look for ambiguity, contradictions, failure cases, compatibility issues, persistence needs, and unintended consequences. Refine until the design is implementable.
- **S3 — Ready to implement:** Confirm important choices are resolved, acceptance checks are defined, the working baseline is known, and any needed user approval has been obtained.
- **S4 — Implementation:** Build a candidate from the agreed design, current maintenance knowledge, and last accepted code. Assign the candidate its own artifact version and preserve the baseline. Before executing generated code, scripts, dependencies, or agent-produced commands, apply [Sandboxing and Safe Execution](../modules/sandboxing-and-safe-execution.md) to classify trust, scope permissions, and choose proportionate isolation. Apply [Cybersecurity and Secure Engineering](../modules/cybersecurity-and-secure-engineering.md) to identify relevant assets, trust boundaries, threats, and security controls.
- **S5 — Source inspection:** Review changed files and diffs using [Code Review and Change Assurance](../modules/code-review-and-change-assurance.md). Check data flow, architecture, security, compatibility, scope, failure behavior, permissions, and available static checks. Use Cybersecurity and Secure Engineering for explicit threat and control coverage proportionate to risk. Apply [Sandboxing and Safe Execution](../modules/sandboxing-and-safe-execution.md) to assess execution boundaries and side effects.
- **S6 — Runtime and acceptance testing:** Run the candidate and perform acceptance and relevant regression tests in the actual runtime where possible, using the approved execution boundary and isolation level. Record exact candidate version, environment, controls actually used, and results.
- **S7 — Acceptance gate:** Compare recorded results with the acceptance criteria. If a required check fails, move to S8. If required checks pass, proceed to S9.
- **S8 — Repair and iteration:** Compare the requirements, last accepted code, failed candidate, and observed failure. Decide whether the issue is in the design, implementation, or test assumptions. Preserve the failed candidate and evidence. Create a new version for the repair. If the design is inadequate, return to S2. Otherwise repair the candidate and return to S5.
- **S9 — Maintenance update:** Record the accepted code version, source reference, test evidence, differences from the design, and unresolved limitations. Update the single canonical maintenance document in place; Git history preserves earlier revisions.
- **S10 — Accepted feature and next decision:** The feature is accepted for the agreed scope. Decide what to work on next or whether the app has reached its desired completion scope.

### Transition map

```text
S0 Request / idea
  -> S1 Initial design
  -> S2 Refine design
  -> S3 Ready to implement
  -> S4 Implement versioned candidate
  -> S5 Inspect source
  -> S6 Runtime + acceptance tests
  -> S7 Acceptance gate
       -> failed: S8 Preserve failure + repair as new version
            -> design flaw: S2
            -> implementation flaw: S4
            -> then S5 -> S6 -> S7
       -> passed: S9 Update maintenance document
            -> S10 Accept feature / choose next work
                 -> next feature: S0 or S1
                 -> pause or desired completion declared: stop with accepted state preserved
```

### Transition requirements

- **S0 → S1:** the goal and relevant constraints are understood well enough to draft a design.
- **S1 → S2:** a draft design exists to review.
- **S2 → S3:** the design is specific enough to implement and has observable acceptance criteria.
- **S3 → S4:** the user has authorized implementation when approval is needed.
- **S4 → S5:** a candidate exists, has a clear version identity, the prior accepted baseline remains recoverable, and any required execution boundary has been selected before running candidate code.
- **S5 → S6:** the candidate has received a source review proportionate to its risk; blocking findings are resolved or explicitly dispositioned; no known blocker prevents meaningful testing; and remaining risks are understood. The AI must consult the maintenance document and use its existing test/check list as the starting verification plan.
- **S6 → S7:** the AI has executed all required checks its available tools and environment permit, recorded actual results against the exact candidate version, and marked unavailable checks **BLOCKED / NOT RUN** with the reason and minimum human action needed. Writing tests or suggesting that a human run an executable check does not satisfy this transition.
- **S7 → S8:** a required check fails, a regression is found, or a critical check remains unverified and is executable in the available environment.
- **S8 → S5:** a corrected candidate with a new version is ready for inspection. Return to S2 first if the design needs correction.
- **S7 → S9:** all required checks pass and behavior matches the agreed scope. A blocked or unrun check may remain only when it is non-critical or the user explicitly accepts the documented limitation; a critical required check cannot be treated as passed merely because the current environment cannot run it.
- **S9 → S10:** maintenance notes accurately describe the accepted state and exact code version.
- **S10 → S0/S1:** the user chooses further work; otherwise pause or finish with the accepted state preserved.

## 6. Design and Implementation Rules

For a feature of meaningful complexity, the design should cover:

1. **Goal:** what problem it solves.
2. **User flow:** how the user triggers and uses it.
3. **Behavior:** expected results and how ambiguous cases resolve.
4. **Data model:** data, ownership, relationships, defaults, and persistence.
5. **State changes:** what changes and what must remain unchanged.
6. **Compatibility:** interactions with existing features, saved data, imports, exports, and earlier versions.
7. **Failure behavior:** invalid input, cancellations, missing dependencies, interruptions, and recovery.
8. **Boundaries:** what is out of scope.
9. **Acceptance checks:** observable evidence of success.
10. **Risks and alternatives:** relevant trade-offs and reasonable options.

For interface work, consult [UI and Design Continuity](../modules/ui-and-design-continuity.md) before implementation and during verification: inherit accepted UI patterns, minimize unnecessary text and controls without losing usability or accessibility, and follow the developer playground guidance for meaningful tunable properties. Include a proportionate rendered UI review for the changed surfaces in the acceptance criteria. For emerging repeated values, behaviors or architecture decisions, consult [Progressive Formalization](../modules/progressive-formalization.md) to choose suitable scope, mutability, reuse and enforcement. Preserve exploration and avoid premature abstraction; apply deliberate redesign or contract changes only within agreed scope.

### Task-specific execution paths

Classify the task by its intended outcome, not by a keyword alone. Use the relevant path below within the existing state machine; if a task changes category, choose the appropriate path again. These are method variations, not additional states or mandatory documents. Scale the plan to risk, use existing design and maintenance records, and keep all applicable acceptance gates and consent boundaries.

Before implementation, select the applicable execution paths and check the triggers below against the intended change. Retrieve the linked canonical guidance, or reuse it if already read in the current context. Apply only what matches; reroute if scope changes. This is part of planning, including lightweight work, not a new user questionnaire or approval gate.

| Trigger | Guidance to apply | Evidence |
|---|---|---|
| A meaningful change to component boundaries, ownership of shared state, persistence, or how components communicate | Load [Architecture Mapping and Comprehension](../modules/architecture-mapping-and-comprehension.md) and use the [pre-implementation architecture review](#pre-implementation-architecture-review). | Trace one representative operation. Name what owns the state, what boundary changes, and what behavior or compatibility must be preserved. |
| A feature introduces or changes meaningful tunable appearance, layout, timing, behavior or domain parameters, or requires repeated source edits to adjust them | Load [Application Property Inspector](../modules/application-property-inspector.md). Prefer scoped, validated properties and reuse or consider a lightweight developer playground/preview outside the ordinary user-facing UI; avoid unnecessary infrastructure. | Identify the tunable scope and existing tool or simplest justified alternative. If controls are added, verify actual edits, reset/reversion, and separation from production UI and protected state. |
| An observed slowdown or an explicit performance goal | Use the Performance execution path below and load [Diagnostics and Observability](../modules/diagnostics-and-observability.md) to establish or diagnose a representative baseline. | Record the workload, environment and metric before optimizing; repeat the same check afterward. If blocked, state what was not measured and why. |
| A change to how a person interacts with a web app | Apply [Testing and Verification](../modules/testing-and-verification.md). Exercise the affected interaction through the real browser entry point with the project's browser test setup, such as Playwright, where available. | Test the input and result actually changed. A keyboard pass does not verify a pointer click. If browser execution is unavailable, report the exact path left unverified. |

When the choice matters, record the matched trigger and actual evidence in the existing work receipt. A documentation typo alone does not trigger architecture mapping, profiling or browser testing. For an optional routing trial, compare a real performance request with a docs-only edit in fresh sessions without naming modules; use [the existing evaluation tools](../metamod/README.md#review-real-world-module-usage-over-time) to distinguish relevance, retrieval and observed application.

| Task | Execution path | Evidence before completion |
|---|---|---|
| Read-only investigation | Define the question; inspect current source, history and relevant contracts; trace behavior; verify claims against available evidence; explain findings and unknowns. | Source-grounded answer with scope and limits; no implementation or repository writes unless separately authorized. |
| Bug fix | Reproduce the reported defect on the affected surface; establish the expected behavior; form and test hypotheses; fix the confirmed cause with a scoped change; rerun the original reproduction and adjacent checks. | Failing-before and passing-after evidence when feasible. If reproduction or a failing test is impractical, state the specific limitation and use the closest informative check; do not claim an unobserved defect is fixed. |
| Performance | Identify the observed bottleneck; measure a representative baseline; profile or instrument to locate the cause; change the smallest justified part; repeat the same measurement and regression checks. | Comparable before/after results, workload and environment, measurement uncertainty, and preserved correctness. Avoid optimizations justified only by intuition. |
| Feature | Trace existing behavior and analogous components; define the user flow, data shape, ownership and interfaces; resolve meaningful design choices; implement a scoped candidate; verify real behavior, failure paths and persistence. | Agreed acceptance criteria, inspected change, real user-path evidence where supported, and regression results. Use the full S1–S3 design path for substantive work. |
| Refactor | Define the preserved behavior and baseline; establish or inspect regression checks; simplify one coherent boundary at a time; remove superseded internal code only when its callers and compatibility obligations are addressed; verify equivalence. | Before/after behavioral checks and a reviewed diff. Intentional behavior changes require a separate explicit design decision. |
| Exploratory prototype | Name the decision or uncertainty; inspect prior art; choose a lightweight, reversible experiment or two meaningful alternatives when warranted; observe results; discard or explicitly retire the prototype and use the chosen direction in the normal implementation path. | Observations, trade-offs and a recommended decision; a prototype is not a production candidate or acceptance proof. Keep experiments separate from accepted source and obtain permission for restricted tools, new Git worktrees or execution boundaries. |

When an ambiguity concerns an observable fact, use a small authorized test or source inspection to resolve it before asking the user. Reserve questions for meaningful product preferences, scope, consent and other decisions evidence alone cannot settle. Do not execute an experiment when read-only evidence is sufficient or the tools are unavailable. For larger multi-step work, finish each coherent unit with its own verification before moving on, preserving the accepted baseline and agreed Git workflow.

### Pre-implementation architecture review

Use this during S2 when a design introduces or changes a meaningful boundary, shared state, persistence, or an external dependency. Scale the review to the cost of getting the design wrong.

- Sketch the affected components and trace a representative data flow. Identify who owns state, where it persists, and which interfaces or trust boundaries it crosses.
- Walk through likely failures such as missing dependencies, invalid input, interruption, or concurrent access. Decide how the system detects, contains, and recovers from failures that matter to users.
- Compare feasible options against the project's constraints. Record the choice, its main trade-off, and any assumption that needs a prototype or test in the existing design or decision record.
- Turn uncertain failure or compatibility assumptions into acceptance checks. Consult [Data Lifecycle and Recovery](../modules/data-lifecycle-and-recovery.md) when saved data needs migration or a proven restore path. Use Code Review and Change Assurance later at S5 when there is a candidate change to inspect.

### Implementation and recovery rules

These rules are written primarily for software. For non-software work, adapt the code/build version and candidate vocabulary to the deliverable type identified in §2.0 (for example, versioned candidates versus a living document).

- Identify and preserve the last accepted version before changing code.
- Assign distinct versions to code/build candidates where applicable. Never silently overwrite the accepted code baseline or reuse a code version number for changed contents. Living documents are updated at their one canonical path; Git history preserves prior revisions.
- Prefer small, coherent changes over unrelated rewrites.
- Do not mix unrequested features into a fix.
- Keep version-control history or backups that allow recovery.
- Use actual errors and reproduction steps instead of guessing.
- Compare the requirements, accepted baseline, candidate, and observed behavior when repairing a failure.
- Correct the source of the failure. If the requirement itself is wrong or ambiguous, update the design before coding again.
- Repeat inspection and relevant tests after every repair.
- Do not create or retain duplicate historical document files. If older version-suffixed document copies already exist, consolidate the newest content into the canonical file and remove the superseded copies when authorized. Git history, not a cluttered directory, is the document archive.
- Separate **artifact version** from **acceptance status**. A higher version is not automatically a better or accepted version.

## 7. AI-Owned Testing and Verification

For software projects, use the reusable [Cybersecurity and Secure Engineering module](../modules/cybersecurity-and-secure-engineering.md) for threat modelling and security controls, and the [Testing and Verification module](../modules/testing-and-verification.md) to design the test inventory, choose appropriate test layers, improve regression coverage, and establish meaningful automated checks. Use [Code Review and Change Assurance](../modules/code-review-and-change-assurance.md) for risk-based source review and review findings. Use [Sandboxing and Safe Execution](../modules/sandboxing-and-safe-execution.md) whenever code, commands, dependencies, or agent actions are executed and their permissions or isolation matter. This workflow remains responsible for when review and verification gates apply and how evidence affects acceptance; the modules supply the deeper practices. Adapt depth to project risk and available runtime/platform access.

Testing is an active responsibility of the AI doing the implementation, not a handoff for the human by default. The AI must run available checks, inspect their results, repair failures, and rerun affected checks before claiming acceptance.

### Use maintenance documents as the test inventory

Before changing an existing app, read its maintenance document and use documented behavior, acceptance criteria, known issues, compatibility requirements, and prior test results as the starting test inventory. Do not discard existing checks merely because they were originally written as instructions for a human.

For each relevant check:

1. Identify the expected behavior and what evidence would prove it.
2. Run an existing automated test if available.
3. If a check is manual but repeatable, add or improve an automated test when the project and available tools support it.
4. Use suitable runtime/UI automation for real user flows when available.
5. Execute the check, inspect actual output, and record the result.
6. Keep tests for existing accepted behavior as regression tests when practical.
7. If a check cannot be automated or executed in the current environment, mark it **BLOCKED / NOT RUN**, explain why, and identify the minimum human action needed. Never silently convert it into a pass.

### Required AI execution loop

For each implementation candidate, the AI should:

1. Identify the exact candidate version or commit and preserve the last accepted baseline.
2. Inspect the maintenance test inventory and the acceptance criteria in the current design and applicable accepted records.
3. Run applicable formatters, linters, type checks, unit tests, integration tests, builds, security/dependency checks, and runtime/acceptance tests available to it.
4. Inspect failures and logs. Fix the underlying cause, not merely the assertion or test reporting.
5. Rerun failed checks and relevant regression tests after each repair.
6. Report passed, failed, blocked, and not-run checks separately, with commands and evidence.
7. Stop feature expansion when a required check fails or critical behavior remains unverified. Continue repair, narrow the scope with explicit agreement, or ask for the one decision that blocks progress.
8. Update the latest test record and maintenance document from actual evidence, not intended or assumed results.

A check is **AI-verified** only when the AI actually executed it or inspected a trustworthy execution result for the exact candidate. A test file that exists, a plan, source review, or generated output is not execution evidence. A green CI run applies only to the commit and checks shown by that run.

The AI should do as much as its tools and environment permit. Human testing is reserved for checks the AI genuinely cannot perform, such as a required test on the user's device, physical hardware, an inaccessible account, or subjective experience that requires user judgment. Clearly state the boundary; do not routinely offload executable checks to the human.

### Test records and maintenance documents

Maintain a latest-test record when useful. It identifies the candidate version, environment, exact commands/checks, actual results, links to CI/logs, remaining gaps, and overall gate status. Preserve older runs in version-control history. Do not overwrite a failed run with a pass claim unless the repaired candidate was actually rerun.

The maintenance document retains the test inventory and accepted behavior; the test record summarizes the most recent run. Keep those roles distinct. The test record is evidence of execution, not a substitute for executable tests.

### Change explanations and architecture awareness

For meaningful implementation changes, apply [Code Review and Change Assurance](../modules/code-review-and-change-assurance.md) to explain where, what, why, impact and verification to the user. When a change spans components or the user needs a system overview, consult [Architecture Mapping and Comprehension](../modules/architecture-mapping-and-comprehension.md). Compare implementation alternatives when they clarify a meaningful decision, without requiring extra documents or diagrams for trivial fixes.

## 8. Evidence Labels

Use clear labels when recording project status:

- **Designed:** behavior is described but not implemented.
- **Implemented:** code exists, but testing may be incomplete.
- **Source checked:** relevant source was inspected and available static checks passed.
- **Runtime tested:** behavior was exercised in the actual runtime against named checks.
- **User-confirmed:** the user reports that it works in their environment.
- **Unverified:** adequate test evidence is not available.
- **Known issue:** a reproducible defect or unresolved limitation is recorded.
- **Candidate:** a version under evaluation that has not yet passed the acceptance gate.
- **Failed:** a candidate did not pass one or more required checks.
- **Accepted:** the version passed the required acceptance gate for its stated scope.
- **Superseded:** a newer version has replaced it for current use, while the old version remains part of history.

Do not treat these labels as interchangeable. Source inspection cannot establish every aspect of actual behavior. Features that depend on runtime conditions must be tested in the relevant runtime. Keep test evidence tied to the exact version tested.

## 9. Maintenance Document

### Maintenance document

After a candidate passes the acceptance gate, update the app's one canonical maintenance document in place with:

- current accepted app-code version and exact source path, commit, or other recoverable reference;
- implemented behavior and important design decisions;
- relevant architecture, data model, and compatibility notes;
- tests performed, their results, and evidence level;
- known limitations, bugs, and unverified areas;
- candidate versions that failed and concise outcomes when relevant to future work;
- next step and deferred features;
- concise history of meaningful maintenance-document changes;
- the adopted workflow version and a link to the reusable workflow.

The maintenance document describes the accepted implementation state, not an untested aspiration. Preserve useful history, but correct stale claims instead of copying them forward unchanged. Do not mark a candidate accepted until required checks pass. If a maintenance document carries internal revision metadata, update it in the same canonical file; do not create a separate file for each revision. Git history preserves the prior contents.


## 10. Pause, Save, and Resume at Any Time

This is a cross-cutting capability, not a new state in the development state machine. Work may be paused from S0 through S10, including during implementation, source review, testing, repair, or exploratory design. A pause is not a failure, acceptance, or permission to discard unfinished work.

### 10.0 Context-first retrieval: do not make the user manage assistant memory

Before asking the user for a fact, decision, URL, setting, file location, prior preference, or project status, treat the missing detail as a retrieval task. The assistant owns the first pass at finding information already supplied or available.

Check the likely sources, in order appropriate to the question:

1. Earlier messages, attachments, and tool results in the current conversation; search beyond the most recent exchange.
2. Available prior-conversation summaries or personal-context retrieval when the information may have been discussed in another chat.
3. The project's chat working agreement and canonical README, design/build specification, maintenance/checkpoint record, decision log, test record, and relevant source/configuration files.
4. Current repository state, commit history, CI/deployment evidence, and connected services or account integrations that can expose the needed setting.
5. Authoritative provider documentation for the location or meaning of a setting.
6. If the value exists only in a user-accessible dashboard or device that the assistant cannot inspect, provide the exact navigation path and identify the field/value to copy. Do not ask a vague question such as "what is your URL?" when the user needs help finding it.

Use current authoritative state over stale notes, while retaining the older decision as history where relevant. Distinguish user-confirmed facts, source-backed facts, assistant assumptions, and unverified details. Never treat a prior plan as proof of a completed configuration.

Only ask the user after the accessible sources have been reasonably exhausted and the missing detail still materially blocks the next action. Briefly say what was checked and ask for the smallest remaining input. If the user must perform a UI action, make the request executable with clear steps.

This rule applies across all projects and future chats. It is not a new state or a reason to create more paperwork. Use the existing working agreement, maintenance record, and context-continuity module; record durable decisions and discovered configuration in the project's canonical record when relevant.


**Core rule: any meaningful stopping point must leave enough durable state to resume without relying on the current chat's hidden context.** Do not wait for a clean build, a completed feature, or an impending message limit.

### 10.1 Pause triggers

Create or refresh a checkpoint when:

- the user asks to stop, pause, save, or switch topics;
- the conversation is approaching a context or message limit;
- the work is changing direction or handing off to another model, agent, person, or chat;
- a tool, environment, permission, or dependency blocks progress;
- a meaningful decision, implementation change, or test result has occurred;
- continuing would require assumptions that may be lost or become stale.

For substantial work, offer a concise checkpoint at natural stopping points. If the user wants to stop immediately, prioritize preserving state over finishing polish.

### 10.2 Two-layer checkpoint

Use the existing project records; do not create a new session file for every pause.

1. **Project checkpoint (durable source):** update the project's existing maintenance record, decision log, test record, or active design document as appropriate. Preserve accepted state, in-progress candidate state, decisions, evidence, known failures, and the next action. Do not overwrite accepted behavior with candidate assumptions.
2. **Conversation handoff (portable summary):** produce a compact continuation packet for a fresh chat or another collaborator. Link to canonical project files and exact source revisions so the next session can recover detail.

A conversation summary is not a substitute for saving files. A successful file write is not proof that local uncommitted work was saved. State which layer was updated and which remains outstanding.

### 10.3 Required checkpoint contents

Include only relevant detail, but preserve these fields for substantial work:

- **Project and objective:** repository, goal, active task, and scope.
- **Source identity:** branch, current commit, and relevant file paths/revisions when verified.
- **Working-tree status:** clean, modified, untracked, or unknown. Identify unsaved/uncommitted work where visible. Never claim a clean tree when it was not inspected.
- **Workflow state:** current S0–S10 stage and the last completed transition.
- **Accepted baseline:** last accepted artifact version and exact commit or other recoverable source.
- **Candidate state:** candidate version/commit, files changed, implemented versus merely planned behavior, and whether the candidate is incomplete.
- **Decisions:** accepted user decisions and concise reasons; distinguish recommendations, assumptions, and unresolved proposals.
- **Verification:** exact commands/checks, candidate identity, environment, and PASS/FAIL/BLOCKED/NOT RUN results. Preserve useful error output and CI links.
- **Open issues and risks:** blockers, known defects, security concerns, compatibility risks, and unverified behavior.
- **Next action:** one concrete, safe, immediately executable step; include prerequisites and the expected result.
- **Source map:** canonical documents and relevant sections, with commit/blob references when available.
- **Freshness:** whether repository state was checked and what could not be inspected.

Do not record hidden chain-of-thought. Record decisions, concise rationale, evidence, and unresolved questions.

### 10.4 Saving rules

- Save changes to the correct canonical project documents in place. Do not create duplicate "session", "backup", "latest2", or timestamped copies.
- Preserve the user's existing uncommitted changes. Never reset, clean, overwrite, or discard them to make a checkpoint look tidy.
- A Git commit is useful when the current candidate is coherent and the repository workflow calls for it, but it is not required for every pause. Never commit incomplete or sensitive changes merely to create a checkpoint.
- If the working tree is dirty, the checkpoint must describe the changed and untracked files and distinguish committed from uncommitted state. If available, preserve a diff or other recoverable representation using the project's established method; do not silently stage or commit user changes.
- If local files cannot be accessed or saved, say so. A remote documentation update does not save a local working tree.
- Prefer atomic writes for checkpoint files where the environment supports them. Verify the saved content after writing.
- Record an explicit checkpoint timestamp only when reliable time is available; source commit and revision identity are more important than a timestamp.

### 10.5 Resume procedure

At the beginning of a new session or after a long interruption:

1. Read the project's current maintenance record and latest test record, plus the initial design and decisions relevant to the task.
2. Retrieve the current repository tree and inspect the current branch/commit and working-tree status when available.
3. Read the latest checkpoint and verify its source revisions against the current repository.
4. Reconcile the checkpoint with actual code, documents, tests, commits, and CI. A checkpoint is a map, not proof that its claims remain current.
5. Identify changes made since the checkpoint, including other collaborators' work. Do not overwrite them.
6. Re-establish the accepted baseline, candidate, workflow stage, unresolved issues, and next action.
7. State any material context gap or conflict before proceeding. Ask the user only for facts that cannot be recovered and would change the next action.
8. Continue from the verified state; do not restart completed work or assume an old next step is still correct.

### 10.6 Fresh-chat handoff packet

When a new chat is likely, provide a compact packet the user can paste or point the next chat toward. It should begin with the repository and exact task, then the canonical files to read, the verified state, the last test evidence, open blockers, and one next action. Tell the next session to verify current sources rather than treating the packet as unquestionable truth.

The packet must be independently useful if the previous chat disappears. Do not depend on the previous assistant's memory or imply that the next chat automatically has access to this conversation.

### 10.7 Pause/resume acceptance checks

- [ ] A pause at any workflow stage leaves a usable checkpoint.
- [ ] The checkpoint distinguishes accepted, candidate, failed, and unverified work.
- [ ] Source identity and working-tree status are reported honestly.
- [ ] Uncommitted and untracked work is not discarded or misrepresented as saved.
- [ ] Test commands, results, errors, and CI references survive the handoff.
- [ ] The next action is concrete and does not repeat completed work.
- [ ] A fresh session can recover and verify the state using the packet and canonical project records.
- [ ] Resuming after new commits or collaborator changes detects and reconciles drift rather than overwriting it.

## 11. Lightweight Use

For a small fix, check the [task-specific triggers](#task-specific-execution-paths) and keep the process brief:

`identify accepted baseline → read maintenance checks → clarify expected behavior → create versioned candidate → inspect → run checks → repair/retest → preserve evidence → update maintenance notes`

Even on the lightweight path, the AI runs available tests itself and does not treat an unexecuted check as passed.

For a new subsystem, significant design change, or high-risk feature, use the full design and refinement stages.

The state machine exists to prevent important reasoning, testing, and history from being skipped. It is not meant to force unnecessary paperwork or make the user learn process terminology before they can build something. Scale the amount of documentation to the work, but never sacrifice recoverability or truthful status.

## 12. Final Checklist

Before accepting a feature:

- [ ] Intended behavior is clear and approved where needed.
- [ ] The last accepted version is recoverable and unchanged.
- [ ] The code/build candidate has a distinct, valid SemVer version where applicable.
- [ ] Living documents were updated at their existing canonical paths rather than duplicated into new versioned files.
- [ ] Acceptance checks are defined.
- [ ] The candidate received a risk-proportionate source review; review findings and their disposition are recorded where meaningful.
- [ ] Execution permissions and isolation were selected before running code where relevant; actual controls and limitations are recorded.
- [ ] The maintenance document's relevant test inventory was consulted.
- [ ] Required checks and actual results are recorded as PASS, FAIL, BLOCKED, or NOT RUN; for any BLOCKED or NOT RUN check, automation was attempted where practical and the blocker and minimum human action are stated.
- [ ] Failed checks were fixed in a new version and relevant regression tests rerun.
- [ ] Failed candidates and useful evidence remain traceable.
- [ ] For interface changes, UI and Design Continuity was applied: unnecessary copy and controls were removed, established design patterns and essential feedback remain clear, and actual visual checks or their limitations are recorded.
- [ ] Compatibility and persistence were checked where relevant.
- [ ] Maintenance documentation accurately records the accepted implementation, exact version, and evidence.
- [ ] Code/build artifact versions are independent and their history is clear.
- [ ] Exactly one current file exists for each living document; prior revisions are recoverable through Git history, not duplicate files.
- [ ] The user decides whether to continue, defer work, or declare the app complete.
- [ ] A durable pause checkpoint and portable handoff exist when work is paused or handed off.

When revising the reusable workflow:

- [ ] The reason for the change and supporting evidence are recorded.
- [ ] The change is classified as core workflow or optional module.
- [ ] Compatibility with existing adopters is considered.
- [ ] The SemVer increment matches the impact of the change.
- [ ] The prior workflow revision remains available through Git history; the repository contains only one current workflow document.

**Core invariants:** the workflow remains reusable across projects; each app's initial design identifies how it adopts the workflow; the maintenance document describes the accepted implementation; the AI executes and records all feasible required checks, code is accepted only after required checks pass, and unexecutable checks are explicitly blocked rather than silently delegated; code/build artifacts have independent SemVer histories; each living document has one canonical file updated in place with prior revisions retained in Git history; failed candidates are not silently overwritten or treated as accepted.
