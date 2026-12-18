import json,glob,re
base='/home/claude/book/tx/'
T={}
for k in range(1,9):
  for x in json.load(open(f'{base}out_{k}.json')): T[(x['kind'],x['num'])]=x
V={}
for f in sorted(glob.glob(base+'v_out_*.json')):
  for v in json.load(open(f)): V[(v['kind'],v['num'])]=v
renum={('Corollary','4.2'):'4.2.3',('Corollary','4.3'):'4.3.3',('Corollary','4.4'):'4.4.4',('Theorem','1.2'):'1.2.1'}
drop={('Corollary','1.2')}
man=json.load(open(base+'manual_fixes.json'))
loc={(x['kind'],x['num']):x for x in json.load(open('/home/claude/book/core_pages.json'))}
out=[];stats={'verified':0,'corrected':0,'dropped':0,'manual':0,'unverified':0}
for key,x in T.items():
  if key in drop: stats['dropped']+=1; continue
  v=V.get(key); st=x.get('statement_latex',''); notes=x.get('notes','') or ''
  ver=False
  if v is not None:
    if v.get('match') in (True,'true'): ver=True
    elif v.get('corrected_latex'): st=v['corrected_latex']; ver=True; stats['corrected']+=1
    if v.get('issues'): notes=(notes+' Verifier: '+'; '.join(v['issues'])).strip()
  num=renum.get(key,x['num'])
  if f"{key[0]}|{key[1]}" in man:
    m=man[f"{key[0]}|{key[1]}"]; st=m['statement_latex']; notes=m['notes']; ver=True; stats['manual']+=1; x=dict(x,page=m['page'])
  if key==('Definition','4.6'): notes=(notes+' The book prints $\\Re^{\\bar I}$; the intended reading is $\\Re^{|\\bar I|}$.').strip()
  st=re.sub(r'\\n(?![a-zA-Z])','\n',st)
  if not st.strip(): stats['unverified']+=1; continue
  stats['verified' if ver else 'unverified']+=1
  sec=loc.get(key,{}).get('section','')
  title=x.get('title') or ''
  out.append({'kind':key[0],'num':num,'title':title,'section':sec,'page':x.get('page'),'text':f"{key[0]} {num}{(' ('+title+')') if title else ''}. "+st,'refs':x.get('refs',[]),'ref_content':x.get('ref_content',''),'notes':notes,'verified':ver})
old=json.load(open('/home/claude/coachsite/book_kb.json'))
rest=[dict(y,verified=('verified card statement' in y['section'])) for y in old if y['kind'] not in ('Definition','Theorem','Corollary','Proposition','Lemma')]
kb=out+rest
json.dump(kb,open('/home/claude/coachsite/book_kb_v2.json','w'),ensure_ascii=False)
print(stats,'core',len(out),'rest',len(rest),'verified rest',sum(r['verified'] for r in rest))
