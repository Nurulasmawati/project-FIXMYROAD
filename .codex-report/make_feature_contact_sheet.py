from pathlib import Path
from PIL import Image, ImageDraw

folder = Path(r"D:\FIXMYROAD\.codex-report\all_feature_screenshots")
files = sorted(folder.glob('*.png'))
thumbs = []
for file in files:
    image = Image.open(file).convert('RGB')
    image.thumbnail((480, 320))
    thumbs.append((file.name, image.copy()))

cols = 2
cell_w, cell_h = 510, 365
rows = (len(thumbs) + cols - 1) // cols
sheet = Image.new('RGB', (cols * cell_w, rows * cell_h), 'white')
draw = ImageDraw.Draw(sheet)
for index, (name, image) in enumerate(thumbs):
    x = (index % cols) * cell_w + 10
    y = (index // cols) * cell_h + 10
    draw.text((x, y), name, fill='black')
    sheet.paste(image, (x, y + 25))
sheet.save(folder / 'contact_sheet.png')
print(len(files))
