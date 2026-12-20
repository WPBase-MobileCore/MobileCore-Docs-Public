"""Build the offline manual. All HTML files share one flat link space."""
from pathlib import Path
from html import escape
from html.parser import HTMLParser
import hashlib,json,markdown,re,shutil
P=Path(__file__).resolve().parent
doc=P/'docs'
doc.mkdir(exist_ok=True)
def write(n,s):(doc/n).write_text(s+'\n',encoding='utf8',newline='\n')
write('.nojekyll','')
write('site.css','''body{margin:0;background:#f5f8fb;color:#172e40;font:17px/1.69 "Segoe UI","Microsoft YaHei",sans-serif}a{color:#075785;text-decoration:underline}a:hover,a:focus{color:#924400}h1,h2,h3{line-height:1.3;font-weight:500}h1{font-size:2em;margin:.25em 0 .6em}h2{font-size:1.35em;border-top:1px solid #d8e1e6;padding-top:1em;margin-top:1.6em}.top{background:#102f49;color:white;border-bottom:5px solid #32c0b3}.top div,.page,.foot{max-width:920px;margin:auto;padding:18px 5%}.top a{color:#fff;display:inline-block;margin-right:20px;padding:5px 0}.top b{letter-spacing:1px}.page{background:white;padding-bottom:42px;overflow-wrap:break-word;word-wrap:break-word}.tag{font-size:.8em;letter-spacing:1px;color:#006f69;margin:1em 0}pre,code{font-family:Consolas,monospace;font-size:.94em}pre{line-height:1.55;background:#112e46;color:#e8f6ff;padding:14px;white-space:pre-wrap;word-break:break-all;border-left:4px solid #18a496}table{border-collapse:collapse;width:100%;font-size:.92em;table-layout:fixed}th,td{text-align:left;padding:8px;border-bottom:1px solid #d8e1e6;vertical-align:top;word-break:break-word;word-wrap:break-word}th{background:#e7f3f5}ul,ol{padding-left:22px}li{margin:.45em 0}.catalog ul{padding:0;list-style:none}.catalog li{display:block;padding:.55em 0;border-bottom:1px solid #e1eaf0;margin:0}.catalog li strong{color:#006b65;font-size:.85em}.catalog li a{display:inline-block;margin-right:8px}.foot{font-size:.87em;color:#40586a}input{font:inherit;padding:10px;width:90%;border:2px solid #0b706f}label{display:block} @media(max-width:560px){body{font-size:15px}h1{font-size:1.65em}td,th{font-size:.89em;padding:4px;word-break:break-all}.top div{padding:8px 5%}.top a{margin-right:12px}pre{font-size:.86em;padding:9px}.catalog li a{display:block}}''')
write('filter.js','''(function(){var input=document.getElementById('find'),rows=document.getElementById('entries').getElementsByTagName('li'),n=document.getElementById('total');
function filter(){var count=0,q=input.value.toLowerCase().split(/\\s+/),i,j,t,yes;
for(i=0;i<rows.length;i++){t=(rows[i].textContent||rows[i].innerText||'').toLowerCase();yes=true;for(j=0;j<q.length;j++){if(t.indexOf(q[j])<0){yes=false;break;}} rows[i].style.display=yes?'block':'none'; if(yes){count++;}}
n.innerHTML=count+' / '+rows.length;}
input.onkeyup=filter;input.oninput=filter;input.onchange=filter;filter();}());''')
for n in ['openapi.json','postman.json','examples.http']:shutil.copyfile(P/n,doc/n)
for f in sorted((P/'reference').glob('*.md')):
 s=f.read_text(encoding='utf8')
 s=re.sub(r'\]\(([\w-]+)\.md\)',r'](\1.html)',s).replace('](../','](')
 title=escape(s.splitlines()[0].strip('# '))
 main=markdown.markdown(s,extensions=['tables','fenced_code'])
 kind='catalog' if f.stem.startswith('module-') or f.stem in ['search','index'] else 'article'
 if f.stem=='search':
  main=main.replace('<ul>','<label for="find">筛选接口　<span id="total"></span></label><input id="find" type="search" placeholder="如 GET messages"><div id="entries"><ul>',1)+'</div><script src="filter.js"></script>'
 write(f.stem+'.html',f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · MobileCore</title><link rel="stylesheet" href="site.css"></head>
<body><div class="top"><div><a href="index.html"><b>MobileCore</b></a><a href="search.html">API 检索</a><a href="wp8.html">WP8.x</a><a href="store.html">Store</a><a href="social.html">Social</a><a href="integration.html">应用接入</a></div></div>
<div class="page {kind}"><div class="tag">开发者参考　/　2026.12.20</div>{main}</div>
<div class="foot"><a href="scopes.html">权限矩阵</a>　<a href="transport.html">错误处理</a>　<a href="changes.html">兼容性</a>　<a href="index.html">返回首页</a></div></body></html>''')
class Check(HTMLParser):
 def handle_starttag(self,tag,attrs):
  for k,v in attrs:
   if k in ('href','src') and not v.startswith(('https://','#')):
    assert v in files,(file.name,v)
files={f.name for f in doc.iterdir()}
for file in doc.glob('*.html'):Check().feed(file.read_text(encoding='utf8'))
spec=json.loads((doc/'openapi.json').read_text(encoding='utf8'))
ops=[o for path in spec['paths'].values() for o in path.values()]
assert len({o['operationId'] for o in ops})==len(ops)
assert all(o['operationId']+'.html' in files for o in ops)
assert not any(o['x-access'] in ('管理员或审核员','内部','第一方登录流程','浏览器交互') for o in ops)
collection=json.loads((doc/'postman.json').read_text(encoding='utf8'))
count=sum(len(f['item']) for f in collection['item'])
assert count==sum(o['x-access'] in ('匿名公开','第三方授权','用户会话') for o in ops)
print('pages',len(list(doc.glob('*.html'))),'operations',len(ops),'collection',count)
