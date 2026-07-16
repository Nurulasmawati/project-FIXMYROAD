from docx import Document
from pathlib import Path
p=Path(r'D:\FIXMYROAD\Laporan_Project_FixMyRoad_IMRAD_FINAL_FULL.docx')
d=Document(p)
print('paragraphs',len(d.paragraphs),'tables',len(d.tables),'sections',len(d.sections))
print('page_breaks',len(d._element.xpath('.//w:br[@w:type="page"]')))
print('screenshots',sum('MASUKKAN SCREENSHOT' in x.text for t in d.tables for row in t.rows for c in row.cells for x in c.paragraphs))
refs=[]
in_refs=False
for x in d.paragraphs:
    if x.text in ('DAFTAR PUSTAKA','DAFTAR PUSTAKA (lanjutan)'): in_refs=True; continue
    if x.text == 'Catatan Pengisian Akhir': in_refs=False
    li=x.paragraph_format.left_indent
    fi=x.paragraph_format.first_line_indent
    if in_refs and li is not None and fi is not None and fi.cm < 0 and x.text.strip(): refs.append(x.text)
print('refs',len(refs))
print('reference_first',refs[0][:80] if refs else '')
print('reference_last',refs[-1][:80] if refs else '')
print('size',p.stat().st_size)
print('citation_markers',sum(x.text.count('(') for x in d.paragraphs[:60]))
