"""Editorial header and concept map. Run from the profile root."""
from pathlib import Path
from math import sin, cos, pi
import cairosvg
out=Path('assets')
out.mkdir(exist_ok=True)
mint='#70f2cc'
blue='#7dcaff'
def canvas(w,h):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs><linearGradient id="bg" x2="1" y2=".55"><stop stop-color="#09182d"/><stop offset="1" stop-color="#113a4c"/></linearGradient></defs><rect width="100%" height="100%" fill="url(#bg)" rx="26"/>'
def text(x,y,size,s,c='white',weight=400):
    return f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" font-weight="{weight}" fill="{c}">{s}</text>'
def line(path,color=mint,width=4):
    return f'<path d="{path}" fill="none" stroke="{color}" stroke-linecap="round" stroke-linejoin="round" stroke-width="{width}"/>'
def dot(x,y,r,c):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def logo(x,y):
    return f'<g transform="translate({x},{y})">'+line('M0 0 L17 19 L34 0 M17 19 V41 M45 0 V41 M45 20 H73 M73 0 V41',mint,7)+'</g>'
def save(name,s):
    s+='</svg>'
    (out/(name+'.svg')).write_text(s)
    cairosvg.svg2png(bytestring=s.encode(),write_to=str(out/(name+'.png')))
save('yh',canvas(120,90)+logo(22,24))
s=canvas(1600,400)+logo(74,59)+text(185,91,22,'CONNECTICUT    /    HEALTH DATA',mint,700)
s+=text(67,213,104,'Yuqi Han','white',700)+text(74,284,43,'Healthcare Data Governance &amp; Analytics','#e6f5ff',700)
s+=text(76,348,27,'Data quality    /    Privacy    /    Responsible AI',blue)
for x in range(995,1590,24):
    for y in range(18,397,24):
        s+=dot(x,y,1.6,'#306075')
for i in range(3):
    for k in range(38):
        a=2*pi*(k+i*.6)/38
        x,y=1300+(145+i*47)*cos(a),200+(115+i*43)*sin(a)
        s+=dot(round(x,1),round(y,1),3+(k%7==0)*3,[mint,blue,'#7795c4'][i])
s+=line('M1300 107 Q1340 134 1375 137 V192 Q1375 250 1300 293 Q1225 250 1225 192 V137 Q1260 134 1300 107Z',mint,7)
s+=line('M1258 199 L1288 227 L1345 166','white',10)
save('banner',s)
s=canvas(1500,628)+text(54,68,35,'How the ten studies fit together','white',700)+text(55,114,24,'Concept map   /   Independent studies grouped by the decision they support',blue)
for j,(title,sub,items) in enumerate([
('Can we release it?','GOVERNANCE',['06   Catalog &amp; access','01   Masking checks','02   AI privacy review','07   Patient identity']),
('What changed?','ANALYTICS',['09   Medicare payments','03   Claims spending','04   FHIR intake']),
('Can we rely on it?','ENGINEERING &amp; AI',['05   ETL recovery','10   Lakehouse controls','08   Model review'])]):
    x=51+470*j
    c=[mint,blue,'#c5b5ff'][j]
    s+=line(f'M{x} 165 h430',c,5)+text(x,211,21,sub,c,700)+text(x,266,31,title,'white',700)
    for k,item in enumerate(items):
        s+=text(x,328+54*k,26,item,'#e1f3ff')
    s+=line(f'M{x+210} 522 v34','#6390a4',3)
s+=line('M261 556 H1201','#6390a4',3)+text(356,601,24,'Shared methods   /   SQL checks, exception review and audit evidence',mint)
save('map',s)
