"""Build with pandoc, typst 0.15.2 and PyMuPDF. Run in the package root."""
from pathlib import Path
import typst, subprocess, re, tempfile
import pymupdf as fitz
root=Path(__file__).resolve().parent
def read(p):return (root/p).read_text()
header='#set document(title: "A seven-factor sieve estimate for twin primes", author: "Research note · 27 Dec 2026")\n#set page(paper: "a4", margin: (x: 22mm,y: 23mm),\n  header: context [#text(size: 8pt, fill: rgb("326763"), weight: "bold")[ANALYTIC NUMBER THEORY   /   TWIN PRIMES] #h(1fr) #text(size: 8pt)[27 December 2026]#v(-3pt)#line(length: 100%, stroke: .6pt + rgb("9dbbb7"))],\n  footer: context [#text(size: 8pt, fill: rgb("386766"))[COMPUTATIONAL RESEARCH NOTE    /    UNREFEREED] #h(1fr) #counter(page).display("1 / 1", both: true)])\n#set text(font: "Libertinus Serif", size: 10.8pt, fill: rgb("1a2632"), lang:"en")\n#set par(leading: .64em, justify:true)\n'
header+='''
#show heading: it => block(above:12pt,below:6pt,sticky:true)[#text(hyphenate:false, fill:rgb("145d5b"), size:(if it.level==1 {19pt} else if it.level==2 {14pt} else {11pt}), weight:"bold")[#it.body]]
#show math.equation.where(block:true): set block(above:7pt,below:7pt)
#show link: set text(fill:rgb("145d5b"))
#show raw: set text(size:8pt)
#set table(stroke:.4pt+rgb("99b6b2"))
#show table: set text(size:9.2pt)
'''
def convert(name):
    md=read(name)
    if name=='main.md':
        md='# Upper bound and verification'+md[md.index(chr(10)):] 
    for a in ['other','high','scale','well','box','subsets','two','prime','max','min','tab','even','odd']:
        md=md.replace('\\rm '+a,'\\mathrm{'+a+'}')
    md=md.replace('endpoints, in units of 1/200','units of 1/200')
    out=subprocess.run(['pandoc','-f','markdown+tex_math_single_backslash','-t','typst','--wrap=none'],input=md,text=True,capture_output=True,check=True)
    if out.stderr: print(name,out.stderr[:2000])
    return re.sub(r'^<[^>]*>\s*$','',out.stdout.replace('times.circle','⊗').replace('I_e sect S eq.not diameter','I_e ∩ S ≠ ∅').replace(' sect ',' ∩ ').replace('inset: 6pt','inset: 3pt'),flags=re.M)
chapters=[('I. Main results','main.md'),('II. Distribution on progressions','compact/signed.md'),
('III. Sieve and localization','compact/sieve/note.md'),('IV. Modulus placement','compact/base/placement.md'),
('V. Initial estimates','compact/base/principal.md'),('VI. Integration in the third coordinate','compact/section/note.md'),
('VII. Independent section check','compact/section/independent.md'),('VIII. Deficit mass','compact/mass/note.md'),
('IX. Mass checks','compact/mass/fine.md'),('X. Successive deductions','compact/continuation.md'),
('XI. Bounds for the means','compact/means.md'),('XII. Density calculation','compact/grids/ordered.md'),
('XIII. Integer ranges','compact/grids/ranges.md'),('XIV. Adversarial checks','compact/checks/checks.md'),
('XV. Extended estimate','extension.md')]
whole=header+'\n'+read('cover.typ')
for i,(title,path) in enumerate(chapters):
    whole+='\n#pagebreak()\n#metadata("start") <part'+str(i)+'>\n#text(size:9pt,weight:"bold",fill:rgb("145d5b"))['+title.upper()+']\n#v(5pt)\n'
    size,gap=[(11.4,.67),(9.94,.487),(10.25,.54),(10.3,.55),(11.25,.615),(11.14,.599),(10.4,.55),(11.8,.65),(10.5,.55),(11.1,.62),(11.0,.60),(11.6,.65),(11.25,.62),(10.4,.55),(11.6,.66)][i]
    whole+=f'\n#set text(size: {size}pt)\n#set par(leading: {gap}em)\n'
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
