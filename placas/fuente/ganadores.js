// uso: node ganadores.js <repo> <carpeta fuentes> <carpeta caras> <salida.jpg>   (caras: <id>.png)
// Para cambiar un ganador, tocar solo G. Con dos ids, comparten el trofeo; con [] queda vacante.
const G={figura:['pmxo47r2a'],muralla:['pmxwahdad'],pulmon:['p13'],jugada:['pmxhl1ebm'],companero:['p1'],oxigeno:['p6']};
const N={pmxo47r2a:'Mati',pmxwahdad:'Juanma',p13:'Emi',pmxhl1ebm:'Goni',p1:'Agus',pmx59a4qo:'Turco',p6:'El Doc'};
const T={figura:['Figura del partido',''],muralla:['La muralla','mejor en el fondo'],pulmon:['El pulmón','el que más corrió'],jugada:['La jugada','o el gol de la fecha'],companero:['El compañero','tiró para el equipo'],oxigeno:['El tubo de oxígeno','el primero que pidió el cambio']};
const fs=require('fs'),{chromium}=require('/opt/node22/lib/node_modules/playwright');const [,,R,F,C,OUT]=process.argv;
const b64=(p,t)=>`data:${t};base64,`+fs.readFileSync(p).toString('base64');
const L=k=>b64(`${R}/placas/fuente/logos/${k}.png`,'image/png');
const html=fs.readFileSync(R+'/index.html','utf8');const i=html.indexOf('id="cgGold"'),a=html.lastIndexOf('<svg',i),z=html.indexOf('</svg>',html.lastIndexOf('<symbol id="cup-'))+6;const syms=html.slice(a,z);
const cup=(k,w)=>`<svg class="cup" width="${w}" height="${w*4/3}"><use href="#cup-${k}"/></svg>`;
const face=(id,s)=>`<img class="f" style="width:${s}px;height:${s}px" src="${b64(C+'/'+id+'.png','image/png')}">`;
const card=(k,cls,s,w)=>`<div class="c ${cls}"><div class="fs">${G[k].map(x=>face(x,s)).join('')||''}</div><div class="t"><b>${G[k].map(x=>N[x]).join(' y ')||'Vacante'}</b><span>${T[k][0]}</span>${T[k][1]?`<i>${T[k][1]}</i>`:''}</div>${cup(k,w)}</div>`;
const page=`<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:S;src:url(${b64(F+'/NSJP.ttf','font/ttf')});font-weight:200 900}@font-face{font-family:I;src:url(${b64(F+'/Lora-Italic.ttf','font/ttf')})}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;position:relative;color:#f6eedc;font-family:S;font-weight:900;background:linear-gradient(#0e3323,#12422c 45%,#0b2a1c)}
.h{position:absolute;top:24px;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:18px;font-size:44px}.h img{width:104px}.h u{width:120px;height:5px;background:#f2c230}
.r{position:absolute;top:150px;left:60px;right:60px;height:92px;background:#f2c230;color:#103420;clip-path:polygon(28px 0,100% 0,calc(100% - 28px) 100%,0 100%);display:grid;place-items:center;font-size:50px;line-height:1;white-space:nowrap}
.s{position:absolute;top:254px;width:100%;text-align:center;font:30px I;color:#bcd3c2}
.g{position:absolute;top:310px;left:60px;right:60px;display:grid;grid-template-columns:1fr 1fr;gap:14px}
.c{background:#0a2e1e;border:2px solid #2c6145;border-radius:24px;display:flex;align-items:center;gap:16px;padding:0 18px;height:158px}.big{grid-column:1/3;border:4px solid #f2c230;height:226px;padding:0 44px;gap:34px}.dos{grid-column:1/3;height:140px;padding:0 40px;gap:26px}
.f{border-radius:50%;border:4px solid #f2c230;object-fit:cover;display:block}.fs{display:flex;flex:none}.fs .f+.f{margin-left:-14px}.t{flex:1;min-width:0;display:flex;flex-direction:column}.t b{font-size:38px;line-height:1.15}.t span{font-size:21px;color:#f2c230;line-height:1.25}.t i{font:19px I;color:#bcd3c2}.big b{font-size:76px}.big span{font-size:36px}.dos span{font-size:26px}.cup{flex:none;filter:drop-shadow(0 5px 6px #0008)}
.n{position:absolute;top:1052px;width:100%;text-align:center;font:22px I;color:#bcd3c2}.sp{position:absolute;top:1084px;left:0;right:0;height:140px;display:flex;flex-direction:column;gap:14px;align-items:center;justify-content:center}.sp div{display:flex;align-items:center;gap:44px}
.e{position:absolute;bottom:0;left:0;right:0;height:112px;background:#0a2e1e;display:flex;align-items:center;justify-content:center;gap:120px;font:48px I}.e u{width:170px;height:4px;background:#f2c230}</style>
<div style="position:absolute;width:0;height:0;overflow:hidden">${syms}</div>
<div class="h"><u></u><img src="${L('crest')}">MARTONA UNITED<u></u></div><div class="r">LOS GANADORES DE LA FECHA</div><div class="s">Martona United 5-0 Laguna Azul · Sábado 26/12</div>
<div class="g">${card('figura','big',182,156)}${['muralla','pulmon','jugada','companero'].map(k=>card(k,'',116,100)).join('')}${card('oxigeno','dos',108,92)}</div>
<div class="n">NOS BANCAN</div><div class="sp"><div><img src="${L('theone-crema')}" style="width:400px"><img src="${L('drmaya-pleno')}" style="height:84px"></div><div style="gap:36px">${['b-fp','b-nr','sp-c','b-mia'].map(k=>`<img src="${L(k)}" style="height:46px">`).join('')}</div></div>
<div class="e"><u></u>¡Vamos Martona!<u></u></div>`;
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage({viewport:{width:1080,height:1350}});await p.setContent(page);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:OUT,type:'jpeg',quality:93});await b.close()})();
