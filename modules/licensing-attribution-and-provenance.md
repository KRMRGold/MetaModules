---
id: licensing-attribution-and-provenance
name: Licensing, Attribution and Provenance
type: specialized
version: "0.2.0"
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

## Distribution artifact review

Source availability, the project's own license, and permission to distribute a build are distinct. Review each intended delivery surface (source checkout, website bundle, ZIP, desktop installer, container, model bundle) independently; development-only tools and runtime binaries can have different terms. An open-source wrapper does not make every bundled component open source.

- Identify the actual artifact and its exact revision/build, dependency versions, embedded components and license texts. Check the distributed and installed file inventory against the upstream grants, including proprietary runtime and redistribution terms. Prefer existing SBOM/package tools (SPDX or CycloneDX) and file-level scanner evidence; a lockfile alone is not a release manifest.
- Include required notices and any source-access instructions in the artifact or another distribution channel that satisfies the applicable terms; a README in the repository may not reach the recipient. Preserve license files through packaging, deployment and upgrades. Keep notices separate from the project's own licensing and end-user terms.
- Explicitly check conditions beyond attribution: allowed redistribution scope, downstream terms/acceptance, copyleft/source obligations, trademarks, modification restrictions, commercial-use limits, and any material contractual responsibility. If reviewed end-user terms are required, allow a packaging mechanism to present and preserve them without inventing an agreement or treating a checkbox as legal approval. Escalate ambiguous contractual terms for qualified legal review.
- Gate public release on evidence for the exact artifact, not merely a clean source scan or successful build. Record artifact digest, scanner versions, evidence, required notices/terms, unresolved items and the distinction between a local candidate and a reviewed distribution. Inspect artifacts as data; never execute an untrusted installer just to inspect its contents. Test installation only in an authorized, appropriate test environment.

Use alongside Prior-Art-First Collaboration and applicable development and external-sharing workflows. Obtain approval before changing project licensing or removing material outside the authorized scope.
