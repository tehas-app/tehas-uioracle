---
name: edit-data
description: Change a prototype's fixture data to demonstrate a state, keeping record ids and view URLs resolvable, and never presenting sample data as a production contract.
---

# Editing data

1. Find the data surface the product names — a fixtures file, a stubbed response table, a seed list. Read it before changing it: existing values carry the shape components expect.
2. Keep record ids stable. A view URL such as `#/items/42` is an address only while 42 exists; renaming or renumbering an id breaks every link written against it, including links in a change already filed.
3. Add data rather than invent fields. To demonstrate an empty list, a long name, a missing value or a failed state, change values and counts you can see the component already reads. Adding a field a component never asked for changes the product's contract, not its appearance.
4. Use synthetic values only. Never copy real records, credentials or personal data into a prototype, and never point a prototype at a live endpoint to get data it lacks.
5. Preview the view after each change, at the URL you recorded. A data edit that changed nothing visible usually means the view reads a different route or a different record.
6. Where the UI asks for data the fixtures do not answer, report what you asked and what came back — the route, the shape the component expected, the view URL you were on. Do not add a stub to hide the gap: an undefined data source is a finding for implementation time.

Sample values are illustrations. Record them as evidence of behavior, never as a schema, an endpoint or a permission rule the product has.
