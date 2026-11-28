#!/usr/bin/env python3
"""Rebuild local search from published HTML (Python 3, standard library only)."""
from html.parser import HTMLParser
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parents[1]
VOID=set('area base br col embed hr img input link meta param source track wbr'.split())
class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.stack=[];self.records=[];self.page_title=[];self.main=False;self.description=''
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='meta' and a.get('name')=='description':self.description=a.get('content','')
        if tag=='main':self.main=True
        if tag in VOID:return
        rec=None
        if self.main and a.get('id') and (tag=='article' or (tag=='section' and 'content-panel' in a.get('class','').split()) or 'data-filter-item' in a):
            rec={'id':a['id'],'text':[],'title':[]};self.records.append(rec)
        self.stack.append((tag,rec))
    def handle_endtag(self,tag):
        for i in range(len(self.stack)-1,-1,-1):
            if self.stack[i][0]==tag:
                del self.stack[i:];break
        if tag=='main':self.main=False
    def handle_data(self,data):
        if not self.main:return
        if any(t=='h1' for t,_ in self.stack):self.page_title.append(data)
        for i,(tag,r) in enumerate(self.stack):
            if r is not None:
                r['text'].append(data)
                if any(t in ('h2','h3') for t,_ in self.stack[i+1:]):r['title'].append(data)
def norm(s):return ' '.join(' '.join(s).split())
records=[]
for p in sorted(ROOT.glob('*.html')):
    parser=Page();parser.feed(p.read_text(encoding='utf-8'));title=norm(parser.page_title).rstrip('.') or p.stem
    records.append(dict(url=p.name,title=title,section=title,text=parser.description))
    for r in parser.records:
        body=norm(r['text']);heading=norm(r['title']) or body
        if body:records.append(dict(url=p.name+'#'+r['id'],title=heading[:150],section=title,text=body))
(ROOT/'assets/search-index.js').write_text('window.AH_SEARCH_INDEX = '+json.dumps(records,ensure_ascii=True,separators=(',',':'))+';\n',encoding='utf-8')
print(f'Indexed {len(records)} records.')
