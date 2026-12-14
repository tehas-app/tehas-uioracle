# Tehas UI Oracle

Turn a prototype conversation into a GitHub issue that a developer or implementation agent can use without the chat history. Works with any frontend, fixture format or issue tracker that accepts Markdown.

## Start here

1. Publish this tree at the root of [tehas-app/tehas-uioracle](https://github.com/tehas-app/tehas-uioracle). The example URLs assume the main branch. No build, Pages site or package installation is required.
2. In your product, copy [the integration snippet](templates/product-llms.txt) into the prototype's llms.txt. Replace the example URLs and repository. Keep the product's existing navigation, asset and data instructions.
3. Copy [the product manifest](templates/manifest.json) alongside that file. Set the exact view URLs, approved issue destination, source revision and documentation links. Use null for unknown optional values. Only publish information cleared for public access.
4. Give the agent the product's llms.txt and a view URL. Try “Replace the free-text category with a dropdown that lets me add a category. Export a ticket.” Compare the result with [the worked example](examples/category.md).
5. For a reproducible release, replace main in the public raw URLs with a published commit SHA. Keep all toolkit links on the same revision — `scripts/check.py` refuses a tree that names two. Product revisions are independent.

## What to use

| Asset | Purpose |
| --- | --- |
| [Public entry point](llms.txt) | Routes readers to the relevant instructions |
| [Visual fidelity](skills/visual-fidelity/SKILL.md) | Constrains the prototype edit and visual checks |
| [Edit markup](skills/edit-markup/SKILL.md) | Changes presentation in the shipped markup, markers and generated assets intact |
| [Edit data](skills/edit-data/SKILL.md) | Changes fixture data to demonstrate a state, ids and view URLs still resolving |
| [Implementation handoff](skills/implementation-handoff/SKILL.md) | Converts decisions and observations into a specification |
| [Issue template](templates/issue.md) | Portable issue title and body |
| [Design context](templates/design-system.md) and [data contracts](templates/data-contracts.md) | Optional product-owned references |
| [Review checklist](docs/review.md) | Check completeness before filing |
| [Manifest schema](schema/manifest.schema.json) | Product manifest structure, JSON Schema 2020-12 |

## Delivery and trust

The toolkit repository hosts instructions. The product owner chooses where product issues go. An export produces Markdown. Filing is a separate authorized operation. No automatic discovery, credentials, permission grants or GitHub integration are implied. Agents can read the linked skills as ordinary Markdown.

For GitHub's issue form, use the first heading without the leading hash as the title and the remaining Markdown as the body. The template is portable and does not install itself in the toolkit's issue tracker.

If the product repository is private, public documentation can describe visible behavior and sanitized contracts. Leave internal paths, sensitive details and private validation to the authorized implementation team.

## Verification

Run `python3 scripts/check.py` from the extracted root. It resolves every public toolkit link against this tree whatever ref it names (`main` or a pinned SHA), refuses a tree whose links name two different revisions, checks local links, skill metadata, manifest/schema agreement, example consistency, and that `VERSION` and the version named in `llms.txt` are the same number. It prints how many links it actually resolved: a run that resolved none is a failure, not a pass. It does not check network availability or validate arbitrary JSON Schema documents.

## Revision

`VERSION` is this toolkit's version, and `llms.txt` names it. A product that pins toolkit links to a commit SHA gets both the number and the bytes; a product on `main` gets the number only. Release discipline is one rule: bump `VERSION`, update the line in `llms.txt`, and `scripts/check.py` refuses the two drifting apart.

**A published tag is never moved.** Products pin links to it, and the raw file host caches a tag path — retagging the same number serves old bytes at a URL that looks current. A fix gets a new tag.

**`$schema` is written verbatim as the schema's `$id`, and that `$id` names no ref.** `$id` is an identity: a validator that resolves by `$id` compares identities, not fetch URLs, so an identity pinned to `main` can never equal what a product pinning a tag writes — the two would silently describe different schemas. Products copy `schema/manifest.schema.json`'s `$id` into their manifest's `$schema` field and keep their *fetched* links (skills, template) pinned to one ref. Pinning says which bytes you read; identity says which schema a document claims to conform to. They are different jobs and one URL cannot do both.

**A consequence of that: the `$id` is not fetchable.** `github.com/tehas-app/tehas-uioracle/schema/manifest.schema.json` answers 404, because a URL that names no ref is not an address GitHub serves. That is intended — but it means the only way to *read* the schema bytes is a link, so `llms.txt` carries one (`schema/manifest.schema.json` under the tree's own ref) and `scripts/check.py` refuses an entry point that does not. A validator comparing identities is fine; a tool that resolves `$schema` by fetching it needs the pinned link, and `llms.txt` is where it finds it. Making identity and fetch one address instead would mean hosting the schema outside the repository (GitHub Pages, a release asset) — a second hosting surface for no gain in correctness, so this toolkit does not.
