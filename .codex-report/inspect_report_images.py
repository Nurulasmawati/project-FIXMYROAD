from pathlib import Path
from zipfile import ZipFile
from PIL import Image, ImageDraw
from io import BytesIO
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph

path = Path(r"D:\FIXMYROAD\Laporan_Project_FixMyRoad_IMRAD_FINAL_FULL.docx")
out = Path(r"D:\FIXMYROAD\.codex-report\report_media")
out.mkdir(parents=True, exist_ok=True)

doc = Document(path)
body = doc.element.body
last_text = ""
for bi, child in enumerate(body.iterchildren()):
    if child.tag.endswith('}p'):
        p = Paragraph(child, doc)
        if p.text.strip():
            last_text = p.text.strip()
            print(f"B{bi} P {last_text[:180]}")
    elif child.tag.endswith('}tbl'):
        table = Table(child, doc)
        imgs = child.xpath('.//w:drawing') + child.xpath('.//w:pict')
        if imgs:
            print(f"B{bi} TABLE images={len(imgs)} preceding={last_text[:180]!r}")

with ZipFile(path) as z:
    media = [n for n in z.namelist() if n.startswith('word/media/')]
    thumbs = []
    for name in media:
        data = z.read(name)
        dest = out / Path(name).name
        dest.write_bytes(data)
        try:
            im = Image.open(BytesIO(data)).convert('RGB')
            print(f"MEDIA {dest.name}: {im.size}")
            im.thumbnail((520, 300))
            thumbs.append((dest.name, im.copy()))
        except Exception as exc:
            print(f"MEDIA {dest.name}: unreadable {exc}")

if thumbs:
    width = 580
    height = sum(im.height + 55 for _, im in thumbs) + 20
    sheet = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(sheet)
    y = 10
    for name, im in thumbs:
        draw.text((10, y), name, fill='black')
        y += 25
        sheet.paste(im, (10, y))
        y += im.height + 30
    sheet.save(out / 'contact_sheet.png')
