"""Arma los dos libros: python3 construir.py (requiere R con bookdown, pandoc, y Python)."""
import subprocess,re,os,shutil,sys,io,contextlib
R=os.path.dirname(os.path.abspath(__file__));os.chdir(R);sys.path.insert(0,'texto')
from fichas import F,PARTES
for f in ('tpm_banco_central.csv','policy_rate_raw.csv'):
    if not os.path.exists('datos/'+f):sys.exit(f'Falta datos/{f}: lee "El dato que falta" en README.md')
import matplotlib;matplotlib.use('agg');matplotlib.rcParams['figure.max_open_warning']=0
if '--sin-codigo' not in sys.argv: subprocess.run([sys.executable,'codigo/generar.py'],check=True,stdout=subprocess.DEVNULL);subprocess.run([sys.executable,'codigo/taller.py'],check=True)
def trozos(p):
    d,k={},None
    for l in open(p,encoding='utf8'):
        m=re.match(r'## ---- (\S+) ----',l)
        if m:k=m.group(1);d[k]=''
        elif k:d[k]+=l
    return {a:b.strip() for a,b in d.items()}
def salidas_py(T,cwd):
    o,ns={},{};os.chdir(cwd)
    for k,c in T.items():
        b=io.StringIO()
        with contextlib.redirect_stdout(b):exec(c,ns)
        o[k]=b.getvalue().rstrip()
    os.chdir(R);return o
def salidas_r(T,cwd):
    s='pdf(NULL)\n'+'\n'.join(f'cat("@@{k}\\n")\n{c}' for k,c in T.items())
    t=subprocess.run(['Rscript','-e','source(file("stdin"),echo=FALSE,print.eval=TRUE)'],input=s,cwd=cwd,capture_output=True,text=True)
    assert t.returncode==0,t.stderr
    o={};k=None
    for l in t.stdout.split('\n'):
        if l.startswith('@@'):k=l[2:];o[k]=''
        elif k:o[k]+=l+'\n'
    return {a:b.rstrip() for a,b in o.items()}
L={'es':dict(fecha='Primera versión, diciembre de 2026',t='Gráficos para economistas',s='De los fundamentos al banco central, con datos y código en R y Python',cod='codigo',n='cap',dat='datos',ficha='Ficha del capítulo, en preparación',preg='La pregunta',res='Lo que vas a construir',sec='Secciones',da='Los datos',ej='Para adelantar',menu='Gráficos para economistas',fig='Figura ',tab='Tabla '),
'en':dict(fecha='First version, December 2026',t='Charts for Economists',s='From the foundations to the central bank, with data and code in R and Python',cod='code',n='ch',dat='data',ficha='Chapter outline, in preparation',preg='The question',res='What you will build',sec='Sections',da='The data',ej='Get started',menu='Charts for Economists',fig='Figure ',tab='Table ')}
shutil.rmtree('sitio',ignore_errors=True);armando=[];ROT={}
for i,g in enumerate(('es','en')):
    v=L[g];b=f'build/{g}';shutil.rmtree(b,ignore_errors=True);os.makedirs(b)
    for d in ('img',v['cod'],v['dat']):shutil.copytree(f'{g}/{d}',f'{b}/{d}')
    for f in ('estilo.css','libro.js'):shutil.copy(f'comun/{f}',b)
    def capitulo(num):
      n=f"{v['n']}{num:02d}"
      r=trozos(f"{g}/{v['cod']}/{n}.R");p=trozos(f"{g}/{v['cod']}/{n}.py")
      ro=RO[num];po=salidas_py(p,b)
      def tabs(m):
        k=m.group(1);x='::::: {.tabs}\n'
        for lang,pre,T,O,ext in (('R','r',r,ro,'r'),('Python','py',p,po,'py')):
            x+=f'\n:::: {{.tab data-lang="{lang}"}}\n\n```{"r" if lang=="R" else "python"}\n{T[f"{pre}-{k}"]}\n```\n'
            if O[f'{pre}-{k}'].strip():x+=f'\n```{{.salida}}\n{O[f"{pre}-{k}"]}\n```\n'
            x+='\n::::\n'
        return x+'\n:::::\n'
      t=open(f'texto/cap{num:02d}.{g}.md',encoding='utf8').read()
      # [[nombre|leyenda]] es una figura numerada; {f:nombre} y {t:nombre} la citan desde el texto
      t=re.sub(r'^\[\[(\w+)\|(.+)\]\]$',lambda m:f'![(\\#fig:c{num:02d}{m[1]}) {m[2]}](img/{n}-{m[1]}-r.png){{width=100%}}',t,flags=re.M)
      t=re.sub(r'\{([ft]):(\w+)\}',lambda m:f"\\@ref({dict(f='fig',t='tab')[m[1]]}:c{num:02d}{m[2]})",t)
      ROT[g,num]=re.findall(r'\(\\#fig:(\w+)\)',t)
      return re.sub(r'^<<(\w+)>>$',tabs,t,flags=re.M)
    from concurrent.futures import ThreadPoolExecutor
    listos=[n for n in range(1,21) if os.path.exists(f'texto/cap{n:02d}.{g}.md')]
    with ThreadPoolExecutor(4) as ex:RO=dict(zip(listos,ex.map(lambda q:salidas_r(trozos(f"{g}/{v['cod']}/{v['n']}{q:02d}.R"),b),listos)))
    hechos={q:capitulo(q) for q in listos}
    # los bloques ```r son texto: nada se ejecuta de nuevo en knitr
    idx=open(f'texto/index.{g}.md',encoding='utf8').read()
    open(f'{b}/index.Rmd','w',encoding='utf8').write(f'---\ntitle: "{v["t"]}"\nsubtitle: "{v["s"]}"\nauthor: "Sebastián Becerra"\ndate: "{v["fecha"]}"\nsite: bookdown::bookdown_site\ndocumentclass: book\nlang: {g}\n---\n\n'+idx)
    fs=['index.Rmd']
    for n in range(1,21):
        part=f'# (PART) {PARTES[n][i]} {{-}}\n\n' if n in PARTES else ''
        if n in hechos:s=hechos[n]
        else:
            slug,*tx=F[n];t,q,a,se,d,e=tx[i]
            s=f'# {t} {{#{slug}}}\n\n[{v["ficha"]}]{{.ficha}}\n\n**{v["preg"]}.** {q}\n\n**{v["res"]}.** {a}\n\n## {v["sec"]} {{-}}\n\n'+'\n'.join('- '+z for z in se)+f'\n\n## {v["da"]} {{-}}\n\n{d}\n\n## {v["ej"]} {{-}}\n\n{e}\n'
        f=f'{n:02d}.Rmd';fs.append(f);open(f'{b}/{f}','w',encoding='utf8').write(part+s)
    open(f'{b}/_bookdown.yml','w').write(f'book_filename: libro\noutput_dir: ../../sitio/{g}\nrmd_files: {fs}\nlanguage:\n  label:\n    fig: "{v["fig"]}"\n    tab: "{v["tab"]}"\n  ui:\n    chapter_name: ""\n')
    open(f'{b}/_output.yml','w').write(f'''bookdown::gitbook:
  css: estilo.css
  split_by: chapter
  number_sections: true
  mathjax: null
  pandoc_args: ["--mathml"]
  includes:
    after_body: pie.html
  config:
    toc:
      collapse: section
      before: |
        <li><a href="index.html"><strong>{v["menu"]}</strong></a></li>
    download: null
    sharing: null
    edit: null
    fontsettings:
      theme: white
      family: sans
''')
    open(f'{b}/pie.html','w').write('<script src="libro.js"></script>\n')
    # los dos idiomas se arman al mismo tiempo
    armando.append((g,v,b,subprocess.Popen(['Rscript','-e','bookdown::render_book("index.Rmd",quiet=TRUE)'],cwd=b,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,text=True)))
for g,v,b,pr in armando:
    e=pr.communicate()[1];print(g,pr.returncode,e[-1500:])
    if pr.returncode:sys.exit(1)
    for d in ('img',v['cod'],v['dat']):shutil.copytree(f'{b}/{d}',f'sitio/{g}/{d}',dirs_exist_ok=True)
    shutil.copy(f'{b}/libro.js',f'sitio/{g}/')
    # el Banco Central pide autorización para distribuir su material: el lector lo copia de la tabla
    for f in ('tpm_banco_central.csv','policy_rate_raw.csv'):
        if os.path.exists(f'sitio/{g}/{v["dat"]}/{f}'):os.remove(f'sitio/{g}/{v["dat"]}/{f}')
# portada: la serie real del capítulo 10 y su abanico
import csv
a=[float(x['var_12m']) for x in csv.DictReader(open('datos/ipc_chile.csv'))]
c=[4.8,5.0]+[5-1.4*k/11 for k in range(12)]+[3.6-.6*k/8 for k in range(1,9)]+[3]*4
X=lambda m:round(m*1200/(len(a)+len(c)-2),1);Y=lambda v:round(320-v*21,1);n0=len(a)-1;o=''
for z,col in((1.645,'#2f6db5'),(.954,'#5a92d3'),(.426,'#94bdeb')):
    d=[z*.94*min(1,(h/12)**.5) for h in range(len(c))]
    o+='<polygon fill="%s" points="%s"/>'%(col,' '.join([f'{X(n0+h)},{Y(v+d[h])}' for h,v in enumerate(c)]+[f'{X(n0+h)},{Y(c[h]-d[h])}' for h in reversed(range(len(c)))]))
o+=f'<path d="M0 {Y(3)}H1200" stroke="#fff" stroke-dasharray="6 6" opacity=".7"/>'
o+='<polyline fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round" points="%s"/>'%' '.join(f'{X(m)},{Y(v)}' for m,v in enumerate(a))
o+=f'<circle cx="{X(n0)}" cy="{Y(a[-1])}" r="8" fill="#f47230"/>'
open('sitio/index.html','w',encoding='utf8').write(open('comun/portada.html',encoding='utf8').read().replace('__P__',o))
# la leyenda de cada figura lleva su número
for (g,num),rot in ROT.items():
    slug=re.search(r'\{#([\w-]+)\}',open(f'texto/cap{num:02d}.{g}.md',encoding='utf8').readline())[1]
    f=f'sitio/{g}/{slug}.html';h=open(f,encoding='utf8').read();it=iter(enumerate(rot,1))
    def leyenda(m):
        k,l=next(it);return f'<div class="figcaption" id="fig:{l}">{L[g]["fig"]}{num}.{k}: '
    h=re.sub(r'<div class="figcaption">\s*',leyenda,h);assert next(it,None) is None,(g,num)
    open(f,'w',encoding='utf8').write(h)
# búsqueda sin depender de un servidor externo; se borran archivos de trabajo
import glob
for g in ('es','en'):
    shutil.copy('comun/fuse.min.js',f'sitio/{g}/libs/fuse.min.js')
    for f in ('plotly-geo.min.js','mundo.js'):shutil.copy(f'comun/{f}',f'sitio/{g}/libs/{f}')
    for f in ('mapa.html','map.html','Rplots.pdf'):
        if os.path.exists(f'{g}/{f}'):os.remove(f'{g}/{f}')
    for f in glob.glob(f'sitio/{g}/*.html'):
        h=open(f,encoding='utf8').read()
        open(f,'w',encoding='utf8').write(h.replace('https://cdn.jsdelivr.net/npm/fuse.js@6.4.6/dist/fuse.min.js','libs/fuse.min.js'))
    for f in ('404.html','reference-keys.txt'):
        if os.path.exists(f'sitio/{g}/{f}'):os.remove(f'sitio/{g}/{f}')
# una sola copia de las bibliotecas para los dos idiomas
shutil.rmtree('sitio/libs',ignore_errors=True);shutil.move('sitio/es/libs','sitio/libs');shutil.rmtree('sitio/en/libs')
for f in glob.glob('sitio/*/*.html'):
    h=open(f,encoding='utf8').read();open(f,'w',encoding='utf8').write(re.sub(r'(["\'])libs/',r'\1../libs/',h))
