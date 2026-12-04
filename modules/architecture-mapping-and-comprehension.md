---
id: architecture-mapping-and-comprehension
name: Architecture Mapping and Comprehension
type: specialized
version: "0.1.0"
related: [pafc, code-review-and-change-assurance, Development-State-Machine-Workflow]
purpose: Explain software architecture through source-grounded system maps, component relationships, dependencies, data flows and execution paths.
use_when: Understand a codebase, visualize architecture, trace a feature across components, or locate the impact of a proposed change.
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

## Maintenance

Prefer on-demand source-grounded maps or reproducible generated views when practical. Keep durable architecture maps in existing canonical project design or maintenance documents only when they serve an ongoing purpose. Update them when relevant architecture changes; do not maintain redundant diagrams or claim automatic synchronization unless implemented and verified.

## Success criteria

The user can locate relevant code, understand component responsibilities and relationships, follow important flows, and identify where a change fits. The map states its scope and evidence limits.
