"""Rebuild book_kb.json from the page-image transcriptions.
Run from this folder: python3 build_index.py  (writes book_kb.json here)
Inputs (all in ./inputs): out_*.json (transcriptions), v_out_*.json (independent checks),
manual_fixes.json, corrections.json (printed vs intended readings), core_pages.json, raw_noncore.json."""
import json, glob, re, os, datetime
H = os.path.dirname(os.path.abspath(__file__)); I = os.path.join(H, 'inputs')
load = lambda f: json.load(open(os.path.join(I, f)))
CORE = ('Definition', 'Theorem', 'Corollary', 'Proposition', 'Lemma')
T = {}
for f in sorted(glob.glob(os.path.join(I, 'out_*.json'))):
    for x in json.load(open(f)): T[(x['kind'], x['num'])] = x
V = {}
for f in sorted(glob.glob(os.path.join(I, 'v_out_*.json'))):
    for v in json.load(open(f)): V[(v['kind'], v['num'])] = v
RENUM = {('Corollary', '4.2'): '4.2.3', ('Corollary', '4.3'): '4.3.3', ('Corollary', '4.4'): '4.4.4', ('Theorem', '1.2'): '1.2.1'}
DROP = {('Corollary', '1.2')}
MAN = load('manual_fixes.json'); COR = load('corrections.json')
LOC = {(x['kind'], x['num']): x for x in load('core_pages.json')}
out = {}; log = {'verified': 0, 'corrected_by_checker': 0, 'manual': 0, 'dropped': 0, 'duplicates_merged': 0, 'unverified': 0, 'readings_applied': 0}
for key, x in T.items():
    sec_override = None
    if key in DROP: log['dropped'] += 1; continue
    num = RENUM.get(key, x['num']); nk = (key[0], num)
    v = V.get(key); st = x.get('statement_latex', ''); notes = x.get('notes', '') or ''; ver = False; page = x.get('page')
    if v is not None:
        if v.get('match') in (True, 'true'): ver = True
        elif v.get('corrected_latex'): st = v['corrected_latex']; ver = True; log['corrected_by_checker'] += 1
        if v.get('issues'): notes = (notes + ' Checker: ' + '; '.join(v['issues'])).strip()
    mk = f"{key[0]}|{key[1]}"
    if mk in MAN: st = MAN[mk]['statement_latex']; notes = MAN[mk]['notes']; ver = True; page = MAN[mk]['page']; log['manual'] += 1; sec_override = MAN[mk].get('section')
    sec_override = sec_override if mk in MAN else None
    st = re.sub(r'\\n(?![a-zA-Z])', '\n', st).strip()
    if not st: log['unverified'] += 1; continue
    if nk in out: log['duplicates_merged'] += 1; continue
    ck = f"{nk[0]}|{nk[1]}"; intended = ''; why = ''
    if ck in COR:
        intended = st
        for a, b in COR[ck]['fix']:
            if a not in intended: raise SystemExit(f'correction fragment not found in {ck}: {a}')
            intended = intended.replace(a, b)
        why = COR[ck]['why']; log['readings_applied'] += 1
    log['verified' if ver else 'unverified'] += 1
    title = x.get('title') or ''
    head = f"{nk[0]} {num}" + (f" ({title})" if title else '')
    out[nk] = {'kind': nk[0], 'num': num, 'title': title, 'section': sec_override or LOC.get(key, {}).get('section', ''), 'page': page,
               'printed_statement': st, 'intended_reading': intended, 'correction_note': why,
               'text': head + '. ' + st, 'refs': x.get('refs', []), 'ref_content': x.get('ref_content', ''), 'notes': notes, 'verified': ver,
               'source': 'verified against the page image' if ver else 'transcribed from the page image; independent check pending'}
rest = []
for y in load('raw_noncore.json'):
    y = dict(y); y['verified'] = 'verified card statement' in y.get('section', '')
    y['source'] = 'verified exercise statement (ladder card)' if y['verified'] else 'raw PDF text: use only to find the item; do not rely on any formula or exact wording in it'
    rest.append(y)
kb = {'version': '2.0', 'built': datetime.date.today().isoformat(), 'log': log, 'items': list(out.values()) + rest}
json.dump(kb, open(os.path.join(H, 'book_kb.json'), 'w'), ensure_ascii=False)
print(json.dumps(log), 'core', len(out), 'other', len(rest))
