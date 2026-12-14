---
id: progressive-formalization
name: Progressive Formalization
type: specialized
version: "0.1.0"
related: [pafc, ui-and-design-continuity, application-property-inspector, code-review-and-change-assurance, testing-and-verification]
purpose: Deliberately evolve exploratory software decisions into scoped defaults, shared abstractions, contracts or invariants when evidence supports doing so, while preserving useful flexibility.
use_when: Discover repeated values, behaviors or patterns; consolidate a maturing design; decide what should be configurable, fixed, shared, abstracted or enforced; or reconsider an established software decision.
---

# Progressive Formalization

## 1. Preserve freedom where it has value

Software decisions may begin as local experiments, then become accepted defaults or conventions through actual use. Recognize repeated decisions and unnecessary corrections as opportunities to encode meaningful intent in the software. Do not prematurely generalize, freeze a value, or introduce a framework solely because something might recur. Use [Prior-Art-First Collaboration](prior-art-first-collaboration.md) to investigate existing solutions.

This module uses progressive formalization as an umbrella for established practices such as refactoring, named constants, configuration, encapsulation, reusable components, interface contracts and invariants; it is not a claim of a standardized linear maturity model.

## 2. Classify before promoting

Consider independent dimensions: ownership/scope, intended mutability, source of truth, persistence, allowed overrides and enforcement. A language-level constant does not by itself make a design decision immutable; a runtime-configurable token can still represent an established shared convention.

Possible roles include:

- Exploratory or instance-specific value: local freedom or temporary experiment.
- Configurable property: approved setting or runtime parameter with validation.
- Established default: inherited value with meaningful overrides.
- Shared token or named constant: one semantic source for a recurring decision; fixed or configurable according to intent.
- Reusable abstraction: shared component, function, schema or policy that carries repeated behavior.
- Architectural contract: explicit obligations across component or API boundaries.
- Invariant: a condition that must always hold for correctness or integrity, enforced at the appropriate boundary.

These are alternative or overlapping roles, not mandatory steps. Equal numeric values can represent independent decisions. A configurable property need not become immutable; an invariant can constrain a variable's valid range or relationship. For example, a card's default width can be a theme token, its own width an override, and a loop's start/end ordering an enforced invariant.

## 3. Promote and demote deliberately

When repeated patterns or accepted decisions emerge:

1. Inspect actual consumers and semantic intent; identify whether duplication or drift is real.
2. Determine appropriate scope, owner, source of truth, override policy and the consequences of changing it.
3. Prefer the smallest useful change: name a value, share a token, extract a component, introduce a contract or enforce a real invariant as justified.
4. Preserve existing behavior and compatibility unless a change is agreed. Explain consequential trade-offs, migration or new constraints.
5. Verify consumers, defaults, valid overrides and boundary cases; update the existing canonical design where the decision matters.

Reconsider an established decision when new use cases or friction justify it. Demote a constant to a validated configurable value, narrow a shared abstraction, or revise a contract deliberately when appropriate. Preserve compatibility, integrity and security requirements; never weaken an invariant merely for easier customization. Use versioning and migration where contracts or persisted formats change.

## 4. Connect experimentation to architecture

A design playground or inspector can reveal candidate properties and permit temporary variations of approved values. Compare against the accepted baseline and explicitly choose whether to discard, keep a preset, adopt an instance override, change a shared default, extract a reusable abstraction or make a code-level convention. Changing a UI control does not itself authorize refactoring or exposure of a protected internal value. For safe property classification and integration, follow [Application Property Inspector](application-property-inspector.md). For visual and interaction decisions, follow [UI and Design Continuity](ui-and-design-continuity.md).

## 5. Apply proportionately

Use this approach for UI, APIs, data models, domain behavior, configuration and architecture. Do not create an inventory of every variable or formalize every small decision. A useful result reduces recurring work or inconsistency, makes the intended freedom and constraints clear, and can be reconsidered as the software evolves.

Prior art: [Replace Magic Literal](https://refactoring.com/catalog/replaceMagicLiteral.html), [Introduce Parameter Object](https://refactoring.com/catalog/introduceParameterObject.html), and semantic design tokens. These are examples of concrete techniques, not prerequisites.
