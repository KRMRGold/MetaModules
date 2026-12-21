---
id: application-property-inspector
name: application-property-inspector
type: specialized
version: "0.3.1"
related: [pafc, existing-knowledge-and-emerging-technologies, intent-and-clarity, testing-and-verification, ui-and-design-continuity, progressive-formalization]
purpose: Make meaningful tunable properties easy to inspect and adjust during development through lightweight editor tooling, safe property schemas, and the application's existing architecture.
use_when: Design or implement a feature with meaningful tunable properties; avoid hard-coded adjustments; build or extend an inspector, developer playground, configuration editor, or theme editor.
---

# Application Property Inspector

## Purpose

Expose meaningful properties of real applications through supported, native controls. Identify safe candidates, authoritative values, representation, update paths and observable effects. Apply to new or existing features; no universal inspector framework is required.

## Development default: easy tuning outside the user-facing app

- When introducing a value that is meaningfully and repeatedly tunable (appearance, layout, timing, sensitivity, behavior or domain parameters), prefer named, validated properties over hidden literals. Make approved tunables editable in the existing developer tool as part of the feature, rather than waiting for a later request to change code.
- Prefer a lightweight development-only playground, preview route, editor tab or existing inspector outside the normal user-facing flow. Use real components and application behavior, not a duplicate mock. Do not add public settings, controls or navigation solely for development convenience.
- Reuse the existing property registration, configuration, controls and reset mechanisms. Support quick feedback, exact values, reversible edits and comparison to defaults where useful. Keep experimental values separate from accepted defaults; promote them deliberately.
- If no tooling exists, choose the smallest useful option: a centralized configuration with a simple preview or editor can be enough. Propose a playground when it removes meaningful iteration friction; do not build a new subsystem for every small feature.
- Treat approved low-risk tunables as a category of the feature's development scope; do not require a separate discussion for each routine property. Explicitly register each editable property, resolve meaningful or risky exposure decisions with the maintainer, and preserve the restrictions in §7. Constants required for integrity, secrets and arbitrary internal state are not tunables.

The goal is for a developer to make and evaluate ordinary adjustments without another source-code change, while the shipped application stays focused on its users.

## 1. Understand the Intended Inspector

Determine users, scope and form. Discover categories, not a prescribed menu: appearance (themes, fonts, colors, spacing, effects); layout (sizes, positions, visibility, docking, responsive behavior); behavior (modes, shortcuts, defaults, feature switches); app/workspace/project/environment settings; selected domain objects; read-only diagnostics (status, timing, counters).

Prefer the separate development surface above. For deliberate user-facing tooling, use existing conventions for docks, side panels, settings, floating windows or another suitable form, not a copied engine inspector. If scope is unspecified, inspect the app and recommend a useful first slice.

## 2. Inspect the Existing Application Before Designing

Read actual code, configuration, architecture and neighboring UI. Identify stack/runtime, settings, themes, state stores, object models, serialization, read/update/validate/persist/reset/load paths, property ownership (app, workspace/project, selected object, session), and suitable placement.

Follow [Prior-Art-First Collaboration](prior-art-first-collaboration.md): reuse supported property editors, settings bindings, form generators, theme tokens or reactive state mechanisms when simpler. Do not infer architecture from a framework name.

## 3. Discover Properties: Propose Broadly, Expose Deliberately

Find settings, theme tokens, runtime-updatable layout/component values, selected domain-object state, repeated hard-coded customization points and safe update commands/APIs. Explain each meaningful candidate's source, scope and effects; obtain maintainer approval for the editable set (routine low-risk properties may be approved as a category). Discovery does not grant write permission. Explicitly register allowed properties.

### Classify each candidate

| Role | Meaning |
|---|---|
| Configuration | Intended to change and possibly persist. |
| Runtime state | Changeable during execution, not necessarily persisted. |
| Theme/design token | Shared visual property. |
| Read-only diagnostic | Inspect, not edit. |
| Implementation detail | Hide absent a justified use. |
| Immutable constant | Fixed by implementation contract. |

Classify by semantic role, not language-level constant syntax or hard-coding. Never expose an invariant as editable. Propose a deliberate configuration refactor and explain impact when an existing literal is a genuine customization point.

### Choose the right exposure boundary

Prefer, in order:

- Existing public settings or supported application APIs.
- Existing state-management or model update mechanisms.
- A small adapter around the existing source of truth.
- A deliberate refactor when no safe extension point exists.

Avoid direct mutation of private internals, arbitrary object traversal, reflection-based write access, or fragile selectors when the application provides a better interface.

### Design playgrounds and property evolution

Use [UI and Design Continuity](ui-and-design-continuity.md) for real-component playgrounds, scoped draft overrides, baseline/reset and explicit adoption. Use [Progressive Formalization](progressive-formalization.md) to choose local override, setting, shared default/token or refactor. No arbitrary source editing or invariant mutation.

## 4. Define a Property Schema

Before building the UI, define a compact, explicit description of each approved property. The schema should be appropriate to the application; it does not need to become a universal standard.

A useful property descriptor can include:

| Field | Purpose |
|---|---|
| `id` | Stable identifier used by the inspector and adapter. |
| `label` | Human-readable control label. |
| `description` | What the value affects, including scope or side effects. |
| `group` | Inspector section or category. |
| `type` | Data/control type, such as boolean, number, string, color, choice, vector, or structured value. |
| `default` | Reset or initial value, when meaningful. |
| `current` | Current value, supplied by the application rather than duplicated as stale inspector state. |
| `constraints` | Bounds, steps, allowed values, patterns, or other validation rules. |
| `scope` | Application, workspace, project, selected object, or runtime session. |
| `persistence` | Whether and where edits are saved. |
| `access` | Editable, read-only, or conditionally editable. |
| `apply` | Whether changes apply immediately, on confirmation, or after restart. |

Include only fields that have a real purpose. A property schema should describe the actual application's capabilities, not force every property into an elaborate generic model.

### Map types to appropriate controls

Boolean: toggle/check; bounded number: slider and/or exact input; unbounded/high-precision number: numeric input; string: text/multiline/specialized editor; enum: select/segmented control; color: supported picker; vector: grouped fields; file/resource: validated picker; structured object: contextual nested editor; diagnostic: read-only. Preserve units, precision, color spaces, coordinates and serialization. Use domain constraints, not invented slider bounds.

## 5. Design the Integration

### Direct integration

When sharing a runtime, subscribe to authoritative state and dispatch supported updates.

### Adapter

Use a narrow adapter if UI and storage/state should remain separate, particularly with multiple sources. It reads, validates, applies, resets when supported, persists/discards by scope, and reports errors/unavailable properties.

### External inspector

Use a separate process/window/tool only when useful. Require an intentional API, local IPC or message channel; specify connection lifecycle, validation, authorization, failures and version compatibility. External tools cannot safely mutate arbitrary internals.

### Keep the layers clear

`Application source of truth ↔ Property adapter/schema ↔ Inspector UI`

UI renders descriptors; adapter owns application-specific access and validation. Do not duplicate authoritative state or settings storage apart from deliberate draft/preview state.

## 6. Make Editing Predictable

Read authoritative current value → render typed control/constraints → receive edit → validate → apply through supported path → reflect authoritative result → persist only by policy → report errors.

Choose useful lifecycle features, not all by default: live preview or Apply/Cancel; reset to default/inherited; undo/revert; dirty state; presets; external updates; missing-context disablement; dependent/conditional controls; restart-required edits; multi-selection/mixed values. Explicit subscription/update direction prevents feedback loops.

## 7. Preserve Safety and Application Integrity

An inspector can become a powerful control surface. Limit it deliberately.

- Expose only approved properties; use an explicit allowlist.
- Never expose credentials, tokens, private keys, secrets, or sensitive personal data as ordinary editable properties.
- Do not provide arbitrary code execution, unrestricted file access, shell commands, or unrestricted object mutation through generic property controls.
- Validate values at the application boundary, not only in the UI.
- Enforce permissions and role restrictions in the application or adapter; hiding a control is not authorization.
- Treat imported configuration, external messages, and persisted values as untrusted input.
- Preserve invariants and reject invalid combinations of settings.
- Make broad-impact changes clear before applying them.
- Keep diagnostic and destructive operations separate from ordinary appearance or preference controls.
- Avoid exposing internal state whose modification could corrupt documents, projects, or application data.

For an inspector intended only for development, omit it from production builds or enforce a real restricted access boundary. A hidden route or menu alone is not authorization. Public previews intended for safe demonstration may expose only deliberately approved harmless controls with isolated state.

## 8. Verify the Inspector Against the Real Application

Derive checks from the approved properties and their expected behavior.

At minimum, verify as applicable:

- Every displayed property maps to the intended source of truth.
- Initial values match the application.
- Each control represents the correct type, units, constraints, and allowed values.
- Valid edits change the intended application behavior or appearance.
- Invalid edits are rejected or safely normalized.
- Read-only properties cannot be changed through the UI or adapter.
- Persistence works across restart or reload when promised.
- Reset and revert behavior restore the correct value.
- External changes are reflected without stale or conflicting UI state.
- Missing context, unavailable properties, and adapter failures are handled clearly.
- The inspector fits the application's layout, navigation, accessibility, and interaction conventions.
- Existing application behavior remains intact when the inspector is closed or disabled.
- Development-only controls do not appear in or introduce access paths into the normal production experience; approved tunables can be adjusted without a source edit.

Test the adapter and schema independently where useful, then test representative end-to-end edits in the actual application runtime. Do not claim a property is editable merely because its control renders. Confirm that changing it reaches the real source of truth and produces the expected result.

Record which properties and behaviors were tested, what passed, and what remains unverified. Follow **Testing and Verification** for evidence and acceptance reporting.

## 9. Implementation Sequence

Define purpose, users, scope and UI (§1) → inspect/research (§2) → classify, propose and approve candidates, resolving meaningful design choices (§3) → specify schema and integration (§§4–5) → build predictable editing with safety (§§6–7) → verify (§8) → update existing canonical design/maintenance record with accepted architecture, properties, limitations and evidence. Combine steps for low-risk tasks; avoid needless paperwork.

## 10. Future Direction: Reusable Inspector Component

Extract a shared library only after real implementations reveal stable contracts (descriptors, controls, validation, grouping, adapters). Keep framework rendering and application access replaceable; this is optional, not a prerequisite.

### Related application research: AI execution inspectors

Interactive AI observability and intervention is a candidate application of the inspector method to AI execution state. Explore read-only trace fields alongside deliberately editable run configuration, typed descriptors, validated adapters, scoped overrides and branch-safe changes. Historical execution records remain immutable; edits create new configurations or runs rather than rewriting provenance. This cross-reference is not a requirement to implement a universal inspector or adopt AI-specific dependencies.

## Prior art

- [Unreal Engine property specifiers](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-uproperties): explicit editability and scope for defaults and instances, with read-only alternatives.
- [Unreal Engine Editor Utility Widgets](https://dev.epicgames.com/documentation/unreal-engine/editor-utility-widgets-in-unreal-engine): custom development tools in the editor rather than the game UI.
- See [UI and Design Continuity](ui-and-design-continuity.md#3-granular-live-design-playgrounds) for component playgrounds and design-tool prior art.

## Success Criteria

Meet §8 with approved/classified properties, accurate schema, supported authoritative updates, validated boundaries, native UI and no unnecessary parallel state. Report remaining runtime verification gaps.
