import re,subprocess,json,os,html
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B=S+"/build"; TC=S+"/tc"
TS=re.compile(r'^\d+\.\d\d(-\d+\.\d\d)?$')
def parse(s):
    t=s.split(); out=[]; i=0
    while i<len(t):
        m=t[i]; a,_,e=m.partition('-'); a=float(a); e=float(e) if e else None; i+=1
        ws=[t[i]]; i+=1
        while i<len(t) and not TS.match(t[i]): ws.append(t[i]); i+=1
        out.append([" ".join(ws),a,e])
    for k,w in enumerate(out):
        nxt=out[k+1][1] if k+1<len(out) else (w[2] or w[1]+.6)
        w[2]=min(w[2] or nxt, nxt, w[1]+1.2)
    return out
VOFIX={"vs.":"vs","Southside":"South Side","Southside":"South Side","Frugal.":"Froogal.","Frugal":"Froogal","Nico":"Niko","Dr.":"Dr","Petty Reviews on":"Petty Reviews on"}
def fixvo(w):
    for k,v in VOFIX.items():
        w=re.sub(r'(?<![\w$])'+re.escape(k)+r'(?!\w)',v,w)
    return w
def ts(x): x=max(x,0); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
def fmt(t):
    t=t if '@' in t else t.upper()
    return re.sub(r'(\$[\d,]+|(?<![\w])\d+(\.\d+)?%?|10S)',r'{\\c&H3FD2FF&}\1{\\c&HFFFFFF&}',t)
HDR="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Inter Black,66,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,5,2,5,40,40,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
SRT=[]
def captions(words,off,dur,pos,path,base):
    ch=[];cur=[]
    for w in words:
        if w[1]>=dur: break
        cur.append(w)
        if len(cur)==3 or re.search(r'[.?!:,"]$',w[0]) or len(" ".join(x[0] for x in cur))>18: ch.append(cur);cur=[]
    if cur: ch.append(cur)
    L=[]
    for k,c in enumerate(ch):
        a=c[0][1]-off; e=c[-1][2]-off+0.35
        if k+1<len(ch): e=min(e,ch[k+1][0][1]-off)
        e=min(e,dur-off-0.02)
        txt=" ".join(x[0] for x in c)
        L.append(f"Dialogue: 0,{ts(a)},{ts(e)},Default,,0,0,0,,{{\\pos({pos[0]},{pos[1]})}}"+" ".join(fmt(x[0]) for x in c))
        SRT.append((base+a,base+e,txt))
    open(path,'w').write(HDR+"\n".join(L)+"\n")
def run(c): subprocess.run(c,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
# --- data
reels={}
cur=None
for line in open(S+"/reel_words.txt"):
    line=line.strip()
    if line.startswith('#'): cur=line[1:]
    elif line: reels[cur]=parse(line)
vo=json.load(open(S+"/vo_words.json"))
vow=[]
for l in vo: vow+=parse(l)
for w in vow: w[0]=fixvo(w[0])
CUTS=[(0,7.47),(7.48,32.05),(32.08,51.70),(51.72,65.62),(65.64,77.74),(77.76,92.32),(92.33,110.38),(110.39,127.88),(127.89,140.74),(140.76,156.45)]
CARDS=[("couples","d19-couples.png","Lucia vs Jason: 3 Couple Fits","@Byneneeeh3232 · @Sergio9690 · @Mic",None,"6.9 avg","MID"),
("watches","d20-watches.png","34 Free Watches vs a $1,159 One","as shown in SSP's Reel",None,"7.3","CLEAN"),
("lucia","d22-lucia.png","Lucia's $2,005 Matching Set","@HxA_RSHA31",None,"6.9","MID"),
("jason","d22-jason.png","Jason's $775 Leopard Swim Set","@igotaurabro",None,"6.4","MID"),
("rank","d23-rank.png","5 Fits, Ranked Blind","@Sunni_D_Luffy · @BiggieShmac · @liarasheart · @SamediBabe · @velvetterror",None,"7.0 avg","CLEAN"),
("items","d23-items.png","3 Items No Store Sells","as shown in SSP's Reel",None,"7.5","CLEAN"),
("racers","d24-racers.png","The $2,613 Red Racers","@bek103745","15.9/20","7.1","CLEAN"),
("free","d25-free.png","4 Free Fits No Store Sells","as shown in SSP's Reel",None,"7.3","CLEAN")]
CSS="""@font-face{font-family:IB;src:url(file:///usr/share/fonts/opentype/inter/Inter-BlackItalic.otf)}@font-face{font-family:IBo;src:url(file:///usr/share/fonts/opentype/inter/Inter-Bold.otf)}
body{margin:0;width:1920px;height:1080px;background:linear-gradient(160deg,#1a1036 0%,#5b1f6e 55%,#c23a6b 100%);font-family:IBo;color:#fff;overflow:hidden;position:relative}"""
def card_html(i,c):
    _,png,title,cred,og,me,badge=c
    bc="#3fd27a" if badge=="CLEAN" else "#ffb02e"
    ogl=f'<div class="r"><span class="k">OG</span><span class="v">{og}</span></div>' if og else '<div class="r"><span class="k">OG</span><span class="v s">not scored</span></div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
.h{{position:absolute;left:90px;top:70px;font-family:IB;font-size:64px;color:#FFD23F}}.n{{position:absolute;left:90px;top:160px;font-size:34px;color:#ddd}}
.t{{position:absolute;left:90px;top:250px;width:880px;font-family:IB;font-size:84px;line-height:1.05}}.cr{{position:absolute;left:90px;top:440px;width:880px;font-size:30px;line-height:1.3;color:#FFD23F}}
.box{{position:absolute;left:90px;top:570px;width:820px}}.r{{display:flex;align-items:baseline;gap:30px;margin-bottom:14px}}.k{{width:130px;font-family:IB;font-size:52px;color:#ccc}}.v{{font-family:IB;font-size:72px}}.s{{font-size:40px;color:#ccc;font-family:IBo}}
.b{{display:inline-block;margin-left:24px;padding:6px 22px;border-radius:14px;background:{bc};color:#111;font-family:IB;font-size:40px;vertical-align:middle}}
img{{position:absolute;right:70px;top:40px;height:1000px}}.p{{position:absolute;right:900px;top:40px;font-size:30px;color:#bbb}}</style></head><body>
<div class="h">SECOND OPINION 🧾</div><div class="n">GTA 6 fits · Week of Dec 25 · {i+1} of {len(CARDS)}</div><div class="t">{html.escape(title)}</div><div class="cr">{html.escape(cred)}</div>
<div class="box">{ogl}<div class="r"><span class="k">ME</span><span class="v">{me}/10</span><span class="b">{badge}</span></div></div>
<img src="file://{TC}/{png}"></body></html>"""
INTRO=f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
.w{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}.a{{font-family:IB;font-size:150px;color:#FFD23F}}.b{{font-family:IB;font-size:70px;margin-top:20px}}.c{{font-size:42px;color:#ddd;margin-top:30px}}</style></head><body><div class="w" style="padding-bottom:160px"><div class="a">SECOND OPINION 🧾</div><div class="b">8 GTA 6 fit reviews. My second opinion on all of them.</div><div class="c">Week of Dec 25</div></div></body></html>"""
OUTRO=f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
.w{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding-bottom:160px}}.a{{font-family:IB;font-size:130px;color:#FFD23F}}.b{{font-family:IB;font-size:80px;margin-top:10px}}.c{{font-size:48px;margin-top:50px}}.d{{font-size:48px;color:#FFD23F;margin-top:12px}}</style></head><body><div class="w"><div class="a">WHO GOT IT RIGHT?</div><div class="b">ME 🤝 OR OG 👑</div><div class="c">Drop YOUR score in the comments 👇 · Get your fit rated:</div><div class="d">DM @OGpettyreviews on Instagram</div></div></body></html>"""
pages=[(INTRO,"intro"),(OUTRO,"outro")]+[(card_html(i,c),f"card{i}") for i,c in enumerate(CARDS)]
args=[]
for h,n in pages:
    open(f"{B}/{n}.html","w").write(h); args+=[f"{B}/{n}.html",f"{B}/{n}.png"]
subprocess.run(["node",S+"/tools/frame.js"]+args,check=True)
ENC=["-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","192k","-ar","48000","-ac","2"]
segs=[];t=0.0
def still(png,a,b,name,ss=0.0):
    out=f"{B}/{name}.mp4"; d=b-a
    run(["ffmpeg","-y","-loop","1","-framerate","30","-i",png,"-ss",str(a),"-t",str(d),"-i",S+"/vo.mp3","-filter_complex",f"[0:v]scale=1920:1080,setsar=1,subtitles={B}/{name}.ass:fontsdir=/usr/share/fonts[v];[1:a]volume=5dB,alimiter=limit=0.95,apad,atrim=0:{d}[a]","-map","[v]","-map","[a]","-t",str(d)]+ENC+[out])
    return out
def vocap(a,b,name,pos):
    ws=[[w[0],w[1]-a,w[2]-a] for w in vow if a-0.01<=w[1]<b]
    captions(ws,0,b-a,pos,f"{B}/{name}.ass",t)
# intro
vocap(*CUTS[0],"intro",(960,930)); segs.append(still(f"{B}/intro.png",*CUTS[0],"intro")); t+=dur(segs[-1])
for i,c in enumerate(CARDS):
    rp=f"{S}/reels/{c[0]}.mp4"; d=dur(rp); name=f"reel{i}"
    captions(reels[c[0]],0,d,(960,985),f"{B}/{name}.ass",t)
    if not os.path.exists(f"{B}/{name}.mp4"): run(["ffmpeg","-y","-i",rp,"-filter_complex",f"[0:v]split[a][b];[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:3,eq=brightness=-0.25[bg];[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,setsar=1,subtitles={B}/{name}.ass:fontsdir=/usr/share/fonts[v];[0:a]aresample=48000[au]","-map","[v]","-map","[au]"]+ENC+[f"{B}/{name}.mp4"])
    segs.append(f"{B}/{name}.mp4"); t+=dur(segs[-1])
    a,b=CUTS[i+1]; vocap(a,b,f"card{i}",(500,985))
    segs.append(still(f"{B}/card{i}.png",a,b,f"card{i}")); t+=dur(segs[-1])
a,b=CUTS[-1]; vocap(a,b+0.01,"outro",(960,930)); segs.append(still(f"{B}/outro.png",a,b+1.5,"outro")); t+=dur(segs[-1])
open(f"{B}/list.txt","w").write("".join(f"file '{p}'\n" for p in segs))
run(["ffmpeg","-y","-f","concat","-safe","0","-i",f"{B}/list.txt","-c","copy","-movflags","+faststart",f"{B}/final.mp4"])
def st(x): return f"{int(x//3600):02d}:{int(x%3600//60):02d}:{int(x%60):02d},{int(round(x%1*1000))%1000:03d}"
open(f"{B}/final.srt","w").write("\n".join(f"{k+1}\n{st(a)} --> {st(b)}\n{x}\n" for k,(a,b,x) in enumerate(SRT)))
print("total",t,"captions",len(SRT))
