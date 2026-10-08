"""Reuse only the frozen independent color-model definitions, without its writes."""
from pathlib import Path
import ast, hashlib, json

old = Path(__file__).with_name("cjn-direct-color.py")
data = old.read_bytes()
assert hashlib.sha256(data).hexdigest() == "07c1f339eb424f4ca2a9a9f6c1a447c3ffdb2b72b65ab9cfb56a265acf4c5c81"
tree = ast.parse(data)
definitions = []
for node in tree.body:
    if isinstance(node, ast.Assign) and any(isinstance(x, ast.Name) and x.id == "cases" for x in node.targets):
        break
    definitions.append(node)
namespace = {}
exec(compile(ast.Module(body=definitions,type_ignores=[]), str(old), "exec"), namespace)
calculate = namespace["calculate"]
edges = [(1,2),(3,4),(3,1),(1,0),(0,2),(2,3)]
restrictions = [(0,2),(0,3),(0,4),(0,5)]
prefix = [calculate(edges,restrictions[:i]) for i in range(5)]
assert [x["R"] for x in prefix] == [-12,-5,-1,0,1]
assert [x["count"] for x in prefix] == [18,9,3,2,1]
result = {"prefixes":prefix,
          "after_vertex1":calculate([(1,2),(3,4),(0,3),(0,2),(2,3)],[(0,2)]),
          "after_both_vertices":calculate([(1,2),(3,4),(0,3),(0,3)],[(0,2),(0,3)])}
assert result["after_vertex1"]["R"] == -1
assert result["after_both_vertices"]["R"] == 1
Path(__file__).with_name("cjn-generated-direct-results.json").write_text(json.dumps(result,indent=2)+"\n")
print([(x["R"],x["count"]) for x in prefix])
print("smoothed",result["after_vertex1"]["R"],result["after_both_vertices"]["R"])
