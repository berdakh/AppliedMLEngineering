import ast,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
entries=json.loads((root/'curriculum.json').read_text())
assert [e['day'] for e in entries]==list(range(1,61))
for e in entries:
    assert (root/e['reading']).is_file()
    for key in ('notebook','solution'):
        path=root/e[key]
        nb=json.loads(path.read_text())
        assert nb['nbformat']==4
        assert 'Open in Colab' in nb['cells'][0]['source']
        for cell in nb['cells']:
            if cell['cell_type']=='code':
                compile(cell['source'],str(path),'exec',flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
print('60 lesson pairs: structure and syntax PASS')
