---
id: accessibility-and-usability
name: Accessibility and Usability
type: specialized
version: "0.1.0"
related: [Development-State-Machine-Workflow, testing-and-verification]
purpose: Help users complete important tasks with keyboard navigation, visible focus, understandable controls and errors, and readable layouts at higher zoom.
use_when: Review accessibility or usability of a core task flow, check focus order, screen reader labels, zoom and reflow, or test onboarding and error recovery without a mouse.
---

# Accessibility and Usability

Pick one important task and follow it from the user's starting point to a recognizable outcome. Include the normal path and a recoverable mistake. Start with flows users rely on, such as creating and reopening work, signing in, or saving a change.

## Define the flow and evidence

- State who is trying to do what, where they begin, what success looks like, and which environments and input methods matter. Use a disposable account or fixture when a check would create or modify data.
- Start with a clear goal a user could understand. Avoid telling the tester which controls to use. Record the point where they hesitate, take a wrong turn, need help, or cannot tell whether the action succeeded.
- Verify the actual interface. Record the build, operating system, browser or app, window size, zoom or display scaling, and assistive technology used where relevant.

## Walk the important steps

- **Keyboard and focus.** Use the keyboard to reach, operate, and leave every necessary control in a sensible order. Check that focus stays visible, including in scrolled areas. When a dialog opens, put focus where the next action makes sense. Keep focus in a modal while it is open, provide a keyboard way to dismiss it, and return focus to the trigger or an appropriate next control when it closes.
- **Controls and status.** Prefer platform controls with built-in keyboard behavior and semantics. Confirm that action names, labels, roles, and states make sense in context. Check that a screen reader can identify controls and receive meaningful status updates without unnecessary focus changes or repeated announcements.
- **Readability and layout.** Check the flow at normal size and with increased browser zoom or text scaling appropriate to the platform. Try a narrow supported window. Confirm that content can be read, focus can be seen, and essential actions remain reachable. Check contrast and pair color-coded states with text or another cue.
- **Feedback and recovery.** Trigger one realistic validation error, empty state, or unavailable dependency. Check whether the message says what happened and what to do next. Preserve valid input where safe and verify that the user can correct it and finish the task.

## Report what the check established

- Record the shortest reproduction, expected and observed behavior, and impact on completing the task. Prioritize barriers that block completion or hide important feedback.
- Automate repeatable checks where useful, such as accessible names or focus movement. Manually verify usability, keyboard behavior, zoom, and assistive technology in representative environments. If only the accessibility tree was checked, record that as an inspection and identify any screen-reader behavior still unverified.
- Report the flow, platform, and conditions tested. Use a separately scoped evaluation for any conformance claim. [W3C accessibility evaluation overview](https://www.w3.org/WAI/test-evaluate/)

## Worked example — create and reopen a conversation in a conversation application

With a disposable app profile, start at the workspace selector. Using only the keyboard, find **New project** next to **Workspace**, create a test project, then find **New conversation** and create a conversation. Verify that the dialogs name their fields, show focus, and return it somewhere sensible when dismissed. Try an empty conversation name and check whether the interface explains why it cannot continue and lets you correct the input.

Close and reopen the app with the same test profile. Find and open the conversation using only the keyboard, then repeat the key steps at higher text scaling and with a representative screen reader when available. Success means the tester can identify each action, recognize the saved conversation, and recover from the bad input without a mouse or coaching.

## Related guidance

- Use [Development State Machine Workflow](../workflows/Development-State-Machine-Workflow.md) to turn these findings into design decisions and acceptance criteria.
- Use [Testing and Verification](testing-and-verification.md) to record evidence and keep meaningful regressions covered.

For web interfaces, consult the applicable WCAG criteria and W3C dialog patterns. For native software, WCAG2ICT explains how to interpret WCAG criteria in a non-web setting. [WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [W3C modal dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) · [WCAG2ICT](https://www.w3.org/TR/wcag2ict/)
