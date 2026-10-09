from pathlib import Path
import json, hashlib
root=Path(__file__).resolve().parent
dest=root/'sources'
dest.mkdir(exist_ok=True)
rows=[]
for path in sorted((root/'acquisition').glob('*.json')):
    if path.stem in ('head-and-commit','peer331-work','peer332-work'): continue
    response=json.loads(path.read_text())
    assert not response.get('isError'), path.name
    raw=response['structuredContent']['content']
    assert raw.startswith('#'), path.name
    target=dest/(path.stem+'.md')
    assert not target.exists(), target
    target.write_bytes(raw.encode('utf-8'))
    b=target.read_bytes()
    rows.append({'name':path.stem,'path':str(target.relative_to(root)),'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(),'url':response['structuredContent']['url']})
(root/'acquired-source-identities.json').write_text(json.dumps(rows,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(rows,indent=2,ensure_ascii=False))
