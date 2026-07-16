from pathlib import Path
from PIL import Image, ImageOps, ImageDraw

src=Path(r'D:\FIXMYROAD\.codex-report\final-full-pages')
files=sorted(src.glob('page-*.png'))
out=src/'sheets'; out.mkdir(exist_ok=True)
for group in range(0,len(files),5):
    ims=[]
    for f in files[group:group+5]:
        im=Image.open(f).convert('RGB')
        im.thumbnail((420,594))
        canvas=Image.new('RGB',(440,630),'white')
        canvas.paste(im,((440-im.width)//2,25))
        ImageDraw.Draw(canvas).text((12,6),f.stem,fill='black')
        ims.append(canvas)
    sheet=Image.new('RGB',(440*len(ims),630),'#cccccc')
    for i,im in enumerate(ims): sheet.paste(im,(440*i,0))
    sheet.save(out/f'sheet-{group//5+1}.png')
