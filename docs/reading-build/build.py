#!/usr/bin/env python3
"""Render a standalone public reading dashboard from a verified README snapshot.
All resources are intentionally restricted to public libraries/open-knowledge catalogs.
Use from repo: python3 docs/reading-build/build.py README.md [snapshot-label]
"""
import sys, pathlib, re, html, urllib.parse, datetime, json
ROOT=pathlib.Path(__file__).parent
source=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else ROOT.parent.parent/'README.md').read_text(encoding='utf-8')
ref=sys.argv[2] if len(sys.argv)>2 else '公开项目快照'
start='<!-- SOURCE_STATUS:START -->'
end='<!-- SOURCE_STATUS:END -->'
assert start in source and end in source,'source snapshot marker not found'
block=source.split(start,1)[1].split(end,1)[0]
allowed={
'gutenberg.org':'公共领域电子书','librivox.org':'公共领域有声书','standardebooks.org':'公共领域电子书','archive.org':'数字馆藏与借阅','openlibrary.org':'书目与合法借阅','libbyapp.com':'图书馆授权借阅','borrowbox.com':'图书馆授权借阅','loc.gov':'公共图书馆与档案','openalex.org':'开放学术索引','crossref.org':'开放书目元数据','doaj.org':'开放获取期刊','doabooks.org':'开放获取图书','arxiv.org':'开放预印本','europeana.eu':'数字文化馆藏','dp.la':'公共数字馆藏','hathitrust.org':'数字文化馆藏','wikimedia.org':'开放媒体馆藏','wikisource.org':'公共领域文献','ndl.go.jp':'公共图书馆与档案','biodiversitylibrary.org':'开放科学文献','oapen.org':'开放获取图书','core.ac.uk':'开放学术索引','worldcat.org':'公共馆藏索引','gallica.bnf.fr':'公共数字馆藏','ndlonline.ndl.go.jp':'公共图书馆与档案','kansai-u.ac.jp':'公共学术馆藏','kobe-u.ac.jp':'公共学术馆藏','cnl.org.cn':'公共图书馆与档案','nlc.cn':'公共图书馆与档案','shlib.org.cn':'公共图书馆与档案','wikipedia.org':'开放百科','openstax.org':'开放教材','oercommons.org':'开放教育资源','zenodo.org':'开放研究资料','hal.science':'开放科研资料','www.ncbi.nlm.nih.gov':'开放学术期刊及索引','ncbi.nlm.nih.gov':'开放学术期刊及索引','unpaywall.org':'开放获取检索','semantic-scholar.org':'开放学术索引','semanticscholar.org':'开放学术索引','europepmc.org':'开放学术索引','data.gov':'开放数据','data.gov.cn':'开放数据','figshare.com':'开放研究资料','osf.io':'开放研究资料','archive.org':'数字馆藏与合法借阅','jstor.org':'学术开放馆藏与授权借阅','eol.org':'开放科学知识库'
}
allowed.update({'bl.uk':'公共图书馆与档案','ncpssd.cn':'学术文献','nla.gov.au':'公共数字馆藏','worldbank.org':'开放发展数据','un.org':'开放统计数据'})
def legal(url):
    try:
        u=urllib.parse.urlsplit(url)
        if u.scheme!='https' or u.username or u.password: return None
        host=u.hostname or ''
        for suffix, kind in allowed.items():
            if host==suffix or host.endswith('.'+suffix):return kind
    except Exception:pass
    return None
rows=[]
for line in block.splitlines():
    if not line.strip().startswith('|'):continue
    cols=[x.strip() for x in line.strip().strip('|').split('|')]
    if len(cols)<4:continue
    link=re.search(r'\[([^\]]+)\]\((https://[^)]+)\)',cols[0])
    if not link:continue
    name,url=link.groups()
    category=legal(url)
    if not category:continue
    icon=next((i for i in ('🟢','🟡','🔴') if i in cols[1]),'🟡')
    status={'🟢':'有响应','🟡':'未能确认','🔴':'检测失败'}[icon]
    rows.append(dict(name=name,url=url,category=category,icon=icon,status=status,method=cols[2],result=cols[3],purpose=cols[4] if len(cols)>=5 else category))
assert len(rows)>=5,'at least five legally accessible reference catalogs expected'
stamp=next((l.strip() for l in block.splitlines() if 'UTC' in l or ('北京时间' in l and ('实测'in l or '探测'in l))),"监测时间未标明")
escape=html.escape
counts={k:sum(r['icon']==k for r in rows) for k in ('🟢','🟡','🔴')}
cards=''.join(f'''<article class="source" data-status="{escape(r['status'])}" data-query="{escape(' '.join([r['name'],r['category'],r['purpose']]).lower(),quote=True)}"><div class="source-head"><span class="tag">{escape(r['category'])}</span><span class="state {'green' if r['icon']=='🟢' else 'amber' if r['icon']=='🟡' else 'red'}"><i></i>{escape(r['status'])}</span></div><h3><a href="{escape(r['url'],quote=True)}" target="_blank" rel="noopener noreferrer">{escape(r['name'])}</a></h3><div class="domain">{escape(urllib.parse.urlsplit(r['url']).hostname or '')}</div><p class="method">检测方式 · {escape(r['method'])}</p><p class="result">{escape(r['result'])}</p><p class="purpose">{escape(r['purpose'])}</p></article>''' for r in rows)
community_start='<!-- COMMUNITY_WATCH:START -->'
community_end='<!-- COMMUNITY_WATCH:END -->'
community=source.split(community_start,1)[1].split(community_end,1)[0] if community_start in source and community_end in source else ''
# Community observations are plain text only, not unscreened third-party links.
community=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',community)
community=re.sub(r'https?://\S+','',community)
paragraphs=[p.strip() for p in community.split('\n\n') if p.strip()]
community_html=''.join('<p>'+escape(p.lstrip('#').strip()).replace('\n',' <br> ')+'</p>' for p in paragraphs[:5])
if not community_html: community_html='<p>当前快照未收录社区观察内容。</p>'
base=(ROOT/'template.html').read_text(encoding='utf-8')
for k,v in {'STAMP':escape(stamp),'TOTAL':str(len(rows)),'GREEN':str(counts['🟢']),'AMBER':str(counts['🟡']),'RED':str(counts['🔴']),'CARDS':cards,'REF':escape(ref),'COMMUNITY':community_html}.items():
    base=base.replace('@@'+k+'@@',v)
assert '@@' not in base
(ROOT.parent/'index.html').write_text(base,encoding='utf-8')
print(json.dumps({'rows':len(rows),'stamp':stamp,'counts':counts,'source_ref':ref},ensure_ascii=False))

