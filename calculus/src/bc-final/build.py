import typst, pypdfium2 as p, os, glob, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
which = sys.argv[1:] or ['exam','key']
for w in which:
    typst.compile(f'{ROOT}/main_{w}.typ', output=f'{ROOT}/{w}.pdf', root=ROOT)
    d=p.PdfDocument(f'{ROOT}/{w}.pdf'); print(w,'pages',len(d))
    os.makedirs(ROOT + '/pages', exist_ok=True)
    for f in glob.glob(f'{ROOT}/pages/{w[0]}*.png'): os.remove(f)
    for i in range(len(d)): d[i].render(scale=1.0).to_pil().save(f'{ROOT}/pages/{w[0]}{i+1:02d}.png')
