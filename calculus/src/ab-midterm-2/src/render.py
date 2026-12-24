import typst, pypdfium2 as pdfium, glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for name in sys.argv[1:]:
    typst.compile(f'{ROOT}/{name}.typ', output=f'{ROOT}/{name}.pdf', root=ROOT)
    d=f'{ROOT}/pages_{name}'; os.makedirs(d, exist_ok=True)
    for f in glob.glob(d+'/p*.png'): os.remove(f)
    pdf=pdfium.PdfDocument(f'{ROOT}/{name}.pdf'); n=len(pdf); print(name,'pages',n)
    for i in range(n): pdf[i].render(scale=1.0).to_pil().save(f'{d}/p{i+1:03d}.png')
