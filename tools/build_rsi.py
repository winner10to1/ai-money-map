# Builds docs/rsi/index.html. Card names come from the map's own data, so links cannot point at a missing card.
# tools/build_all.py runs this and then adds the tags that make a preview picture when the page is shared.
import json,os,sys,html
docs=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'docs');d=json.load(open(docs+'/data.json',encoding='utf-8'));by={n['id']:n for n in d['nodes']}
esc=html.escape
AN='https://www.anthropic.com/institute/recursive-self-improvement';OA='https://openai.com/index/research-acceleration-view-inside-openai/'
M1='https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment';M2='https://metr.org/blog/2026-11-20-q4-2026-capability-update/'
FR='https://forecastingresearch.org/research/recursive-self-improvement';EC='https://arxiv.org/pdf/2609.15802';EP='https://epoch.ai/trends';HY='https://epoch.ai/data-insights/hyperscalers-control-most-compute'
AE='https://deepmind.google/en/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/';FO='https://forethought.org/research/three-types-of-intelligence-explosion'
S={AN:'Anthropic',OA:'OpenAI',M1:'METR, 5 November 2026',M2:'METR, 20 November 2026',FR:'Forecasting Research Institute',EC:'economics paper, September 2026',EP:'Epoch AI',HY:'Epoch AI',AE:'Google DeepMind',FO:'Forethought','https://en.wikipedia.org/wiki/ASML_Holding':'Wikipedia'}
def a(u,t=None): return f'<a href="{esc(u)}" target="_blank" rel="noopener">{esc(t or S[u])}</a>'
def li(t,u=None): return f'<li>{t}{" <small>"+a(u)+"</small>" if u else ""}</li>'
def who(ids):
    for i in ids.split(): assert i in by,i
    return '<div class="who"><span>On the map</span>'+''.join(f'<a class="b" href="../#{i}">{esc(by[i]["name"])}</a>' for i in ids.split())+'</div>'
def card(n,title,lead,ev,ids,sure): return f'<li><div class="n">{n}</div><h3>{title}</h3><p>{lead}</p><ul>{"".join(ev)}</ul><p class="sure"><b>How sure:</b> {sure}</p>{who(ids)}</li>'
def loop(name,time,claim,boxes,arrows,mid):
    B=[(90,14),(166,164),(14,164)]
    bx=''.join(f'<rect x="{x}" y="{y}" width="120" height="46" rx="2" fill="{"#f6f3ec" if i else "#e0353c"}"/>'+''.join(f'<text x="{x+60}" y="{y+(28 if len(t)==1 else 20+17*j)}" text-anchor="middle" font-weight="700" fill="{"#1c1918" if i else "#fff"}">{esc(l)}</text>' for j,l in enumerate(t)) for i,((x,y),t) in enumerate(zip(B,boxes)))
    P=[('M196 62 L222 160',214,104,'start'),('M164 187 L138 187',151,232,'middle'),('M78 162 L104 64',84,104,'end')]
    ar=''.join(f'<path d="{p}" fill="none" stroke="#ff8a83" stroke-width="2.5" marker-end="url(#h{mid})"/><text x="{x}" y="{y}" text-anchor="{an}" fill="#f3efe6">{"".join(f"<tspan x=%s dy=%s>%s</tspan>"%(chr(34)+str(x)+chr(34),chr(34)+str(0 if j==0 else 16)+chr(34),esc(l)) for j,l in enumerate(t))}</text>' for (p,x,y,an),t in zip(P,arrows))
    return f'<div><h3>{esc(name)}</h3><p class="t">{esc(time)}</p><svg viewBox="0 0 300 262" role="img" aria-label="{esc(claim)}" font-family="Archivo Narrow, Arial Narrow, Arial, sans-serif" font-size="15"><defs><marker id="h{mid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="#ff8a83"/></marker></defs>{ar}{bx}</svg></div>'
LOOPS=''.join([
 loop('Software','About three months a round','Better AI writes code and runs experiments, people pick what goes into the next training run, and about three months later that gives better AI.',[['Better AI'],['Code and','experiments'],['Next training','run']],[['writes'],['people choose'],['about','3 months']],1),
 loop('Money','About two years a round','Better AI brings in sales and investors, who pay for chips and data centres, and about two years later those give better AI.',[['Better AI'],['Sales and','investors'],['Chips and','data centres']],[['sells'],['pay for'],['about','2 years']],2),
 loop('Hardware','Years a round','Better AI helps design new chips, factories in Taiwan and elsewhere make them, and years later the extra computing power gives better AI.',[['Better AI'],['New chip','designs'],['More','computing']],[['helps','draw'],['factories make them'],['years']],3)])
DR=''.join([
 card(1,'AI doing the research work','This is what makes self-improvement different from ordinary progress. The labs now use their own AI to write code, run experiments and read the results.',[
  li('Anthropic says Claude wrote more than 80% of the code it added in May 2026, up from a few percent before February 2025. It also warns that counting lines of code makes the gain look bigger than it is.',AN),
  li('OpenAI counts 3.1 working days by AI agents for every working day by a human researcher, as of mid-August 2026.',OA),
  li('METR, an outside tester, estimates that Anthropic’s AI is improving on well-specified tasks at about twice its rate from March 2024 to October 2025. It guesses that most of the extra, perhaps 80%, comes from using AI. It says the true figure could be as low as 1.3 times or as high as 3.',M1)],
  'anthropic openai google-deepmind xai recursive','Medium. Most of these numbers come from the companies themselves.'),
 card(2,'Computing power','Ideas have to be tested, and every test needs chips. More chips means more tries.',[
  li('The computing used to train the biggest models has grown about five times a year since 2020. Chips give about 49% more for the same money each year.',EP),
  li('Five companies owned about 71% of the world’s AI computing power at the end of 2025: Google, Microsoft, Amazon, Meta and Oracle.',HY),
  li('OpenAI calls computing “another gating factor” for its automated research.',OA)],
  'nvidia microsoft amazon alphabet meta oracle coreweave','High that it sets a limit. The labs say so themselves.'),
 card(3,'The money to pay for it','Whoever keeps paying keeps the loop turning. This is the part the map shows.',[
  li('A data centre that draws one gigawatt costs about $38 billion to build.',EP),
  li('Anthropic has promised about $900.9 billion for computing, about half of it due before the end of 2030. OpenAI’s deals were projected to cost about $750 billion up to 2030. The sources are on their cards.'),
  li('Better AI can earn the money for more computing, which makes better AI. Economists who modelled this say the loop is getting stronger but cannot yet run by itself.',EC)],
  'softbank mgx amazon nvidia alphabet ai-debt-market','High that it matters. Nobody knows how long investors will keep paying.'),
 card(4,'Work a computer can check','AI improves fastest where a machine can mark the answer, as in code, maths and chip layouts.',[
  li('Google DeepMind says its AlphaEvolve system made one key step 23% faster and cut 1% off the time to train Gemini.',AE),
  li('Anthropic’s agents closed 97% of the gap on one research problem. Two people had closed about 23%. People had picked the problem and how to score it, and the result did not carry over cleanly to full-size models.',AN),
  li('Where the marking is fuzzy, it gets weaker. METR asked AI agents to design new tests, and none was useful enough to go into its report.',M2)],
  'google-deepmind surge-ai scale-ai','Medium. The best examples are the ones the companies chose to publish.')])
BR=''.join([
 card(5,'Judgment: knowing what to try next','Agents do the work. People still mostly decide which work is worth doing.',[
  li('Forecasters who studied the labs found that “humans still supply most of the research judgment”.',FR),
  li('OpenAI says high-level planning is “a minimal fraction” of what its agents write.',OA),
  li('This brake may be getting weaker. Anthropic picked 129 moments where the person could have chosen better, and had another Claude judge. Its best model won 64% of the time in April 2026, up from 51% in November 2025. Where the person had already chosen well, it won only about 20% of the time.',AN)],
  'jakub-pachocki mark-chen demis-hassabis ilya-sutskever','Medium. Good judgment is hard to measure.'),
 card(6,'Chips, memory and electricity','Software can improve in months. Factories and power lines take years.',[
  li('A gigawatt data centre takes about two years to build.',EP),
  li('TSMC of Taiwan makes Nvidia’s AI chips. It needs machines that only one company, ASML, sells.','https://en.wikipedia.org/wiki/ASML_Holding'),
  li('Anthropic itself says supply chains, energy and computing may turn out to be the real limit.',AN)],
  'tsmc asml sk-hynix samsung micron taiwan-government sb-energy ricursive','High. These are physical things, and they can be counted.')])
SW=card(7,'The few people who can speed it up or stop it','A handful of people decide how much to automate, how much to spend and when to pause.',[
  li('OpenAI is aiming for an automated AI researcher by March 2028. It also says: “We do not yet know how to safely get all the way to aligned, full RSI.”',OA),
  li('The seven founders of Anthropic control about 61% of its votes. Elon Musk holds about 84% of the votes at SpaceX, which owns xAI. The sources are on their cards.'),
  li('Outsiders see little of it. Anthropic blacked out most of the evidence that METR found most useful.',M1)],
  'sam-altman openai-foundation dario-amodei anthropic-ltbt elon-musk sundar-pichai mark-zuckerberg donald-trump xi-jinping','High on who decides. Nobody can say what they will do.')
page=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>What drives AI that improves itself</title>
<meta name="description" content="The seven things that drive or slow down recursive self-improvement in AI, with sources, and who holds each one on the AI money map.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath d='M4 27 16 9l12 14' fill='none' stroke='%23f3efe6' stroke-width='2.5'/%3E%3Ccircle cx='16' cy='10' r='7' fill='%23e0353c'/%3E%3C/svg%3E">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo+Narrow:wght@500;700&family=Courier+Prime:wght@400;700&family=Permanent+Marker&display=swap">
<style>
:root{{color-scheme:dark;--bg:#1d1b1b;--bar:#141212;--ink:#f3efe6;--dim:#b8b0a4;--paper:#f6f3ec;--red:#e0353c;--line:#443d3a}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:18px/1.5 "Archivo Narrow",Arial Narrow,Arial,sans-serif}}
header{{background:var(--bar);padding:8px 16px}}
a{{color:#ff9c96}}:focus-visible{{outline:3px solid #ffd9a0;outline-offset:1px}}
.b{{display:inline-flex;align-items:center;min-height:44px;padding:0 12px;border:1px solid var(--line);border-radius:3px;color:inherit;text-decoration:none}}.b:hover{{background:#3a3331}}
main{{width:min(1120px,100% - 32px);margin:0 auto;padding:34px 0 70px}}
h1{{font:400 clamp(34px,6vw,58px)/1.05 "Permanent Marker",cursive;margin:0 0 16px;text-wrap:balance}}
h2{{font-size:32px;line-height:1.1;margin:54px 0 6px}}h3{{margin:0;font-size:25px;line-height:1.12}}
p,main>ul{{max-width:68ch;margin:8px 0}}.lead{{font-size:21px}}small{{font-size:15px}}
figure{{margin:34px 0 0}}.loops{{display:grid;grid-template-columns:repeat(3,1fr);gap:34px;border-block:1px solid var(--line);padding:22px 0}}.loops svg{{width:100%;max-width:330px;display:block;margin-top:10px}}.t{{font:700 17px "Courier Prime",monospace;color:#ff8a83;margin:2px 0}}
figcaption{{color:var(--dim);font-size:16px;max-width:76ch;margin-top:12px}}
.r{{list-style:none;margin:20px 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:26px}}
.r>li{{background:var(--paper);color:#1c1918;padding:18px 20px 16px;color-scheme:light}}.r a{{color:#a5131b}}.r ul{{margin:10px 0;padding-left:20px}}.r ul li{{margin:0 0 8px}}
.n{{display:inline-block;font:400 24px/1.25 "Permanent Marker",cursive;background:#dccfa4;padding:0 12px;margin:-4px 0 8px -4px;transform:rotate(-1.5deg)}}
.sure{{border-top:1px solid #d5cfc2;padding-top:8px}}
.who{{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-top:12px}}.who span{{color:#5d554e;font-size:15px;margin-right:4px}}.r .b{{color:#1c1918;border-color:#8a8177;font-size:16px}}.r .b:hover{{background:#e8e2d5}}
.one{{grid-template-columns:minmax(0,1fr)}}
@media(max-width:820px){{.r,.loops{{grid-template-columns:minmax(0,1fr)}}main{{padding-top:24px}}body{{font-size:17px}}.r>li{{padding:16px 15px}}}}
</style>
</head>
<body>
<header><a class="b" href="../">Back to the AI money map</a></header>
<main>
<h1>What drives AI that improves itself</h1>
<p class="lead">Recursive self-improvement, or RSI, means that AI does the work of building better AI, and each better version speeds up the next.</p>
<p>In December 2026 AI already helps the biggest labs move faster, but it does not run on its own. People still choose what to work on, and chips and electricity limit how much can be tried. These are the seven things that matter most. The order is a judgment by Claude, which wrote this page. The evidence is linked so you can judge for yourself.</p>
<figure>
<div class="loops">{LOOPS}</div>
<figcaption>There are three loops, and each one feeds better AI back into the next round. The software loop turns fastest, so it matters first. The other two decide how far it can go. Timings: {a(FO)} for software, {a(EP)} for building a large data centre.</figcaption>
</figure>
<h2>The four drivers, strongest first</h2>
<ol class="r">{DR}</ol>
<h2>The two brakes</h2>
<ol class="r" start="5">{BR}</ol>
<h2>The switch</h2>
<ol class="r one" start="7">{SW}</ol>
<h2>Does it run by itself yet?</h2>
<p>No. Three groups have looked at it, and none of them says it does. Two of them overlap: METR employs the economics paper’s lead author and helped fund it.</p>
<ul>
{li('Economists worked out how strong the loop would have to be. A one-point rise on their index of AI ability would need to make research at least 15% more productive. They estimate about 9% since coding agents arrived, and rising.',EC)}
{li('Anthropic staff told METR that the speed-up mostly comes from AI helping people, not from AI working alone. METR saw no sign of a serious bottleneck in the next year, but says it is not confident.',M1)}
{li('Forecasters asked four AI models, two of them made by Anthropic, about a “fast year”, one with about twice the normal progress. The models gave it a 36% chance by the end of 2027 and 61% by the end of 2030. A simple trend line gives 12% and 38%.',FR)}
</ul>
<h2>What to watch</h2>
<ul>
{li('Whether OpenAI has an automated AI researcher by March 2028, as it plans.',OA)}
{li('How long a task AI can finish alone. METR says that length doubles about every 3.6 months.',M2)}
{li('Who writes the research plan: people, or the agents.')}
{li('Electricity, memory chips and Taiwan.')}
{li('How much the labs let outsiders check.')}
</ul>
<h2>About this page</h2>
<p>Claude wrote it. Claude is made by Anthropic, one of the companies described here, so read the Anthropic parts with extra care. Figures from the labs are their own claims, and outside testers are quoted next to them where possible. The sources were read on 23 December 2026.</p>
<p><a class="b" href="../">See who pays for all this on the map</a></p>
</main>
</body>
</html>
'''
open(docs+'/rsi/index.html','w',encoding='utf-8',newline='\n').write(page);print(len(page))
