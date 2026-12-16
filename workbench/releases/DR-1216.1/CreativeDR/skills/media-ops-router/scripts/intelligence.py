"""RSS/Atom collection and explicit public-data imports with local incremental deduplication."""
import argparse,csv,hashlib,json,sqlite3,sys,urllib.request,urllib.parse,xml.etree.ElementTree as ET
from pathlib import Path
from common import now,read,write

def canonical(url):
    p=urllib.parse.urlsplit(url)
    q=[(k,v) for k,v in urllib.parse.parse_qsl(p.query,keep_blank_values=True) if not k.lower().startswith('utm_')]
    return urllib.parse.urlunsplit((p.scheme.lower(),p.netloc.lower(),p.path,urllib.parse.urlencode(q),'')).rstrip('/')
def parse_feed(data,source):
    root=ET.fromstring(data);rows=[]
    def tag(e):return e.tag.split('}')[-1]
    if tag(root) not in ('rss','feed','RDF'):raise ValueError('响应不是受支持的RSS/Atom，不能当空资讯源')
    for item in root.iter():
        if tag(item) not in ('item','entry'):continue
        fields={tag(x):(x.text or '').strip() for x in item}
        links=[x for x in item if tag(x)=='link']
        link=next((x.attrib['href'] for x in links if x.attrib.get('href') and x.attrib.get('rel','alternate')=='alternate'),fields.get('link',''))
        key=fields.get('guid') or fields.get('id') or canonical(link)
        if not key:continue
        rows.append({'source_id':source,'item_id':key,'url':link,'title':fields.get('title',''),'published_at':fields.get('pubDate') or fields.get('published') or fields.get('updated'),'summary':fields.get('description') or fields.get('summary') or fields.get('content',''),'collected_at':now()})
    return rows
def collect(settings,db,out):
    sources=read(settings).get('sources',[])
    if not sources:raise ValueError('来源列表为空，未执行采集；不把未配置当零条真实资讯。')
    Path(db).parent.mkdir(parents=True,exist_ok=True)
    con=sqlite3.connect(db);con.execute('create table if not exists items(source text, item text, payload text, primary key(source,item))')
    records=[];states=[]
    for source in sources:
        try:
            url=source['url'];scheme=urllib.parse.urlsplit(url).scheme
            if scheme not in ('http','https'):raise ValueError('feed只支持明确配置的HTTP/HTTPS URL')
            req=urllib.request.Request(url,headers={'User-Agent':'Codex-Media-Workflow/1.0'})
            with urllib.request.urlopen(req,timeout=30) as response:
                data=response.read(5*1024*1024+1)
            if len(data)>5*1024*1024:raise ValueError('来源超过5MiB上限')
            rows=parse_feed(data,source['id']);added=0
            for row in rows:
                cur=con.execute('insert or ignore into items values(?,?,?)',(row['source_id'],row['item_id'],json.dumps(row,ensure_ascii=False)))
                if cur.rowcount:records.append(row);added+=1
            con.commit();states.append({'source_id':source['id'],'status':'read','observed_entries':len(rows),'new_entries':added})
        except Exception as error:states.append({'source_id':source.get('id'),'status':'failed','error':str(error),'new_entries':None})
    result={'collected_at':now(),'source_states':states,'new_items':records,'scope':'configured feeds only; not platform private analytics'}
    write(out,result);return result
def import_comments(path,platform,content_id,out,expected_total=None):
    p=Path(path)
    if p.suffix.lower()=='.csv':
        with p.open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
    else:
        value=read(p)
        if isinstance(value,dict) and 'comments' not in value:raise ValueError('JSON缺少comments数组，不能当零条评论')
        rows=value['comments'] if isinstance(value,dict) else value
    if not isinstance(rows,list):raise ValueError('评论输入必须是数组')
    seen=set();result=[]
    for row in rows:
        if row.get('platform') not in (None,'',platform) or row.get('content_id') not in (None,'',content_id):raise ValueError('导入范围与目标平台/作品不一致')
        identity=str(row.get('comment_id') or '')
        if not identity:raise ValueError('评论必须有真实comment_id，不能仅按文字误合并不同评论')
        key=(str(row.get('parent_id') or ''),identity)
        if key in seen:continue
        seen.add(key);result.append({**row,'platform':platform,'content_id':content_id,'comment_id':identity})
    receipt={'platform':platform,'content_id':content_id,'source_file':str(p.resolve()),'collected_at':now(),'unique_comments':len(result),'expected_total':expected_total,'coverage':'imported export scope only; deleted, collapsed, hidden or unvisited replies unknown','comments':result}
    if expected_total is not None and len(result)>expected_total:raise ValueError('导入去重数量大于声明总数，需核对口径')
    write(out,receipt);return receipt
def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd',required=True)
    a=s.add_parser('collect');a.add_argument('--sources',required=True);a.add_argument('--db',required=True);a.add_argument('--out',required=True)
    a=s.add_parser('comments');a.add_argument('input');a.add_argument('--platform',required=True);a.add_argument('--content-id',required=True);a.add_argument('--out',required=True);a.add_argument('--expected-total',type=int)
    a=p.parse_args()
    try:r=collect(a.sources,a.db,a.out) if a.cmd=='collect' else import_comments(a.input,a.platform,a.content_id,a.out,a.expected_total)
    except Exception as e:p.exit(2,str(e)+'\n')
    print(json.dumps({k:v for k,v in r.items() if k not in ('comments','new_items')},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
