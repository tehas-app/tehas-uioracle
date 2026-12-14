# prototype(catalog): Select an existing category or add a new one

## Context and problem

Fictional example for example-org/example-product. Source view: https://example.org/prototype/catalog/?module=catalog#/items/42. The example uses a simulated baseline with no production revision. The item editor accepts arbitrary category text, so inconsistent spellings make filtering unreliable.

**Readiness:** The editor interaction is specified. Shared persistence and permissions need product decisions before release.

## Decisions and evidence

| ID | Origin | Statement | Evidence or decision owner |
| --- | --- | --- | --- |
| C1 | CONFIRMED | Select a preset category or add a new one in the item editor. | Example request |
| C2 | CONFIRMED | Keep the surrounding form and light appearance unchanged. | Example correction |
| B1 | OBSERVED | Item 42 displays Books in a text field. | Example baseline |
| P1 | PROPOSED | Trim whitespace and reuse case-insensitive matches. | Reduce duplicates |
| Q1 | OPEN | Who can add categories and which users can reuse them? | Product owner, blocks access rules |
| Q2 | OPEN | Does a new category survive cancellation of the item edit? | Product owner, blocks write timing |

## Interaction and visual behavior

C1 replaces the field in place. Start with Books selected. Pick a preset or choose Add category, enter a name and confirm. The editor shows the new selection. Keep the existing item Save action.

C2 retains the original labels, spacing, light canvas and neighboring fields. Reuse existing menu and dialog controls.

Proposed details: focus the name on open. Escape or Cancel restores the prior selection and returns focus. Reject blank names. Keep typed text on failure and allow retry. While loading, avoid showing a misleading empty list. When empty, offer creation to authorized users.

## Data and integration

Preserve existing category values. Verify legacy mappings before migrating anything. Resolve Q1 and Q2 before implementing shared writes. The sample list is illustrative. No production schema or endpoint has been verified.

### Missing fixtures

No fixture requests were executed in this example. Production availability is unknown.

## Acceptance criteria

- [ ] C1 — Open item 42, select another preset, save and reopen. The saved category is selected.
- [ ] C1 — Add a category from the editor and confirm. The new name appears as the selected option.
- [ ] C2 — Compare the form at desktop and narrow widths under both OS themes. Surrounding fields and the light background match the baseline. Input text and both dialog actions are readable.

## Regression checks and exclusions

Retest ordinary item edits and existing uncategorized records. Exclude global theme changes and a separate category administration screen. Pending P1 approval, test that “ books ” reuses Books.

## Implementation notes

Inspect repository guidance, the existing item editor and save path. Add interaction tests for C1 and visual comparisons for C2. Add permission and cancellation tests after Q1 and Q2 are resolved. No tests were run against a live product in this fictional example.
