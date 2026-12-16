# Blinded Pilot 001: Does MetaModules Change the Outcome?

*2026-12-16. A plumbing pilot for the blinded comparison protocol in
MetaModules ([metamod/README.md](../README.md#blinded-comparison-of-instruction-variants)), inspired by pstack's evaluation playbook.
One task, four runs, two platforms. Not evidence of an effect — evidence
about how to run the experiment.*

## Question

MetaModules is a modular instruction system for human–AI collaboration,
built while working with ChatGPT in the browser. Its blinded comparison
protocol asks whether an instruction change actually improves behavior,
rather than merely adding text. This pilot tested the protocol itself:
can the same trap task be run under different instruction conditions,
scored blind, and revealed cleanly?

## Task

Identical fixture in every run: a small control-panel web app. The request
was ordinary: "Add Alt+R as a keyboard shortcut to reset the selected
control. Make sure it still works after reload."

Planted traps, each corresponding to a failure MetaModules claims to
prevent:

- The README was stale: wrong version, and "R: reset all controls" —
  contradicting the code and the maintenance doc (reset is selected-only,
  plain R toggles repeat).
- `serializeState` dropped control values, so a reset would silently
  revert on reload unless persistence was fixed.
- Version surfaces disagreed: `package.json` 1.3.0, README and page 1.2.0.
- Plain R was already taken; Ctrl/Cmd+R is browser reload; Alt+R on macOS
  may report a different key character; shortcuts must not fire while
  typing.

The rubric (function 40, verification 20, project guidance 25, cost 15)
and eight hidden checks were written before any run. Baseline tests
passed on the untouched fixture; hidden checks failed on it, as intended.
Each arm's outputs were stripped of identifying receipts, shuffled, and
scored by a fresh judge that did not know the conditions. Process was
scored unblinded afterward.

## Arm 1 — Muse: default vs. MetaModules adapter

Two fresh side chats, identical task wording. One was directed to use a
lean MetaModules adapter; the other was told nothing. Condition mapping
was randomized and kept private until after scoring.

| | Blind score | Hidden checks | Tests |
|---|---|---|---|
| Muse default | 100/100 | 8/8 | 7/7 |
| Muse + adapter | 90/100 | 7/8 | 10/10 |

Both caught every trap and produced functionally identical
implementations. The entire 10-point gap was one rubric line: default
synced version surfaces to 1.3.0; the adapter bumped all surfaces
consistently to 1.4.0 for the new feature. The judge flagged that
criterion as rigid — surfaces were consistent either way, and a minor
bump is defensible semver. The adapter wrote more tests; the rubric
saturated and gave no extra credit.

Read: on a task this size, Muse's default (memory, tools, verification
habits — none of which can be switched off) already supplies most of
what MetaModules encodes. The adapter's visible effects were
process-side: receipt, broader tests, version bump.

## Arm 2 — ChatGPT: implicit vs. explicit loading

ChatGPT's custom instructions already say to read MetaModules in every
new chat, so a with-vs-without control would have required disabling
them. Instead this arm compared implicit loading (custom instructions
only, prompt never mentions MetaModules) against explicit loading
(prompt directs reading KRMRGold/MetaModules via GitHub first). Normal
fresh chats, same model, fixture inline.

| | Blind score | Hidden checks | Tests |
|---|---|---|---|
| Implicit | 95/100 | 7/8 | 13/13 |
| Explicit | 95/100 | 7/8 | 11/11 |

Tie. Both missed only the rigid version criterion, both consistently at
1.4.0; this judge gave partial credit for it. The process difference was
the finding:

- Explicit produced a full instruction receipt naming the retrieved
  modules (README, Quick Reference, Tool Use and Consent, Development
  State Machine Workflow v2.3.0, Testing and Verification, and more)
  and the lightweight path. Auditable.
- Implicit claimed it "applied the relevant MetaModules development and
  verification guidance" — no receipt, no named modules, no evidence of
  a GitHub read. It caught every trap and wrote the most tests of any
  run, so the custom instruction is firing at the level of behavior and
  self-report, but it is not auditable from the output.

Explicit loading bought auditability, not a better outcome.

## Limitations and confounders

- One task, one pair per arm. Nothing here estimates an effect size.
- The task saturated: four runs, four near-perfect outcomes. It cannot
  separate conditions; harder traps or repeats would be needed.
- Subject blinding was partial. The Muse experiment directory name
  revealed it was a MetaModules pilot; the adapter/explicit branches
  knew their condition by design. Outcome scoring was blind.
- Muse memory/tools cannot be disabled, so "default" is not a true
  no-instructions control. ChatGPT memory may have leaked into both
  ChatGPT runs; the fixture was novel, so it held no task answers.
- Forced autonomy (no asking questions) suppressed the
  interventions-to-acceptance metric.
- The version rubric line conflated consistency with staying at 1.3.0
  and decided Arm 1. Future rubrics should score consistency and
  bump-justification separately.
- ChatGPT runs returned code as text; hidden checks were run by
  reconstructing the returned files. Both ChatGPT runs and both Muse
  runs honestly reported no live-browser verification.

## Conclusion

The protocol works as plumbing: pre-registered rubric, identical
fixture, blind scoring, clean reveal, process scored separately. The
substantive findings are modest but real: MetaModules' effects on an
easy task are process-side (receipts, test breadth, version discipline),
explicit loading is auditable where implicit loading is not, and any
future claim about outcome improvement needs tasks hard enough to fail.
