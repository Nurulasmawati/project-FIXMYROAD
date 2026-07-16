from pathlib import Path
from PIL import Image, ImageDraw

folder = Path(r"D:\FIXMYROAD\.codex-report\video_frames")
files = sorted(folder.glob('*.png'))
cols, cell_w, cell_h = 4, 340, 235
rows = (len(files) + cols - 1) // cols
sheet = Image.new('RGB', (cols * cell_w, rows * cell_h), 'white')
draw = ImageDraw.Draw(sheet)
for index, file in enumerate(files):
    image = Image.open(file).convert('RGB')
    image.thumbnail((320, 190))
    x = (index % cols) * cell_w + 10
    y = (index // cols) * cell_h + 8
    draw.text((x, y), file.stem.replace('-', ':'), fill='black')
    sheet.paste(image, (x, y + 22))
sheet.save(folder / 'contact_sheet.png')
print(len(files))
