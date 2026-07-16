from pathlib import Path
from docx import Document
from docx.oxml.ns import qn

ROOT = Path(r"D:\FIXMYROAD")
FILES = [
    ROOT / "Black Box Testing FixMyRoad - Semua Fitur Lulus.docx",
    ROOT / "Laporan_Project_FixMyRoad_IMRAD_FINAL_FULL.docx",
]

def inspect(path):
    doc = Document(path)
    print(f"\n=== {path.name} ===")
    print(f"paragraphs={len(doc.paragraphs)} tables={len(doc.tables)} inline_shapes={len(doc.inline_shapes)}")
    image_index = 0
    for i, paragraph in enumerate(doc.paragraphs):
        drawings = paragraph._p.xpath('.//w:drawing')
        picts = paragraph._p.xpath('.//w:pict')
        if drawings or picts:
            image_index += len(drawings) + len(picts)
            before = next((doc.paragraphs[j].text.strip() for j in range(i-1, max(-1, i-5), -1) if doc.paragraphs[j].text.strip()), '')
            after = next((doc.paragraphs[j].text.strip() for j in range(i+1, min(len(doc.paragraphs), i+5)) if doc.paragraphs[j].text.strip()), '')
            print(f"IMG#{image_index} p={i} own={paragraph.text.strip()!r} before={before!r} after={after!r}")
    for ti, table in enumerate(doc.tables):
        images = len(table._tbl.xpath('.//w:drawing')) + len(table._tbl.xpath('.//w:pict'))
        if images:
            sample = ' | '.join(cell.text.strip().replace('\n', ' / ')[:120] for row in table.rows[:2] for cell in row.cells)
            print(f"TABLE#{ti} images={images} sample={sample!r}")
    for i, p in enumerate(doc.paragraphs):
        text = p.text.strip()
        if text and any(key in text.lower() for key in ('gambar', 'screenshot', 'tangkapan layar', 'pengujian')):
            print(f"TEXT p={i}: {text[:240]}")

for file in FILES:
    inspect(file)
