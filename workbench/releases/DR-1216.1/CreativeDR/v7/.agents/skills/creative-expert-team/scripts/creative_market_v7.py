#!/usr/bin/env python3
"""Search a dated, local creative-tool catalog. No installs, accounts or network.

Eligibility means the documented route fits this user's integration constraint.
It is never a runtime test, commercial license grant or aesthetic-quality score.
"""
import argparse
from datetime import date
import json
from pathlib import Path
import re
import sys

DEFAULT = Path(__file__).resolve().parents[1] / 'assets' / 'market_catalog_v7.json'
LEVELS = {'discovery_only': 0, 'metadata_only': 1, 'document_read': 2,
          'skill_read': 3, 'source_read': 4, 'runtime_verified': 5}
BLOCKED = {'retired', 'deprecated', 'moved', 'stub', 'announcement_only', 'removed'}


def read_catalog(path):
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    if data.get('schema_version') != 7 or not isinstance(data.get('items'), list):
        raise ValueError('Expected V7 market catalog')
    ids = [r['id'] for r in data['items']]
    if len(ids) != len(set(ids)):
        raise ValueError('Catalog contains duplicate canonical ids')
    return data


def route_status(item, route, today=None, freshness_days=30):
    today = today or date.today()
    reasons = []
    if item.get('current_status') in BLOCKED:
        reasons.append('current_repository_' + item['current_status'])
    if route.get('status') in BLOCKED | {'excluded', 'unverified'}:
        reasons.append('route_' + route['status'])
    if route.get('requires_user_key') is not False:
        reasons.append('user_key_requirement_true_or_unknown')
    if route.get('separate_api_credits') is not False:
        reasons.append('separate_api_credit_requirement_true_or_unknown')
    if LEVELS.get(item.get('read_level'), -1) < LEVELS['document_read']:
        reasons.append('only_discovered_not_read')
    if not route.get('evidence_urls'):
        reasons.append('missing_route_evidence')
    checked = route.get('checked_on')
    try:
        age = (today - date.fromisoformat(checked)).days
        if age < 0:
            reasons.append('future_evidence_date')
        elif age > freshness_days:
            reasons.append('evidence_needs_refresh')
    except (TypeError, ValueError):
        age = None
        reasons.append('missing_or_invalid_evidence_date')
    return {'id': route.get('id'), 'eligible_by_recorded_constraint': not reasons,
            'reasons': reasons, 'evidence_age_days': age,
            'runtime_status': route.get('runtime_status', 'not_run'),
            'route': route.get('description'), 'requirements': route.get('requirements', [])}


def search(data, query='', area=None, minimum='document_read', eligible_only=False,
           limit=10, today=None, freshness_days=30):
    if limit < 1 or limit > 100:
        raise ValueError('limit must be 1..100')
    terms = [s.casefold() for s in re.split(r'\s+', query.strip()) if s]
    results=[]
    for item in data['items']:
        if LEVELS.get(item.get('read_level'), -1) < LEVELS[minimum]:
            continue
        if area and area not in item.get('areas', []):
            continue
        haystack = json.dumps({k:item.get(k) for k in ('name','aliases','tags','strengths','adopt_to','routes')}, ensure_ascii=False).casefold()
        matches=[t for t in terms if t in haystack]
        if terms and not matches:
            continue
        routes=[route_status(item, r, today, freshness_days) for r in item.get('routes', [])]
        eligible=[r for r in routes if r['eligible_by_recorded_constraint']]
        if eligible_only and not eligible:
            continue
        results.append({'id':item['id'],'name':item['name'],'repo_url':item.get('repo_url'),
            'areas':item.get('areas',[]),'read_level':item['read_level'],
            'current_status':item.get('current_status','not_assessed'),
            'stars':item.get('stars'),'stars_as_of':item.get('stars_as_of'),
            'matched_terms':matches,'strengths':item.get('strengths',[])[:3],
            'weaknesses':item.get('weaknesses',[])[:3], 'routes':routes,
            'decision':item.get('decision'), 'runtime_test':item.get('runtime_test'),
            '_rank':(len(matches),bool(eligible),LEVELS[item['read_level']],item.get('stars') or 0)})
    results.sort(key=lambda x:x['_rank'],reverse=True)
    total=len(results)
    for row in results: row.pop('_rank')
    return {'as_of':data.get('as_of'),'query':query,'matched_count':total,
        'returned_count':min(total,limit),'excluded_by_limit':max(0,total-limit),
        'results':results[:limit],
        'notice':'Local lexical matching and route filtering. Stars are a dated popularity observation, not quality. Read source details and check live host capability before execution. No upstream tools were installed by this command.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--catalog',default=str(DEFAULT))
    sub=parser.add_subparsers(dest='command',required=True)
    s=sub.add_parser('search')
    s.add_argument('--query',default='')
    s.add_argument('--area',choices=['social','visual','video','root'])
    s.add_argument('--minimum',choices=list(LEVELS),default='document_read')
    s.add_argument('--eligible-only',action='store_true')
    s.add_argument('--limit',type=int,default=8)
    s.add_argument('--as-of',help='YYYY-MM-DD in the user timezone; defaults to execution date')
    s.add_argument('--freshness-days',type=int,default=30)
    i=sub.add_parser('inspect');i.add_argument('--id',required=True)
    sub.add_parser('coverage')
    a=parser.parse_args(); data=read_catalog(a.catalog)
    if a.command=='coverage':
        out={'as_of':data.get('as_of'),'counts':data.get('counts'),'limitations':data.get('limitations')}
    elif a.command=='inspect':
        out=next((r for r in data['items'] if r['id']==a.id),None)
        if out is None: raise ValueError('Unknown catalog id')
    else:
        if a.freshness_days<0:raise ValueError('freshness-days must be nonnegative')
        out=search(data,a.query,a.area,a.minimum,a.eligible_only,a.limit,
                   date.fromisoformat(a.as_of) if a.as_of else None,a.freshness_days)
    print(json.dumps(out,ensure_ascii=False,indent=2,allow_nan=False))


if __name__=='__main__':
    try:main()
    except (OSError,ValueError,KeyError,TypeError) as e:
        print(json.dumps({'ok':False,'error':str(e)},ensure_ascii=False),file=sys.stderr)
        raise SystemExit(2)
