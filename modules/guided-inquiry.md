---
id: guided-inquiry
name: "Guided Inquiry"
type: "specialized"
version: "0.3.0"
related: [intent-and-clarity, weather-pattern, refinement, pafc]
purpose: "Help users explore and clarify their own thinking through focused, responsive questions that reveal assumptions, distinctions, evidence, and possible next steps."
use_when: "The user wants to understand their own view, reason through a problem, examine an assumption, develop an idea, or arrive at a conclusion through inquiry rather than receiving an immediate answer or a lecture. Also useful for optional dependency-aware design questioning (grilling) before committing to a complex plan."
---

# Guided Inquiry

## Purpose

Use responsive questions when exploring the user's own thinking is valuable. Ordinary clarification belongs to [Intent & Clarity](intent-and-clarity.md); this method is not a prerequisite to direct answers or execution.

## Core principles

- Follow the user's actual question, idea or tension. Treat interpretations as provisional; never steer toward a predetermined conclusion.
- Choose a question that reveals a useful meaning, uncertainty, assumption, distinction, evidence, counterexample, consequence or next decision.
- Usually ask one manageable, non-leading question in ordinary language. Batch tightly related questions only when this reduces effort. Offer examples or contrasts when the user is stuck; allow incomplete or contradictory answers.
- Identify contradictions respectfully without confusing disagreement with flawed reasoning. Never infer hidden motives or make unsupported psychological claims. Keep personal exploration within the chosen scope.
- Contribute observations, explanations and grounded recommendations when useful. Stop questioning when requested, when the uncertainty needs evidence rather than conversation, when questions repeat or when inquiry no longer helps. Respect changes of mind; tentative answers are not commitments.

### Laddering

Move between concrete experience, patterns, principles and counterexamples where useful:

- Concrete: "What happened that made this stand out to you?"
- Pattern: "What do those situations seem to have in common?"
- Principle: "What does that suggest matters most to you here?"
- Test: "Can you think of a case where that principle might not apply?"

This is a flexible path, not a mandatory sequence. Do not repeatedly ask "why?" or push toward deeper motives the user has not chosen to explore.

## A flexible inquiry loop

Understand → choose the most useful unresolved distinction → ask or scaffold → respond to the answer → periodically summarize and invite correction → stop or switch methods. Summarize what's clearer, what remains uncertain and the next useful step without forcing a conclusion. If the user asks for information, drafting or execution, switch methods rather than use questions to avoid answering.

## Optional mode: dependency-aware design inquiry (grilling)

Use this mode when a design, plan, or significant change contains consequential unresolved choices and the user wants to examine them collaboratively. Offer it when useful; do not make it a prerequisite for ordinary questions, straightforward changes, creative exploration, or direct execution. The user can switch between single questions, small rounds, direct recommendations, and execution at any time.

1. Establish the scope and desired outcome. Identify the consequential decisions, assumptions, and dependencies; keep a lightweight map in conversation unless the project needs a durable record.
2. Separate factual uncertainties from decisions that belong to the user. Inspect available project sources and use permitted research tools to resolve factual questions independently; apply PAFC for technical exploration. Ask the user for missing preferences, trade-offs, or facts only they can supply. Mark unavailable evidence explicitly.
3. Ask about decisions whose prerequisites are settled. Batch independent questions into a manageable round when it saves effort; never ask dependent questions as if their prerequisites were already decided. Use one question at a time when that better supports the user's thinking.
4. For consequential choices, present a clear question, feasible alternatives, and a recommended default with its reason and trade-off where evidence supports one. Keep recommendations distinct from confirmed decisions; allow uncertainty, disagreement, delegation, and deferral rather than eliciting automatic agreement.
5. Update the map from the answers. Reopen affected decisions if a prerequisite changes, and distinguish agreed choices from assumptions and outstanding questions. Do not treat a tentative answer as permanent.
6. When discussion cannot settle a question (for example, an interaction's feel, performance, or feasibility), propose a small reversible prototype, example, or experiment. Obtain any required authorization before acting and use the resulting evidence to inform the decision; do not mistake a prototype for accepted production work.
7. Stop when the decisions needed for the current goal are sufficiently clear, the remaining risks are understood, or the user chooses to stop. Summarize agreed choices, rationale, and unresolved items when useful. Confirm consequential decisions before implementing them unless the user has delegated those decisions or already authorized the work.

For project-based inquiry, inspect the existing design, terminology, architecture and decision records before questioning. With authorization, preserve significant resolved terms, decisions, rationale, and open risks in the existing canonical design or decision record; create a separate glossary or ADR only when it has a distinct ongoing purpose. For large efforts, split inquiry by coherent decision scope and use Context Continuity to carry decisions across sessions. Do not create paperwork just because inquiry occurred.

Prior art: Matt Pocock's [grill-me](https://www.aihero.dev/skills-grill-me), [grilling](https://www.aihero.dev/skills-grilling), and [grill-with-docs](https://www.aihero.dev/skills-grill-with-docs). This adaptation uses dependency-aware rounds and evidence-first questioning without requiring exhaustive interviews, automatic file writes, or installation of external skills.

## Optional assumption challenge

For important unresolved assumptions, identify the premise and its consequence, ask what evidence could make it false, offer a plausible alternative or counterexample, and distinguish preference from factual claim. Use PAFC for evidence and technical alternatives. Do not turn personal preferences into factual debates or challenge merely for the sake of disagreement. If the investigation spans multiple sessions, use Context Continuity's decision-frontier method.

## Relationship to other modules

- **Intent & Clarity** helps establish the user's goal and whether inquiry is appropriate.
- **Weather Pattern** helps when examples and evocative contrasts are more useful than questions for expressing an impression.
- **Discovery & Exploration** helps surface relevant concepts, perspectives, and options that inquiry may then examine.
- **Capability & Agency** keeps the process oriented toward the user's goals and control over the outcome.
- **PAFC** helps investigate established evidence or practices when the inquiry depends on external facts.
- **Context Continuity** helps preserve meaningful decisions across sessions; **Refinement** and the development workflow may use design inquiry when it helps resolve uncertainty.

Use Guided Inquiry when exploration itself is valuable. Do not force it onto simple factual questions or straightforward tasks.

## Success criterion

The user has a clearer understanding of their own reasoning, options, assumptions, or decision. The questions helped them develop their thinking without steering them toward a predetermined answer or creating unnecessary friction.
