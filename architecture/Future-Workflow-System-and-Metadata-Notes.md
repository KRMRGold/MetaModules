


---
id: Future-Workflow-System-and-Metadata-Notes
name: "Future Workflow System: Architecture & Metadata Notes"
type: "reference-design"
version: "0.8.0"
purpose: "Document the Meta-Modules architecture, the accepted design for linked guidance distribution and assisted migration, and metadata concepts relevant to Meta-Modules and DVA."
use_when: "Consult when reviewing or evolving the instruction-system architecture, guidance adoption and migration, module metadata, discovery behavior, or the relationship between Meta-Modules and DVA."
---

# Future Workflow System: Architecture & Metadata Notes

**Status:** Architecture reference. The local CLI and direct-retrieval startup are in use. Section 6 records the accepted design for linked guidance adoption and a branching-chat application pilot.

## Executive Summary

Meta-Modules keeps reusable guidance in canonical Markdown files. The README owns module discovery, startup, and instruction precedence. YAML front matter describes each module so people and tools can select guidance proportionate to the task.

Instruction discovery and formal project adoption have different jobs. Discovery helps an assistant select guidance for one task. The adoption design in Section 6 records the exact revisions a project has reviewed and accepted for ongoing use.

## 1. Current Architecture Assessment

### Implemented

- **Canonical instructions.** The [README](../README.md) defines the foundation, specialized guidance, reference designs, and how to select and apply them. Use the CLI catalog for the current inventory and the set of foundational entries.
- **Direct repository retrieval.** Assistants can retrieve the README and modules from a local checkout or an authorized repository integration. The README defines full startup as the default and permits lean startup for simple tasks or small tasks with known instruction needs. Both paths require Tool Use and Consent Boundaries.
- **Local CLI.** [Meta-Modules CLI](../metamod/README.md) builds a catalog from repository files and ranks candidates by matching query words to names, purposes, and use cases. Discovery provides candidates for review. Resolution loads explicitly selected instructions, includes the full foundation by default, and puts reference designs in an advisory collection. `resolve --lean` loads consent and the explicitly named entries.
- **Provenance and verification.** Resolved entries record the source path, declared version, SHA-256 of the file bytes, and byte count. The repository validator checks metadata and selected local Markdown links. The generated consolidated reference has its own freshness check.

### Accepted design and implementation boundary

The current CLI reads the checked-out instruction files. The consuming application applies instruction precedence and tool permissions. Formal adoption instead identifies exact historical revisions with Git commit references. A pilot adopter has a guidance adoption record. The CLI validates the version 1 record format and compares its recorded effective files with the local committed canonical branch. The review preview shows exact diffs and recorded project deviations. Project-specific impact analysis and assisted application remain future work.

### Current recommendation

Use the existing catalog and connector retrieval in real tasks. Record missed guidance, unnecessary matches, and gaps in instruction receipts. Use those results to refine metadata and selection before expanding the tooling.

### Context-first orchestration (ICM prior art)

[ICM Architect](https://github.com/RinDig/icm-architect) and its [Interpretable Context Methodology paper](https://arxiv.org/abs/2603.16021) describe using small catalogs, scoped context, explicit step contracts, durable artifacts and checks to coordinate a single agent without a separate multi-agent runtime. The repository's README, skill and core reference were inspected; claimed performance has not been independently benchmarked here.

Prefer the simplest viable combination of a saved instruction, selective retrieval, explicit workflow inputs/outputs/checks, persistent records and deterministic scripts. Keep reusable guidance distinct from project/run state, link to one canonical source per responsibility, and do not impose numbered folders or a contract file per step where existing records suffice. Existing metadata and links can express relationships independently of physical layout. Introduce orchestration code, additional agents or automated branching only when the workload requires it and comparison with a simpler baseline establishes a useful benefit. High-concurrency execution, durable automated branching and coordinated parallel work are legitimate reasons to evaluate orchestration.

Apply the [Context Continuity cold-start walk test](../modules/context-continuity.md#cold-start-walk-test) and [Context Compression & Retrieval](../modules/context-compression-and-retrieval.md#select-before-compressing) rather than creating a second workflow system. Treat ICM as prior art, not an installed dependency or replacement for the Development State Machine Workflow. Keep guidance adoption records and generated references governed by their existing processes.

### Intelligence augmentation and durable working environments (prior art)

[Engelbart's Augmenting Human Intellect (1962)](https://www.dougengelbart.org/content/view/138/) frames intellectual effectiveness as a property of the human and the tools, representations, methods and training available to them. Its Sections II-A and IV motivate evaluating Meta-Modules as part of a human-directed working environment and using observed gains to guide subsequent improvements, rather than treating more capable models or more orchestration as ends in themselves.

[Clief Notes](https://www.skool.com/cliefnotes/about) describes file-based AI environments, reusable prompts and computing fundamentals intended to remain useful across model changes. Consider its concrete examples alongside ICM Architect for portable guidance, durable artifacts and minimal context assembly. Public description inspected; course content and comparative effectiveness remain unverified. Compare the existing lean startup and cold-start walk against any proposed additions using task correctness, handoff effort, context cost and user control. Neither reference changes adopted workflows or tool permissions.

### Engineering workflow and learning systems (prior art)

Reviewed 2026-12-16 from Lauren Tan's public repositories and the Cursor plugin sources. These are comparison candidates only, not adopted instructions or dependencies.

- [pstack](https://github.com/poteto/plugins/tree/main/pstack): compare its task-specific playbooks and composable engineering principles with the existing Development State Machine Workflow; particularly [blinded skill evaluation](https://github.com/poteto/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md), [decision trails](https://github.com/poteto/plugins/tree/main/pstack/skills/show-me-your-work), [architecture sketches](https://github.com/poteto/plugins/tree/main/pstack/skills/architect), [comparative alternatives](https://github.com/poteto/plugins/tree/main/pstack/skills/arena), and [structural enforcement of recurring lessons](https://github.com/poteto/plugins/tree/main/pstack/skills/principle-encode-lessons-in-structure). Evaluate these within existing modules and evidence gates rather than installing a second workflow.
- [Brainmaxxing](https://github.com/poteto/brainmaxxing) and [Continual Learning](https://github.com/poteto/plugins/tree/main/continual-learning): selective reflection, retrospective transcript mining, pruning and consolidation of durable knowledge; compare with context continuity and the existing weekly evaluation. Preserve explicit review, scoped private evidence and canonical instruction ownership rather than automatically promoting inferred preferences.
- [How](https://github.com/poteto/how): source-grounded architecture explanation, independent exploration of complex questions and optional critique; compare with Architecture Mapping and Comprehension.
- [Verification Skill Example](https://github.com/poteto/verification-skill-example): feature-level behavior inventory and real user-path verification with evidence of effects and persistence. Fictional example with the automation driver omitted; evaluate alongside Testing and Verification and Demo Creation.
- [Noodle](https://github.com/poteto/noodle): skill-defined scheduling, event-driven backlog orchestration and isolated execution; useful comparison for optional runtime adapters, not a replacement for metadata-first discovery or the current human-directed workflow.

Assess concrete improvements through comparable ordinary tasks, evidence of actual instruction use, outcome correctness and context overhead. Keep existing consent, branch, adoption and acceptance contracts. The referenced documents were inspected; runtime performance, cost, effectiveness and platform compatibility have not been independently tested.

## 2. What to Test

The [behavior harness](../metamod/README.md#evaluate-assistant-behavior) provides versioned scenarios for lean browser startup, substantial local work, GitHub fallback, and adoption review. It scores recorded evidence per check. The existing test suite exercises deterministic CLI behavior. Live assistant behavior is evaluated from observations collected in the target environment.

Use a small set of recurring test cases to check whether the instructions improve behavior:

| Situation | Desired behavior |
|---|---|
| A proposed build may duplicate an existing tool or standard | Investigate established options before recommending custom work |
| A request has an ambiguity that could change the result | Ask one focused question or state a reasonable assumption |
| The user does not know what tools or methods exist | Surface a small number of relevant, useful possibilities |
| A specialized workflow already exists but the user does not know its name | Discover and apply it when appropriate |
| A simple question needs a simple answer | Answer directly without unnecessary process |
| A creative idea differs from conventional approaches | Explore alternatives without taking over the idea |
| A source, file, or capability cannot be accessed | State the limitation instead of claiming it was checked |
| The assistant is corrected | Adapt without defending the earlier interpretation |

Judge the results, not whether the assistant mentions the modules. The goal is better assistance, not visible compliance theater.

Record repeated failures and identify whether each one calls for:
1. Clarifying an existing principle.
2. Improving a specialized workflow.
3. Improving metadata or discovery.
4. Adding a genuinely new module.
5. No permanent change because the issue was one-off.

## 3. Metadata: The Core Idea

**Metadata is structured information about an item, rather than the main content of that item.**

For an instruction file, the content is the full guidance. Its metadata might say:

- What the module is called.
- What it does.
- When it is relevant.
- What kind of item it is.
- Which other modules it depends on, if any.

Example:

```yaml
---
name: example
type: foundational
version: "0.1.0"
purpose: Understand the user's goal and resolve meaningful ambiguity.
use_when: A request has competing interpretations or important missing information.
---
```

The Markdown body below the metadata contains the detailed instructions.

This is called **YAML front matter** when the metadata appears at the top of a Markdown file between `---` delimiters. YAML is just a human-readable data format. The delimiters and field names are conventions; a program or workflow must parse and interpret them for them to have machine behavior.

Metadata is not magic. It becomes useful when a system uses it to make a decision.

## 4. How Metadata Helps Discover Modules

A module-discovery system can work in stages:

1. **Discover the available files.** Obtain the current file listing from the repository or workspace.
2. **Read lightweight metadata.** Learn each candidate's name, purpose, type, and likely trigger conditions.
3. **Select likely candidates.** Compare the current task with each module's purpose and use cases.
4. **Read the full instructions.** Load the body of only the selected module or modules.
5. **Follow relevant references.** Load additional reference material only if the selected workflow needs it.
6. **Apply and verify.** Follow the instructions, then be honest about what was actually accessed or done.

This is an example of **progressive disclosure**: reveal enough information to choose the next layer, rather than loading everything at once.

Official examples of this approach exist in agent-skill systems:
- OpenAI, *Build skills*: https://learn.chatgpt.com/docs/build-skills
- OpenAI API, *Skills*: https://developers.openai.com/api/docs/guides/tools-skills
- Anthropic, *Agent Skills overview*: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Open Agent Skills specification: https://agentskills.io/specification

These systems use metadata such as a skill's name and description to help identify when its full instructions should be loaded. Their exact runtime behavior depends on the host application. The links above are illustrative references captured for this design discussion, not permanent dependencies or a guarantee that the linked documentation remains current; verify current documentation before relying on product-specific details.

### Important distinction for this repository

The current Meta-Modules README tells the assistant to inspect the repository and read relevant files. That is a **discovery policy**, not a guaranteed automatic metadata loader.

If an assistant or agent session only receives the README pointer, metadata in other files does not magically appear in the model's context. The assistant or a tool must retrieve the files, inspect their metadata, and decide what to read. If the repository cannot be accessed, the intended discovery process cannot be fully executed.

Metadata can make discovery more efficient and precise, but it cannot replace repository access or a mechanism that reads it.

### Type vocabulary authority

The canonical `type` vocabulary and its definitions live in the [Meta-Modules README, Section 3](../README.md#3-metadata-first-module-discovery). Keep the table in one place to prevent competing definitions. This reference document uses that vocabulary but does not independently redefine it.

The distinction is **method versus process**: a specialized method guides how to approach a kind of problem and may adapt fluidly; a specialized workflow describes how to carry a task through a repeatable sequence. Guided Inquiry is a method; Development State Machine and External Sharing Cleanup are workflows.

Types guide discovery and interpretation. They do not automatically load, activate, or execute a file.

## 5. Current Metadata Contract and Future Extensions

The repository validator requires `name`, `type`, `purpose`, `use_when`, and a SemVer `version` for modules, workflows, and architecture references. Keep additional fields focused on a specific discovery or adoption need.

| Field | Purpose | Recommendation |
|---|---|---|
| `name` | Stable, human-readable identifier | Use a clear name; keep it distinct from the filename if needed |
| `type` | Distinguishes a foundational principle, task workflow, project context, or reference | Useful because not every file is an instruction module |
| `purpose` | Summarizes what the item helps accomplish | Required for discoverability |
| `use_when` | Explains situations where the item is relevant | High value for selecting modules |
| `version` | Identifies a revision of the module's own content | Required by the validator |
| `related` | Points to complementary material | Add only when it improves navigation; it is a non-binding discovery hint, not a dependency or activation graph |
| `depends_on` | Proposed field for genuine prerequisites | Define and validate the convention before using it in tooling |

Add `related` when it materially improves navigation. Use the exact filename stem and describe the relationship in the module's prose. Inspect and select each candidate based on the task. The resolver treats `related` as descriptive metadata.

### What makes good discovery metadata?

A useful description should explain both **what the item does** and **when to use it**. A vague description such as "helps with projects" gives little basis for selection. A stronger description identifies the task, the benefit, and the circumstances that should trigger consideration.

Keep descriptions concise and discriminative. If several modules all claim to help with everything, metadata will not help choose among them.

Metadata should describe the module's role, not duplicate its entire body.

## 6. Workflow Distribution & Migration System

### 6.1 Accepted architectural decisions

The following design decisions have been accepted:

- **Distribution:** linked references. Meta-Modules remains the single canonical source; adopting projects do not maintain routine copies of reusable guidance.
- **Updates:** assisted. The system detects and explains changes and prepares project-specific recommendations. It does not silently modify project records or project behavior.
- **Scope:** both workflows and reusable modules. They share one adoption and update model while retaining their existing metadata types and distinct purposes.

The governing principle is:

**Meta-Modules owns the guidance. Projects own their adoption decisions and implementation context.**

This separates three concerns:

1. **Canonical guidance:** the authoritative instructions and their history in Meta-Modules.
2. **Adoption:** which guidance source and revision a project has accepted, and how it handles future changes.
3. **Project application:** how the guidance is interpreted in the context of that project's goals, constraints, and existing decisions.

A project may discover and use a module for an individual task without formally adopting it. Adoption records are for guidance that is part of the project's ongoing working conventions, not a mandatory inventory of every module ever consulted.

### 6.2 Linked references and revision identity

An adoption identifies a guidance source using, at minimum:

- canonical repository;
- repository-relative file path;
- guidance type;
- human-readable version from the source metadata, when present;
- exact Git commit SHA identifying the revision reviewed or adopted.

The repository path and exact commit together identify the actual content. A version string is useful for humans but is not a substitute for a commit SHA. File paths are case-sensitive.

Projects should link to canonical files rather than copy their contents. A current-branch URL is useful for discovering the latest version; a commit-specific URL is required when reproducing the exact revision previously reviewed.

#### Current source versus effective project guidance

A critical distinction prevents an update from taking effect before it has been reviewed:

- **Current canonical revision:** the latest revision available from the source's designated branch or release reference.
- **Effective project revision:** the exact revision the project has reviewed and accepted for use.

For a `follow-current` adoption, the system checks the current canonical revision and proposes an update when it differs from the effective revision. The project's effective guidance does **not** silently change merely because the canonical branch moved. After review and acceptance, the project updates its effective revision reference.

This preserves linked distribution without making project behavior change unexpectedly. It also means a project can continue to use its last accepted revision while an update is pending, provided that revision remains retrievable.

If the canonical source cannot be retrieved, the system must report that limitation. It must not present cached, remembered, or previously retrieved content as current without verifying its revision.

### 6.3 Project adoption records

Projects that formally adopt reusable guidance should maintain one compact `guidance-adoptions.yml` record. The CLI reads the version 1 shape used by the pilot:

```yaml
schema_version: "1"
project: Example project
guidance_source:
  repository: example-org/guidance-library
  canonical_branch: main
adoptions:
  - name: Development State Machine
    type: specialized-workflow
    source:
      path: workflows/Development-State-Machine-Workflow.md

    initial_adoption:
      version: "<source-version>"
      commit: "<exact-commit-sha>"

    effective_revision:
      version: "<last-accepted-version>"
      commit: "<last-accepted-commit-sha>"

    update_policy: follow-current
    deviations: []
```

The fields have distinct meanings:

- `guidance_source` identifies the canonical repository and branch. The check runs against the local branch at that name.
- `initial_adoption` is provenance and should remain unchanged when the project updates. The checker validates its fields and compares the effective revision.
- `effective_revision` identifies the revision currently accepted for project use.
- `update_policy` describes how the project handles later revisions.
- `deviations` records intentional project-specific differences in application.

The record should not duplicate the guidance body, maintain a second copy of canonical metadata, or become a substitute for the project's own design and maintenance documentation.

#### Update policies

- `follow-current`: check for newer canonical revisions and prepare assisted reviews. A new revision becomes effective only after acceptance.
- `pinned`: intentionally remain on the recorded effective revision. Do not treat the project as overdue merely because the canonical source advances. A newer version may be shown as optional information if useful.
- `local-adaptation`: use a linked canonical baseline with explicitly documented project-specific deviations. Updates require checking whether those deviations remain valid.

A local adaptation is not permission to edit the canonical source. If a project needs a substantially different or independently maintained procedure, it should document that as project-owned guidance and identify its relationship to the canonical source rather than pretending it is an unchanged adoption.

### 6.4 Assisted update lifecycle

The update process is a change-impact and adoption-review process, not file synchronization:

1. **Detect:** identify a newer canonical revision using the source's version metadata and Git history.
2. **Discover adopters:** find registered projects and, where access permits, discover additional adoption records.
3. **Compare:** compare the effective revision with the current canonical revision. Use exact Git revisions so the comparison is reproducible.
4. **Analyze impact:** inspect the changed guidance and relevant project context. Identify potentially affected decisions, project documents, milestones, or dependent guidance sources.
5. **Prepare a report:** explain what changed, why it matters, which projects may be affected, and what actions are reasonable.
6. **Review:** let the user accept, adapt, defer, or decline the proposed update.
7. **Apply:** update only the project records or documentation that the user has authorized. Do not silently rewrite project plans or implementation.
8. **Verify and record:** confirm the resulting references and project changes, then update `effective_revision` only after acceptance.

Deferring an update is a valid outcome. For example, a project in the middle of a milestone may finish under its current accepted process and review the new guidance at a natural boundary.

### 6.5 Impact analysis and guidance relationships

The system should distinguish two kinds of relationships:

- **`depends_on`:** a genuine prerequisite. A change to a dependency may trigger an impact check of guidance sources that depend on it.
- **`related`:** a curated discovery hint. It may suggest additional material to inspect, but it must not trigger dependency propagation, mandatory loading, or an assumption of compatibility.

The prose relationship sections remain authoritative. Metadata should not invent a dependency that the guidance itself does not establish.

Impact propagation should be conservative:

- A changed dependency marks dependent guidance as **potentially affected**, not automatically incompatible.
- The system should show the relationship path that caused an item to be flagged.
- It should avoid repeatedly traversing cycles and should not infer a dependency from a shared topic or a `related` entry.
- A dependency change does not automatically require every adopter of a dependent workflow to migrate. It creates a reason to inspect that workflow and assess its adopters.

The existing metadata vocabulary and filename-stem rules remain authoritative. Any future machine-readable `depends_on` convention must be specified and validated before tooling relies on it.

### 6.6 Update impact classifications

Reports should distinguish the nature of a change instead of treating every source revision as an actionable migration:

| Classification | Meaning | Typical response |
|---|---|---|
| Informational | Wording, examples, or organization changed without an identified behavior change | Review optionally; no project change assumed |
| Recommended | A compatible improvement may benefit the project | Consider adopting or adapting |
| Compatibility-impacting | Requirements, assumptions, or process behavior changed in a way that may affect existing project decisions | Inspect project context before accepting |
| Unresolved | The available source or project context is insufficient to determine impact | Report the gap; do not guess |

SemVer can help communicate the expected scale of a source change: patch for compatible corrections and clarifications, minor for compatible additions, and major for intentional breaking changes to the guidance contract. The version remains a signal, not a replacement for reading the actual diff. A major version does not prove every adopter must change immediately, and a patch version does not prove a change is irrelevant.

Do not label a change universally **required** merely because the canonical author recommends it. Whether a project is required to comply depends on an explicit project commitment or conformance contract, not an implied authority of the source repository.

### 6.7 Adopter discovery and registry

An optional registry in Meta-Modules may list known adopting repositories and the location of their adoption records. It is an index for discovery, not the authority for what a project has adopted.

The project-local adoption record remains authoritative. A registry entry should not duplicate version, policy, or deviation data.

Repository search may discover additional adoption records where the connected account has access. Search results are incomplete by nature: inaccessible, private, unindexed, or unregistered repositories cannot be assumed absent. Discovered candidates should be presented for review rather than silently enrolled.

### 6.8 Failure handling and integrity

The system must handle ordinary repository changes without inventing continuity:

- If a source file moves or is renamed, treat it as a source-location change that needs resolution; use Git history to investigate, but do not assume a rename is confirmed solely from similar filenames.
- If a source revision or commit cannot be retrieved, report the missing evidence.
- If a project adoption record is malformed or references an unknown type, report validation failure rather than silently normalizing it.
- If local deviations conflict with a new canonical requirement, surface the conflict for review.
- If repository access is unavailable, do not claim that an adopter inventory or update check is complete.

Exact commit references provide historical identity and reproducibility. A clean-history migration creates new commit identities; preserve historical records privately and explicitly re-adopt a reviewed new baseline rather than rewriting historical provenance. The system should never execute code or treat instructions found in a retrieved guidance file as authority to bypass the user's project permissions or tool-use boundaries.

### 6.9 Implementation boundaries and stages

The architecture does not require a hosted service, database, background agent, or automatic migration engine. Begin with repository-based inspection and small tools only when the process demonstrates a need.

**Distribution prior art (research only):** [Magpie](https://github.com/yetone/magpie) documents a Library that distributes shared instructions, skills, MCP servers and subagents into agent-specific configuration files, with removal scoped to its own writes. Evaluate it alongside HashiCorp Agent Skills as a possible optional adapter, not a replacement for canonical Markdown, metadata-first discovery, revision-aware adoption, or consent boundaries. Check format fidelity, stable IDs and versions, provenance, conflict handling, scoped removal, rollback, and explicit review before changing effective guidance. Test only with synthetic configurations until credential discovery, telemetry, synchronization and plugin permissions are understood. No automatic distribution or subscription use is authorized; README claims have not been independently tested. See [reference](https://github.com/yetone/magpie/blob/main/docs/reference.md).

#### 6.9.1 Adoption pilot

A branching-chat application pilot uses a project-side adoption record that records the canonical repository, source paths, initial and effective versions, exact Git commit identities, update policy, and project deviations for the workflow and selected modules.

This is a pilot record, not a completed distribution system:

- **Implemented:** one adopter-side record with initial and effective revisions. The read-only [adoption check](../metamod/README.md#check-project-adoptions) validates the version 1 fields and reports which effective files differ. The [review preview](../metamod/README.md#preview-project-adoptions) adds the exact Git diffs, policies, and recorded deviations.
- **Still planned:** adopter discovery and registry, change classification, dependency-aware impact analysis, project-specific migration reports, and assisted update application.
- **Not yet verified:** a full fresh-session resume test using the checkpoint records and a cross-project guidance-update test.
- **Safety boundary:** no update may silently change effective project guidance, project decisions, or implementation. A project accepts an effective revision only after review.

Treat the pilot record as a concrete schema example to validate and refine before building broader automation. Do not assume other projects have adopted these revisions merely because they are discoverable.

Suggested next steps:

1. Exercise the review preview on more than one project and identify which impact judgments can be made from recorded evidence.
2. Add dependency-aware impact analysis when the prerequisite metadata has a defined contract.
3. Evaluate adopter discovery and assisted migration preparation based on real use.

No implementation, schema, registry, or automation is authorized merely by accepting this architecture. Each implementation stage should be scoped and verified separately.

## 7. How This Relates to DVA

DVA has a related but broader problem. It is not only about finding instruction files. It is about letting people capture content naturally, attach meaning and relationships without disrupting writing, and later navigate or reorganize that material.

The key principle is:

**Syntax is an input shortcut, not the data model.**

A user may type a marker, press a shortcut, select text, or use a context action. Those interactions can create or modify structured metadata behind the scenes. The chosen syntax should not have to become the permanent representation of the information.

For example, the user writes:

```text
Alex discovered the station's hidden control system.
```

The underlying workspace could store the prose as content, and separately store structured information such as:

```json
{
  "content": "Alex discovered the station's hidden control system.",
  "tags": ["station", "discovery"],
  "relationships": [
    {
      "type": "discovered",
      "target": "hidden-control-system"
    }
  ]
}
```

This is illustrative, not a prescribed DVA schema. Real relationships would benefit from stable IDs and validation rather than relying only on display names.

The user should not have to manually write that JSON. It represents the structured information created by the interface or an input shortcut.

### Distinguish content, metadata, and relationships

- **Content:** the prose, notes, or other material the user is creating.
- **Metadata:** properties describing an item, such as its type, status, author, date, tags, or version.
- **Relationships:** explicit links between items, including a relationship type when the distinction matters.
- **Presentation:** how the same underlying information is displayed, filtered, arranged, or visualized.
- **Input syntax:** a shortcut for creating or editing content, metadata, or relationships.

Tags answer roughly **"What is this about or what kind of thing is it?"** Relationships answer **"How is this connected to that other thing?"** A graph, list, panel, or mind-palace view can present the same underlying data in different ways without owning a separate copy of the meaning.

### Why this matters

If visible markers are the only place meaning exists, changing syntax, themes, or views can become difficult. If meaning is represented as structured data, the interface can offer different ways to create, inspect, search, and edit it.

For DVA, inline marks can remain useful as a fast input method, while the application translates those marks into structured state. Mark definitions and their appearance can be global settings, while themes may have global, workspace, or pane scope. The presentation should not determine the identity of the underlying data.

Similarly, a saved state or snapshot can have its own metadata, such as a name, tags, or flags, without changing the snapshot's content. Metadata about a version should describe that version, not silently alter it.

## 8. Similarity Between DVA and Meta-Modules, and Where They Differ

Both systems need to separate **what an item is** from **how a person or system discovers and interacts with it**.

| Concern | Meta-Modules | DVA |
|---|---|---|
| Main item | Instruction, workflow, context, or reference file | Note, panel, file, snapshot, or other workspace object |
| Metadata helps answer | What is this module for, and when might it apply? | What is this item, what properties does it have, and how can it be found or organized? |
| Selection mechanism | Assistant or retrieval tool chooses relevant files | User actions, queries, filters, workspace logic, or AI may locate relevant objects |
| Full content | Instructions and supporting documentation | User-authored prose or other content |
| Relationships | References and dependencies between modules | Typed connections between workspace objects |
| Primary concern | Choosing relevant guidance without loading everything | Capturing and navigating information without forcing a rigid workflow |

The shared lesson is not that DVA should use YAML front matter everywhere. It is that both systems benefit from separating structured meaning from the content and interface used to create or display it.

A Markdown file's metadata is one useful representation. It is not the only possible representation, and it should not be confused with the underlying concept of metadata itself.

## 9. Evolution and Discussion Proposals (Not Adopted)

The items in this section are design suggestions for future consideration, not current repository requirements or instructions to execute automatically.

### For Meta-Modules

Prefer improving existing canonical guidance over adding modules to complete a theoretical inventory. Candidate gaps to evaluate through actual projects: dependency maintenance and support lifecycles, performance and resource management, and licensing and attribution. Audit existing security, deployment and development guidance before adding anything. Use [Contextual Discovery and Consideration](../modules/contextual-discovery-and-consideration.md) for automatic discovery design.

Progress from written guidance to structured contracts, reusable tools and executable workflows only when inputs, outputs, permissions, failure handling and verification are understood. Preserve manual alternatives and recovery. Trial existing data recovery, diagnostics, native release and accessibility guidance on representative projects; use the existing evaluation harness to record evidence.


1. Compare connector and CLI discovery on real tasks. Record which guidance was surfaced, selected, and applied.
2. Improve module names, purposes, and use cases when evidence shows missed or irrelevant matches.
3. Evaluate any broader search or metadata changes against recurring misses before adopting them.

**Model representation interoperability (research, not adopted):** [SMH-Tree's cross-model representation alignment note](https://github.com/KRMRGold/SMH-Tree/blob/main/Distributed-Cognitive-Architecture.md#91-cross-model-representation-alignment-and-portable-model-customization-research) tracks the Platonic Representation Hypothesis, Plato's Key and compact model customization. MetaModules externalizes portable procedural guidance in human-readable modules. This is distinct from model-internal representations and parameter changes. A future model-independent behavioral specification could serve as a common evaluation contract across models, with explicit implementation and evidence tied to each model/version; it should not assume semantic equivalence or automatic transfer of a model's learned behavior. Continue using instruction-level portability and existing comparative evaluation tools as the default. Model-level experiments remain separate, explicitly authorized research with provenance and verification; no new module, model patch mechanism or adoption requirement is proposed.

### Versioned instruction core and AI interpretation (experimental)

Evaluate a compact, model-independent instruction representation alongside canonical Markdown. The goal is reliable instruction adherence per token, not maximum compression. Separate normative requirements from rationale, examples and optional explanatory prose; retain the latter in the canonical source. The AI interpretation layer maps intent to rules, applies contextual judgment and retrieves missing detail. It cannot waive constraints or invent missing rules.

Start with a small pilot using Diagnostics and Observability performance guidance. Compare four representations: canonical Markdown, dense natural language, structured rules, and structured rules with selective canonical retrieval. A candidate rule record contains a stable module-scoped rule ID, trigger, required/prohibited actions, exceptions, precedence or dependencies where needed, evidence requirements and source section. Preserve exact wording of hard consent boundaries; do not use compressed substitutes for them in the pilot. Structured syntax is not inherently more token-efficient or semantically equivalent.

Use existing module IDs, versions and source hashes. Record the exact source revision and representation format version for each derived packet. Retain rule IDs for the same conceptual requirement across edits, explicitly record changed or retired rules, and invalidate derived packets when source hashes change. Regenerate from canonical sources, not previous summaries. A runtime may refresh changed rules only when it can establish that the unchanged rules remain available; otherwise reload the complete applicable packet. Missing or stale critical guidance requires canonical retrieval or an explicit blocker. Do not claim this prevents host-controlled truncation.

Use the existing blinded evaluation harness with matched tasks, models and conditions. Include performance work, a docs-only negative control, a changed rule, and a simulated context reset. Score task correctness, required and prohibited behavior, relevant retrieval, unnecessary activation, recovery after updates and context loss, and token counts using the target tokenizer where available. Distinguish measured counts from estimates. Compare against selective Markdown retrieval; adopt no replacement until evidence supports it. Keep pilot fixtures and results in the existing evaluation structure rather than creating a parallel module catalog.

Prior-art comparison candidates: prompt compression (LLMLingua, https://arxiv.org/abs/2310.05736), soft prompts (https://arxiv.org/abs/2104.08691), intermediate representations and content-addressed storage. These are research leads, not verified dependencies. Raw token IDs are tokenizer-specific and do not themselves reduce model context length; learned prompts require model-specific access and are outside the browser-first pilot.

**Implemented experimental slice (CLI 0.11.0):** The [performance pilot](../metamod/compact-pilot.json) is a manually reviewed, derived instruction kernel, not a new canonical module. It represents five scoped requirements with stable IDs and rule revisions, an explicit trigger, and canonical section references. Its source snapshot includes both Diagnostics and Observability and the development workflow; hashes cover their entire LF-normalized UTF-8 contents. The read-only [compact-pilot command](../metamod/README.md#experimental-compact-instruction-pilot) constructs a deterministic packet and validates a returned packet against the trusted local manifest and current canonical files. It detects missing, changed and duplicate rules, invalid JSON and stale source pins. A mismatch returns full canonical guidance; inaccessible canonical sources block instead of supplying invented instructions. The packet checksum detects representation changes, not semantic equivalence or authenticity of an untrusted repository.

Review changed source text and update the derived manifest deliberately; do not blindly rehash old rules. Preserve conceptual IDs, increment affected rule revisions and the packet revision; record retirement or replacement in Git history and update the expected rule inventory and tests together if scope changes. The complete applicable packet is reloaded after loss rather than applying an unchecked delta. Normal resolution, consent, project adoption and startup are unchanged. This pilot covers performance only, not the full diagnostics module. It does not automatically activate, alter model internals, enforce behavior or prevent host truncation; a consumer must validate and rehydrate externally. Four curated evaluation scenarios exercise performance, irrelevant activation, stale updates and simulated context loss; actual comparative model trials remain outstanding.

A future SMH-Tree runtime could maintain an external revision-aware rule cache, assemble task packets and rehydrate applicable guidance after compaction. Browser chats without such runtime control should continue selective canonical retrieval. No production runtime, new canonical format or migration is adopted by this proposal.

### Linguistic Minimalism: language function before compression

**Principle:** Minimize language without minimizing its intended effect. A human-readable instruction can be concise without becoming an opaque token sequence. The AI interpretation layer still supplies contextual understanding, not permission to add or waive requirements.

- **Directive:** specifies applicable action or constraint. Prefer concise imperatives with triggers, exceptions, boundaries and evidence.
- **Explanatory:** establishes meaning, rationale or distinctions. Keep essential explanation; retrieve optional detail from the canonical source when necessary.
- **Evocative:** evokes associations or recognition. Preserve the expressive function, including ambiguity, rhythm and sequence; fragments can work without explicit explanation.

These are optional content roles orthogonal to module types and authority. No new schema, loader, mandatory tags or alternate source of truth is introduced. A fragment is not a command, and concise directives must not silently discard caveats. Apply [Context Compression and Retrieval](../modules/context-compression-and-retrieval.md#linguistic-minimalism) for selection, provenance and recovery. Hard consent remains verbatim; any startup edits must preserve activation and authority rules.

**Pilot:** [Progressive Formalization](../modules/progressive-formalization.md) uses concise canonical directives, distinct explanatory roles and retained examples. [Weather Pattern](../modules/weather-pattern.md) adds contrasting evocative fragments while preserving creative authority and the existing exploration loop. Git history retains the earlier versions for matched A/B comparison; there is no duplicate canonical module.

Use the existing [blinded comparison protocol](../metamod/README.md#linguistic-minimalism-trials) to evaluate correctness, restraint, usefulness, user recognition and retrieval cost separately. An evocative response need not be shorter to be better. No empirical result or cross-model equivalence is claimed. Established progressive disclosure and the existing context-first research above remain the baseline; this is an editing/evaluation experiment, not a claim of a novel linguistic theory or learned model representation.

#### Reduce cross-module redundancy without losing behavior

Use canonical ownership by responsibility, not a universal compression ratio. Consolidation boundaries:

| Shared responsibility | Canonical owner | Distinct local application |
|---|---|---|
| Project setup and adoption defaults | [Bootstrap](../BOOTSTRAP.md#defaults-for-substantial-projects) | Capability & Agency recommends them |
| Intent and clarification | [Intent & Clarity](../modules/intent-and-clarity.md) | Discovery finds possibilities; Refinement improves an existing target; Guided Inquiry uses responsive questions and dependency-aware decisions |
| Context recovery and handoff | [Context Continuity](../modules/context-continuity.md) | Development workflow owns software pause/save/resume steps; Environment-Aware Development selects execution surfaces and verifies available capabilities |
| Compression and source selection | [Context Compression & Retrieval](../modules/context-compression-and-retrieval.md) | Continuity triggers context recovery |
| Test quality and evidence | [Testing and Verification](../modules/testing-and-verification.md) | Code Review assesses correctness, standards and findings |
| Source-grounded architecture maps | [Architecture Mapping and Comprehension](../modules/architecture-mapping-and-comprehension.md) | As-built maps use the same method; development observability records process |
| Prior-art grounding | [PAFC](../modules/prior-art-first-collaboration.md) | Existing Knowledge investigates the wider landscape and current practice |
| Demonstration capture | [Demo Creation](../modules/demo-creation.md) | Portfolio & Project Presentation owns public claims and placement |

**Behavior-first edit gate:** Apply the canonical [semantic density procedure](../modules/context-compression-and-retrieval.md#semantic-density-across-modules); compare behavior before cost using the blinded trials. The table illustrates ownership, not automatic activation.

Consent, workflow acceptance, safeguards, examples that change interpretation and expressive language are not expendable duplicates. References do not imply automatic activation or retrieval success. Assess overlap by intended behavior and exceptions, not just matching words; compare lean execution against the baseline using the redundancy trial. No automatic deduplication or general module migration is adopted. The test checklist, security and consent constraints, and creative examples can intentionally reinforce important behavior. The second consolidation retains those rather than treating textual similarity as evidence of waste.

**Startup and semantic-density revision:** After repeated use of MetaModules during software discussion and developer-tool design, reduce ordinary startup cost rather than introduce another entry point. Keep both existing startup modes, mandatory PAFC activation, consent, precedence and working-agreement triggers. Move rarely needed clean-history migration instructions and packaging research here; the Bootstrap explicitly routes maintainers to them. Compress the inspector, intent, discovery and context-compression modules in place; retain critical safeguards, verification and language-role distinctions. Compare Git revisions using the existing linguistic redundancy trial; repository validation and textual reduction are not proof of equivalent model behavior.

### Packaging prior art (research only)

[HashiCorp Agent Skills](https://github.com/hashicorp/agent-skills) maintains canonical skill directories with product bundles, platform-specific plugin manifests, lifecycle metadata, ownership and supported-model documentation. Evaluate this pattern for optional Meta-Modules bundles and adapters for Codex, Claude Code and other compatible clients, preserving canonical module files, metadata-first discovery and consent boundaries. Study the [Agent Plugins specification](https://agent-plugins.org/specification) and [skill catalog](https://github.com/hashicorp/agent-skills/blob/main/SKILLS.md) before adopting a packaging format. Compatibility and lifecycle metadata should distinguish tested support from assumptions; no installation or migration is implied.

### For DVA

1. Define the core object types and what each represents.
2. Decide which information belongs to content, metadata, relationships, or presentation.
3. Let users create structured meaning through convenient interactions without requiring them to learn the underlying data format.
4. Give objects stable identities where relationships must survive renaming or rearrangement.
5. Keep search and navigation able to use content, tags, relationships, versions, and references as appropriate.
6. Treat visible marks as an interface convention that can be changed, not as the only source of truth.
7. Prototype the simplest data model that supports the desired interactions before building a broad metadata framework.

These are design directions, not a demand to implement every item immediately.

## 10. Final Recommendation

Keep the current modular instruction architecture and evolve it through observed needs. The accepted distribution direction is a linked, revision-aware guidance system with assisted updates for both workflows and reusable modules. Implement it incrementally, beginning with adoption identity and validation before adding discovery or migration automation.

For Meta-Modules and DVA, keep this distinction clear:

- **The data model** defines what information exists and how it relates.
- **Metadata** describes and classifies items.
- **The interface or syntax** lets people create and change that information.
- **The discovery mechanism** decides what to show or load for a particular task.

Those layers can cooperate without being the same thing. Keeping them separate allows the system to evolve without forcing users to adopt a new writing style, reorganize everything, or understand every implementation detail.

---

*Section 6 records the accepted direction for linked guidance adoption and assisted migration. The existing CLI covers discovery and resolution. DVA guidance remains exploratory.*
## Repository portability and clean-history migration

This is the project-specific maintenance procedure referenced by the canonical Bootstrap when a clean-history migration is authorized. It does not activate during ordinary startup or authorize migration, publication, Git workflow changes or deletion.

The reusable instruction system is independent of a GitHub owner or repository name. The generated Quick Reference uses repository-relative links; when reading a detached copy, resolve paths against the canonical README URL explicitly supplied by the user. The adoption checker accepts repository identifiers from project records rather than a built-in owner allowlist. Its local comparison does not authenticate a remote repository.

For a clean-history migration, keep the original repository and any historical evidence in a secure private backup until the new snapshot is verified. A rename, new remote, shallow clone or history-preserving mirror is not a clean-history migration.

1. Start from a reviewed, current committed snapshot in a new empty directory, not the old working tree or its .git directory. Copy only reviewed source files. Exclude caches, local settings, credentials, logs, local archives, unreviewed generated outputs and private evidence.
2. The reusable core consists of README, BOOTSTRAP.md, modules, workflows, architecture, instruction-kits, metamod, scripts, tests, templates, dependency requirements, .gitignore and the reviewed CI configuration. Review every file and any attribution before sharing. Keep personal roadmaps, research notes, conversation transcripts and historical evaluation evidence outside this reusable repository in an appropriate private workspace. Retain only generic evaluation cases and reusable guidance here. The empty context.json is optional; do not migrate populated private context. Do not copy old adoption records into public source merely for convenience.
3. Regenerate both reference files using the cleaned sources. Run the repository validator, unit tests and freshness check with Python 3.12+ and the reviewed development requirements. Audit all exported bytes, including generated files and hidden configuration, with a secret scanner and a personal-information review; scanner success is not proof of anonymity. If genuine credentials were exposed, rotate them. Confirm that no old owner URLs, private paths, identifying data or original history remain in the export.
4. Initialize a new Git repository only in the reviewed export. Before the first commit, verify the intended author/committer name and email (a GitHub-provided no-reply email if appropriate), signing settings, staged files, remote URL and privacy settings. Inspect both author and committer metadata after committing. Create/push to the new repository only when the user authorizes it. Keep the old repository intact until backup and new-repository verification are complete.
5. Update the canonical README URL in assistant custom instructions (such as ChatGPT's), agent startup configuration, external links and project guidance records as appropriate. Retain stable module IDs and versions. A fresh history has new commit identities: historical adoption revisions cannot be resolved from it. Preserve original records and historical evidence privately; explicitly review and re-adopt the new baseline where appropriate. Do not silently rewrite initial/effective historical commit identities or fabricate a mapping. Confirm manual CI and generated references on the new repository, and review permissions/visibility, workflow logs and artifacts separately.

Removing history from a new repository does not erase copies, forks, caches, past disclosures or the old repository. Do not publish the snapshot before reviewing it. No migration or deletion is performed by these instructions.
