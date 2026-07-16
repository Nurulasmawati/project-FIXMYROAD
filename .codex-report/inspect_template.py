from docx import Document
from pathlib import Path
import json

p = Path(__file__).with_name('template.docx')
d = Document(p)
out = {
    'sections': [], 'paragraphs': [], 'tables': [],
}
for s in d.sections:
    out['sections'].append({
        'page_width': s.page_width, 'page_height': s.page_height,
        'top_margin': s.top_margin, 'bottom_margin': s.bottom_margin,
        'left_margin': s.left_margin, 'right_margin': s.right_margin,
        'header_distance': s.header_distance, 'footer_distance': s.footer_distance,
    })
for i, p in enumerate(d.paragraphs):
    out['paragraphs'].append({
        'i': i, 'text': p.text, 'style': p.style.name,
        'align': p.alignment,
        'runs': [{'text': r.text, 'bold': r.bold, 'italic': r.italic,
                  'font': r.font.name, 'size': r.font.size.pt if r.font.size else None}
                 for r in p.runs]
    })
for ti, t in enumerate(d.tables):
    out['tables'].append({
        'i': ti, 'style': t.style.name if t.style else None,
        'rows': [[c.text for c in row.cells] for row in t.rows]
    })
print(json.dumps(out, ensure_ascii=False, indent=2, default=str))
