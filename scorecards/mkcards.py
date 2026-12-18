import html, re, subprocess, sys
tpl = open('scorecards/template.html').read()
head = tpl.split('<div class="card">')[0]
extra = '<style>.row .lab{max-width:560px}.sm{font-size:38px}.num{font-family:IB;color:#FFD23F;font-size:52px}.og{color:#bbb;font-size:30px;font-family:IBo;margin-left:14px}</style>'
def stars(n):
    return '<div class="stars">' + '★'*n + ('<span>'+'★'*(5-n)+'</span>' if n<5 else '') + '</div>'
def card(name, tag, rows, score, roast, ol='OVERALL', small=False):
    r = ''
    for lab, val in rows:
        right = stars(val) if isinstance(val, int) else f'<div class="num">{val}</div>'
        r += f'<div class="row{" sm" if small else ""}"><div class="lab">{lab}</div>{right}</div>'
    body = f'''<div class="card">
<div class="brand">PETTY REVIEWS WITH OG</div><div class="title">FIT CHECK</div>
<div class="tag">{tag}</div>{r}
<div class="overall"><div class="ol">{ol}</div><div class="score">{score}</div><div class="out">/10</div></div>
<div class="roast">"{html.escape(roast)}"</div>
<div class="foot">@pettyreviews-og · @OGpettyreviews</div></div></body></html>'''
    p = f'scorecards/out/{name}.html'
    open(p,'w').write(head.replace('</head>', extra+'</head>') + body)
    subprocess.run(['node','scorecards/shot.js', __import__('os').path.abspath(p), f'scorecards/out/{name}.png'], check=True)
card('1-lucia-6712', '"The Baddest" · @notrllysage',
     [('👙 Top', 4), ('👖 Bottoms', 5), ('💇 Hair + Makeup', 4), ('💎 Extras', 2)],
     '7', '$20 jeans carrying a $5,150 chain on their back.')
card('2-gemothy-805', 'Fit 2 · @gemothy',
     [('👕 Top', 4), ('👖 Bottoms', 4), ('👟 Shoes', 2), ('💎 Extras', 3)],
     '7.5', 'The $31 shoes walked in from a different fit.')
card('3-top-fits', 'Top Fits · Second Opinion',
     [('🤠 Saddle Stalker <span class="og">OG: 6</span>', '7'), ('🎭 Bank Robber <span class="og">OG: 7</span>', '6'),
      ('⛓️ Sky High <span class="og">OG: 8</span>', '8'), ('📼 The Notebook <span class="og">OG: 10</span>', '9')],
     '7.5', "10s don't need a co-star.", ol='AVERAGE', small=True)
card('4-legends', 'Legends Edition',
     [('🤠 Arthur · @Mariano4573', '7'), ('🧥 Niko · @Kratos476fame', '6'), ('💚 CJ · @kvviks', '9')],
     '7.3', 'One store, one trip, all green. Grove Street did that.', ol='AVERAGE', small=True)
