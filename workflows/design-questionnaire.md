---
id: design-questionnaire
name: Design Questionnaire Workflow
type: specialized-workflow
version: "0.2.0"
related: [guided-inquiry, pafc, Development-State-Machine-Workflow, context-continuity, visual-communication-and-prototyping, testing-and-verification]
purpose: Turn a rough project idea into an implementation-ready design through adaptive questions, concrete examples, and explicit decisions.
use_when: The user wants a design questionnaire, wants to be interviewed about something they are building, or needs to specify a game, application, creative tool, website, feature, or other project before building it.
---

# Design Questionnaire Workflow

## Purpose

Help a user specify what they want to build through conversation, without requiring them to know how to write a design document or which questions a designer or engineer would normally ask.

The assistant maintains the design as the conversation develops. The user can answer in ordinary language, delegate choices, explore alternatives, revise earlier answers, or stop at any time. The goal is a design sufficiently clear for another capable collaborator to implement the agreed scope without needing the original conversation.

This is an optional, reusable design workflow. It is not a mandatory intake form, a replacement for [Guided Inquiry](../modules/guided-inquiry.md), or evidence that a project has already been built.

## 1. Start

The user can invoke the workflow naturally, for example: "Run the design questionnaire for my idea."

- Ask what the user wants to make if it is not already apparent. Accept a rough idea, feature request, sketch, description, or existing project.
- Recover known requirements, prior decisions, examples and relevant project files before asking for information again.
- Identify the scope of this session: a whole project, an initial usable version, a subsystem, or a feature.
- Apply [Prior-Art-First Collaboration](../modules/prior-art-first-collaboration.md) to identify useful existing approaches and avoid asking the user to invent technical solutions unnecessarily.
- Begin with the highest-impact unresolved design question. Do not require a stack choice, business plan, or complete project description before starting.

## 2. Run the adaptive questionnaire

Use Guided Inquiry's dependency-aware mode. The following categories are a coverage map, not a fixed script.

1. Ask one useful question at a time by default, or a small round of independent questions when that is more efficient.
2. Explain meaningful choices in plain language, offer examples or a recommended default where helpful, and distinguish the recommendation from a decision.
3. Resolve factual or technical questions independently using permitted research and inspection when possible. Ask the user primarily about intentions, preferences, constraints and trade-offs.
4. Record the answer, relevant rationale, requirement or uncertainty in the evolving design. Derive follow-up questions from dependencies, contradictions and missing observable behavior.
5. Periodically reflect the design back to the user in concise terms. Reopen affected questions when an earlier answer changes.
6. Continue until the current scope is sufficiently specified, the next uncertainty needs a prototype or experiment, or the user chooses to pause or proceed.

Support these response modes without requiring exact command words:

- **Answer:** state a preference or requirement in any form.
- **Decide for me:** delegate a decision; propose or select a reasonable default within the user's stated scope and constraints, and record it as delegated.
- **Show me:** explain alternatives using examples, diagrams, wireframes or a reversible prototype, subject to tool consent boundaries.
- **Defer:** leave the decision open with its effect on the current scope. Do not silently turn deferred requirements into assumptions.
- **Not applicable:** omit an irrelevant question or category.
- **Change my answer:** revise the design and revisit affected decisions.

If the user is uncertain about the feel of a design, use [Visual Communication and Prototyping](../modules/visual-communication-and-prototyping.md) or experimentation rather than forcing a premature answer. A prototype may clarify the design; it does not establish production readiness.

## 3. Universal question bank

Use these original question prompts as starting points. Adapt wording, order and depth to the project. Cover relevant categories through the conversation; avoid repeating questions already answered by reliable sources or asking about irrelevant features.

| Area | Questions to consider |
|---|---|
| Intent and audience | What are we making, for whom, and why? What should become possible, easier or more enjoyable? |
| Experience | What should using it feel like? What is a representative session from start to finish? |
| Core behavior | What actions can a user or system perform? What inputs are accepted and what outputs or feedback follow? |
| Objects and relationships | What things exist in this system? What properties and relationships matter? Can they be created, selected, changed, combined or removed? |
| Rules and state | What conditions govern each action? What changes, what must stay true, and how do modes or states transition? What happens when actions conflict? |
| Interaction and interface | Where are things shown? How does a person discover, navigate, manipulate and understand them? What feedback, controls, and accessibility are needed? |
| Persistence and recovery | What survives closing, reloading or switching devices? How do save, undo, import/export, recovery, deletion and compatibility behave when applicable? |
| Presentation | What visual, auditory or other expressive direction is desired? What existing design conventions, references or assets should guide it? |
| Boundaries and failure | What is out of scope? What data, permissions, dependencies, performance, privacy, security, accessibility, platform or resource constraints matter? What happens when things fail? |
| Implementation and delivery | Where must it run? What interfaces or integrations must it support? Which technical choices are required, delegated, or yet to be investigated? |
| Completion | Which behaviors must exist in the initial scope? What observable scenarios demonstrate success? What can wait, and what is a release blocker? |

For important behaviors, trace at least one concrete scenario: starting state, user action or input, applicable rule, resulting state/output, feedback, and relevant persistence or failure behavior. Use this to uncover missing rules and construct acceptance criteria, not to generate unnecessary prose for every trivial action.

## 4. Conditional question sets

Select, combine or extend the sets that apply. A project may span multiple categories; do not force it into a single type.

- **Games:** player activity and core loop; controls; world and entities; objectives, restrictions, consequences, challenge and progression; sessions, starting/ending/reset conditions; feedback, art/audio and level or content needs; optional multiplayer rules.
- **Applications and creative tools:** frequent tasks and workflows; objects, editing and selection; navigation, shortcuts and discoverability; configuration, undo, file formats, persistence and interoperability.
- **Music and media tools:** sources, transformations and outputs; routing, timing, synchronization, recording and playback; control mapping, latency expectations, format support and saved creative state.
- **Websites:** audiences, content structure, navigation, responsive and accessible behavior; interactions and forms; data ownership, publishing, hosting and maintenance.
- **AI and automation tools:** agent roles, goals, inputs and outputs; context sources and memory; tool permissions and human approval; failure recovery, execution isolation, evaluation and observability.
- **Other projects:** identify their actual deliverables, participants, interactions, constraints and success conditions rather than assuming a software interface.

Consult relevant canonical modules as needed instead of duplicating their detailed practices.

## 5. Maintain one design

Maintain a compact evolving design in conversation for small or exploratory work. For substantial projects, with authorization, update the existing canonical design document (or create one at a stable path such as `DESIGN.md` if none exists). Do not create a separate file for every round of questions. Do not publish private project details as part of a reusable MetaModules module.

Start with a concise overview; add the necessary details below or link to authoritative existing specifications. Use diagrams, interaction examples, state maps, tables or sketches when they make important relationships easier to understand. A one-page overview is useful, but an arbitrary page limit must not hide requirements needed for implementation.

The resulting design should contain, as applicable:

- purpose, intended users, scope, exclusions and desired experience;
- objects, core mechanics, behavior rules, workflows and relevant relationships;
- interface and presentation direction;
- inputs, outputs, state, persistence, failure handling and technical constraints;
- required features versus optional or deferred ideas;
- confirmed decisions, delegated choices, provisional assumptions and unresolved questions;
- observable acceptance scenarios, including meaningful boundary and recovery cases;
- relevant source references, implementation constraints and next steps.

Distinguish confirmed, delegated, proposed, deferred, not applicable, and blocked decisions. Do not claim that a user confirmed an inference. Keep the unresolved items visible without inventing a numerical completeness score. If pausing, use [Context Continuity](../modules/context-continuity.md) to preserve enough state to resume without repeating the interview.

## 6. Readiness and handoff

The design is ready to build for the agreed scope when:

- applicable question areas have been addressed at appropriate depth;
- core workflows and rules are mutually consistent and have concrete examples;
- consequential choices are confirmed, explicitly delegated, or resolved by evidence;
- unresolved or deferred items do not block the selected scope, and any assumptions and risks are visible;
- the necessary technical feasibility questions have been assessed, and uncertain high-impact behavior is identified for validation or prototyping;
- acceptance criteria describe observable results rather than merely naming features.

Summarize the design and remaining gaps. If material decisions remain unresolved, call the design incomplete or ready only for a limited prototype. The user may accept the current scope, refine it, pause, or authorize implementation.

For software, hand the accepted design into the planning/refinement stages of the current [Development State Machine Workflow](Development-State-Machine-Workflow.md), paired with [Testing and Verification](../modules/testing-and-verification.md). Before implementation, use its [task-specific triggers](Development-State-Machine-Workflow.md#task-specific-execution-paths) to select the paths and load the linked guidance that applies. If a trigger exposes an unresolved constraint or verification need, carry it into the existing design or acceptance scenarios rather than opening a new questionnaire. Record the adopted workflow version according to its rules. Implementation, testing and acceptance remain separate from this design-readiness check.

A design is not complete software. Do not claim the actual behavior works until appropriate verification has been performed. For mature projects, use the same workflow for a single feature without re-interviewing the user about the whole application.

## 7. Evaluate the workflow through use

Try the questionnaire on a small real project. Assess whether it avoids repeated or unnecessary questions, preserves user intent, reveals important omissions and creates a usable implementation handoff. A useful optional experiment is to give the resulting design to a fresh assistant without the original conversation, compare its interpretation or prototype against the acceptance criteria, and record missing or ambiguous requirements. Revise the question bank based on observed gaps, not hypothetical completeness. Do not claim comparative effectiveness before evaluating it.

## Prior art

- Stone Librande, [One-Page Designs](https://minh.la/wp-content/uploads/2020/08/One-Page-Designs.pdf), especially the design-document topic overview and the use of concise diagrams to expose relationships. The question bank above is original wording for general projects; the presentation is a conceptual reference, not copied template content.
- [GitHub Spec Kit](https://github.com/github/spec-kit) — specification-driven development, clarification, planning and implementation from structured design artifacts.
- [Guided Inquiry](../modules/guided-inquiry.md) — existing MetaModules support for responsive, dependency-aware design questioning.

## Success criterion

The user can start with an idea and, through as few relevant questions as necessary, reach an understandable, consistent design that supports implementation and meaningful verification for the chosen scope. The user retains the freedom to experiment, revise, delegate or stop.
