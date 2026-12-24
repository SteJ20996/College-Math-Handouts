import pypdf,re,sys
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D=ROOT
r=pypdf.PdfReader(D+'/out.pdf'); n=len(r.pages)
txt=[p.extract_text() for p in r.pages]
ks=[i for i,t in enumerate(txt) if 'Answer Key and Scoring Guide' in t][0]
cjk=sum(len(re.findall(r'[\u3000-\u9fff\uff00-\uffef]',t)) for t in txt)
for name,rng in (('Calculus_AB_Final_Exam.pdf',range(ks)),('Calculus_AB_Final_Exam_Answer_Key.pdf',range(ks,n))):
    w=pypdf.PdfWriter()
    for i in rng: w.add_page(r.pages[i])
    w.add_metadata({'/Title':'AP Calculus AB Final Exam' + (': Answer Key' if 'Key' in name else '')})
    w.write(D+'/'+name)
print('total',n,'exam',ks,'key',n-ks,'CJK',cjk)
