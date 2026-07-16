from pathlib import Path
from docx import Document

root = Path(r"D:\FIXMYROAD")
files = [
    root / "Laporan_Project_FixMyRoad_IMRAD_FINAL_FULL_REVISI.docx",
    root / "Black Box Testing FixMyRoad - Semua Fitur Lulus_REVISI.docx",
]

for path in files:
    doc = Document(path)
    body_images = len(doc.element.body.xpath('.//w:drawing')) + len(doc.element.body.xpath('.//w:pict'))
    texts = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    captions = [t for t in texts if t.startswith('Gambar ')]
    stale = [t for t in texts if 'perlu menampilkan' in t or 'sebaiknya memperlihatkan' in t]
    print(f"\n{path.name}")
    print(f"paragraphs={len(doc.paragraphs)} tables={len(doc.tables)} images={body_images} captions={len(captions)} stale={len(stale)}")
    for caption in captions:
        i = texts.index(caption)
        explanation = texts[i + 1] if i + 1 < len(texts) else ''
        print(f"- {caption}")
        print(f"  {explanation[:220]}")
    assert body_images >= 6
    assert len(captions) >= 6
    assert not stale

print("\nAUDIT OK")
