---
id: visual-communication-and-prototyping
name: Visual Communication and Prototyping
type: specialized
version: "0.1.0"
related: [intent-and-clarity, guided-inquiry, refinement, architecture-mapping-and-comprehension, weather-pattern]
purpose: Communicate spatial ideas, layouts, flows and interactions through inexpensive editable visuals and proportionate prototypes.
use_when: Show an interface, spatial relationship, conceptual model, interaction, or alternative design where text alone is less effective; use ASCII wireframes, diagrams, sketches or small prototypes to clarify intent.
---

# Visual Communication and Prototyping

## Choose the lightest useful representation

- Use a concrete example or plain-text ASCII/Unicode sketch first when layout, hierarchy, containment, movement, or relationships are the question. Use a fenced monospace block, labels and a short explanation; keep diagrams narrow enough to read, and provide a textual equivalent when accessibility matters.
- Use a flowchart, sequence diagram, state diagram or editable diagram source for relationships that need more structure. For actual software architecture, follow [Architecture Mapping and Comprehension](architecture-mapping-and-comprehension.md).
- Use a sketch, wireframe, or reversible interactive prototype when static text cannot settle an interaction or visual decision. State what the prototype is intended to learn, what it leaves out, and how the result will be judged. Do not treat an illustrative prototype as implemented or accepted behavior.
- Compare two or three meaningful alternatives side by side when helpful; do not make decorative visuals or generate images when plain text works. Respect [Tool Use and Consent](tool-use-consent.md), including separate approval for each image-generation action and authorization before executing or persisting prototypes.

## Human-to-AI visual communication

The user's [SketchText (sketch-to-ascii)](https://github.com/KRMRGold/sketch-to-ascii) is a practical optional tool for drawing spatial ideas and copying the live ASCII/Unicode representation into a chat. Its README describes rectangles, lines, arrows, text labels and Markdown copying in a browser without a build step or AI service. Treat the pasted diagram and accompanying descriptor as complementary evidence: ask about ambiguous symbols only when interpretation matters, preserve the user's spatial intent, and offer a revised diagram for correction. Do not require the tool, assume access to a local canvas, or claim that text diagrams preserve precise geometry. The tool is a prototype; verify current features before relying on them.

## Close the loop

Use the visual to make the next decision easier. Label existing versus proposed behavior, show important states and transitions, and invite correction rather than treating an illustrative layout as a specification. Preserve only meaningful agreed outcomes in the existing canonical project design. Follow Guided Inquiry for unresolved design decisions and Testing and Verification for empirical checks; do not add a permanent document for each sketch.

Prior-art inspiration: show-me, ASCII wireframes, and the user's SketchText project. This is an independently written, tool-agnostic adaptation, not a claim of compatibility with an external skill.
