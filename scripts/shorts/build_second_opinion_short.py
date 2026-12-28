# usage: copy next to shorts.json, vo_words.json, vo-<name>.mp3 and frame9x16.js, then: python3 build_second_opinion_short.py
# shorts.json fields: name, reel, card, hook (s), cta_word, sub, foot, cta_a, cta_b; optional hook_y (default 960), fix {old: new}
import json,re,subprocess,os,html
D=os.path.dirname(os.path.abspath(__file__)); B=D+"/b"
CFG=json.load(open(D+"/shorts.json")); W=json.load(open(D+"/vo_words.json"))
TS=re.compile(r'^\d+\.\d\d(-\d+\.\d\d)?$')
def parse(s):
    t=s.split(); out=[]; i=0
    while i<len(t):
        a,_,e=t[i].partition('-'); a=float(a); e=float(e) if e else None; i+=1
        ws=[t[i]]; i+=1
        while i<len(t) and not TS.match(t[i]): ws.append(t[i]); i+=1
        out.append([" ".join(ws),a,e])
    for k,w in enumerate(out):
        nxt=out[k+1][1] if k+1<len(out) else (w[2] or w[1]+.6)
        w[2]=min(w[2] or nxt,nxt,w[1]+1.2)
    return out
CSS="""@font-face{font-family:IB;src:url(file:///usr/share/fonts/opentype/inter/Inter-BlackItalic.otf)}@font-face{font-family:IBo;src:url(file:///usr/share/fonts/opentype/inter/Inter-Bold.otf)}
body{margin:0;width:1080px;height:1920px;background:linear-gradient(160deg,#1a1036 0%,#5b1f6e 55%,#c23a6b 100%);font-family:IBo;color:#fff;position:relative;overflow:hidden}"""
def bg(sub,foot):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.h{{position:absolute;top:70px;width:100%;text-align:center;font-family:IB;font-size:76px;color:#FFD23F}}.s{{position:absolute;top:170px;width:100%;text-align:center;font-size:36px}}.f{{position:absolute;bottom:40px;width:100%;text-align:center;font-size:26px;color:#ddd}}</style></head><body><div class="h">SECOND OPINION 🧾</div><div class="s">{html.escape(sub)}</div><div class="f">{html.escape(foot)}</div></body></html>"""
def cta(a,b):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.w{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding-bottom:300px}}.a{{font-family:IB;font-size:110px;color:#FFD23F;line-height:1.05;padding:0 40px}}.b{{font-family:IB;font-size:80px;margin-top:30px}}.c{{font-size:50px;margin-top:110px}}.d{{font-size:50px;color:#FFD23F;margin-top:14px}}.e{{font-size:38px;color:#ddd;margin-top:20px}}</style></head><body><div class="w"><div class="a">{a}</div><div class="b">{b}</div><div class="c">Drop YOUR pick in the comments 👇</div><div class="c" style="margin-top:40px">Get your fit rated:</div><div class="d">DM @OGpettyreviews</div><div class="e">YouTube: @pettyreviews-og</div></div></body></html>"""
def ts(x): x=max(x,0); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
def st(x): return f"{int(x//3600):02d}:{int(x%3600//60):02d}:{int(x%60):02d},{int(round(x%1*1000))%1000:03d}"
def fmt(t):
    t=t if '@' in t else t.upper()
    return re.sub(r'(\$[\d,]+|(?<![\w])\d+(\.\d+)?%?)',r'{\\c&H3FD2FF&}\1{\\c&HFFFFFF&}',t)
HDR="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Inter Black,84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,6,2,5,40,40,0,1
Style: Hook,Inter Black,80,&H00FFFFFF,&H00FFFFFF,&H40000000,&H40000000,0,0,0,0,100,100,0,0,3,16,0,5,40,40,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def run(c): subprocess.run(c,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
pages=[]
for c in CFG:
    n=c["name"]
    open(f"{B}/{n}-bg.html","w").write(bg(c["sub"],c["foot"])); open(f"{B}/{n}-cta.html","w").write(cta(c["cta_a"],c["cta_b"]))
    pages+=[f"{B}/{n}-bg.html",f"{B}/{n}-bg.png",f"{B}/{n}-cta.html",f"{B}/{n}-cta.png"]
subprocess.run(["node",D+"/frame9x16.js"]+pages,check=True)
for c in CFG:
    n=c["name"]; ws=parse(W[n])
    for w in ws:
        for k,v in c.get("fix",{}).items(): w[0]=w[0].replace(k,v)
    end=ws[-1][2]+0.6
    ctaT=next(w[1] for w in ws if w[0].startswith(c["cta_word"]) and w[1]>end-8)-0.1
    H=c["hook"]
    ch=[];cur=[]
    for w in ws:
        cur.append(w)
        if len(cur)==3 or re.search(r'[.?!:,]$',w[0]) or len(" ".join(x[0] for x in cur))>16: ch.append(cur);cur=[]
    if cur: ch.append(cur)
    L=[];SR=[]
    for k,cc in enumerate(ch):
        a=cc[0][1]; e=cc[-1][2]+0.35
        if k+1<len(ch): e=min(e,ch[k+1][0][1])
        e=min(e,end); txt=" ".join(x[0] for x in cc)
        if a<H: e=min(e,H)
        sty,y=("Hook",c.get("hook_y",960)) if a<H else ("Default",1660)
        L.append(f"Dialogue: 0,{ts(a)},{ts(e)},{sty},,0,0,0,,{{\\pos(540,{y})}}"+" ".join(fmt(x[0]) for x in cc))
        SR.append(f"{k+1}\n{st(a)} --> {st(e)}\n{txt}\n")
    open(f"{B}/{n}.ass","w").write(HDR+"\n".join(L)+"\n"); open(f"{B}/{n}.srt","w").write("\n".join(SR))
    fc=(f"[0:v]trim=0:{H},setpts=PTS-STARTPTS,scale=1080:1920,setsar=1,fps=30[hk];"
        f"[2:v]scale=1000:-1[c2];[1:v][c2]overlay=40:250[cd];[cd]trim=0:{ctaT-H},setpts=PTS-STARTPTS,fps=30[cv];"
        f"[3:v]trim=0:{end-ctaT},setpts=PTS-STARTPTS,fps=30[ct];"
        f"[hk][cv][ct]concat=n=3:v=1:a=0,subtitles={B}/{n}.ass:fontsdir=/usr/share/fonts[v];"
        f"[4:a]volume=3dB,alimiter=limit=0.95,apad,atrim=0:{end}[a]")
    run(["ffmpeg","-y","-i",c["reel"],"-loop","1","-framerate","30","-i",f"{B}/{n}-bg.png",
         "-loop","1","-framerate","30","-i",c["card"],"-loop","1","-framerate","30","-i",f"{B}/{n}-cta.png",
         "-i",f"{D}/vo-{n}.mp3","-filter_complex",fc,"-map","[v]","-map","[a]","-t",str(end),
         "-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",f"{B}/{n}.mp4"])
    print(n,round(end,1),"cta at",round(ctaT,1))
