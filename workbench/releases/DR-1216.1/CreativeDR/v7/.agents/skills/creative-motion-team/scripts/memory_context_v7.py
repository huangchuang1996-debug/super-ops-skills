#!/usr/bin/env python3
"""Read a compact scoped index, then expand original memory events.

Uses the existing V6 store, does not create a second database, call a model,
rewrite preferences or strengthen memories merely because they were retrieved.
"""
import argparse
import json
from pathlib import Path
import sqlite3
import sys
from urllib.parse import quote
from creative_memory_v6 import Memory, SCOPES, resolve_root


def open_existing(root):
    root=Path(root).resolve(); db=root/'memory.sqlite3'
    if not db.is_file():raise ValueError('Memory store does not exist; no empty replacement was created')
    mem=Memory.__new__(Memory);mem.root=root
    mem.db=sqlite3.connect('file:'+quote(str(db))+'?mode=ro',uri=True)
    version=mem.db.execute("SELECT value FROM meta WHERE key='schema'").fetchone()
    if not version or version[0]!='6':
        mem.close();raise ValueError('Expected existing V6 memory schema')
    return mem


def pack(mem,context,query='',limit=12,char_budget=5000,as_of=None):
    if limit<1 or char_budget<100:raise ValueError('limit must be positive; char-budget must be at least 100')
    all_records=mem.recall(context,at=as_of)
    effective=all_records['effective']
    terms=[x.casefold() for x in query.split() if x]
    selected=[]
    for e in effective:
        d=e['data']; hay=(d['statement']+' '+d['slot']).casefold()
        if d['kind']=='explicit' or not terms or any(t in hay for t in terms):selected.append(e)
    cards=[];used=0;omitted=[]
    for e in selected:
        d=e['data']; statement=d['statement']
        card={'id':e['id'],'scope':d['scope'],'target':d['target'],'slot':d['slot'],
              'kind':d['kind'],'polarity':d['polarity'],'excerpt':statement[:240],
              'content_truncated':len(statement)>240,'evidence_count':len(d['evidence'])}
        cost=len(json.dumps(card,ensure_ascii=False))
        if len(cards)>=limit or used+cost>char_budget:
            omitted.append(e['id']);continue
        cards.append(card);used+=cost
    explicit_ids=[e['id'] for e in effective if e['data']['kind']=='explicit']
    must_expand=[e['id'] for e in selected if e['id'] in explicit_ids and
                 (e['id'] in omitted or any(c['id']==e['id'] and c['content_truncated'] for c in cards))]
    return {'context':context,'as_of':as_of,'query':query,'applicable_count':len(effective),
        'matched_count':len(selected),'returned_count':len(cards),'excluded_by_budget':len(omitted),
        'omitted_ids':omitted,'explicit_ids':explicit_ids,'must_expand_before_creation':must_expand,
        'index_complete_for_explicit_constraints':not must_expand,
        'cards':cards,'alternatives_count':len(all_records['alternatives']),
        'instruction':'Expand relevant original events before applying nuanced preferences or citing evidence. Explicit scoped preferences are included regardless of query; expand omitted/truncated explicit records before creation. Retrieval is not reinforcement, user acceptance or permission to publish.'}


def expand(mem,ids):
    events={e['id']:e for e in mem.events()}
    unknown=[x for x in ids if x not in events]
    if unknown:raise ValueError('Unknown memory ids: '+','.join(unknown))
    active={e['id'] for e in mem.active()}
    return {'events':[dict(events[x],currently_active_assertion=x in active) for x in ids],
            'instruction':'These are original events, including source and evidence references. Apply only effective records for the task scope; active alone does not mean applicable to every project.'}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root')
    sub=p.add_subparsers(dest='command',required=True)
    r=sub.add_parser('pack');r.add_argument('--query',default='');r.add_argument('--limit',type=int,default=12)
    r.add_argument('--char-budget',type=int,default=5000);r.add_argument('--as-of')
    for s in SCOPES:
        if s!='global':r.add_argument('--'+s)
    e=sub.add_parser('expand');e.add_argument('--id',action='append',required=True)
    a=p.parse_args();m=open_existing(resolve_root(a.root))
    try:
        out=expand(m,a.id) if a.command=='expand' else pack(m,{s:getattr(a,s) for s in SCOPES if s!='global' and getattr(a,s)},a.query,a.limit,a.char_budget,a.as_of)
        print(json.dumps(out,ensure_ascii=False,indent=2,allow_nan=False))
    finally:m.close()


if __name__=='__main__':
    try:main()
    except (ValueError,OSError,KeyError,TypeError,sqlite3.Error) as e:
        print(json.dumps({'ok':False,'error':str(e)},ensure_ascii=False),file=sys.stderr)
        raise SystemExit(2)
