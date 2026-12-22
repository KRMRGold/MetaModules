---
id: progressive-formalization
name: Progressive Formalization
type: specialized
version: "0.3.0"
related: [pafc, ui-and-design-continuity, application-property-inspector, code-review-and-change-assurance, testing-and-verification]
purpose: Deliberately evolve exploratory software decisions into scoped defaults, shared abstractions, contracts or invariants when evidence supports doing so, while preserving useful flexibility.
use_when: Discover repeated values, behaviors or patterns; consolidate a maturing design; decide what should be configurable, fixed, shared, abstracted or enforced; or reconsider an established software decision.
---

# Progressive Formalization

**Linguistic Minimalism pilot:** State the directives directly; keep distinctions and examples where they prevent a change in meaning. This is the canonical module, not a lossy summary.

## 1. Preserve freedom where it has value

- Preserve local experiments. Promote decisions through evidence and acceptance.
- Recognize repeated decisions, corrections and inconsistency as candidates.
- Investigate existing solutions using [Prior-Art-First Collaboration](prior-art-first-collaboration.md).
- Do not generalize, freeze values or introduce frameworks merely because a pattern might recur.

Progressive formalization covers refactoring, constants, configuration, encapsulation, components, contracts and invariants; it is not a standardized linear maturity model.

### Explore, discover, consolidate

- Build concrete, reversible experiments to discover capabilities and interactions before fixing abstractions. Temporary implementations and interfaces can be useful even if they are later discarded. Keep experiments recoverable and proportionate; do not abandon correctness or data integrity.
- Observe actual use. Identify valuable behavior, distinct responsibilities, redundant concepts and shared semantics. Repetition is evidence to investigate, not an automatic instruction to generalize.
- Choose deliberately: retain a distinct feature, consolidate capabilities into an existing interface, share implementation without merging interfaces, or retire an experiment. Preserve useful behavior unless its removal is agreed.
- Revisit overlap after substantial exploratory development or when navigation, concepts or maintenance become burdensome. Compare common tasks, discoverability, independent control and implementation complexity. Avoid both premature generalization and indefinite accumulation.
- Before consolidation, inventory affected consumers, persisted data, references and tests. Plan compatible migration/recovery and verify behavioral equivalence where intended. Keep a reversible baseline. Remove superseded surfaces and code only within authorized scope.
- Use [UI and Design Continuity](ui-and-design-continuity.md) to test conceptual simplicity and progressive disclosure. Fewer types or controls are worthwhile only if they reduce friction without losing meaningful control.

## 2. Classify before promoting

Identify scope, ownership, mutability, source of truth, persistence, overrides and enforcement separately.

| Role | Meaning |
|---|---|
| Exploratory / instance value | Local freedom or temporary experiment |
| Configurable property | Approved setting with validation |
| Established default | Inherited value with meaningful overrides |
| Shared token / named constant | One semantic source for a recurring decision |
| Reusable abstraction | Component, function, schema or policy carrying repeated behavior |
| Architectural contract | Obligations across component or API boundaries |
| Invariant | Correctness or integrity condition enforced at the appropriate boundary |

**Distinctions:** These roles overlap; none is a mandatory next stage. Equal values may encode unrelated decisions. A constant does not make a decision immutable; a configurable token may encode an established convention. An invariant can constrain a variable without freezing it.

Example: a card's default width is a theme token; its own width is an override; a loop's start/end ordering is an invariant.

## 3. Promote and demote deliberately

1. Inspect actual consumers and semantic intent. Establish real duplication or drift.
2. Define scope, owner, source, override policy and change impact.
3. Choose the smallest justified abstraction or enforcement.
4. Preserve behavior and compatibility unless change is agreed. Explain consequential trade-offs, migration and constraints.
5. Verify consumers, defaults, valid overrides and boundary cases. Update existing canonical design where the decision matters.
6. Reconsider when new uses or friction justify it: demote constants to validated settings, narrow abstractions or revise contracts.
7. Preserve compatibility, integrity and security. Never weaken an invariant for customization convenience. Version and migrate changed contracts or persisted formats.

## 4. Connect experimentation to architecture

- Use playgrounds or inspectors to vary approved values and reveal candidates.
- Compare against the accepted baseline; explicitly choose discard, preset, instance override, shared default, reusable abstraction or code-level convention.
- A control change does not authorize refactoring or exposing protected internals.
- Follow [Application Property Inspector](application-property-inspector.md) for safe integration and [UI and Design Continuity](ui-and-design-continuity.md) for visual or interaction decisions.

## 5. Apply proportionately

Apply to UI, APIs, data models, domain behavior, configuration and architecture. Do not inventory every variable or formalize every minor decision. Reduce recurring work or inconsistency; clarify freedom and constraints; retain the ability to reconsider.

Prior art: [Replace Magic Literal](https://refactoring.com/catalog/replaceMagicLiteral.html), [Introduce Parameter Object](https://refactoring.com/catalog/introduceParameterObject.html), and semantic design tokens. These are examples of concrete techniques, not prerequisites. [Sacrificial Architecture](https://martinfowler.com/bliki/SacrificialArchitecture.html) supports deliberately replaceable implementations; evolutionary design, exploratory prototyping, refactoring and the Rule of Three inform the approach without making any repetition count a mandatory threshold.
