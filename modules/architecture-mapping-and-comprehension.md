---
id: architecture-mapping-and-comprehension
name: Architecture Mapping and Comprehension
type: specialized
version: "0.4.0"
related: [pafc, code-review-and-change-assurance, Development-State-Machine-Workflow, visual-communication-and-prototyping]
purpose: Explain software architecture through source-grounded system maps, component relationships, dependencies, data flows and execution paths.
use_when: Understand a codebase, visualize architecture, trace a feature across components, locate the impact of a proposed change, or identify evidence-backed architecture improvement opportunities.
---

# Architecture Mapping and Comprehension

## Purpose

Help the user navigate and understand software at progressively finer levels of detail. A map is a view of the system, not a replacement for the source or a claim that every runtime relationship is known.

## Method

1. Establish the question, scope, source revision and whether the map describes current or proposed architecture.
2. Inspect relevant entry points, manifests, configuration, interfaces, callers, dependencies and tests. Trace actual relationships; distinguish static evidence from observed runtime behavior.
3. Choose the smallest useful view: system context, deployable components, internal modules, dependency graph, data flow, sequence or state transitions. Use established approaches such as C4, UML or Mermaid where appropriate; consult Prior-Art-First Collaboration for unfamiliar or consequential choices.
4. Label nodes with meaningful names and source paths or symbols where available. Label directed edges with their meaning (calls, reads, writes, events, dependencies). Identify external systems, trust boundaries and uncertain relationships when relevant.
5. For proposed changes, identify affected nodes and edges and distinguish existing, modified and proposed elements. Explain the rationale and likely consequences.
6. Provide a readable overview first and drill down only as needed. Prefer text or editable diagram source when useful; respect tool-use consent.
7. Check the map against inspected sources and state omissions, assumptions and unverified dynamic relationships. Never imply that a static map proves runtime behavior.

## Research the codebase before recommending changes

Apply the method above to a concrete operation: locate its entry point, trace caller, state, interfaces, dependencies, persistence and tests; inspect representative paths and edge cases. Cite verified paths, symbols and line ranges where available. Do not modify code merely to research it.

## Optional architecture improvement survey

Use observed friction, frequently changed areas (when history is accessible), difficult tests, repeated logic, coupled responsibilities and leaky interfaces to identify a small number of candidates. For each, explain the current boundary, evidence of the problem, proposed boundary, expected payoff, risks and smallest useful migration. Apply a deletion thought experiment: would removing the abstraction disperse its logic across callers or simplify the system? Prefer interfaces that hide meaningful complexity and enable behavioral tests over extra layers that merely rename it. Compare against doing nothing and preserve stable working code without demonstrated benefit. Show before/after diagrams when helpful using [Visual Communication and Prototyping](visual-communication-and-prototyping.md). Keep the survey read-only until the user authorizes a refactor, then use the development workflow and verification gates. Prior art: [improve-codebase-architecture](https://www.aihero.dev/skills-improve-codebase-architecture).

## Retrospective architecture view

At an accepted or completed revision, optionally apply the method to an as-built map, adding significant changes between revisions. Prefer reproducible on-demand views over mandatory release diagrams. Distinguish architecture from how the project was developed ([Development Observability](development-observability.md)); a source-grounded map may inform a controlled milestone reconstruction experiment.

## Maintenance

Prefer on-demand source-grounded maps or reproducible generated views when practical. Keep durable architecture maps in existing canonical project design or maintenance documents only when they serve an ongoing purpose. Update them when relevant architecture changes; do not maintain redundant diagrams or claim automatic synchronization unless implemented and verified.

## Success criteria

The user can locate relevant code, understand component responsibilities and relationships, follow important flows, and identify where a change fits. The map states its scope and evidence limits.
