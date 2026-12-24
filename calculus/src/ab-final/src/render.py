import typst, pypdfium2 as pdfium, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D=ROOT
typst.compile(D+'/main.typ', output=D+'/out.pdf', root=D)
os.makedirs(D+'/pages', exist_ok=True)
for f in glob.glob(D+'/pages/p*.png'): os.remove(f)
pdf=pdfium.PdfDocument(D+'/out.pdf'); n=len(pdf); print('pages',n)
for i in range(n):
    pdf[i].render(scale=1.0).to_pil().save(f'{D}/pages/p{i+1:03d}.png')
