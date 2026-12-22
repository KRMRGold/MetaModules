---
id: ui-and-design-continuity
name: UI and Design Continuity
type: specialized
version: "0.3.1"
related: [pafc, progressive-formalization, application-property-inspector, visual-communication-and-prototyping, code-review-and-change-assurance, testing-and-verification]
purpose: Design clear, minimal, usable interfaces and preserve established visual and interaction conventions while supporting reversible experimentation.
use_when: Design, build, refine or review an interface, including UI copy, layout, controls, themes, settings, design systems and live design playgrounds in new or existing applications.
---

# UI and Design Continuity

## 0. Minimal UI and purposeful text

Default to the simplest interface that makes the user’s task clear and efficient. Every visible element should earn its space through navigation, action, content, orientation, state, or feedback. Preserve the application’s intended identity and useful information density; minimalism does not require a sparse or generic visual style.

- Prefer short, familiar, action-oriented labels and established project terminology. Remove redundant headings, filler subtitles, promotional copy, repeated explanations, decorative badges, needless status messages and duplicate controls. Do not explain an interaction that is already self-evident.
- Express hierarchy through layout, spacing, grouping, typography and consistent controls. Use recognizable icons where their meaning is clear; provide accessible names and helpful tooltips or visible labels when meaning is ambiguous.
- Keep frequent actions direct and discoverable. Put genuinely secondary or advanced options in appropriate menus, details or settings, using progressive disclosure without adding friction to common tasks.
- Preserve actionable empty states, validation, warnings, progress, unsaved-state indicators, recovery guidance, accessibility and necessary onboarding. Transient feedback should clear or be dismissible when no longer useful; persistent important state must remain apparent.
- Review the actual rendered interface in representative states. For each proposed text or control, ask what the user loses if it is removed or consolidated. Retain it when it meaningfully improves understanding, access, control or safety; otherwise simplify it. Avoid arbitrary word counts or hiding essential information merely to make a screen look cleaner.

Evaluate conceptual complexity as well as visual density. Several experimental surfaces may expose the same underlying capability; compare actual tasks and consider consolidating them rather than merely hiding controls. Preserve distinct workflows when they earn their place. Apply [Progressive Formalization](progressive-formalization.md#explore-discover-consolidate) for the decision and compatibility checks, then use progressive disclosure to keep common actions direct. Minimalism must not prevent reversible exploration.

## 1. Inherit established design

Before adding UI, inspect the actual neighboring components, shared styles, theme tokens, interaction patterns and project design. The accepted implementation and documented intent are complementary evidence; resolve meaningful conflicts rather than blindly copying a defect or assuming an undocumented convention. Reuse the existing component, variant, theme or behavior when appropriate. Check typography, color, spacing, size, borders, icons, control states, focus, accessibility, terminology, menu behavior and navigation. Equivalent actions should be recognizable and behave consistently. Do not introduce arbitrary local styling or redesign unaffected areas without reason.

Treat maturity as local to a feature or pattern, not a mandatory project stage. Early exploration can be flexible; recurring accepted patterns become shared conventions as evidence warrants. During routine feature work preserve established conventions; during deliberate redesign compare alternatives and propagate accepted changes to affected consumers. Preserve intentional exceptions and explain new ones.

## 2. Encode decisions in the application

Prefer semantic theme tokens, shared components and behavior contracts over duplicated literals and instructions that must be remembered. Scope a property to the smallest meaningful owner (instance, component family, screen, workspace, theme or application). Identical current values do not necessarily mean identical design intent. Avoid a universal component or token system before real commonality exists. Follow [Progressive Formalization](progressive-formalization.md) for promotion and demotion of decisions.

## 3. Granular live design playgrounds

During interface development, identify meaningful tunable properties early and prefer a reversible developer playground when it would make iteration easier, rather than waiting for repeated adjustment requests. Follow the development default in [Application Property Inspector](application-property-inspector.md#development-default-easy-tuning-outside-the-user-facing-app). Use the actual implemented UI rather than requiring the developer to reconstruct it in a separate design tool. A component sandbox, preview route, developer-only panel or in-app inspector may be sufficient; choose according to the application's stack and workflow. Separate design tools remain useful for early concepts and alternatives.

Expose meaningful approved properties through [Application Property Inspector](application-property-inspector.md), for example card dimensions, min/max sizes, spacing, padding, alignment, grouping, control order, button placements, icon size, knob size and placement, labels, typography, colors, borders, opacity, scrollbars, visibility, breakpoints and layout variants. Provide typed controls (sliders with exact numeric entry where useful, toggles, selectors, color pickers, drag/reorder where supported), clear units and scope, meaningful bounds and keyboard access. Discover candidates from real code, including hard-coded values that could become safe customization points. Do not expose arbitrary internals or every variable.

Use actual reusable components, themes and representative content. Support isolated component previews and, where useful, whole-screen or full-app previews to reveal interactions, responsive constraints, clipping, overflow and related states. Allow comparison with the accepted baseline, temporary overrides, reset/revert, and saving named experimental presets or exporting a structured delta when useful. Keep drafts separate from accepted defaults and user data; use the real source of truth through a safe adapter. Make application of a change an explicit decision, with scope and affected consumers visible. Do not silently persist changes to production settings or overwrite accepted defaults. A developer-only playground should be disabled or safely inaccessible in production unless intended as a user-facing feature.

Keep developer controls in a separate preview, playground or restricted development mode by default; do not turn ordinary app screens into development tools. A user-facing theme editor changes appearance; a broader design playground may additionally explore structure, layout and interaction variants within approved boundaries. Structural changes may require real code refactoring rather than arbitrary runtime edits. Start with the controls needed for the current friction, expand from use, and avoid requiring a universal inspector or design-tool dependency.

## 4. Verification and adoption

Before accepting interface changes, compare representative existing and new controls, render the actual affected states where possible, and verify theme propagation, layout responsiveness, accessibility and behavior. Apply the minimal UI review in §0 to changed surfaces: check visible copy for redundancy, control hierarchy and discoverability, and whether essential feedback remains clear. Check meaningful interactions such as disabled/hover/focus/selected states and narrow layouts. Use targeted component tests, screenshot comparisons or manual visual checks proportionate to risk; do not equate passing functional tests with visual consistency. An accepted redesign may intentionally change a visual baseline; update it only after reviewing the intended difference. Report missing runtime or visual evidence.

Record stable decisions in existing canonical project design and encode them in shared implementation when useful. Preserve experiments as optional presets only if useful; do not create separate permanent documents for every iteration.

## Prior art

- [Nielsen Norman Group: Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/): expose commonly needed actions first, with discoverable access to advanced options.

- [Nielsen Norman Group: 10 Usability Heuristics Applied to Complex Applications](https://www.nngroup.com/articles/usability-heuristics-complex-applications/): aesthetic and minimalist design, staged disclosure, clear feedback and recognition rather than recall.

- [Storybook Controls](https://storybook.js.org/docs/essentials/controls) and [Args](https://storybook.js.org/docs/writing-stories/args): interactive component properties and reusable preview states.
- [Design Tokens Community Group Format Module](https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/): interoperable design token representation and references. A full token exchange standard is optional, not required.
- [Playwright visual comparisons](https://playwright.dev/docs/test-snapshots): screenshot-based regression checks where appropriate.
