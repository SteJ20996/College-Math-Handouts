import typst, pypdfium2 as pdfium, glob, os, sys
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
typst.compile(ROOT + '/main.typ', output=ROOT + '/out.pdf', root=ROOT)
os.makedirs(ROOT + '/pages', exist_ok=True)
for f in glob.glob(ROOT + '/pages/p*.png'): os.remove(f)
pdf=pdfium.PdfDocument(ROOT + '/out.pdf'); n=len(pdf); print('pages',n)
for i in range(n):
    pdf[i].render(scale=1.3).to_pil().save(f'{ROOT}/pages/p{i+1:02d}.png')
