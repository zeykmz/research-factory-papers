"""Build with pandoc, typst 0.15.2 and PyMuPDF. Run in the package root."""
from pathlib import Path
import typst, subprocess, re, tempfile, fitz
root=Path(__file__).resolve().parent
def read(p):return (root/p).read_text()
p=read('maynard/proof.typ')
header=p[:p.index('#show heading:')].replace('A fractional power-sum trial family for the Maynard sieve','Upper bounds for twin primes and two related sieve problems').replace('VARIATIONAL SIEVE','TWIN PRIMES').replace('12pt','11pt')
header+='''
#show heading: it => block(above:12pt,below:6pt,sticky:true)[#text(fill:rgb("145d5b"), size:(if it.level==1 {19pt} else if it.level==2 {14pt} else {11pt}), weight:"bold")[#it.body]]
#show math.equation.where(block:true): set block(above:7pt,below:7pt)
#show link: set text(fill:rgb("145d5b"))
#show raw: set text(size:8pt)
#set table(stroke:.4pt+rgb("99b6b2"))
#show table: set text(size:9.2pt)
'''
def convert(name):
    md=read(name)
    for a in ['well','box','subsets','two','prime','max','min']:
        md=md.replace('\\rm '+a,'\\mathrm{'+a+'}')
    md=md.replace('endpoints, in units of 1/200','units of 1/200')
    out=subprocess.run(['pandoc','-f','markdown+tex_math_single_backslash','-t','typst','--wrap=none'],input=md,text=True,capture_output=True,check=True)
    if out.stderr: print(name,out.stderr[:500])
    return re.sub(r'^<[^>]*>\s*$','',out.stdout.replace('inset: 6pt','inset: 3.5pt'),flags=re.M)
chapters=[
    ('I. The starting weight','count/note.md'),
    ('II. Distribution and factorization','count/supplement.md'),
    ('III. The fourth and fifth Buchstab steps','count/refinement.md'),
    ('IV. Final integration and comparisons','sieve/TRANSFER.md'),
    ('V. The Maynard functional','maynard/proof.typ'),
    ('VI. Asymptotics and a second certificate','maynard/appendix.md'),
    ('VII. An upper bound for Brun’s constant','brun/upper/UPPER.md'),
    ('VIII. Two finite prefix bounds','brun/prefix/PROOF.md'),
    ('IX. Independent enumeration above the prefix','brun/scan/SCAN.md')]
whole=header+'\n'+read('cover.typ')
for i,(title,path) in enumerate(chapters):
    whole+='\n#pagebreak()\n#metadata("start") <part'+str(i)+'>\n#text(size:9pt,weight:"bold",fill:rgb("145d5b"))['+title.upper()+']\n#v(5pt)\n'
    if i==8:whole+="\n#set text(size:10.35pt)\n#set par(leading:.56em)\n"
    if path.endswith('.typ'):
        whole+=p[p.index('#let E ='):].replace('#pagebreak()','').replace('= 1. The','== 1. The').replace('\n= ','\n== ')
    else:
        whole+=convert(path)
    if i==5:whole+='\n'+convert('maynard/priority.md')
with tempfile.TemporaryDirectory() as wd:
    src=Path(wd)/'body.typ'
    src.write_text(whole)
    try:
        pdf=typst.compile(str(src))
    except typst.TypstError as err:
        print(err.diagnostic[:3000])
        raise
    d=fitz.open(stream=pdf,filetype='pdf')
    toc=[[1,'Results and scope',1]]
    for i,(title,path) in enumerate(chapters):
        m=next(pg.number for pg in d if title.upper()[:12] in pg.get_text())
        toc.append([1,title,m+1])
    print(toc)
    d.set_toc(toc)
    d.save(str(root/'paper.pdf'),deflate=True,garbage=4)
