---
name: implementation-handoff
description: Export a standalone implementation specification or prepare an authorized issue from a prototype discussion, even without repository access.
---

# Implementation handoff

## Gather evidence

Read the product instructions, available manifest and relevant product references. Use the exact source view including query and hash. Record version and module, affected entities and related views. If access fails, retain useful work and mark the evidence limit. Never fabricate a route, response, test, commit or issue.

Review the whole decision history. Apply later corrections to the affected decisions. Keep rejected approaches under exclusions. A question alone does not approve a change. Separate what the original does, what the prototype demonstrated and what production should do.

## Classify each material statement

| Label | Evidence | Treatment |
| --- | --- | --- |
| CONFIRMED | Explicit request or approval | Required behavior with a test |
| OBSERVED | Direct evidence from a named source or demo | Baseline or evidence only |
| PROPOSED | Recommendation or unapproved demo choice | Optional pending approval |
| OPEN | Missing decision or conflicting evidence | Identify owner, impact and blocked work |

Give each decision a stable ID. Keep evidence concise. Do not turn sample values, database choices, permissions or sharing assumptions into requirements. Mark an unresolved decision as blocking only for the behavior it affects.

## Write the issue

Use [the template](../../templates/issue.md). Replace placeholders, remove authoring prompts and mark inapplicable areas with a short reason. Use the product's title convention when supplied. Explain the problem in user terms. Include enough detail to implement without chat access or a working prototype.

Map each confirmed behavior to a check with observable outcomes. Keep proposed tests separate from acceptance criteria. Include failure and cancellation paths when relevant. Cover data ownership, existing records, shared visibility, permissions and persistence. Document missing fixtures with method, route, expected shape, triggering view and evidence. If unknown, say so. Distinguish fixture gaps from production design questions.

The implementation team should inspect repository instructions, skills, existing components, services and tests before choosing an architecture. Record required outcomes and integration constraints. Avoid prescribing an unverified schema or copying mock logic.

## Deliver

Run the [review checklist](../../docs/review.md). Redact secrets and personal data. Only include links and attachments appropriate to the recipient. Report readiness as ready for implementation or identify the specific decisions still needed.

- Export or draft requested: return a Markdown file with the issue title as the first heading. Do not post.
- Filing requested and authorized: verify the product destination and access. Check for an existing matching issue when possible. Submit the title and body separately. Verify the returned issue URL before reporting success.
- Missing destination, ambiguous access or failed submission: preserve the draft and describe the blocker. If submission status is uncertain, check for duplicates before retrying.

If toolkit references are inaccessible, disclose that limitation and use available product instructions. Never claim unverified skill compliance.
