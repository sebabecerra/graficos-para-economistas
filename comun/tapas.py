"""Dibuja las tres tapas (es/en) y la imagen de la tarjeta. Uso: python3 tapas.py"""
import csv,math,base64,os
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
# Para probar otro título basta cambiar 'l' (sus líneas) y 's' (bajada), 'e' (ejemplos) en T
AQ=os.path.dirname(os.path.abspath(__file__));D=os.path.join(AQ,'..','datos','')
F=base64.b64encode(open(AQ+'/space-grotesk.woff2','rb').read()).decode()
W,H=1000,1414
T={'es':dict(l=['Visualizar','la economía'],s=['Cómo pensar y comunicar','con datos económicos'],e='Aplicaciones reales en R y Python',ch='Chile'),
'en':dict(l=['Visualizing','the Economy'],s=['How to Think and Communicate','with Economic Data'],e='Real-World Applications in R and Python',ch='Chile')}
def tx(x,y,t,s,c,w=400,a='start',e=''):return f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" font-weight="{w}" text-anchor="{a}" {e}>{t}</text>'
def marco(L,c1,c2,ac):
    z=min(147,round(147*11/max(map(len,L['l']))))  # el título se cambia solo en T; el tamaño se ajusta
    n=len(L['l']);o=''.join(tx(66,210+i*145,t,z,c1,700,e='letter-spacing="-7"') for i,t in enumerate(L['l']))
    y=210+(n-1)*145+92
    o+=''.join(tx(72,y+i*56,t,46,c2) for i,t in enumerate(L['s']))
    return o+tx(72,1330,'Sebastián Becerra',50,c1,600)+tx(72,y+len(L['s'])*56+26,L['e'],40,ac,600)
def A(L):
    v=[float(r['var_12m']) for r in csv.DictReader(open(D+'ipc_simulado.csv'))][8:]
    c=[4.5,4.7]+[4.7-1.2*k/11 for k in range(12)]+[3.5-.5*k/8 for k in range(1,9)]+[3]*4
    n=len(v)-1;X=lambda m:m*W/(n+len(c)-1);Y=lambda z:1215-z*38;o=''
    for z,col in((1.645,'#5c3700'),(.954,'#a86500'),(.426,'#ffb000')):
        d=[z*1*.88*min(1,(h/12)**.5) for h in range(len(c))]
        o+=f'<polygon fill="{col}" points="'+' '.join([f'{X(n+h):.1f},{Y(q+d[h]):.1f}' for h,q in enumerate(c)]+[f'{X(n+h):.1f},{Y(c[h]-d[h]):.1f}' for h in reversed(range(len(c)))])+'"/>'
    o+=f'<path d="M0 {Y(3)}H{W}" stroke="#9aa3af" stroke-width="2" stroke-dasharray="8 10"/>'
    o+='<polyline fill="none" stroke="#fff" stroke-width="10" stroke-linejoin="round" points="'+' '.join(f'{X(m):.1f},{Y(q):.1f}' for m,q in enumerate(v))+'"/>'
    return f'<rect width="{W}" height="{H}" fill="#0b0d11"/>'+o+f'<circle cx="{X(n)}" cy="{Y(v[-1])}" r="17" fill="#ffb000" stroke="#0b0d11" stroke-width="6"/>'+marco(L,'#fff','#b4bcc8','#ffb000')
def B(L):
    r=[int(q['puntos']) for q in csv.DictReader(open(D+'liga_2026.csv'))]
    o=f'<rect width="{W}" height="{H}" fill="#ffb000"/>'
    for i,p in enumerate(r):o+=f'<rect x="0" y="{640+i*37}" width="{p*14.3:.0f}" height="27" fill="{"#0b0d11" if i<3 else "#d08c00"}"/>'
    return o+marco(L,'#0b0d11','#2a2000','#0b0d11')
def C(L):
    r=[q for q in csv.DictReader(open(D+'co2_pib.csv')) if q['anio']=='2022' and float(q['co2_pc'])>0]
    X=lambda v:60+(math.log10(v)-2.8)/2.4*890;Y=lambda v:1235-(math.log10(v)+1.6)/3.3*600
    o=f'<rect width="{W}" height="{H}" fill="#0b0d11"/>'
    for q in sorted(r,key=lambda q:-float(q['poblacion'])):
        R=max(6,(float(q['poblacion'])/1.42e9)**.5*92);ch=q['iso']=='CHL';x,y=X(float(q['pib_pc'])),Y(float(q['co2_pc']))
        if ch:cx,cy=x,y;continue
        o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R:.1f}" fill="#c9d1dc" fill-opacity=".26" stroke="#c9d1dc" stroke-opacity=".85" stroke-width="2"/>'
    o+=f'<path d="M{cx+14} {cy+16}L{cx+78} {cy+120}" stroke="#ffb000" stroke-width="4"/><circle cx="{cx}" cy="{cy}" r="21" fill="#ffb000" stroke="#0b0d11" stroke-width="5"/>'+tx(cx+66,cy+165,L['ch'],46,'#ffb000',700)
    return o+marco(L,'#fff','#b4bcc8','#ffb000')
css=f'<style>@font-face{{font-family:SG;src:url(data:font/woff2;base64,{F}) format("woff2");font-weight:300 700}}body{{margin:0;background:#050608}}text{{font-family:SG}}svg{{display:block}}</style>'
def tarjeta(f,L):
    k=540/H;w=W*k;x=600-w/2
    lomo='<linearGradient id="g"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".025" stop-color="#000" stop-opacity=".28"/><stop offset=".05" stop-color="#000" stop-opacity="0"/></linearGradient>'
    return f'''<svg width="1200" height="600"><defs>{lomo}<radialGradient id="h"><stop offset="0" stop-color="#ffb000" stop-opacity=".30"/><stop offset="1" stop-color="#ffb000" stop-opacity="0"/></radialGradient></defs>
<rect width="1200" height="600" fill="#0b0d11"/><ellipse cx="600" cy="310" rx="560" ry="330" fill="url(#h)"/>
<rect x="{x+w}" y="36" width="9" height="530" fill="#d9d4c7"/><rect x="{x+10}" y="{30+540}" width="{w-2}" height="7" fill="#000" opacity=".6"/>
<svg x="{x}" y="30" width="{w}" height="540" viewBox="0 0 {W} {H}">{f(L)}<rect width="{W}" height="{H}" fill="url(#g)"/><rect x="1" y="1" width="{W-2}" height="{H-2}" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="3"/></svg></svg>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for l,L in T.items():
        for n,f in(('A',A),('B',B),('C',C)):
            for tipo,s,(a,z) in(('tapa',f'<svg width="{W}" height="{H}">{f(L)}</svg>',(W,H)),('tarjeta',tarjeta(f,L),(1200,600))):
                g=b.new_page(viewport={'width':a,'height':z});g.set_content(css+s);g.evaluate('document.fonts.ready');g.wait_for_timeout(200)
                g.screenshot(path=f'{AQ}/{tipo}_{n}_{l}.png');g.close()
s=Image.new('RGB',(2040,1010),'#fff');d=ImageDraw.Draw(s);fo=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
for i,(n,t) in enumerate((('A','A. Inflación y proyección'),('B','B. Lo que importa, en negro'),('C','C. El mundo, con Chile'))):
    d.text((30+i*670,22),t,fill='#111',font=fo);s.paste(Image.open(f'{AQ}/tapa_{n}_es.png').resize((640,905),Image.LANCZOS),(30+i*670-0,80))
s.save(f'{AQ}/tapas.png')
# la tapa elegida, en el tamaño que usa el libro
for l in T:Image.open(f'{AQ}/tapa_A_{l}.png').convert('RGB').resize((800,1131),Image.LANCZOS).save(f'{AQ}/tapa-{l}.jpg',quality=88)
for l in T:Image.open(f'{AQ}/tarjeta_A_{l}.png').convert('RGB').save(f'{AQ}/tarjeta_{l}.jpg',quality=92)
