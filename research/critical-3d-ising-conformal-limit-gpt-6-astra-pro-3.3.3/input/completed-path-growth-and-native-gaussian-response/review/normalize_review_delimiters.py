"""Reviewer-owned Markdown delimiter normalization; text only."""
from pathlib import Path
import re
import json
import hashlib
p=Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pgr-review/complete-independent-review.md')
s=p.read_text(encoding='utf-8')
before=hashlib.sha256(s.encode()).hexdigest()
parts=[]; cursor=0; stack=[]; nested_tokens=0
for m in re.finditer(r'\\[()]',s):
    parts.append(s[cursor:m.start()])
    token=m.group()
    if token==r'\(':
        inner=bool(stack)
        stack.append(inner)
        parts.append('(' if inner else token)
        nested_tokens+=int(inner)
    else:
        assert stack, ('unmatched closing delimiter',m.start())
        inner=stack.pop()
        parts.append(')' if inner else token)
        nested_tokens+=int(inner)
    cursor=m.end()
assert not stack
parts.append(s[cursor:])
fixed=''.join(parts)
assert nested_tokens==18
p.write_text(fixed,encoding='utf-8',newline='\n')
log=p.parent/'review-formatting-repair.json'
record=json.loads(log.read_text(encoding='utf-8'))
record['second_text_only_pass']={
    'reason':'The first formatting pass also enclosed parentheses inside already delimited math; actual readback identified seven affected lines.',
    'execution_repair':'First normalization attempt asserted 20 tokens instead of the actual 18 in the seven displayed lines; it stopped before writing. Only this reviewer-owned text-metadata assertion was corrected before the successful second attempt.',
    'before_sha256':before,'after_sha256':hashlib.sha256(fixed.encode()).hexdigest(),
    'nested_delimiter_tokens_restored_to_parentheses':nested_tokens,
    'affected_LF':[19,21,25,29,43,55,93],
    'mathematical_content_changed':False,'candidate_or_source_changed':False}
log.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record['second_text_only_pass'],ensure_ascii=False))
