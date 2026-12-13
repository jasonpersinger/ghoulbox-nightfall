const {createCanvas,loadImage}=require('@napi-rs/canvas'),fs=require('fs')
async function run(){
let list=JSON.parse(fs.readFileSync('inspect.json')),c=createCanvas(880,236*list.length),g=c.getContext('2d')
for(let [i,items] of list.entries()){
g.save();g.translate(0,236*i)
for(let a of items){
 let {x,y,width:w,height:h}=Object.fromEntries(['x','y','width','height'].map(k=>[k,+a[k]]))
 if(a.wave){g.fillStyle='#19150f';g.fillRect(x,y,w,h);g.strokeStyle='#ef9a29';g.lineWidth=1.6;g.beginPath();a.wave.forEach((v,k)=>g.lineTo(x+k,y+h/2+v*h/2));g.stroke();continue}
 let img=await loadImage(a.path||a.customSkinImage||a.mainImage)
 if(a.customSkinImage){let frame=Math.round((a.value-a.minValue)/(a.maxValue-a.minValue)*(a.customSkinNumFrames-1));g.drawImage(img,0,frame*92,92,92,x,y,w,h)}
 else if(a.numFrames)g.drawImage(img,0,0,24,60,x,y,w,h)
 else g.drawImage(img,x,y,w,h)
}
g.restore();let single=createCanvas(880,236);single.getContext('2d').drawImage(c,0,-236*i);fs.writeFileSync('ui'+i+'.png',single.toBuffer('image/png'))
}
fs.writeFileSync('inspection.png',c.toBuffer('image/png'))
} run()
