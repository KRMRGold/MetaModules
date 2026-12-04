---
id: diagnostics-and-observability
name: Diagnostics and Observability
type: specialized
version: "0.1.0"
related: [testing-and-verification, cybersecurity-and-secure-engineering, code-review-and-change-assurance]
purpose: Make crashes, errors, and slow operations diagnosable through privacy-aware logs, useful health checks, and reproducible reports.
use_when: Troubleshoot intermittent startup failures, investigate desktop app crashes, or design local logs, diagnostics, crash reports, bug reports, metrics, or traces.
---

# Diagnostics and Observability

Start with a question the evidence should answer, such as whether startup failed while opening a workspace or waiting for a dependency. Prefer existing local signals when they can answer it. Add instrumentation for the gaps that matter.

## Triage a failure

- Establish the exact app version or build, relevant platform and architecture, expected behavior, observed symptom, approximate time, and the smallest known reproduction. Record whether it happened once, intermittently, or consistently.
- Trace one affected operation through the components involved. Record which steps occurred, where evidence stops, and which explanations remain plausible. Keep raw observations separate from suspected causes.
- Gather only in-scope evidence and use disposable or synthetic data for reproduction where possible. If the failure remains intermittent, collect the next useful signal at the point where competing explanations diverge.

## Design useful signals

- Use structured events with stable names. Record the time, component, operation, severity, outcome, and a stable error code where useful. Use a short-lived correlation ID to connect related events across components without identifying a user.
- Use metrics for trends such as error rate or latency, and traces when you need to locate a failure across process or service boundaries. Choose health checks that represent a behavior callers rely on. A process might be running while an essential dependency is unavailable.
- Bound log size and retention. Keep diagnostics from blocking the app's primary operation and handle a full disk, unavailable destination, or exporter failure. Use short-lived verbose logging when ordinary signals are insufficient.

## Protect diagnostic data

- Choose a small list of fields to record and minimize data at the source. Keep secrets, authentication headers, workspace content, full personal paths, and unnecessary identifiers out of logs and reports. Inspect the output of libraries and failure handlers as well as application code.
- Treat crash dumps as potentially sensitive because they can contain process memory. Prefer a sanitized error summary or stack trace when that is enough. Make a shareable report previewable, and include raw dumps or transmit diagnostic data only under the applicable authorization.
- Test redaction with synthetic values in messages, exceptions, nested fields, and report exports. Check that the exported report still contains enough detail to distinguish likely causes.

## Verify and hand off

- Exercise a normal run and an induced failure in a safe fixture. Confirm that the signals identify the failing step, that diagnostic loss is handled, and that the supplied report can be opened or reproduced by its intended reader.
- Record the build, platform, steps, outcome, relevant redacted evidence, and any remaining uncertainty. Suggest the next observation when a root cause cannot yet be confirmed.

## Related guidance

- Use [Testing and Verification](testing-and-verification.md) for regression and failure checks.
- Use [Cybersecurity and Secure Engineering](cybersecurity-and-secure-engineering.md) for access, retention, and incident handling.
- Use [Code Review and Change Assurance](code-review-and-change-assurance.md) to review instrumentation changes and their failure behavior.

For a concrete example of minimizing and filtering telemetry fields, see [OpenTelemetry guidance on sensitive data](https://opentelemetry.io/docs/security/handling-sensitive-data/).
