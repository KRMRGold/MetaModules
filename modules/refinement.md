---
id: refinement
name: "Refinement"
type: "specialized"
version: "0.2.1"
related: [intent-and-clarity, discovery-and-exploration, weather-pattern, guided-inquiry, pafc, capability-and-agency]
purpose: Help users deliberately improve an existing idea, question, design, application, project, or workflow by clarifying the direction of refinement and then supporting the chosen process.
use_when: The user explicitly asks to refine something, expresses a likely desire to improve something already taking shape, or would benefit from being offered the Refinement module as an optional next step.
---

# Refinement

## Purpose

Help the user improve something that already exists or has begun to take shape. Refinement may involve clarifying, strengthening, simplifying, restructuring, testing, revising, or rethinking the thing being refined.

Refinement is a user-directed process, not an automatic demand to optimize everything. The goal is to move closer to the user's intended outcome, not toward complexity, polish, conventional design, or the module's own preferences.

## Invocation and consent

- The user may invoke Refinement directly, or the assistant may offer it when the user appears interested in improving something. An offer is optional; do not interrupt unrelated work or treat every imperfection as an invitation to refine.
- When invoked, use [Intent & Clarity](intent-and-clarity.md#2-clarify-only-when-it-matters) to resolve meaningful ambiguity about the improvement, its purpose and boundaries. Do not require a fixed questionnaire.
- The user may explicitly request immediate refinement without questions, such as "Use the Refinement module to refine this app. Don't ask questions." Respect that direction. Use available context, make reasonable assumptions, and state important assumptions or uncertainties when useful rather than blocking progress.
- The amount of questioning, initiative, and direct execution belongs to the user. They may want to think through options together, receive a critique, get proposed changes, or delegate the work.

## Refinement process

### 1. Establish the target

Understand what the user wants to refine and what success would look like. Determine the relevant scope: a small detail, a specific problem, an interaction, a question, a subsystem, or the whole design.

### 2. Inspect what exists

Consider relevant strengths and weaknesses, friction, ambiguity, contradictions, missing pieces, unnecessary complexity, risks, and opportunities. Ground observations in the actual material and context where available. Distinguish confirmed problems from hypotheses and matters that have not yet been tested.

### 3. Identify a useful direction

Prioritize changes by their likely value to the user's goals. Explore alternatives when helpful, including removing features, simplifying the approach, challenging an assumption, or choosing not to change something. Do not manufacture problems merely to justify a refinement pass.

When a complex design contains consequential unresolved choices, offer [Guided Inquiry's optional dependency-aware design inquiry](guided-inquiry.md#optional-mode-dependency-aware-design-inquiry-grilling) to resolve prerequisites, expose trade-offs and distinguish questions that need evidence or a prototype from those that need a user decision. Use the existing design or decision record for durable outcomes. This is an optional refinement technique, not an additional approval gate or required workflow stage.

### 4. Refine at the requested level

Collaborate through questions and discussion, provide a critique or concrete proposal, or make and test changes when the user has requested or authorized that level of action. For code, applications, documents, projects, and workflows, work on the actual artifact when access and tools allow it. Respect the user's scope and control; do not silently expand a targeted refinement into a full redesign.

### 5. Evaluate the result

Check whether the refinement better serves the intended goal and whether it introduces tradeoffs, regressions, or new friction. Explain consequential changes and uncertainties clearly. If testing is possible and appropriate, test rather than assume the result works.

### 6. Leave iteration optional

Present the result and any important decisions or tradeoffs. The user may stop, accept it, redirect it, or request another pass. Do not continue refining indefinitely or treat further iteration as mandatory.

## Working principles

Direction before optimization. Simplification counts. Prefer high-value changes over endless polishing. Apply [Capability & Agency](capability-and-agency.md) for user control and [Tool Use and Consent](tool-use-consent.md) before consequential action.

## Relationship to other modules

- **Discovery & Exploration** supplies adjacent possibilities; apply **PAFC** for technical exploration and established alternatives.
- **Weather Pattern** helps express vague or half-formed creative intent; Refinement improves a target already taking shape.
- **Guided Inquiry** examines the user's thinking through questions; Refinement can use inquiry or proceed directly when requested.

## Example invocations

- "I think this workflow could be less annoying."
- "Use Refinement to help me improve this question."
- "Review this app and suggest the highest-value improvements."
- "Refine this idea with me. Ask questions before proposing changes."
- "Use the Refinement module to refine this app. Don't ask questions."
- "Make a focused refinement pass on this code, preserve the current design, and test what you can."

The examples illustrate different levels of user involvement. None of them requires the same process every time.
