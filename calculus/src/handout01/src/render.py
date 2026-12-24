import typst, pypdfium2 as pdfium, glob, os, sys
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
typst.compile(ROOT + '/main.typ', output=ROOT + '/out.pdf', root=ROOT)
os.makedirs(ROOT + '/pages', exist_ok=True)
for f in glob.glob(ROOT + '/pages/*'): os.remove(f)
pdf=pdfium.PdfDocument(ROOT + '/out.pdf'); n=len(pdf); print('pages',n)
ims=[]
for i in range(n):
    im=pdf[i].render(scale=1.1).to_pil(); im.save(f'{ROOT}/pages/p{i+1:02d}.png'); ims.append(im)
w,h=ims[0].size
for k in range(0,n,4):
    M=Image.new('RGB',(2*w,2*h),'white')
    for i,im in enumerate(ims[k:k+4]): M.paste(im,((i%2)*w,(i//2)*h))
    M.save(f'{ROOT}/pages/m{k//4+1:02d}.png')
