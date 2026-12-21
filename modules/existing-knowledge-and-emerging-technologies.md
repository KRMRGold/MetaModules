---
id: existing-knowledge-and-emerging-technologies
name: existing-knowledge-and-emerging-technologies
type: specialized
version: "0.2.0"
related: [pafc]
purpose: Map the relevant body of existing knowledge, active practice, and emerging developments so project decisions benefit from what people already know, build, test, and use.
use_when: Technical exploration, a project, or a task touches a field, technology, method, or problem where established knowledge, current implementations, active development, or fast-moving research could materially affect the approach.
---

# Existing Knowledge & Emerging Technologies

## Core principle

[Prior-Art-First Collaboration (PAFC)](prior-art-first-collaboration.md) owns the baseline research, grounding, evidence and proportionate recommendation rules. Apply it first. Use this module when the decision needs a deeper map of established knowledge, actual practice and emerging work, not just a prior-art check.

## 1. Map the relevant landscape

Start from the user's actual goal and constraints. Identify the relevant fields, disciplines, terminology, and neighboring areas. Consider more than direct competitors or tools with the same label.

Depending on the task, investigate:

- Established concepts, methods, architectures, algorithms, standards, protocols, formats, and design patterns.
- Existing products, applications, libraries, frameworks, platforms, services, and open-source projects.
- What practitioners, researchers, developers, and communities are actively building, deploying, discussing, and maintaining.
- Current research, prototypes, benchmarks, experiments, and emerging techniques.
- Adjacent disciplines or less obvious approaches that could solve the underlying problem better.
- Relevant hardware, infrastructure, ecosystems, compatibility constraints, licensing, governance, and deployment models.

Do not assume the user knows the right search terms or that the most visible category contains the best solution. Translate the problem into useful terminology and follow promising connections.

## 2. Investigate what people actually build and use

Do not stop at naming technologies or repeating project descriptions. Where useful, determine:

- What a tool, method, or project actually does and how it is used.
- Whether it is used in production, active experimentation, research, hobby projects, or demonstrations.
- Who maintains or develops it, whether it is active, and what its ecosystem looks like.
- Evidence of adoption, practical results, integrations, deployment examples, and community experience.
- Maturity, reliability, performance, accessibility, interoperability, and known limitations.
- Cost, hardware needs, operational burden, privacy implications, licensing, and lock-in.
- Whether the approach is suitable for the user's scale, resources, skills, and intended environment.

Distinguish an announced capability, a working prototype, a maintained project, and a proven production practice. Popularity, stars, downloads, benchmark claims, and marketing language are signals, not proof of suitability.

## 3. Pay special attention to active and fast-moving fields

When a field changes quickly, treat freshness as part of correctness. Examples at the time this module was written include local and open-weight AI models, model training and adaptation, inference runtimes, quantization, agentic systems, orchestration, tool use, memory, evaluation, synthetic data, knowledge distillation, and model-serving infrastructure. This list is illustrative, not exhaustive or permanent; verify the current landscape and terminology rather than treating the examples as a fixed taxonomy.

For these areas, investigate the relevant layers rather than treating the topic as one product category. For example, a local-AI project may involve model families and licenses, model formats, inference engines, hardware backends, serving interfaces, quantization methods, fine-tuning options, and surrounding applications.

Look for recent releases, active repositories, changelogs, technical reports, papers, benchmarks, implementation examples, and practitioner experience when they could change the recommendation. Check dates and version compatibility. Do not present outdated knowledge as current.

This applies beyond AI. Identify rapidly changing areas relevant to the project, such as web standards, developer tooling, creative software, communications protocols, security practices, scientific methods, and new hardware.

## 4. Compare approaches, not just names

Compare against the user's requirements: actual mechanism, practical advantages, dependencies, failure modes, reuse/integration potential and evidence quality. Distinguish a conceptual reference from a reusable implementation. Apply PAFC's recommendation and experimentation rules.

## 5. Turn research into useful understanding

Synthesize established concepts and terminology, strongest candidates, opportunities, gaps, trade-offs and reusable work. Explain unfamiliar mechanisms plainly. Distinguish established knowledge, observed practice, emerging evidence, judgment and speculation. Preserve disagreements and caveats; link sources near claims.

## 6. Use evidence appropriate to the claim

Apply [PAFC's grounding and empirical evidence rules](prior-art-first-collaboration.md#required-activation-and-grounding). Prefer primary sources, implementation evidence and recent versions for consequential claims. Use independent practitioner reports for real-world experience, not proof; corroborate important claims. A README, announcement or popularity signal does not establish working behavior. Disclose unavailable research and unverified current claims.

## 7. Keep the investigation proportionate

Brief prior-art checks suffice for familiar stable tasks. Investigate broadly when novelty, impact, rapid change or uncertainty could alter the decision. Stop when additional research is unlikely to change it. Ask about scope only if the choice materially affects the work.

## 8. Apply findings to the project

Research should inform decisions, not become an end in itself. Connect discoveries to the current project:

- Identify what should be adopted, adapted, integrated, tested, monitored, or rejected.
- Explain whether building a custom solution is justified and what existing work it would need to outperform.
- Record consequential terminology, sources, constraints, and decisions in the project's appropriate documentation when requested or when the agreed workflow calls for it.
- Revisit findings when the landscape changes or a later decision depends on current versions.

**Default behavior:** Before committing to a substantial approach, build a useful picture of the relevant knowledge landscape: what is established, what is actively used and developed, what is emerging, and what the user may not yet know to consider. Turn that understanding into a grounded recommendation without forcing exhaustive research onto every task.
