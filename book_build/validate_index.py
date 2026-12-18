"""Check book_kb.json: counts, duplicate numbers, verification flags, corrections, references. Exits non-zero on failure."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); kb = json.load(open(os.path.join(H, 'book_kb.json')))
items = kb['items']; fails = []
CORE = ('Definition', 'Theorem', 'Corollary', 'Proposition', 'Lemma')
keys = [(x['kind'], x['num']) for x in items]
dups = {k for k in keys if keys.count(k) > 1}
if dups: fails.append(f'duplicate item numbers: {sorted(dups)}')
core = [x for x in items if x['kind'] in CORE]
if any(not x['verified'] for x in core): fails.append('unverified core items: ' + str([x['num'] for x in core if not x['verified']]))
if any(not x.get('page') for x in core): fails.append('core items without page numbers')
if any(not x.get('printed_statement', '').strip() for x in core): fails.append('empty statements')
for x in core:
    if x.get('intended_reading') and not x.get('correction_note'): fails.append(f"reading without note: {x['num']}")
    if x.get('intended_reading') == x.get('printed_statement'): fails.append(f"reading identical to print: {x['num']}")
    for r in x.get('refs', []):
        if not re.match(r'^\(?[\w.\-–, ]+\)?$', str(r)) and 'Definition' not in str(r) and 'Theorem' not in str(r) and 'Algorithm' not in str(r) and 'Problem' not in str(r): fails.append(f"odd ref {r} in {x['num']}")
raw = [x for x in items if x['kind'] not in CORE and not x['verified']]
if any('raw PDF text' not in x['source'] for x in raw): fails.append('raw entries without warning label')
t = next(x for x in core if x['kind'] == 'Theorem' and x['num'] == '7.1.1')
if '\\ominus}(\\epsilon)-z^*\\right|\\ge' not in t['intended_reading']: fails.append('Theorem 7.1.1 reading wrong')
print(f"version {kb['version']} built {kb['built']}: {len(items)} items, core {len(core)} (all verified: {all(x['verified'] for x in core)}), corrected readings {sum(1 for x in core if x.get('intended_reading'))}, raw {len(raw)}")
print('VALIDATION FAILURES:', len(fails)); [print(' -', f) for f in fails]
sys.exit(1 if fails else 0)
