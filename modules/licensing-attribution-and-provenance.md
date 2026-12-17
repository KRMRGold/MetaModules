---
id: licensing-attribution-and-provenance
name: Licensing, Attribution and Provenance
type: specialized
version: "0.1.0"
related: [pafc]
purpose: Verify permissions and preserve third-party attribution when incorporating or distributing external material.
use_when: Adding dependencies, adapting external material, choosing licenses, auditing repositories, or preparing public releases.
---

# Licensing, Attribution and Provenance

Apply before incorporating external code, instructions, assets, datasets, models or other material, and revisit before distribution.

- Distinguish research citation and inspiration from copying, adaptation, linking, dependency use and redistribution. Attribution is not permission.
- Identify the exact upstream source, version or revision, license text, copyright holder, and intended use and distribution. Check separate terms for assets, model weights, documentation and trademarks. Unknown or absent licensing is unresolved, not permission.
- Check obligations and compatibility against the project's actual license and intended commercial/noncommercial use. Preserve required notices, source offers, modification notices and other applicable conditions. Do not silently relicense original or third-party work.
- Reuse established tooling: [ScanCode Toolkit](https://github.com/aboutcode-org/scancode-toolkit) for file-level evidence, [OSS Review Toolkit](https://github.com/oss-review-toolkit/ort) for dependency compliance, [SPDX](https://spdx.org/licenses/) for identifiers, and [REUSE](https://reuse.software/) for declarations. Respect tool consent boundaries; do not execute untrusted target scripts.
- Inventory direct and transitive dependencies, vendored code, fonts, icons, images, audio, model weights and adapted instructions. Record evidence and scope; scanner matches are not legal conclusions.
- Classify each item as permitted for the stated use, conditional, incompatible, or unresolved. Explain conditions and distinguish verified facts from assumptions. Escalate consequential ambiguity for qualified legal review.
- Keep the README concise: link to the project's LICENSE and required third-party notices. Maintain notices in an existing appropriate file or THIRD_PARTY_NOTICES.md when needed; keep research citations in existing prior-art documentation. Do not add speculative notices for unused material.
- Verify required notices and links against upstream evidence and distributed artifacts. Report actual scanner execution, versions, exclusions, unresolved items and limitations. Never claim compliance solely from a scanner result.

Use alongside Prior-Art-First Collaboration and applicable development and external-sharing workflows. Obtain approval before changing project licensing or removing material outside the authorized scope.
