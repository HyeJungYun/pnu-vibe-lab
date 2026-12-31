"""부산대 공개 게시판, RSS와 채용 API를 읽습니다. 브라우저의 개인 메모와 일정은 읽지 않습니다."""
from pathlib import Path
from email.utils import parsedate_to_datetime
from datetime import datetime,timezone,timedelta,date
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request,urlopen
from urllib.parse import urlsplit,parse_qs
import xml.etree.ElementTree as ET
import json, re, html
root=Path(__file__).resolve().parent
kst=timezone(timedelta(hours=9))
sources={
 'bjob':('인크루트 부산','https://www.incruit.com/rss/job.asp?ct=3&ty=2&cd=12'),
 'ijob':('인크루트 인턴','https://www.incruit.com/rss/job.asp?ct=14&ty=1&cd=4'),
 'gong':('공모아뷰','https://www.gongmoaview.com/rss.xml'),
 'coupang':('쿠팡','https://boards-api.greenhouse.io/v1/boards/coupang/jobs'),
 'krafton':('크래프톤','https://boards-api.greenhouse.io/v1/boards/krafton/jobs'),
}
def fetch(key):
 req=Request(sources[key][1],headers={'User-Agent':'CareerArchiveRSS/1.0 (student workshop feed reader)','Accept':'application/rss+xml, application/json, application/xml, text/html;q=0.5'})
 with urlopen(req,timeout=10) as r:
  data=r.read(6000001)
  if len(data)>6000000:raise ValueError('response too large')
  return data
def parse(key,raw):
 label=sources[key][0]
 if key in ['coupang','krafton']:
  for j in json.loads(raw)['jobs']:
   job=html.unescape(j.get('title','')).strip()
   if not re.search(r'인턴|신입|\bintern(ship)?\b|경력\s*무관|fellowship',job,re.I):continue
   loc=(j.get('location') or {}).get('name','')
   if not re.search(r'korea|seoul|busan|pangyo|서울|부산|판교',loc,re.I) or 'test & templates' in loc.lower():continue
   url=j['absolute_url']
   if urlsplit(url).hostname not in ('www.coupang.jobs','job-boards.greenhouse.io','boards.greenhouse.io') or not url.startswith('https://'): continue
   day=datetime.fromisoformat(j['updated_at'].replace('Z','+00:00')).astimezone(kst).date().isoformat()
   yield dict(id=key+str(j['id']),title=job,source=label,kind='취업',date=day,url=url,info=loc.split(';')[0]+' · 공고 수정일 기준')
  return
 for item in ET.fromstring(raw).findall('.//item'):
  read=lambda field: (item.findtext(field) or '').strip()
  title=html.unescape(read('title')).rstrip('}').strip()
  url=read('link');parts=urlsplit(url);day=read('pubDate')
  if not title:continue
  if parts.scheme!='https':continue
  try:day=parsedate_to_datetime(day).astimezone(kst).date().isoformat()
  except (TypeError,ValueError,AttributeError):day=''
  desc=html.unescape(read('description')); info='';due=''
  if key=='gong':
   kind=read('category');m=re.match(r'/contests/(\d+)',parts.path)
   if parts.hostname!='www.gongmoaview.com' or kind not in ('공모전','대외활동','교육·강연') or not m:continue
   uid='gong'+m[1]
   dates=re.search(r'접수\s*(\d{4}\.\d\d\.\d\d)\s*~\s*(\d{4}\.\d\d\.\d\d)',desc)
   if dates:
    info=dates[0]
    try:due=date.fromisoformat(dates[2].replace('.','-')).isoformat()
    except ValueError:pass
  else:
   if parts.hostname!='job.incruit.com':continue
   num=parse_qs(parts.query).get('job',[''])[0]
   if not num.isdigit():continue
   uid='incruit'+num; kind='취업'
   def field(n):
    m=re.search(n+r'\s*:\s*([^<▨]+)',desc)
    return m[1].strip().strip('|').replace('|',', ')[:60] if m else ''
   deadline=field('마감일')
   info=' · '.join(i for i in [field('경력'),field('지역'),'마감 '+deadline if deadline else ''] if i)
   # 연도가 없는 마감일은 날짜로 추정하지 않습니다.
  yield dict(id=uid,title=title,source=label,kind=kind,date=day,url=url,info=info,due=due)
import re,html,json
from datetime import datetime,timezone,timedelta
from pathlib import Path
from urllib.parse import urljoin
from concurrent.futures import ThreadPoolExecutor
links={'pnu':('부산대 본부','https://www.pusan.ac.kr/kor/CMS/Board/Board.do?mCode=MN095&mode=list'),
'career':('부산대 취업공지','https://job.pusan.ac.kr/ko/notice/notice'),
'recruit':('부산대 일반채용','https://job.pusan.ac.kr/ko/recruit/board'),
'placement':('현장실습지원센터','https://placement.pusan.ac.kr/main.do')}
sources={**links,**{k:v for k,v in sources.items() if k not in ('coupang','krafton')}}
def plain(s):
 return ' '.join(html.unescape(re.sub('<[^>]+>',' ',s)).split())
def extract(k,b):
 label,site=links[k];s=b.decode('utf8','replace')
 def get(p,r):
  m=re.search(p,r,re.I|re.S);return m[1].strip() if m else ''
 for row in re.findall('<tr\\b[^>]*>(.*?)</tr>' if k=='pnu' else '<li\\b[^>]*>(.*?)</li>',s,re.S|re.I):
  day=due='';u=site;title=''
  if k=='pnu':
   path=get(r"""<a\s+href=['"](\?mCode=MN095&mode=view[^'"]*board_seq=\d+)""",row)
   if not path:continue
   u=urljoin(site,html.unescape(path));title=plain(get(r"""alt="'(.*?)'의 첨부파일""",row) or get(r'<a\s+href=[^>]+>(.*?)</a>',row))
   day=get(r'class="date">\s*([\d-]+)',row)
  if k in ('career','recruit'):
   path=get(r'href="(/ko/(?:notice/notice|recruit/board)/view/\d+)',row)
   if not path:continue
   u=urljoin(site,path);title=plain(get('<a [^>]+/view/[^>]+>(.*?)</a>',row))
   day=get(r'datetime="([\d-]+)T',row);due=get(r'class="end_date">\s*([\d-]+)',row)
  if k=='placement':
   title=plain(get(r'<dt class="ellipsis-02">(.*?)</dt>',row))
   if not title:continue
   day=get(r'<p class="date fontENG">([\d.]+)',row).replace('.','-')
  if title:yield dict(title=title,kind={'pnu':'학교 공지','career':'취업 프로그램','recruit':'채용','placement':'현장실습'}[k],source=label,date=day,due=due,url=u)
def collect(old,read=None):
 def worker(k):
  try:
   b=read(k) if read else fetch(k)
   raw=list(extract(k,b) if k in links else parse(k,b))
   out=[]
   for x in raw:
    if not x['url'].startswith('https://'):continue
    if k not in links:x['kind']='채용' if x['kind']=='취업' else x['kind']
    out.append({key:str(x.get(key,'')).strip() for key in ['source','kind','title','date','due','url']})
   print(sources[k][0],len(out),flush=True)
   return out
  except Exception as e:
   print(sources[k][0],'연결 실패',type(e).__name__);return []
 with ThreadPoolExecutor(4) as ex:groups=list(ex.map(worker,sources))
 now=datetime.now(kst).isoformat(timespec='minutes')
 by_url={}
 status={}
 if not any(groups):raise RuntimeError('No sources responded. Previous feed kept.')
 for (name,(label,_)),group in zip(sources.items(),groups):
  stamp=old.get('sources',{}).get(label,{}).get('at','')
  status[label]={'ok':bool(group),'at':now if group else stamp}
  if not group:
   print('Previous copy retained:',label)
   group=[x for x in old.get('items',[]) if x['source']==label]
  for x in group[:130]:
   ident=x['url']+(' '+x['title'] if x['kind']=='현장실습' else '')
   by_url.setdefault(ident,x)
 return {'fetched':now,'sources':status,'items':list(by_url.values())}

if __name__=='__main__':
 import os
 f=root/'site'/'notices.json'
 old=json.loads(f.read_text(encoding='utf-8'))
 repo=os.getenv('GITHUB_REPOSITORY','')
 if re.fullmatch('[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',repo):
  owner,project=repo.split('/')
  try:
   address=f'https://{owner}.github.io/{project}/notices.json'
   with urlopen(address,timeout=8) as r:
    v=json.loads(r.read(1500000))
   if (isinstance(v.get('sources'),dict) and isinstance(v.get('items'),list)
       and all(isinstance(x,dict) and set(x)=={'title','kind','date','source','due','url'} and str(x.get('url')).startswith('https://') for x in v['items'])
       and v.get('fetched','')>=old['fetched']):
    old=v
  except Exception:
   print('Previous deployment unavailable. Using the packaged baseline.')
 data=collect(old)
 if not data['items']:raise RuntimeError('Empty results. Keeping previous deployment.')
 for label,details in data['sources'].items():
  if not details['ok']:print('::warning::Previous list retained for '+label)
 f.write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8')
 print('Updated',data['fetched'],len(data['items']))
