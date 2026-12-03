import os,re,json,asyncio,random,html
from content import S
from playwright.async_api import async_playwright
src=open('../public/musee/index.html').read()
DATA=json.loads(re.search(r'const DATA = (\{.*?\});',src).group(1))
W,H=2688,1520
def art(i,k,acc,w,h):
  r=random.Random(i*10+k);cx,cy=w*(.62+r.random()*.2),h*(.45+r.random()*.2)
  s=f'<svg width="{w}" height="{h}" style="position:absolute;inset:0"><defs><radialGradient id="g{i}{k}"><stop offset="0" stop-color="{acc}" stop-opacity=".95"/><stop offset=".35" stop-color="{acc}" stop-opacity=".35"/><stop offset="1" stop-color="{acc}" stop-opacity="0"/></radialGradient></defs>'
  R=min(w,h)*.5
  s+=f'<circle cx="{cx}" cy="{cy}" r="{R*1.3}" fill="url(#g{i}{k})"/>'
  for j in range(7):
    s+=f'<circle cx="{cx}" cy="{cy}" r="{R*(.18+j*.14)}" fill="none" stroke="{acc}" stroke-opacity="{.55-j*.06}" stroke-width="1.2" {"stroke-dasharray=\"2 6\"" if j%2 else ""}/>'
  for j in range(40):
    a=r.random()*6.283;d=R*(.2+r.random()*1.1);import math
    s+=f'<circle cx="{cx+math.cos(a)*d}" cy="{cy+math.sin(a)*d*.8}" r="{r.random()*2.4+.6}" fill="#F6EFE6" fill-opacity="{r.random()*.8+.2}"/>'
  return s+'</svg>'
def hy(t): return html.escape(t).replace('-','<span style="font-family:J">-</span>')
def tag(real): return f'<span class="tag {"re" if real else "fi"}">{"Fait réel" if real else "Futur imaginé"}</span>'
def hero(i,k,w,h,big):
  n,acc,real,yrs,title,intro,objs,q=S[i]
  if k is None: yr,tt,sub,rl=yrs,title,f"Salle {i+1:02d} · {n}",real
  else: o=objs[k];yr,tt,sub,rl=o[0],o[1],o[2],o[3]
  f=1 if big else .78
  return f'''<div class="hero" style="height:{h}px;background:radial-gradient(120% 90% at 80% 40%,{acc}33,transparent 60%),linear-gradient(160deg,#241A11,#120D08)">{art(i,k or 9,acc,w,h)}
  <div class="nav"><b>Musée 2046</b><span>Salles · Frise · Visite</span></div>
  <div class="ht" style="font-size:{int(18*f)}px"><div class="yr" style="color:{acc};font-size:{int(26*f)}px">{yr}</div><h1 style="font-size:{int(66*f)}px">{hy(tt)}</h1><p style="font-size:{int(17*f)}px">{html.escape(sub)}</p>{tag(rl)}</div></div>'''
def tall(i,w,h):
  n,acc,real,yrs,title,intro,objs,q=S[i]
  hh=int(h*.37)
  cards=''.join(f'<div class="obj"><div class="ov" style="background:radial-gradient(80% 80% at 70% 40%,{acc}55,#1a130c)">{art(i,j,acc,360,190)}<b style="color:#F6EFE6">{o[0]}</b></div><h3>{hy(o[1])}</h3><p>{html.escape(o[2])}</p>{tag(o[3])}</div>' for j,o in enumerate(objs))
  return f'''<div class="page" style="width:{w}px;height:{h}px">{hero(i,None,w,hh,True)}
  <div class="intro"><p>{html.escape(intro)}</p></div><div class="grid">{cards}</div>
  <div class="quote" style="background:linear-gradient(120deg,#1d150d,{acc}44)"><p>« {hy(q)} »</p><small>{"Archive vérifiée · " if real else "Souvenir de 2046 · scénario imaginé · "}{yrs}</small></div>
  <div class="foot"><b>Salle {i+1:02d} · {n}</b><span>Nuit de l'Info 2026</span></div></div>'''
CSS='''@font-face{font-family:B;src:url(../public/musee/assets/fonts/bodonimoda-normal-400.woff2)}@font-face{font-family:J;src:url(../public/musee/assets/fonts/jost-normal-400.woff2)}@font-face{font-family:J;font-weight:500;src:url(../public/musee/assets/fonts/jost-normal-500.woff2)}
*{margin:0;box-sizing:border-box}body{width:2688px;height:1520px;background:#0c0906;position:relative;font-family:J;color:#F1EBE4;overflow:hidden}
.cell{position:absolute;overflow:hidden}.page{background:#F3ECE2;color:#231A12;display:flex;flex-direction:column}
.hero{position:relative;overflow:hidden;color:#F6EFE6;flex:none}.nav{position:absolute;top:22px;left:30px;right:30px;display:flex;justify-content:space-between;font-size:15px;letter-spacing:.04em}.nav b{font-family:B;font-weight:400;font-size:21px}.nav span{opacity:.7}
.ht{position:absolute;left:30px;bottom:30px;max-width:66%}.yr{font-family:B;font-style:italic;margin-bottom:6px}.ht h1{font-family:B;font-weight:400;line-height:1.02;margin-bottom:10px}.ht p{opacity:.8;margin-bottom:12px;line-height:1.35}
.tag{display:inline-block;font-size:12px;letter-spacing:.14em;text-transform:uppercase;padding:5px 10px;border-radius:2px;font-weight:500}.tag.re{background:#E9D9BE;color:#3a2a14}.tag.fi{background:#2f3a52;color:#dfe7f5;border:1px solid #8FA4BC}
.intro{padding:36px 70px 26px;font-size:19px;line-height:1.5;text-align:center;color:#3b2f24}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:22px 24px;padding:0 34px 30px}.obj .ov{height:170px;position:relative;overflow:hidden;border-radius:3px}.obj .ov b{position:absolute;left:14px;bottom:8px;font-family:B;font-weight:400;font-size:40px}
.obj h3{font-family:B;font-weight:400;font-size:23px;margin:10px 0 3px}.obj p{font-size:14px;line-height:1.35;color:#5a4a3a;margin-bottom:7px}.obj .tag{font-size:10px;padding:3px 7px}
.quote{flex:1;display:flex;flex-direction:column;justify-content:center;padding:30px 44px;color:#F6EFE6}.quote p{font-family:B;font-style:italic;font-size:40px;line-height:1.1;max-width:85%}.quote small{margin-top:14px;font-size:13px;letter-spacing:.1em;text-transform:uppercase;opacity:.7}
.foot{background:#100c08;color:#F1EBE4;display:flex;justify-content:space-between;padding:18px 30px;font-size:14px}.foot b{font-family:B;font-weight:400;font-size:18px}'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':W,'height':H})
    for s in range(5):
      cells=[];used={}
      for c in DATA['cards']:
        if c['s']!=s: continue
        x,y,w,h=int(c['x']*W),int(c['y']*H),round(c['w']*W),round(c['h']*H)
        if c['page']==1: inner=tall(c['p'],w,h)
        else:
          k=used.get(c['p'],-1)+1;used[c['p']]=k
          inner=hero(c['p'],k%4 if (s==4 or k) else None,w,h,False) if True else ''
        cells.append(f'<div class="cell" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{inner}</div>')
      open(f'sheet{s}.html','w').write(f'<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{"".join(cells)}</body></html>')
      await pg.goto('file://'+os.path.abspath(f'sheet{s}.html'));await pg.evaluate('document.fonts.ready')
      await pg.screenshot(path=f'sheet{s}.png')
    await b.close()
asyncio.run(main())
from PIL import Image
for s in range(5):
  Image.open(f'sheet{s}.png').convert('RGB').save(f'../public/musee/sheets/sheet{s}.webp',quality=85)
