"""Combine the page, model, projects and data into ../index.html."""
from pathlib import Path
HERE = Path(__file__).resolve().parent
read = lambda name: (HERE / name).read_text(encoding='utf-8')
strip = lambda s: '\n'.join(l for l in s.split('\n') if not l.startswith('if(typeof module'))
page = read('tpl.html').replace('/*MODEL*/', strip(read('model.js'))).replace('/*PROJ*/', strip(read('proj.js'))).replace('/*DATA*/', read('data.json'))
(HERE.parent / 'index.html').write_text(page, encoding='utf-8', newline='\n')
print('Wrote', HERE.parent / 'index.html')
