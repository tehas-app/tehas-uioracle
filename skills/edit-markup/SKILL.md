---
name: edit-markup
description: Change a prototype's presentation in the markup the product shipped, without touching generated assets or inventing a structure the product does not have.
---

# Editing markup

1. Find the view by its URL in the package's table of contents, not by guessing from filenames. Record the URL you are editing.
2. Edit only inside the surfaces the product declares editable. Generated bundles, stylesheets and compiled assets are off limits whatever they are called; if the product names no editable markup surface, there is nothing to edit here — use the data surface or report the limit.
3. If the shipped markup carries component or region markers, keep every opening marker paired with its closing one and never move one. A marker is how an edit is traced back to the code that owns it; a broken marker loses that trace.
4. Reuse what the view already has: its existing field, menu, dialog, label style and validation pattern. Do not add a component the product does not have, a dependency, or a global stylesheet change.
5. If the product offers a way to see the markup without running it, preview that way before editing and again after, so an edit that had no effect is not mistaken for a working one.
6. Compare your edited view against the same view as shipped, at the same viewport and at a narrow width. Check text you typed into, keyboard focus, cancel and save, overflow, and any empty or error state the change touches.
7. Diff before handing back: the difference should be the requested change and nothing else. Build noise, formatting churn or an unrelated restyle means the edit is not ready.

Record which view URLs and which marked components you changed. A markup change that cannot name its view URL cannot be ported back.
