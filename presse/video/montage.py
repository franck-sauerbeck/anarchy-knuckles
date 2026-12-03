import subprocess, os, json
S='/tmp/claude-0/-home-user/9c2ceff6-22a3-5461-b2e4-9c80adaa45f6/scratchpad'; B=S+'/ba'; O=S+'/seg'; os.makedirs(O,exist_ok=True)
R='/home/user/bash_shell_script/ANARCHY KNUCKLES'
F='/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf'
LOGO='/home/user/anarchy-knuckles/presse/jaquette/logos/tutyfruty-neogeo/tutyfruty-256x96.png'
JAQ='/home/user/anarchy-knuckles/presse/jaquette/haute-resolution/face-avant.png'
def run(a): subprocess.run(a,check=True)
def txt(t,y='h-150',size=64,col='0xFFCE32',start=0.2,dur=None,x='(w-text_w)/2'):
    t=t.replace(':','\\:').replace("'","\u2019")
    en=f":enable='gte(t,{start})'" if dur is None else f":enable='between(t,{start},{start+dur})'"
    return f"drawtext=fontfile={F}:text='{t}':fontsize={size}:fontcolor={col}:borderw=6:bordercolor=0x120A14:x={x}:y={y}{en}"
GAME="scale=-2:720:flags=neighbor,pad=1280:720:(ow-iw)/2:0:color=0x120A14"
def seg(i,src,ss,d,texts=(),fade=True,masque=False):
    vf=GAME+(',drawbox=x=0:y=455:w=iw:h=170:color=0x120A14@1:t=fill' if masque else '')
    for tt in texts: vf+=','+txt(*tt) if isinstance(tt,tuple) else ','+txt(tt)
    if fade: vf+=f",fade=in:st=0:d=0.1,fade=out:st={d-0.1}:d=0.1"
    run(['ffmpeg','-loglevel','error','-y','-ss',str(ss),'-i',src,'-t',str(d),'-vf',vf,'-r','30','-an','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',f'{O}/{i:02d}.mp4'])
def still(i,img,d,flt,texts=()):
    vf=flt
    for tt in texts: vf+=','+txt(*tt)
    vf+=f",fade=in:st=0:d=0.6,fade=out:st={d-0.4}:d=0.4"
    run(['ffmpeg','-loglevel','error','-y','-loop','1','-i',img,'-t',str(d),'-vf',vf,'-r','30','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',f'{O}/{i:02d}.mp4'])
# 1 logo
still(1,LOGO,3.5,"scale=768:288:flags=neighbor,pad=1280:720:(ow-iw)/2:(oh-ih)/2-40:color=0x120A14",[("PRESENTS","h-200",44,'0xFFFFFF',0.8)])
seg(2,B+'/intro.mp4',2.0,5.5,[("PORT DIABLO - SUMMER 1988",'h-120',56,'0xFFCE32',0.4)])
seg(3,B+'/intro.mp4',10.5,5.0,[("THE CROWN WANTS THE HARBOR",'h-90',52,'0xFF5035',0.3)],masque=True)
seg(4,B+'/bar.mp4',0.3,4.5,[("ONE BAR STILL STANDS",'h-120',56,'0xFFCE32',0.3)])
seg(5,B+'/select.mp4',1.0,3.5,[("BRODY  &  DUKE",'h-120',60,'0x43C8FF',0.3)])
cuts=[('bar',9),('metro',5),('la',4.5),('casino',2),('redhalo',6),('casse',5)]
names=['STAGE 1  VELVET & CHROME','STAGE 2  LAST TRAIN','STAGE 3  LOS ANGELES','STAGE 4  DOUBLE OR NOTHING','STAGE 5  RED VELVET','STAGE 6  SCRAP & CHROME']
for k,((n,t),nm) in enumerate(zip(cuts,names)):
    seg(10+k,B+f'/{n}.mp4',t,1.4,[(nm,'h-110',46,'0xFFFFFF',0.0)],fade=False)
seg(20,B+'/arme.mp4',3.0,6.1,[("SMASH IT. GRAB IT. USE IT.",'h-120',56,'0xFFCE32',0.3)])
seg(21,B+'/moto.mp4',20.0,4.5,[("STEAL A HARLEY",'h-120',60,'0xFF5035',0.3)])
seg(22,B+'/raven.mp4',2.0,5.0,[("2 PLAYERS  -  NO CONTINUES",'h-120',54,'0xFFCE32',0.3)])
seg(23,B+'/intro.mp4',21.5,6.0,[])
X="640+(640-text_w)/2"
still(24,JAQ,8.4,"scale=-2:720,pad=1280:720:80:0:color=0x120A14",
      [("A NEW NEO GEO GAME",'180',50,'0xFFFFFF',0.6,None,X),("PLAY FREE NOW",'260',72,'0xFFCE32',1.0,None,X),
       ("tutyfruty.itch.io/anarchy-knuckles",'370',30,'0x43C8FF',1.4,None,X),
       ("1-2 PLAYERS  -  6 STAGES",'470',36,'0xFF5035',1.8,None,X),("© 2026 TUTYFRUTY",'600',34,'0xFFFFFF',2.2,None,X)])
segs=sorted(f for f in os.listdir(O) if f.endswith('.mp4'))
open(O+'/liste.txt','w').write(''.join(f"file '{O}/{f}'\n" for f in segs))
run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',O+'/liste.txt','-c','copy',S+'/video_muette.mp4'])
print(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',S+'/video_muette.mp4']).decode())
