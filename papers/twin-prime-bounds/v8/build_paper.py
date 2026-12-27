"""Build with pandoc, typst 0.15.2 and PyMuPDF. Run in the package root."""
from pathlib import Path
import typst, subprocess, re, tempfile
import pymupdf as fitz
root=Path(__file__).resolve().parent
def read(p):return (root/p).read_text()
header='#set document(title: "Lowering the sifting threshold for twin primes", author: "Research note · 27 Dec 2026")\n#set page(paper: "a4", margin: (x: 22mm,y: 23mm),\n  header: context [#text(size: 8pt, fill: rgb("326763"), weight: "bold")[ANALYTIC NUMBER THEORY   /   TWIN PRIMES] #h(1fr) #text(size: 8pt)[27 December 2026]#v(-3pt)#line(length: 100%, stroke: .6pt + rgb("9dbbb7"))],\n  footer: context [#text(size: 8pt, fill: rgb("386766"))[COMPUTATIONAL RESEARCH NOTE    /    UNREFEREED] #h(1fr) #counter(page).display("1 / 1", both: true)])\n#set text(font: "Libertinus Serif", size: 10.8pt, fill: rgb("1a2632"), lang:"en")\n#set par(leading: .64em, justify:true)\n'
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
    for a in ['scale','well','box','subsets','two','prime','max','min','tab','even','odd']:
        md=md.replace('\\rm '+a,'\\mathrm{'+a+'}')
    md=md.replace('endpoints, in units of 1/200','units of 1/200')
    out=subprocess.run(['pandoc','-f','markdown+tex_math_single_backslash','-t','typst','--wrap=none'],input=md,text=True,capture_output=True,check=True)
    if out.stderr: print(name,out.stderr[:2000])
    return re.sub(r'^<[^>]*>\s*$','',out.stdout.replace('times.circle','⊗').replace('I_e sect S eq.not diameter','I_e ∩ S ≠ ∅').replace(' sect ',' ∩ ').replace('inset: 6pt','inset: 3pt'),flags=re.M)
chapters=[('I. The upper estimate','main.md'),('II. The principal sieve','principal.md'),
          ('III. The signed correction','analytic/delay.md'),('IV. Placement of prime factors','analytic/placement.md'),
          ('V. The arithmetic estimate','analytic/convex.md'),('VI. A further extraction','fourth/note.md'),
          ('VII. Selected active cubes','active/active.md'),('VIII. Later terms','tails/note.md'),
          ('IX. Full factorizations','switch/mass.md'),('X. Pricing the deficit','switch/credit.md')]
whole=header+'\n'+read('cover.typ')
for i,(title,path) in enumerate(chapters):
    whole+='\n#pagebreak()\n#metadata("start") <part'+str(i)+'>\n#text(size:9pt,weight:"bold",fill:rgb("145d5b"))['+title.upper()+']\n#v(5pt)\n'
    if i in (5,6):
        whole+='\n#set text(size: 10.25pt)\n#set par(leading: .57em)\n'
    elif i in (1,2,3,4,9):
        whole+='\n#set text(size: 9.65pt)\n#set par(leading: .47em)\n'
    elif i in (0,7,8):
        whole+='\n#set text(size: 9.95pt)\n#set par(leading: .50em)\n'
    elif i>0:
        whole+='\n#set text(size: 10.35pt)\n#set par(leading: .56em)\n'
    else:
        whole+='\n#set text(size: 10.8pt)\n#set par(leading: .64em)\n'
    whole+=convert(path)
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
