from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
import json
for f,path in [('V','../src/assets/fonts/VT323-Regular.ttf'),('G','../src/assets/fonts/PirataOne-Regular.ttf'),('L','lato/Lato_400Regular.ttf'),('B','lato/Lato_700Bold.ttf')]:pm.registerFont(TTFont(f,path))
W,H=540,720
c=Canvas('../out/GHOULBOX-Nightfall-RC5-Players-Guide.pdf',pagesize=(W,H),pageCompression=1)
c.setTitle('GHOULBOX  /  Nightfall  •  Player’s Guide');c.setAuthor('MESSYQUEST');c.setSubject('A dungeon/fantasy synth instrument for Decent Sampler | Installation, sound design and preset reference')
A='#F6A32F';P='#F6E7CF';D='#141212';N='#0E0D0E';M='#C5B6A1';R='#EA5841';F='#69451E'
def box(x,y,w,h,col):c.setFillColor(HexColor(col));c.rect(x,H-y-h,w,h,stroke=0,fill=1)
def text(x,y,s,f='L',z=14,col=P,align='left',width=470):
 w=pm.stringWidth(s,f,z)
 if w>width+.1:print('WIDE',pg,s,w,width)
 c.setFillColor(HexColor(col));c.setFont(f,z);getattr(c,dict(left='drawString',mid='drawCentredString',right='drawRightString')[align])(x,H-y,s)
def para(x,y,s,w=468,z=14,lead=19,col=P,f='L'):
 for line in simpleSplit(s,f,z,w):
  text(x,y,line,f,z,col,width=w);y+=lead
 return y
def rule(y,x=36,w=468):box(x,y,w,1,F)
def link(x,y,w,h,no):c.linkRect('',f'p{no}',(x,H-y-h,x+w,H-y),relative=0,thickness=0)
def url(x,y,w,h,u):c.linkURL(u,(x,H-y-h,x+w,H-y),thickness=0)
def start(n,title,tag='PLAYER GUIDE'):
 global pg
 pg=n;c.bookmarkPage('p'+str(n));c.addOutlineEntry(title,'p'+str(n));box(0,0,W,H,N)
 for row in range(2):
  for i in range(-1,12):box(50*i+row*25,10*row,47,8,'#282426')
 if n==1:return
 text(36,47,'GHOULBOX','G',23,A);text(504,45,'NIGHTFALL   /   '+tag,'V',17,M,'right');rule(58)
 text(35,105,title,'G',41,P);rule(671);box(36,669,5,5,R);text(48,695,'CONTENTS','V',19,A);link(22,670,120,46,2)
 text(270,695,'NIGHTFALL   /   DECENT SAMPLER','V',16,M,'mid');text(504,695,f'{n:02} / 20','V',18,P,'right')
 if n>2:link(431,671,88,45,n+1 if n<20 else 2)
def tip(y,label,s):
 box(36,y,468,651-y,'#211912');box(36,y,3,651-y,A);text(51,y+23,label,'V',20,A)
 end=para(51,y+44,s,438,13.5,17)
 if end>666:print('tip',pg,end)
def entry(y,label,s):
 text(36,y,label,'V',22,A)
 return para(36,y+21,s,468,14,18)
def end():c.showPage()
start(1,'Nightfall')
# Frame the wordmark and the lower border separately in the PDF.
def coverBand(top,bottom,offset):
 c.saveState()
 p=c.beginPath()
 p.rect(48,H-47-(bottom-offset)*444/512,444,(bottom-top)*444/512)
 c.clipPath(p,stroke=0,fill=0)
 c.drawImage('Art/original.png',48,H-47-444+offset*444/512,444,444)
 c.restoreState()
coverBand(0,398,0)
coverBand(461,512,64)
text(270,531,'Nightfall','G',76,A,'mid');text(270,573,'PLAYER’S GUIDE','V',33,P,'mid');rule(596,95,350)
text(270,628,'A dungeon/fantasy synth instrument for Decent Sampler','B',16,P,'mid')
text(270,667,'MESSYQUEST     /     75 PRESETS     /     11 CATEGORIES','V',18,M,'mid');link(0,0,540,720,2);end()
start(2,'Find your way')
para(36,137,'Nightfall brings GHOULBOX to Decent Sampler as a library of sampled instruments. Explore 63 individual sounds and kits, or mix four voices in each of twelve layered presets.',468,14.7,19)
text(36,211,'SELECT A SECTION TO OPEN IT','V',18,A)
for j,(title,note) in enumerate([('Open the library','Desktop and mobile setup'),('Play and record','Standalone or in a host'),('First notes','Read the panel and find a sound'),('HOME','Tone and effect levels'),('ENV','Shape each note'),('FX','Drive, chorus and delay'),('SPACE','Four reverb types'),('LFO','Vibrato and tremolo'),('ARP','Turn chords into patterns'),('MIX','Balance the four voices'),('Nightfall Layers I','Original combinations 60–65'),('Nightfall Layers II','New combinations 70–75'),('Preset index I','Layers, pads, basses, voices, FX and kits'),('Preset index II','Strings, brass, keys and Dark Appalachia'),('Three starting patches','Settings to play'),('Drum kits','MIDI notes and a one-bar pattern'),('Dark Appalachia','Banjos, dulcimer and mandolin'),('Troubleshooting','Quick fixes and resources')]):
 y=238+j*23.9;rule(y-17);text(36,y,'%02d'%(j+3),'V',19,A);text(75,y,title,'B',13.7);text(504,y,note,'L',12.7,M,'right');link(34,y-17,474,23.9,j+3)
end()
start(3,'Open the library','QUICK START')
para(36,137,'You need Decent Sampler 1.27 or later and the Nightfall .dslibrary file. The player runs the instrument. The library contains the sounds, effects and control panels.',468,14.5,19)
rule(199)
entry(225,'01   GET THE PLAYER','Install the current Decent Sampler for your device. On a computer, install the standalone app and the plug-in format your music software supports. On iPhone or iPad, get the app from the App Store.')
entry(327,'02   KEEP THE LIBRARY TOGETHER','If your download came in a ZIP, extract that outer package once. Keep the .dslibrary file intact. Choose a permanent location and make sure the entire file is stored locally before you play.')
entry(428,'03   LOAD NIGHTFALL','On Windows, macOS or Linux, open Decent Sampler and choose Load from the File menu. Select the Nightfall .dslibrary file. On iPhone or iPad, use File and Load, or select the library in Files and share it with Decent Sampler.')
tip(544,'PLAY A SOUND','Choose Pads and Leads, then 06 Crypt Pad in the preset menu. Press a key on the on-screen keyboard. If you hear a soft sustained tone, the library is ready.')
end()
start(4,'Play and record','QUICK START')
para(36,138,'Use the standalone player to practice or explore. To record a part alongside other instruments, open Decent Sampler in a music host.',468,14.5,20)
rule(194)
entry(222,'PLAY STANDALONE','Open the Decent Sampler app. On a computer, choose Audio/MIDI Settings under Options. Select your audio output and enable your MIDI keyboard. Test the on-screen keys first, then play the controller.')
entry(331,'RECORD IN A HOST','Create an instrument track, or a MIDI track routed to an instrument. Select Decent Sampler in the instrument slot. Load Nightfall inside that instance. Choose the track’s MIDI input and turn on monitoring if needed.')
entry(444,'BUILD AN ARRANGEMENT','Arm the track and record a short phrase. Play it back before adding another part. To use a second Nightfall sound independently, put another instance of Decent Sampler on a separate track.')
tip(551,'KEEP YOUR SESSION PORTABLE','Save the project with the library in a stable location. When moving a session, keep a copy of the .dslibrary and export an audio stem of any part you want to preserve exactly.')
end()
start(5,'First notes','QUICK START')
para(36,135,'Choose 06 Crypt Pad and hold a middle C. Try the changes below one at a time so you can hear what each control does.',468,14,19)
c.drawImage('ui0.png',36,H-182-126,468,126,mask='auto')
text(36,328,'06   /   CRYPT PAD     •     HOME','V',17,M)
entry(362,'FIND A SOUND','Select the preset name above the panel. Choose a category, then a sound. The name and number beneath the waveform match the index on pages 15 and 16.')
entry(455,'USE THE PANEL','Click or tap a page button. The amber bar marks the active page. Drag knobs up or down. Select an arrow button repeatedly to cycle its choices. The moving line between the torches represents the combined audio output.')
tip(554,'LISTEN FOR THE DIFFERENCE','Bring Tone down to about 6 kHz and raise Chorus to 20%. Raise Reverb to 35%, then release the note. The echoing tail is easiest to hear after you lift the key.')
end()
def panel(j,title,sub,rows,extra,call):
 start(j+6,title,'CONTROLS');text(36,133,sub,'L',14,M)
 c.drawImage('ui%d.png'%j,36,H-150-126,468,126,mask='auto')
 text(36,297,'PANEL EXAMPLE   /   '+['06  CRYPT PAD','48  DUNGEON HARP','46  LUTE','62  BLACK MASS','54  VIELLE','65  WITCHLIGHT','60  THE PROCESSION'][j],'V',16,M)
 for k,(key,s) in enumerate(rows):
  y=327+k*55;rule(y-16);text(36,y+3,key,'V',21,A,width=111)
  if para(154,y+2,s,350,13.5,16.5)>y+53:print('row',pg,key)
 tip(540,extra,call);end()
panel(0,'HOME','Start here to change the color and depth of a sound.',[
('TONE','Sets the low-pass cutoff from 180 Hz to 15.5 kHz. Turn it down to soften a sharp or bright sample.'),
('CHORUS','Blends in a gently shifting copy of the sound. Raise it a little to thicken a single sustained note.'),
('DELAY','Brings up the echo. On FX, use Time to space the repeats and Feedback to control how long they last.'),
('REVERB','Sets the amount of room sound. The same dial appears on SPACE. Turn it up before comparing reverb types.')],'PLAY THE PANEL','The starting master volume is −6 dB to leave room for chords. The panel illustrations show example settings and sample traces. Dial numbers are approximate.')
panel(1,'ENV','Shape the start, body and ending of every note.',[
('ATTACK','1 ms to 3 s. A short attack keeps the pluck. A longer one fades a note in like a distant choir.'),
('DECAY','10 ms to 5 s. After the attack, the level falls toward Sustain over this time.'),
('SUSTAIN','0–100%. Sets the level held while the key is down. At 100%, there is no drop to hear during Decay.'),
('RELEASE','10 ms to 6 s. Sets the fade after you lift the key. Shorten it when quick passages blur together.')],'HEAR THE ENVELOPE','Turn Delay and Reverb down on HOME. Hold a note with Sustain at 35%, then drag Decay upward and play it again. A plucked sample can die away naturally even with Sustain at 100%.')
panel(2,'FX','Set the character of the drive and the timing of the effects.',[
('DRIVE','Cycle through Off, Ember and Burn. Ember adds a little grit. Burn pushes the sound harder. Start with the volume low.'),
('CHO RATE','0.1–4 Hz. Controls the speed of the chorus movement. Raise Chorus on HOME to hear the change.'),
('TIME','50–850 ms. Sets the time between echoes. At 60 BPM, 500 ms is an eighth note.'),
('FEEDBACK','0–68%. Feeds some of each echo back into the delay. Add a little for a few repeats or turn it up for a trail.')],'MATCH THE TEMPO','Delay time is in milliseconds. For an eighth-note echo, divide 30,000 by the project BPM. At 72 BPM, aim for about 417 ms. The ARP page follows host tempo automatically.')
panel(3,'SPACE','Select TYPE to cycle spaces. Each loads its own Size and Damp settings.',[
('HALL','82% Size  /  42% Damp. A broad tail for slow chords. Start here with Crypt Pad.'),
('ROOM','28% Size  /  65% Damp. A shorter, darker space that keeps a lute or harp close.'),
('SPRING','56% Size  /  32% Damp. A ringing, metallic response. Try short notes to bring out the spring sound.'),
('CATHEDRAL','98% Size  /  55% Damp. A longer Hall captured at maximum size. Leave a gap between chords.')],'WHAT CHANGES WHEN YOU CHANGE TYPE','Each space blends a fixed GHOULBOX reverb response with an adjustable tail. Size changes the tail’s scale. Damp softens its highs. Type resets both dials and keeps your Reverb amount.')
panel(4,'LFO','Add a repeating rise and fall in pitch or loudness.',[
('VIB RATE','0.1–10 Hz. Sets how fast the pitch moves. Try 4–5 Hz to give a bowed note a gentle quiver.'),
('VIBRATO','Up to 40 cents of pitch movement. A hundred cents equals one semitone. Try 5–10 cents first.'),
('TRM RATE','0.1–10 Hz. Sets the speed of the volume pulse. At 0.5 Hz, one rise and fall takes two seconds.'),
('TREMOLO','0–65%. Controls how deep the volume pulse is. Keep it low for a slow swell or raise it for a stronger rhythm.')],'TWO INDEPENDENT SINE WAVES','Both depths start at zero. Turn up Vibrato or Tremolo before adjusting its rate. For a drifting string sound, try 8 cents of vibrato at 4.5 Hz against a 12% tremolo at 0.5 Hz.')
panel(5,'ARP','Hold a chord and let the arpeggiator play its notes in sequence.',[
('ORDER','Choose Up, Down, Bounce or Random. Bounce reverses direction at each end. Return to Off to play chords.'),
('STEP','Choose 1/4, 1/8, 1/8T, 1/16, 1/16T or 1/32. T marks a triplet. In a host, the project sets the tempo.'),
('OCTAVES','Choose 1, 2 or 3. One uses the notes you hold. Two adds the next octave. Three adds one more.'),
('GATE','5–100% of a step. Lower values leave a gap between notes. A long envelope release can fill that gap.')],'TRY A PATTERN','Load 65 Witchlight. Set the project tempo to 72 BPM, then choose Bounce, 1/8, two octaves and 65% Gate. Hold D, F and A together. If the pattern smears, shorten Release on ENV.')
panel(6,'MIX','Presets 60–65 and 70–75 each have four MIX dials.',[
('FOUR DIALS','Each controls one named layer. The four sounds are fixed for that preset. Pages 13–14 list them in dial order.'),
('LEVEL','The readout is an approximate gain in dB. A value nearer zero is louder. Drag all the way down to silence a layer.'),
('MIN','The bottom of the dial covers a small range. MIN can still be faintly audible until you reach the lower stop.'),
('SHARED FX','The four layers share the other pages. Changing Tone, the envelope or the reverb affects the combined sound.')],'BUILD A CHORD BY EAR','On 60 The Procession, pull Monks and Wheel down. Hold D and A. Bring up Wheel until the low note feels steady, then slowly raise Monks until the choir just emerges behind the hurdy gurdy.')
start(13,'Nightfall Layers I','SOUND BANK')
text(36,136,'The four instruments appear in the same order as their MIX knobs.','L',14,M)
sets=json.load(open('originals.json'))
notes=['Start with the gurdy and fade the choir into a held fifth.','Let the harp attack stand out over a bed of wind and voices.','Lower Bell for a continuous organ drone between chords.','Bring the lute forward and use Torch as a faint background texture.','Play a low octave. Add the strings gradually to soften the brass.','Use short arpeggios to separate the two plucked layers.']
for j,(k,(title,parts,space,wet)) in enumerate(sets.items()):
 y=177+j*81;rule(y-22);text(36,y,k+'  '+title,'V',24,A);text(503,y-1,space.upper()+'  '+str(round(100*wet))+'%','V',18,M,'right')
 s=['Hurdy Gurdy  /  Crypt Pad  /  Monks  /  Drone Wheel','Dungeon Harp  /  Frozen  /  Glass Choir  /  Cave Wind','Cathedral  /  Crypt Choir  /  Low Drone  /  Bell','Lute  /  Vielle  /  Soft Flute  /  Torch','War Horn  /  Dirge Bass  /  Grim Brass  /  Dark Strings','Virginal  /  Chip Choir  /  Cloud Pad  /  Folk Harp'][j]
 text(36,y+21,s,'B',14);text(36,y+41,notes[j],'L',13,M)
end()
start(14,'Nightfall Layers II','SOUND BANK')
text(36,136,'Use the MIX knobs to balance the four sounds in each preset.','L',14,M)
sets=json.load(open('scenes.json'))
notes=[
'Play a low D, then answer it with a softer A above the drone.',
'Play short rolls. Raise Vielle to bring out a bowed note after each pick.',
'Alternate hard and soft picks. Let Wraith swell on the last long note.',
'Hold a minor chord and release it slowly. Lower Bell to soften the attack.',
'MIDI 36–47 plays drums alone. Use 48–127 for chords. Below 36 is silent.',
'Let the dulcimer ring over a low D. Bring in the flute as the notes fade.']
parts=['Gourd Banjo  /  Crypt Pad  /  Cave Wind  /  Low Drone','Hollow Banjo  /  Mountain Dulcimer  /  Vielle  /  Wind','Dusk Mandolin  /  Wraith  /  Frozen  /  Torch','Harmonium  /  Monks  /  Glass Choir  /  Bell','War Horn  /  Dark Strings  /  Crypt Choir  /  Tomb Drums','Mountain Dulcimer  /  Cloud Pad  /  Soft Flute  /  Gurdy Drone']
for j,(k,(title,voices,space,wet,*rest)) in enumerate(sets.items()):
 y=177+j*81;rule(y-22);text(36,y,k+'  '+title,'V',24,A);text(503,y-1,space.upper()+'  '+str(round(100*wet))+'%','V',18,M,'right')
 text(36,y+21,parts[j],'B',14);text(36,y+41,notes[j],'L',13,M)
end()
idx=json.load(open('index.json'))
for n,cols in [(15,[[0,1],[2,3,8,9]]),(16,[[4,7,10],[5,6]])]:
 start(n,'Preset index '+('I' if n==15 else 'II'),'SOUND BANK')
 text(36,135,'Select the preset name in Decent Sampler, then choose a category.','L',14,M)
 for a,ns in enumerate(cols):
  x=36+244*a;y=172
  for pos in ns:
   name=list(idx)[pos];rule(y-18,x,223);text(x,y,name,'B',15,A,width=222);y+=24
   for val in idx[name]:
    text(x,y,val[:2],'V',18,M);text(x+33,y,val[3:],'V',19,P,width=190);y+=(19 if a==0 else 17) if n==15 else 18
   y+=24
  print('index end',n,y-44)
 if n==15:text(36,648,'MIX   /   60–65 AND 70–75     •     SPLIT KEYS   /   SEE PAGE 14','V',17,M)
 end()
start(17,'Three starting patches','PLAYBOOK')
text(36,137,'Load a fresh preset for each idea. These are suggested settings.','L',14,M)
for j,(nm,sub,body) in enumerate([
('06   /   Crypt Pad','A slow swell','On HOME, bring Tone down to about 6 kHz and set Chorus to 20%. On SPACE, choose Hall and set Reverb to 35%. Turn Attack to roughly one third and Release to halfway. Hold D and A for four beats, then let the tail fade.'),
('48   /   Dungeon Harp','An answering echo','Set the project tempo to 60 BPM. Start with Delay at 25% on HOME. In FX, set Time near 500 ms and Feedback near 30%. Choose Room on SPACE and bring Reverb to 15%. Play one short note on each beat and let the echoes play between them.'),
('62   /   Black Mass','A choir under the organ','On MIX, turn Bell all the way down. Lower the organ until you hear Crypt Choir distinctly. Keep Cathedral selected on SPACE and start at 38% Reverb. Play D and A together, then move the upper note down to F while the low D holds.')]):
 y=184+j*160;rule(y-23);text(36,y,nm.upper(),'V',24,A);text(504,y,sub,'B',14,M,'right');para(36,y+27,body,468,14.5,21)
end()
start(18,'Drum kits','REFERENCE')
para(36,138,'Choose 58 Crypt Kit or 59 Tomb Drums under Drums. Both cover MIDI notes 35–81. Tomb Drums gives the same pattern a lower, longer sound.',468,14.5,20)
text(36,212,'EIGHT KEYS TO START WITH','V',21,A)
for j,(num,label) in enumerate([(36,'Kick'),(37,'Rim'),(38,'Snare'),(39,'Clap'),(42,'Closed hat'),(45,'Tom'),(46,'Open hat'),(56,'Bell')]):
 x=36+244*(j//4);y=246+28*(j%4)
 rule(y-19,x,224);text(x,y,str(num),'V',21,A);text(x+46,y,label,'B',14)
text(36,379,'ONE BAR   /   4 BEATS   /   8 EIGHTH NOTES','V',20,A)
for j,beat in enumerate(['1','&','2','&','3','&','4','&']):
 text(171+j*44,406,beat,'V',19,P if j%2==0 else M,'mid')
for j,(label,hits) in enumerate([('42  CLOSED HAT',[0,2,4,6,7]),('38  SNARE',[2,6]),('36  KICK',[0,3,4])]):
 y=416+j*32;text(36,y+18,label,'V',18,P)
 for i in range(8):
  x=151+i*44;box(x,y,40,24,'#31271F' if i%2==0 else '#211E1C')
  if i in hits:box(x+3,y+3,34,18,A)
tip(544,'PROGRAM THE AMBER STEPS','Turn ARP off. Set an eighth-note grid at 72 BPM and place a hit on each amber square. Loop the bar. Swap the final closed hat for note 46 to hear an open hat lead back into beat one.')
end()
start(19,'Dark Appalachia','SOUND BANK')
para(36,136,'Each modeled string sound cycles through three takes per picking strength. Play at MIDI velocities 1–79 for a soft pluck or 80–127 for a brighter attack. The takes also rotate in layered presets.',468,14,19)
entry(214,'66   HOLLOW BANJO','A sharp attack with a hollow ring. Pick out a low melody and slip a quieter high G between the beats to imitate a fifth string.')
entry(294,'67   GOURD BANJO','A low, woody plunk with a quick decay. Leave a beat of silence after each phrase so you can hear the Hall reverb trail off.')
entry(374,'68   MTN DULCIMER','Paired strings shimmer as they fade. Strike D and A together, then play a melody above them. Repeat the low notes as the sound dies away.')
entry(454,'69   DUSK MANDOLIN','A bright double strike with a short Spring tail. Alternate firm and soft sixteenth notes on the same key for a tremolo picking effect.')
tip(546,'TRY A HOLLOW BANJO ROLL','At 72 BPM, play eight even eighth notes. Use MIDI notes 50, 57, 62, 67, 65, 62, 57, 67. Accent the first and fifth notes. Play both high Gs (67) softly. On the repeat, drop the first D (50) to C (48).')
end()
start(20,'Troubleshooting','REFERENCE')
y=137
for k,s in [
('I can’t find Nightfall in the instrument list','Look for Decent Sampler in your host. Open the .dslibrary from inside the player. If the player is missing, check which plug-in formats your host accepts and rescan its instruments.'),
('The keys move but there’s no sound','Check the output device, track level and mute state. Try 06 Crypt Pad on the on-screen keys. If that works, check the MIDI input and track monitoring.'),
('The waveform looks flat','Listen before raising the volume. A quiet signal can look small. Compare Crypt Pad with The Procession. If both sound normal, a flat trace may be a display issue.'),
('An effect seems to do nothing','Raise the matching level on HOME. For LFO, turn up a depth. For SPACE, raise Reverb before comparing types. Lower Sustain to hear envelope Decay.'),
('Notes repeat or playback breaks up','Choose Off under ARP Order for ordinary chords. If playback crackles, try fewer notes, a shorter Release or a larger audio buffer. Each layered key can trigger four voices.')]:
 text(36,y,k,'B',15,A);y=para(36,y+20,s,468,13.5,17)+16
print('last',y)
rule(560);text(36,585,'RESOURCES AND CREDITS','V',20,A)
for x,w,s,u in [(36,150,'Get Decent Sampler','https://store.decentsamples.com/downloads/decent-sampler/versions'),(203,138,'Player support','https://www.decentsamples.com/qa/'),(355,150,'ghoulbox.messy.quest','https://ghoulbox.messy.quest')]:
 text(x,608,s,'B',13,P);url(x,590,w,24,u)
text(36,634,'GHOULBOX by Jason Persinger  /  MESSYQUEST     •     Based on Felucca by Leo Kuroshita','L',11,M)
text(36,652,'This edition covers Nightfall RC5. Decent Sampler is available separately from Decent Samples.','L',11,M)
end();c.save()
