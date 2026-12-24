"""Builds the front page of the .dev site from the map's own data, so its figures cannot drift from the map.
Usage: python tools/build_dev_site.py <docs folder> <output folder> [video address]. tools/build_all.py runs it for you."""
import html,json,math,os,re,sys
DOCS,OUT=sys.argv[1],sys.argv[2];VIDEO=sys.argv[3] if len(sys.argv)>3 else ''
d=json.load(open(os.path.join(DOCS,'data.json'),encoding='utf-8'));by={n['id']:n for n in d['nodes']};H={h['when']:h for h in d['history']}
esc=html.escape;REPO='https://github.com/winner10to1/ai-money-map'
host=lambda u:re.sub(r'^www\.','',u.split('/')[2])
def src(us):
    seen={};out=[]
    for u in us:
        h=host(u);seen[h]=seen.get(h,0)+1;out.append(f'<a href="{esc(u)}" target="_blank" rel="noopener">{esc(h)}{f" ({seen[h]})" if seen[h]>1 else ""}</a>')
    return '<p class="s">Source: '+', '.join(out)+'</p>'
def cards(ids):
    for i in ids: assert i in by,i
    return '<p class="on">On the map: '+', '.join(f'<a href="map/#{i}">{esc(re.sub(r" [(].*","",by[i]["name"]))}</a>' for i in ids)+'</p>'
def fact(i,q):
    f=[x for x in by[i]['facts'] if q in x['t']];assert len(f)==1,(i,q,len(f));return f[0]['s']
def edge(a,b,q):
    e=[x for x in d['edges'] if x['from']==a and x['to']==b and q in x['label']];assert len(e)==1,(a,b,q,len(e));return e[0]['s']
def cheque(when,usd,amt=None,ids=None):
    h=H[when];k=(math.log10(usd)-math.log10(7500))/(math.log10(9.009e11)-math.log10(7500))
    return f'<li style="--k:{max(0,k):.2f}"><i class="pin"></i><p class="d">{esc(h["when"])}</p><p class="a">{esc((amt or h["amt"]).split(" ",1)[0])}{"<small>"+esc((amt or h["amt"]).split(" ",1)[1])+"</small>" if " " in (amt or h["amt"]) else ""}</p><h4>{esc(h["title"])}</h4><p>{esc(h["t"])}</p>{src(h["s"])}{cards(ids if ids is not None else h["ids"][:4]) if (ids or h["ids"]) else ""}</li>'
ERAS=[('First it was grants and governments',[('1955',7500),('1963',2.2e6),('1987',5e7,'48.3% of a chip factory'),('1993',4e4)]),
 ('Then the tech companies bought in',[('Dec 2012',4.4e7),('Jan 2014',6.5e8),('Dec 2015',1e9),('Mar–July 2019',1e9),('Apr 2022',5e8)]),
 ('Then everybody paid',[('Jan 2023',1.3e10),('Jan 2025',5e11,'$500B planned'),('Aug 2025',8.9e9),('Nov 2026',9.35e10),('Dec 2026',9.009e11,'$900.9B promised')])]
STORY=''.join(f'<li class="era"><h3>{esc(t)}</h3></li>'+''.join(cheque(*x) for x in L) for t,L in ERAS)
CW='https://content.edgar-online.com/ExternalLink/EDGAR/0001769628-26-000191.html?dest=crwv-20260422_htm&hash=758fee42aa6d59865255dde1d2032f29e90b7020f0ac5c0cd1bd3633cc1e6110'
assert edge('michael-intrator','coreweave','38.7%')==CW
V=[('SpaceX, which owns xAI','Elon Musk',84,'about 84%',edge('elon-musk','spacex','voting power'),'spacex'),
 ('CoreWeave','three co-founders',73.6,'73.6%',CW,'coreweave'),
 ('Anthropic','seven co-founders',61.3,'61.3%',fact('dario-amodei','seven co-founders control 61.3%'),'anthropic'),
 ('Meta','Mark Zuckerberg',60.8,'60.8%',edge('mark-zuckerberg','meta','60.8%'),'meta'),
 ('Baidu','Robin Li',59.9,'59.9%',edge('robin-li','baidu','59.9%'),'baidu'),
 ('Alphabet, which owns Google','Larry Page and Sergey Brin',52.7,'52.7%',edge('larry-page','alphabet','27.4%'),'alphabet'),
 ('Oracle','Larry Ellison',38.2,'38.2%',fact('larry-ellison','38.2%'),'oracle'),
 ('SoftBank','Masayoshi Son',32.7,'32.7%',edge('masayoshi-son','softbank','32.67%'),'softbank'),
 ('Amazon','Jeff Bezos',8.8,'8.8%',edge('jeff-bezos','amazon','8.8%'),'amazon'),
 ('Nvidia','Jensen Huang',3.58,'3.6%',edge('jensen-huang','nvidia','3.58%'),'nvidia')]
VOTES=''.join(f'<li><p><a href="map/#{i}">{esc(c)}</a><span>{esc(w)}</span></p><div class="bar"><i style="width:{p}%">{f"<b>{t}</b>" if p>70 else ""}</i>{"" if p>70 else f"<b>{t}</b>"}</div><a class="src" href="{esc(u)}" target="_blank" rel="noopener">{esc(host(u))}</a></li>' for c,w,p,t,u,i in V)
PLACES=[('Taiwan','makes the chips',f'TSMC sold $46.7B in the three months to September 2026. High-performance computing, which includes AI, was 68% of that. Taiwan’s government still owns 6.38% of it. Nvidia’s Jensen Huang said in May 2026 that Nvidia spends about $100B a year in Taiwan.',[fact('tsmc','Q3 2026 revenue US$46.72B'),fact('taiwan-ndf','6.38%'),fact('nvidia','Jensen Huang, 27 May 2026')],['tsmc','taiwan-ndf','taiwan-government']),
 ('China','pays for its own supply','China’s third state chip fund was registered in 2024 with 344bn yuan, about $51B, from 19 state shareholders. Six big state banks committed a third of it. That is a promise of capital, not money already spent.',[fact('china-big-fund-iii','Registered May 2024'),fact('china-big-fund-iii','Six big state banks')],['china-big-fund-iii','china-government','deepseek']),
 ('The Gulf','buys into every side','Abu Dhabi’s MGX closed a $49B AI fund in July 2026. It has money in OpenAI, Anthropic and xAI at the same time. How much it put into each is not public.',[fact('mgx','Closed Fund I at $49B')],['mgx','mubadala','g42'])]
WHERE=''.join(f'<li><i class="pin"></i><h3>{esc(a)} <small>{esc(b)}</small></h3><p>{esc(t)}</p>{src(dict.fromkeys(s))}{cards(i)}</li>' for a,b,t,s,i in PLACES)
rsi=open(os.path.join(DOCS,'rsi','index.html'),encoding='utf-8').read()
DR=re.findall(r'<div class="n">(\d)</div><h3>(.*?)</h3><p>(.*?)</p>',rsi);assert len(DR)==7
RSI=''.join(f'<li><b>{t}</b> {p}</li>' for _,t,p in DR)
def slip(t,big,text,srcs,ids): return f'<li><i class="pin"></i><h3>{esc(t)}</h3><p class="a">{esc(big)}</p><p>{esc(text)}</p>{src(dict.fromkeys(srcs))}{cards(ids)}</li>'
YOU=''.join([
 slip('Your pension','$578B or more','US public pension funds had at least this much in AI-related companies in June 2026. Ontario’s teachers own part of Anthropic.',[fact('us-public-pensions','Held between $578.1B'),edge('you','otpp','Ontario teachers')],['us-public-pensions','otpp','vanguard']),
 slip('The ads you see','98 cents in a dollar','That is how much of Meta’s sales came from ads from July to September 2026: $63.1B in all. In the same three months it put $34.9B into buildings and equipment. Free ChatGPT shows ads now too, in six countries.',[edge('you','meta','98%'),fact('openai','Shows ads')],['meta','openai','alphabet']),
 slip('Your taxes','$3.2B','Texas alone gives up this much sales tax on data centres over two years. Washington turned $8.9B of chip grants into Intel shares.',[fact('us-states','Texas will give up'),edge('you','us-government','Federal taxes')],['us-states','us-government','intel']),
 slip('Your power bill','$29.4B','What data centres add to the capacity charges on the biggest US grid over four yearly auctions, by its monitor’s count. All its customers pay those.',[fact('pjm','Its independent monitor')],['pjm','constellation','vistra']),
 slip('Your subscription','1 in 12','That is how many ChatGPT users pay. OpenAI still made an operating loss of about $13.5B from July to September 2026.',[fact('you','About 1 in 12'),fact('openai','operating loss $13.5B')],['openai'])])
O=[n for n in d['nodes'] if n.get('ppl',{}).get('n') is not None]
TOT=sum(n['ppl']['n'] for n in O if n['ppl']['g'] in('tech','money','chip','cloud','lab') and 'in' not in n['ppl']);LAB=sum(n['ppl']['n'] for n in O if n['ppl']['g']=='lab')
assert 15.5e6<TOT<16.5e6 and 44500<LAB<45500,(TOT,LAB)
FUN='<ul class="fun"><li><b>16 million</b><span>people work at the companies and funds on the map. Most of them have nothing to do with AI.</span></li><li><b>45,000</b><span>work at the AI labs and start-ups.</span></li><li><b>15</b><span>are the founders who can outvote everyone else at six of the ten companies below.</span></li></ul><p class="half"><a href="map/#people">See every headcount, with its source</a></p>'
film=f'<section class="band film" id="film"><div class="in"><h2>The film</h2><p>The same story in ten minutes, told by a paper detective. The voice is made by a computer, and Claude, an AI made by Anthropic, wrote the script.</p><video controls preload="metadata" poster="img/video.jpg" src="{esc(VIDEO)}"><track kind="captions" srclang="en" label="English" src="img/film.vtt"></video></div></section>' if VIDEO else ''
FNAV,FGO=('<a href="#film">The film</a>','<a class="b" href="#film">Watch the film</a>') if VIDEO else ('','')
page=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Who pays for AI?</title>
<meta name="description" content="Seventy years of AI money, from a $7,500 grant to promises of about $900 billion: who pays, who decides, and what drives AI that improves itself. Every figure links to its source.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<!--share-->
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath d='M4 27 16 9l12 14' fill='none' stroke='%23f3efe6' stroke-width='2.5'/%3E%3Ccircle cx='16' cy='10' r='7' fill='%23e0353c'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo+Narrow:wght@500;700&family=Courier+Prime:wght@700&family=Permanent+Marker&display=swap">
<style>
:root{{color-scheme:dark;--bg:#1d1b1b;--ink:#f3efe6;--dim:#b8b0a4;--paper:#f6f3ec;--red:#e0353c;--line:#443d3a}}
*{{box-sizing:border-box;min-width:0}}html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--bg);color:var(--ink);font:18px/1.5 "Archivo Narrow",Arial Narrow,Arial,sans-serif;overflow-x:clip}}
a{{color:#ff9c96}}:focus-visible{{outline:3px solid #ffd9a0;outline-offset:2px}}p{{margin:8px 0;max-width:66ch}}
.in{{width:min(1120px,100% - 32px);margin:0 auto}}.band{{padding:clamp(40px,6vw,84px) 0}}
header{{background:#141212}}header .in{{display:flex;flex-wrap:wrap;align-items:center;gap:0 6px;padding:6px 0}}
header b{{font:400 21px "Permanent Marker",cursive;margin-right:auto}}nav{{display:flex;flex-wrap:wrap;margin:0 -11px}}header a{{color:inherit;text-decoration:none;padding:0 11px;min-height:44px;display:flex;align-items:center;border-radius:3px}}header a:hover{{background:#3a3331}}
h1,h2{{font:400 clamp(44px,9vw,104px)/.98 "Permanent Marker",cursive;margin:0;text-wrap:balance}}h2{{font-size:clamp(31px,5vw,52px);line-height:1.05;margin-bottom:12px}}
.hero{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(24px,4vw,56px);align-items:center;padding:clamp(28px,5vw,70px) 0}}
.hero p{{font-size:21px;margin:18px 0 0}}.go{{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}}
.b{{display:inline-flex;align-items:center;min-height:48px;padding:0 20px;border-radius:3px;border:1px solid #8a8177;color:inherit;text-decoration:none;font-weight:700}}.b:hover{{background:#3a3331}}.b.p{{background:#c9252d;border-color:#c9252d;color:#fff}}.b.p:hover{{background:#a81b22}}
.photo{{display:block;position:relative;background:var(--paper);padding:12px 12px 14px;transform:rotate(1.2deg);box-shadow:7px 9px 0 #0d0b0b;color:#1c1918;text-decoration:none}}.photo img{{display:block;width:100%;height:auto}}.photo span{{display:block;margin-top:10px;font-size:16px;line-height:1.35}}
.pin{{position:absolute;top:-9px;left:50%;width:18px;height:18px;margin-left:-9px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ff8f8f,var(--red) 45%,#8f1118);box-shadow:3px 5px 3px #0008;z-index:2}}
#story ol{{list-style:none;margin:34px 0 0;padding:0;position:relative}}#story svg{{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}}
#story li{{position:relative;width:min(100%,650px);margin:0 0 54px}}#story li:not(.era){{background:var(--paper);color:#1c1918;padding:20px 22px 16px;box-shadow:5px 7px 0 #0d0b0b;transform:rotate(-.5deg)}}#story li:nth-child(even):not(.era){{margin-left:auto;transform:rotate(.6deg)}}
#story .era{{width:100%;margin:70px 0 44px}}#story .era:first-of-type{{margin-top:0}}.era h3{{display:inline-block;background:#dccfa4;color:#1c1918;font:400 clamp(21px,3.2vw,30px)/1.2 "Permanent Marker",cursive;margin:0;padding:6px 16px;transform:rotate(-1.2deg)}}
.d{{font-weight:700;color:#5d554e;margin:0}}.a{{font:700 calc(27px + var(--k)*clamp(26px,8.4vw,94px))/1 "Courier Prime",monospace;color:#b3141c;margin:2px 0 6px;letter-spacing:-.04em;overflow-wrap:anywhere}}.a small{{font:700 20px/1 "Archivo Narrow",Arial,sans-serif;letter-spacing:0;margin-left:10px;white-space:nowrap}}h4{{font-size:23px;line-height:1.15;margin:0}}
li a{{color:#a5131b}}.s,.on{{font-size:15px;margin:6px 0 0;color:#5d554e}}
.votes{{background:var(--paper);color:#1c1918}}.votes a{{color:#a5131b}}.votes ul{{list-style:none;margin:26px 0 0;padding:0}}.fun{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px 36px}}.fun b{{display:block;font:700 clamp(38px,5.6vw,70px)/1 "Courier Prime",monospace;letter-spacing:-.05em;color:#b3141c}}.votes .fun span{{color:#1c1918;font-size:18px;line-height:1.35;margin-top:6px}}.vt li{{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr) 150px;gap:4px 20px;align-items:center;padding:9px 0;border-top:1px solid #d5cfc2}}.vt li p{{margin:0;line-height:1.25}}.vt li p a{{font-weight:700;font-size:19px;color:#1c1918}}.votes span{{display:block;color:#5d554e;font-size:16px}}
.bar{{display:flex;align-items:center;gap:10px;height:32px;background:linear-gradient(90deg,#0000 calc(50% - 1px),#8a8177 calc(50% - 1px),#8a8177 calc(50% + 1px),#0000 0)}}.bar i{{display:block;height:26px;background:#b3141c}}.bar b{{font:700 19px "Courier Prime",monospace;background:var(--paper);padding:0 4px;white-space:nowrap}}.bar i b{{float:right;background:none;color:#fff;font-style:normal;line-height:28px;padding:0 9px}}.src{{font-size:15px;overflow-wrap:anywhere}}
.half{{margin:14px 0 0;color:#5d554e;font-size:16px}}
.you ul{{list-style:none;padding:0;margin:44px 0 0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px 28px;position:relative}}.you svg{{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:0}}.you li{{position:relative;z-index:1;background:var(--paper);color:#1c1918;padding:22px 20px 16px;box-shadow:5px 7px 0 #0d0b0b}}.you li:nth-child(odd){{transform:rotate(-.7deg)}}.you li:nth-child(even){{transform:rotate(.6deg)}}.you h3{{margin:0;font-size:21px;line-height:1.2}}.you .a{{font:700 clamp(25px,2.6vw,31px)/1.1 "Courier Prime",monospace}}.you .me{{background:#cf2830;color:#fff;display:flex;flex-direction:column;justify-content:center}}.me b{{font:400 clamp(76px,9vw,124px)/.9 "Permanent Marker",cursive}}
.where ul{{list-style:none;padding:0;margin:40px 0 0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:26px}}.where li{{position:relative;background:var(--paper);color:#1c1918;padding:22px 20px 16px;box-shadow:5px 7px 0 #0d0b0b}}.where h3{{font:400 31px/1 "Permanent Marker",cursive;margin:0}}.where small{{display:block;font:700 19px/1.3 "Archivo Narrow",Arial,sans-serif;color:#b3141c;margin-top:4px}}
.rsi{{background:#141212}}.rsi ol{{columns:2;column-gap:48px;padding-left:26px;margin:24px 0}}.rsi li{{break-inside:avoid;margin:0 0 14px}}.rsi li b{{display:block;font-size:20px}}
video{{width:100%;aspect-ratio:16/9;background:#000;display:block}}
footer{{background:#141212;color:var(--dim);padding:26px 0 40px;font-size:16px}}
.band ul.plain{{padding-left:22px;max-width:70ch}}.plain li{{margin:0 0 8px}}
@media(max-width:820px){{body{{font-size:17px}}.hero,.where ul,.you ul{{grid-template-columns:minmax(0,1fr)}}.rsi ol{{columns:1}}.vt li{{grid-template-columns:minmax(0,1fr)}}.fun{{grid-template-columns:minmax(0,1fr)}}.src{{margin-top:-2px}}#story li{{margin-bottom:46px}}header b{{width:100%;margin-top:6px}}}}
@media(prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
</style>
</head>
<body>
<header><div class="in"><b>Who pays for AI?</b><nav>{FNAV}<a href="#you">Where you come in</a><a href="#story">The story</a><a href="#votes">Who decides</a><a href="rsi/">Self-improving AI</a><a href="map/">The map</a><a href="{REPO}">GitHub</a></nav></div></header>
<main>
<div class="in hero"><div><h1>Who pays for AI?</h1><p>ChatGPT is free for most people. Somebody still pays for every answer. This is who, how much, and who decides: from a $7,500 grant in 1955 to about $900 billion promised by one company, Anthropic, in 2026.</p><div class="go"><a class="b p" href="map/">Open the map</a>{FGO}<a class="b" href="#story">Read the story</a></div></div>
<a class="photo" href="map/"><i class="pin"></i><img src="img/board.jpg" width="1600" height="895" alt="A dark pinboard of several hundred paper cards joined by red string, sorted into governments, funders, AI labs, big tech, banks, chip makers, Taiwan and China."><span>The map has {len(d["nodes"])} people, companies, funds and governments, joined by {len(d["edges"]):,} strings. Tap any of them to see the figures and where they come from.</span></a></div>
{film}
<section class="band you" id="you"><div class="in"><h2>The short answer: partly, you do</h2><p>Most people who use ChatGPT pay nothing, and the company behind it loses money. Big tech, banks, funds and governments fill the gap. But some of their money came from ordinary people first.</p><ul><li class="me"><i class="pin"></i><b>You</b><p>Not every string here will be yours, and nobody publishes the total.</p></li>{YOU}</ul></div></section>
<section class="band" id="story"><div class="in"><h2>Seventy years of cheques</h2><p>These are {sum(len(L) for _,L in ERAS)} moments when somebody paid for AI, or promised to. The bigger the number is printed, the bigger the sum.</p><ol><svg aria-hidden="true"></svg>{STORY}</ol></div></section>
<section class="band votes" id="votes"><div class="in"><h2>A few founders hold the votes</h2><p>Investors put in most of the money. At six of these ten companies, the founders together can outvote everyone else.</p>{FUN}<ul class="vt">{VOTES}</ul><p class="half">The line marks half of the votes. Oracle, SoftBank, Amazon and Nvidia figures are shares owned. At Anthropic, a separate trust picks a growing part of the board. OpenAI has no bar, because a charity, the OpenAI Foundation, <a href="https://openai.com/our-structure/" target="_blank" rel="noopener">appoints its board</a>.</p></div></section>
<section class="band where"><div class="in"><h2>Beyond America</h2><ul>{WHERE}</ul></div></section>
<section class="band rsi" id="rsi"><div class="in"><h2>What could speed it all up</h2><p>Recursive self-improvement means AI doing the work of building better AI. In December 2026 AI helps the labs move faster, but it does not run on its own. Seven things decide how far it goes.</p><ol>{RSI}</ol><a class="b" href="rsi/">See the evidence for each one</a></div></section>
<section class="band"><div class="in"><h2>What nobody outside knows</h2><ul class="plain"><li>How much each investor put into most of the big funding rounds. Usually only the total is public.</li><li>Whose money is inside MGX, and how much it gave OpenAI, Anthropic and xAI.</li><li>Nvidia’s largest customers by name. Its filings give percentages only.</li><li>Who owns and earns what inside China’s private AI companies.</li><li>Whether sales will ever cover what has been promised.</li></ul>
<h2 style="margin-top:56px">How this was made</h2><p>Claude, an AI, did the research and built this site. Claude is made by Anthropic, which is one of the companies on the map, so check those parts with extra care. Other Claude agents opened the sources behind about 1,000 of the claims, and a separate reviewer went over the board twice. Their corrections are in. No person has checked every line.</p><p>If you find a mistake, <a href="{REPO}/issues">report it on GitHub</a> with a link to a better source. The full data is there too.</p></div></section>
</main>
<footer><div class="in">Figures as of 23 December 2026. This is not investment advice.</div></footer>
<script>
const wire=(L,star)=>{{const S=L.querySelector('svg')||L.appendChild(document.createElementNS('http://www.w3.org/2000/svg','svg')),draw=()=>{{const b=L.getBoundingClientRect(),p=[...L.querySelectorAll('.pin')].map(x=>{{const r=x.getBoundingClientRect();return[r.x-b.x+9,r.y-b.y+9]}}),q=(a,c)=>`M${{a}} Q${{(a[0]+c[0])/2}} ${{(a[1]+c[1])/2+30}} ${{c}}`;S.setAttribute('viewBox',`0 0 ${{b.width}} ${{b.height}}`);S.innerHTML=`<path fill="none" stroke="#e0353c" stroke-width="3" d="${{p.slice(1).map((c,i)=>q(star?p[0]:p[i],c)).join('')}}"/>`}};new ResizeObserver(draw).observe(L);document.fonts.ready.then(draw)}};
wire(document.querySelector('#story ol'));wire(document.querySelector('.you ul'),matchMedia('(min-width:821px)').matches)
</script>
</body>
</html>
'''
os.makedirs(OUT,exist_ok=True);open(os.path.join(OUT,'index.html'),'w',encoding='utf-8',newline='\n').write(page);print('front page',len(page))
