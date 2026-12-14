---
name: visual-fidelity
description: Preserve the original product UI when editing or evaluating a prototype, including system theme behavior and interaction states.
---

# Visual fidelity

1. Identify the exact route, query, hash, viewport, theme, locale and initial record. Capture a baseline if accessible. Record the version or date observed.
2. Use the product's documented copy method. Preserve asset paths, fonts, icons, scripts, stylesheets and fixture behavior. Keep an untouched baseline. Verify the copy opens at the same view before editing.
3. If assets are unavailable, explain what is missing. Provide a behavioral spec if useful. Label any separately requested reconstruction as illustrative. Never claim visual equivalence without comparison.
4. Make the smallest requested change. Reuse an existing field, menu, dialog and validation pattern. Preserve layout, spacing, typography, focus order and neighboring actions. Avoid global resets, theme overrides and new dependencies unless explicitly requested.
5. Match the reference under each supported appearance setting. A light-only reference stays light under a dark OS preference. A theme-aware reference retains its modes. Check page, overlay, input text, caret, placeholders, secondary buttons, hover, focus and disabled states together.
6. Compare the same record before and after at the same viewport and a narrow width. Type into new fields, use keyboard navigation, cancel, save and reopen. Check validation, overflow and regressions. Use synthetic data. Report untested checks explicitly.
7. For missing fixtures capture the view, triggering action, method and path, expected shape and observed response. Mark inferred details. Do not mask errors with invented successful responses.

Record necessary differences, unchanged areas and verification limits in the handoff. Keep mock data and prototype workarounds out of production requirements.
