---
id: development-observability
name: Development Observability
type: specialized
version: "0.1.0"
related: [architecture-mapping-and-comprehension, milestone-specification-and-reconstruction, context-continuity, diagnostics-and-observability]
purpose: Inspect the recorded development process of a project, including context, iterations, decisions, verification and AI resource consumption.
use_when: Review how a project was built, investigate development cost or context overhead, or plan optional instrumentation for retrospective analysis.
---

# Development Observability

## Scope

Distinguish three complementary views: the accepted software architecture (what was built), the development provenance (how it was built), and reconstruction benchmarking (what it takes to build equivalent behavior again). Use the architecture mapping and milestone reconstruction modules for the first and third views. This module covers the second. It is optional, not a mandatory development stage.

## Capture the minimum useful evidence

- Associate runs, sessions, tasks, milestones and iterations with stable IDs and source revisions. Connect model calls, context compilation, retrieval, tool calls, tests, retries, failed approaches, decisions and human interventions when recorded.
- Record context source references and versions, inclusion/exclusion or transformation evidence where exposed, provider/model/settings, timestamps, outcomes and acceptance evidence. Prefer references and minimal metadata over duplicating conversation content. Do not claim access to hidden reasoning or unexposed provider context.
- Record provider-reported input/output tokens and cached or reasoning-token breakdowns when available, distinguishing subsets from additive counts. Keep estimates (with tokenizer/model/method) separate from measured usage and unknown values; unknown is not zero. Record elapsed time and known charges separately from token counts, including currency, pricing date and whether charges are actual or estimated.
- Preserve failed and abandoned iterations in totals. Use unique call IDs to avoid counting shared branch ancestry, parent spans, cached-token subsets or retried telemetry twice. Distinguish per-task, per-milestone, whole-project and cumulative versus incremental usage; report coverage and unallocated usage. Distinguish AI consumption from human time and other resource costs.
- Reuse existing local logs, Git history, test evidence and authorized exports before adding instrumentation. Consider provider-neutral OpenTelemetry GenAI conventions and optional local Arize Phoenix inspection rather than building a replacement tracing stack by default.

## Retrospective views

For a completed project, identify the accepted revision and available evidence. Offer a compact timeline or drill-down tree of milestones, iterations, decisions, calls and outcomes; a context-source breakdown; and measured/estimated resource totals with coverage and gaps. Link events to relevant commits, specifications and acceptance tests. Git history and current source can establish some implementation evolution but cannot establish missing prompts, discarded context, exact historical token use or unrecorded attempts. Do not substitute a new reconstruction run for historical cost.

Start with an on-demand summary or a small structured local event record. Add automated aggregation or interactive inspection only when useful. Keep evidence private by default; exclude credentials, personal paths and unnecessary raw prompts/tool results; scope access, retention and export. Do not publish private traces in a repository or send context to external services without authorization.

## Relationship to benchmarking

Use [Milestone Specification and Reconstruction](milestone-specification-and-reconstruction.md) for fresh-session experiments comparing original development against equivalent rebuilds. Preserve the original development record and separate measured experiments from estimates or counterfactuals. Do not require paid inference, new dependencies or a benchmark for every completed project.

Prior art: [OpenTelemetry GenAI semantic conventions](https://github.com/open-telemetry/semantic-conventions-genai), [Arize Phoenix](https://github.com/Arize-ai/phoenix), and version-controlled decision records. Evaluate applicable contracts and tool support before adoption.

## Success criteria

The user can inspect available evidence of how a project evolved, identify costly iterations and context overhead, understand what remains unknown, and compare reproducible measurements without conflating the original development process with reconstruction.
