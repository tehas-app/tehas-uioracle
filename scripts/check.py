"""Offline smoke checks for this distribution. Run with Python 3.9+."""
from pathlib import Path
import json, re

root = Path(__file__).resolve().parents[1]

# The ref segment is whatever the tree actually names: `main`, or a published
# commit SHA. README tells products to pin a SHA for a reproducible release, and
# matching only `main` made a pinned tree invisible here — every link stopped
# being counted, nothing was resolved, and the run still printed "passed". A
# gate that checked nothing must not report a pass.
BASE = r'https://raw\.githubusercontent\.com/tehas-app/tehas-uioracle/([^/\s"\']+)/([\w./-]+)'

def check(ok, message):
    if not ok:
        raise SystemExit('FAIL: ' + message)

refs = set()
resolved = 0
local_links = 0
scanned = 0

for path in sorted(root.rglob('*')):
    if path.suffix not in {'.md', '.txt', '.json'}:
        continue
    scanned += 1
    text = path.read_text(encoding='utf8')
    for ref, target in re.findall(BASE, text):
        check((root / target).is_file(), 'Missing toolkit file: ' + target)
        refs.add(ref)
        resolved += 1
    for target in re.findall(r'\]\(([^)]+)\)', text):
        if '://' not in target:
            check((path.parent / target).is_file(), 'Broken link: ' + target)
            local_links += 1
    if path.name == 'SKILL.md':
        check(text.startswith('---\nname: ' + path.parent.name + '\ndescription: '), str(path))

# "Keep all toolkit links on the same revision" is a rule this distribution
# states; it was nothing's job to hold. A tree with 14 links pinned to one SHA
# and one left on `main` serves two revisions at once, silently.
check(len(refs) <= 1, 'Toolkit links name more than one revision: ' + ', '.join(sorted(refs)))
check(resolved > 0, 'No toolkit self-link found: nothing here routes to this repository')

m = json.loads((root / 'templates/manifest.json').read_text())
s = json.loads((root / 'schema/manifest.schema.json').read_text())
check(m['$schema'] == s['$id'] and set(m) == set(s['required']), 'Schema mismatch')

# $id is an identity, and a validator that resolves by $id compares identities rather
# than fetch URLs. An $id naming one ref can never equal the value a product pinning a
# different ref writes, so the identity must name no ref at all — while the links a
# product follows to *read* the toolkit stay pinned, which is what `refs` above checks.
check('/main/' not in s['$id'] and not re.search(r'/[0-9a-f]{40}/', s['$id']),
      'schema $id names a ref: ' + s['$id'])
check(m['$schema'] == s['$id'], 'Example manifest $schema does not equal the schema $id')

# The identity is deliberately unfetchable (it names no ref, and github.com serves 404
# for it), so the only way a reader or a tool gets the schema bytes is a link. An agent
# handed a product manifest with nothing to validate against had no route here at all:
# llms.txt did not mention the schema, and no document in the tree linked a fetchable
# schema URL. The entry point must carry one.
llms = (root / 'llms.txt').read_text(encoding='utf8')
check('schema/manifest.schema.json' in llms,
      'llms.txt does not route to the manifest schema: nothing links fetchable schema bytes')
check(m['delivery'] == 'export' and len(m['skills']) == 4, 'Check example defaults')
example = (root / 'examples/category.md').read_text()
check(m['views'][0]['url'] in example and m['repository'] in example, 'Example mismatch')
for label in ['CONFIRMED', 'OBSERVED', 'PROPOSED', 'OPEN']:
    check(label in example, 'Missing label: ' + label)

# The version this distribution claims, and the version its routing document
# claims, must be the same number. A toolkit that tells products to pin revisions
# cannot itself be unversioned, and a stamp nothing reads is a stamp that drifts.
version = (root / 'VERSION').read_text(encoding='utf8').strip()
check(re.fullmatch(r'\d+\.\d+\.\d+', version), 'VERSION must be a plain X.Y.Z: ' + version)
check('Toolkit version ' + version in (root / 'llms.txt').read_text(encoding='utf8'),
      'llms.txt does not name this VERSION: the stamp and the entry point have drifted apart')

revision = refs.pop() if refs else 'none'
print(f'Offline checks passed: {resolved} toolkit links resolved ({revision}), '
      f'{local_links} relative links resolved, across {scanned} files, version {version}.')
