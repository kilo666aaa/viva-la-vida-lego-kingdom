/* Title cards are vector type, rasterised in the delivery pixel grid. No footage is read here. */
const fs=require('fs'),path=require('path')
const {createCanvas,GlobalFonts}=require('@napi-rs/canvas')
const R=path.resolve(__dirname,'..'),D=path.join(R,'work','atelier','type')
fs.mkdirSync(D,{recursive:true})
const fonts=path.join(process.env.USERPROFILE,'.codex','skills','canvas-design','canvas-fonts')
for(const [f,k] of [['C:/Windows/Fonts/msyhbd.ttc','YaB'],['C:/Windows/Fonts/STZHONGS.TTF','BookS'],['C:/Windows/Fonts/Dengb.ttf','DengB'],[path.join(fonts,'GeistMono-Bold.ttf'),'Mono'],['C:/Windows/Fonts/georgiab.ttf','GBook']]){
    if(!GlobalFonts.registerFromPath(f,k))throw Error('Font missing '+f)
}
const chapter=[
 [0,47,'初版试拍','国王快和|城门|一样高了'],
 [53,144,'白模对照','于是，我把|王宫|重建了'],
 [163,255,'198 帧  /  8.25 秒','从运河到炼金摊，|一镜到底'],
 [416,467,'小鸟的初稿','它的眼睛原本是颗|金扣'],
 [474,547,'零件拆解','后来，一只眼睛用了| 7 |个零件'],
 [551,609,'','连这|两点亮光|也是单独装上的'],
 [636,721,'动作匹配','小鸟振翅，|巨龙|接着飞'],
 [751,864,'运动轨迹','|107 |个部件，拼回一座桥'],
 [897,990,'','镜头拉远，就看不清它的|眼睛|了'],
 [1001,1079,'','但你知道，它还在|那艘船上'],
 [1084,1151,'','最后一块金砖']
]
const ink='#081723',cream='#FFF8E8',gold='#FFD78A'
function fresh(w,h){let c=createCanvas(w,h);let g=c.getContext('2d');g.textBaseline='middle';g.textAlign='center';g.lineJoin='round';return [c,g]}
function rgba(hex,a){return 'rgba('+[1,3,5].map(i=>parseInt(hex.slice(i,i+2),16)).join(',')+','+a+')'}
function line(g,x1,y1,x2,y2,w,c){g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.lineWidth=w;g.strokeStyle=c;g.stroke()}
function diamond(g,x,y,r,c){
    g.save();g.translate(x,y);g.beginPath()
    for(let i=0;i<16;i++){let a=i*Math.PI/8,rad=i%2?r*.279:(i%4?r*.61:r);g.lineTo(rad*Math.cos(a),rad*Math.sin(a))}
    g.closePath();g.fillStyle=c;g.fill();g.restore()
}
function track(g,t,x,y,font,size,gap,col,stroke=0,shadow=0){
    g.save();g.font=size+'px '+font
    let cc=[...t],ww=cc.map(z=>g.measureText(z).width)
    let w=ww.reduce((a,b)=>a+b,0)+gap*(ww.length-1);let q=x-w/2
    g.fillStyle=col
    if(shadow){g.shadowColor='#000d17';g.shadowBlur=shadow;g.shadowOffsetY=shadow*.25}
    cc.forEach((z,i)=>{let a=q+ww[i]/2;if(stroke){g.lineWidth=stroke;g.strokeStyle=rgba(ink,.84);g.strokeText(z,a,y)}g.fillText(z,a,y);q+=ww[i]+gap})
    g.restore();return w
}
function write(c,n){fs.writeFileSync(path.join(D,n+'.png'),c.toBuffer('image/png'))}
for(let v of [0,1]){
 const prefix=v?'V':'H',W=v?1080:3840,km=v?1:1.72
 chapter.forEach(([first,last,caption,copy],i)=>{
    const H=v?282:452;let [c,g]=fresh(W,H)
    const mx=W*.5,my=H*.587
    if(i===chapter.length-1){
        const size=v?89:162
        track(g,'VIVA LA VIDA',mx,my-size*1.10,'GBook',size*.274,size*.10,gold,km*1.2,6*km)
        track(g,copy,mx,my,'BookS',size,size*.097,cream,km*2,6*km)
        const ww=track(g,'制作手记',mx,my+size*.953,'DengB',size*.345,size*.145,gold,km*1.3,4*km)
        for(const sign of [-1,1]){
            line(g,mx+sign*(ww/2+size*.16),my+size*.94,mx+sign*size*2.17,my+size*.94,km*1.4,gold)
            diamond(g,mx+sign*size*2.32,my+size*.94,size*.082,gold)
        }
    }else{
        let parts=copy.split('|')
        let sz= v?57:97
        const max=v?850:2740
        function widths(size){return parts.map(z=>{g.font=size+'px YaB';return g.measureText(z).width})}
        let ww=widths(sz),total=ww.reduce((s,z)=>s+z,0)
        if(total>max){sz=Math.floor(sz*max/total);ww=widths(sz);total=ww.reduce((s,z)=>s+z,0)}
        let left=mx-total/2
        if(caption){
            let y=my-sz*1.169
            const tw=track(g,caption,mx,y,'DengB',sz*.545,sz*.108,'#ffe5b1',km*1.18,km*5)
            for(let s of [-1,1]){
                let off=tw/2+14*km
                line(g,mx+s*off,y,mx+s*(off+sz*.874),y,km*1.2,rgba(gold,.89))
                diamond(g,mx+s*(off+sz*.993),y,sz*.090,gold)
            }
        }
        for(let k=0;k<parts.length;k++){
            let t=parts[k],xx=left+ww[k]/2
            g.font=sz+'px YaB';g.textAlign='center';g.textBaseline='middle'
            g.save();g.lineWidth=km*2.3;g.strokeStyle=rgba('#06131d',.84);g.shadowColor='rgba(2,10,17,.96)';g.shadowBlur=8*km;g.shadowOffsetY=km*2.4;g.strokeText(t,xx,my)
            g.fillStyle=k%2?gold:cream;g.fillText(t,xx,my);g.restore();left+=ww[k]
        }
    }
    write(c,prefix+'c'+i)
 })
 // Gold-edged, neutral counters are integrated into the join of the two views.
 for(let n=1;n<=198;n++){
    let w=v?608:986,h=v?67:98
    let [c,g]=fresh(w,h),sz=v?29:43,mid=w/2
    let left='机位',right='成片',ct=String(n).padStart(3,'0')+' / 198'
    g.beginPath();g.roundRect(1.4,1.4,w-2.8,h-2.8,h*.16);g.fillStyle=rgba('#071722',.966);g.fill();g.strokeStyle=rgba('#e2b466',.94);g.lineWidth=km*1.33;g.stroke()
    if(v){
        track(g,'上 · '+left,w*.18,h*.547,'DengB',sz,.6,cream)
        track(g,'下 · '+right,w*.822,h*.547,'DengB',sz,.6,cream)
    }else{
        track(g,'摄影机轨迹',w*.166,h*.535,'DengB',sz,.9,cream)
        track(g,'镜头画面',w*.832,h*.535,'DengB',sz,.9,cream)
    }
    track(g,ct,mid,h*.51,'Mono',sz*.941,.55*km,gold)
    for(const x of [.327,.673])diamond(g,w*x,h*.495,sz*.19,gold)
    write(c,prefix+'f'+n)
 }
}
fs.writeFileSync(path.join(D,'edit.json'),JSON.stringify(chapter,null,2))
console.log('Video graphics',fs.readdirSync(D).length)
