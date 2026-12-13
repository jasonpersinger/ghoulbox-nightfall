const {createCanvas,loadImage,GlobalFonts}=require('@napi-rs/canvas'),fs=require('fs')
if(!GlobalFonts.registerFromPath('../src/assets/fonts/VT323-Regular.ttf','vt'))throw Error('Need VT323')
const A='#ef9a29',B='#efdfc6',N='#080808'
let C,c;function start(w,h){C=createCanvas(w,h);c=C.getContext('2d');c.imageSmoothingEnabled=false}
const box=(x,y,w,h,col)=>{c.fillStyle=col;c.fillRect(x,y,w,h)}
function label(t,x,y,sz,color,max=130){c.font=sz+'px vt';c.textBaseline='middle';c.textAlign='center';c.fillStyle=color;c.fillText(t,x,y,max)}
const save=n=>fs.writeFileSync('Art/'+n+'.png',C.toBuffer('image/png'))
async function main(){
 let back=await loadImage('Art/60.png'),scenes=JSON.parse(fs.readFileSync('scenes.json'))
 for(let [n,[name,parts]] of Object.entries(scenes)){
  start(880,236);c.drawImage(back,0,0);box(26,182,305,27,'#21190f');box(32,185,38,22,A);label(n,51,195,20,N);label(name,201,195,name.length>20?25:29,B,248);save(n)
  let base=C;start(355,236);c.drawImage(base,0,0);c.clearRect(65,106,228,70);save('Bezel'+n)
  start(500,140);box(0,0,500,140,N)
  for(let i=0;i<4;i++){
   let x=125*i;box(x+2,1,121,129,'#51371b');box(x+3,2,119,127,'#141210')
   label(parts[i][1],x+62,109,25,B,110)
  }
  box(434,133,64,5,A);box(434,133,4,5,'#ffca74');save('Page7MIX'+n)
 }
 start(512,512);c.drawImage(await loadImage('Art/original.png'),0,0)
 box(66,399,380,58,N);box(68,401,376,54,'#543817');box(69,402,374,52,'#141210')
 label('N I G H T F A L L',256,416,26,A,340);label('A DUNGEON/FANTASY SYNTH INSTRUMENT',256,440,23,B,355)
 save('Cover')
}main()
