from pathlib import Path
import sys,json
from openapi_spec_validator import validate
from jsonschema import Draft202012Validator
for f in sys.argv[1:]:
 s=json.loads(Path(f).read_text(encoding='utf8'))
 try:validate(s)
 except Exception as e:raise ValueError(str(e)[:450]) from e
 count=0;bad=0
 for p,ops in s['paths'].items():
  for m,o in ops.items():
   for loc,b in [('request',o.get('requestBody',{})),*o['responses'].items()]:
    for ct,k in b.get('content',{}).items():
     if 'example' not in k:continue
     count+=1
     v=Draft202012Validator({'components':s['components'],**k['schema']},format_checker=Draft202012Validator.FORMAT_CHECKER)
     errors=list(v.iter_errors(k['example']))
     if errors:
      bad+=1
      print(m,p,loc,errors[0].json_path,errors[0].message[:95])
 print(f,'valid OAS',count,'bad',bad)
 assert bad==0
