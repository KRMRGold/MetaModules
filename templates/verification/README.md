# Optional manual verification templates

These are inactive examples, not installed workflows. Choose a template only after inspecting the project's existing commands, dependencies, runtime versions, runner availability, repository visibility, and consent boundaries. Prefer extending an existing verification workflow over duplicating it. Never make a private repository public to obtain free compute.

| Template | Assumptions | Evidence / limitations |
|---|---|---|
| [Python](python.yml) | Python 3.12, reviewed requirements-dev.txt, unittest tests/ | Unit tests; adapt to pytest or existing project command if needed. |
| [JavaScript / TypeScript](javascript-typescript.yml) | Node 24, npm lockfile, real test and build scripts | Unit tests and build; add project lint, typecheck and integration scripts where applicable. |
| [Electron](electron.yml) | Windows runner, npm lockfile, test and package scripts (Forge example) | Tests and Windows packaging; not a GUI, installer, signing or hardware test. |
| [Static website](static-website.yml) | npm-based site with tests and dist/index.html (Astro example) | Tests, build and entry page; adjust output path and add browser/link tests as needed. Plain HTML sites need a different project-specific check. |
| [Godot](godot.yml) | Godot 4 standard GDScript project at repository root, main scene, official version and independently verified ZIP SHA-256 repository variables | Headless import and startup smoke check; not gameplay, graphical, export, or comprehensive unit tests. Add the actual game test runner when present; adapt for C# or other targets. |

## Adoption

1. Inspect the project and existing CI; adapt paths, runtime, lockfile, commands, timeouts and acceptance criteria. Do not add no-op scripts to make checks pass. Use exact approved toolchain versions, pin trusted actions to reviewed full commit SHAs where practical, and review dependency lifecycle scripts. The examples use Node 24-compatible action major versions; verify runner compatibility. Use locked dependencies where supported. Avoid credentials, publishing, signing and deployment steps. Hosted runners are not unrestricted command sandboxes.
2. If authorized, copy the selected adapted YAML to .github/workflows/verify.yml (or extend the existing workflow). It is manual-only and uses read-only repository permissions. Verify cost eligibility before execution; standard public runners may be eligible for free use, while private allowances and paid runners are restricted by Tool Use and Consent. Do not alter repository visibility or bypass quotas.
3. Open the repository Actions page, select the workflow, click Run workflow and select the intended existing branch. Verify the exact checked-out candidate commit, job/step conclusions and raw logs; diagnose failures and retest the repaired candidate. Never infer a successful run from this template's existence.
4. Record the run URL, commit, commands, results, skipped checks, and remaining local/GUI requirements. Reuse the project's existing records.

See [Environment-Aware Development](../../modules/environment-aware-development.md), [CI/CD Pipeline](../../workflows/ci-cd-pipeline.md), and [Testing and Verification](../../modules/testing-and-verification.md).

Status: candidate examples; repository-level structural regression tests do not prove execution on target projects. The MetaModules manual workflow is a verified reference, not evidence that these five examples have been executed.

Primary references: [GitHub Actions workflow syntax](https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions), [checkout](https://github.com/actions/checkout), [setup-python](https://github.com/actions/setup-python), [setup-node](https://github.com/actions/setup-node), [Godot official builds](https://github.com/godotengine/godot-builds), [Godot command line](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html).
