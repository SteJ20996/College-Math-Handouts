import typst, pypdfium2 as p, os, sys, glob
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S=ROOT
name=sys.argv[1]
typst.compile(f'{S}/{name}.typ', output=f'{ROOT}/{name}.pdf', root=S)
d=p.PdfDocument(f'{ROOT}/{name}.pdf'); n=len(d); print(name,'pages',n)
od=f'{ROOT}/{name}_p'; os.makedirs(od,exist_ok=True)
for f in glob.glob(od+'/*'): os.remove(f)
ims=[d[i].render(scale=1.0).to_pil() for i in range(n)]
for i,im in enumerate(ims): im.save(f'{od}/p{i+1:02d}.png')
w,h=ims[0].size
for k in range(0,n,4):
  g=Image.new('RGB',(w*4,h),'white')
  for j,im in enumerate(ims[k:k+4]): g.paste(im,(j*w,0))
  g.save(f'{ROOT}/{name}_sheet{k//4}.png')
