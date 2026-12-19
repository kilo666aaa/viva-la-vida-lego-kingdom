/* Vector lower thirds and a shaped matte for two independent poster gates. The footage
   layers are selected and combined in the film conformer, never flattened in this script. */
const fs=require('fs'),path=require('path')
const {createCanvas,GlobalFonts}=require('@napi-rs/canvas')
const R=path.resolve(__dirname,'..'),W=path.join(R,'work','atelier','press')
fs.mkdirSync(W,{recursive:true})
for(const [p,n] of [['C:/Windows/Fonts/Dengb.ttf','DengB'],['C:/Windows/Fonts/georgiab.ttf','GBook']])GlobalFonts.registerFromPath(p,n)
const list=[
  ['V4',1620,2160,343,.370,.104,.80,.88],
  ['H4',2880,2160,343,.417,.102,.803,.71],
  ['V1',1620,2160,342,.419,.103,.805,.863],
  ['V2',1620,2160,345,.48,.153,.794,.885],
  ['V3',1620,2160,340,.362,.135,.810,.869],
  ['H1',2880,2160,339,.442,.125,.81,.694],
  ['H2',2880,2160,344,.405,.134,.816,.71],
  ['H3',2880,2160,342,.501,.169,.812,.683],
]
function save(c,n){fs.writeFileSync(path.join(W,n+'.png'),c.toBuffer('image/png'))}
function star(g,x,y,r,col){
    g.save();g.translate(x,y);g.beginPath()
    for(let i=0;i<16;i++){let a=i*Math.PI/8,d=i%2?r*.254:(i%4?r*.641:r);g.lineTo(d*Math.cos(a),d*Math.sin(a))}
    g.closePath();g.fillStyle=col;g.fill();g.restore()
}
function line(g,x1,y1,x2,y2,w,c){g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.lineWidth=w;g.strokeStyle=c;g.stroke()}
function spaced(g,txt,x,y,font,gap,c){
 g.save();g.font=font;g.textBaseline='middle';g.textAlign='center'
 let ww=[...txt].map(ch=>g.measureText(ch).width),l=ww.reduce((a,b)=>a+b,0)+(ww.length-1)*gap
 let u=x-l*.5;g.fillStyle=c;g.shadowColor='#070e15';g.shadowBlur=9
 ;[...txt].forEach((ch,i)=>{g.fillText(ch,u+ww[i]/2,y);u+=ww[i]+gap});g.restore();return l
}
for(let [name,w,h,f,cut,dx,ty,tw] of list){
 let v=name[0]=='V',y=ty*h,titW=Math.round(w*tw/2)*2
 let mask=createCanvas(w,h),m=mask.getContext('2d'),o=createCanvas(w,h),g=o.getContext('2d')
 let xTop=w*cut+dx*h*.353,xBot=xTop-dx*h
 m.fillStyle='black';m.fillRect(0,0,w,h);m.fillStyle='white';m.beginPath();m.moveTo(0,0);m.lineTo(xTop,0);m.lineTo(xBot,h);m.lineTo(0,h);m.closePath();m.fill()
 let n=g.createLinearGradient(0,0,w,0);n.addColorStop(0,'rgba(23,47,65,.27)');n.addColorStop(.5,'rgba(20,31,57,0)');n.addColorStop(1,'rgba(20,31,57,0)');g.fillStyle=n;g.fillRect(0,0,w,h)
 g.shadowColor='#fdaa49';g.shadowBlur=21;line(g,xTop,0,xBot,h,6.6,'#ffc468');line(g,xTop,0,xBot,h,2.74,'#fff7d8');g.shadowBlur=0
 let b=g.createLinearGradient(0,h*.465,0,h)
 for(let [a,k] of [[0,0],[.22,.08],[.447,.56],[.657,.908],[.824,.945],[1,.982]])b.addColorStop(a,'rgba(4,15,27,'+k+')')
 g.fillStyle=b;g.fillRect(0,0,w,h)
 let vgn=g.createRadialGradient(w*.5,h*.327,h*.258,w*.5,h*.327,Math.hypot(w*.537,h*.693))
 vgn.addColorStop(0,'rgba(0,0,0,0)');vgn.addColorStop(.695,'rgba(0,4,12,.167)');vgn.addColorStop(1,'rgba(3,10,17,.621)')
 g.fillStyle=vgn;g.fillRect(0,0,w,h)
 let high=y-titW*.115-10,low=y+titW*.113
 let k=v?1:1.156
 let L=spaced(g,'VIVA LA VIDA',w/2,high,Math.round(39*k)+'px GBook',13*k,'#ffe0a3')
 for(let s of [-1,1]){
    let a=w*.5+s*(.5*L+56*k),q=w*.5+s*titW*.387
    line(g,a,high,q,high,1.9*k,'#cba066');star(g,a-16*s*k,high,11.8*k,'#ffd77e')
 }
 let label='制 作 手 记'
 let extent=spaced(g,label,w/2,low,Math.round(56*k)+'px DengB',6*k,'#ffe1a7')
 for(let s of [-1,1]){
   let site=w*.5+s*(.5*extent+49*k)
   star(g,site,low,12.6*k,'#ffcc6d')
 }
 save(mask,name+'-matte');save(o,name+'-ink')
}
fs.writeFileSync(path.join(W,'list.json'),JSON.stringify(list))
console.log('MASTER SHUTTERS READY')
