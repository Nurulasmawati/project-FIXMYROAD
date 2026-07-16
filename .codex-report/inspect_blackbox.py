from docx import Document
d=Document(r'Black Box Testing FixMyRoad - Semua Fitur Lulus.docx')
print('paras',len(d.paragraphs),'tables',len(d.tables))
for i,p in enumerate(d.paragraphs):
    if p.text.strip(): print('P',i,p.text[:250])
for ti,t in enumerate(d.tables):
    print('T',ti,'ROWS',len(t.rows))
    for row in t.rows[:40]: print([c.text[:180] for c in row.cells])
