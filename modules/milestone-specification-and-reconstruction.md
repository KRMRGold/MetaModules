---
id: milestone-specification-and-reconstruction
name: milestone-specification-and-reconstruction
type: specialized
version: "0.1.0"
related: [Development-State-Machine-Workflow, testing-and-verification, context-continuity]
purpose: Reconcile an accepted project state into a coherent milestone specification that can guide reconstruction and be evaluated in a fresh session.
use_when: The user wants a reconstruction-ready specification for a significant accepted project state, a deliberate milestone, or an experiment in reproducing an application from its documentation.
---

# Milestone Specification and Reconstruction

## Optional activation

This module is an independent, optional method extracted from the Development State Machine Workflow. Use it when the user deliberately chooses a milestone or wants to test whether a project can be reconstructed from its documentation. Reaching the desired completion scope, accepting a feature, pausing, or adopting the development workflow does not automatically activate it. Projects that explicitly adopt milestones can continue using this method. Do not create milestone documentation merely to satisfy a workflow stage.

## Method

A milestone document is a deliberate milestone reference, not a replacement for version control and not a claim that the app can never change again.

When the user chooses to capture a significant accepted state:

1. Identify the exact accepted code version and commit or equivalent source reference.
2. Bring the maintenance document up to date with actual behavior and test evidence.
3. Reconcile **the app's initial design document, the latest maintenance document, and the accepted code** into one coherent milestone specification.
4. Preserve links to the source documents and code so the origin of decisions remains traceable.
5. Distinguish implemented behavior from planned or deferred behavior. Resolve discrepancies rather than blindly copying conflicting statements.
6. Include goals, user experience, architecture, data model, important algorithms, dependencies, constraints, and acceptance tests as relevant.
7. Keep the milestone document at its one canonical path and update it in place. Identify the exact accepted code version it describes. Use Git history for prior document revisions, not separate versioned milestone files.
8. Test the milestone in a fresh LLM session without relying on hidden conversation context. Compare the resulting recreation against the accepted app using the same acceptance criteria.
9. Record important gaps and refine the milestone if necessary, by updating the one canonical document in place; Git history retains the previous revision.

The development workflow may guide the project, but it is not an app-specific design source that must be merged into the milestone document. The milestone should record which workflow version was used where that context matters.

A successful reproduction test provides evidence that the milestone communicates the design well. It cannot guarantee identical results across models, tools, or environments.

## Storage and verification

Keep a single current milestone specification at a stable canonical path; preserve prior revisions in Git history. Creating a milestone does not reset the project's artifact versions or replace the maintenance record, tests, or version control. Use existing documentation where it already serves this purpose rather than creating overlapping files.

Run a reconstruction test only when useful and feasible within the user's authorized tools and execution boundaries. Record the actual model/environment, accepted baseline, acceptance checks, results, and gaps. If reconstruction has not been attempted, label it NOT RUN; if unavailable, label it BLOCKED and explain why. A specification may be useful before reconstruction is verified, but do not call it verified until evidence exists.

## Relationship to the development workflow

[Development State Machine Workflow](../workflows/Development-State-Machine-Workflow.md) ends its core acceptance cycle at S10. A milestone is a separate optional activity, not a state or a transition requirement. Normal development, completion, and pause/resume do not depend on it.
