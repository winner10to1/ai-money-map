# The narration. Each line: (id, spoken text, caption text or None if the same, pause after in seconds, sources)
FY='https://finance.yahoo.com/technology/ai/articles/openai-cash-burn-reportedly-set-203821451.html'
S=[
('open','ChatGPT is free',[
 ('o1','Ask ChatGPT a question, and here’s your bill. Zero.',None,.5,[]),
 ('o2','More than a billion people use it every week. About eleven in twelve of them pay nothing.','More than a billion people use it every week. About 11 in 12 of them pay nothing.',.35,['https://mlq.ai/news/chatgpt-tops-100-million-paying-subscribers-as-dots-comes-to-20-plus/']),
 ('o3','But the answers aren’t free to make. From July to September, the company behind it reportedly took in about ten billion dollars. And it lost about thirteen and a half.','But the answers aren’t free to make. From July to September, the company behind it reportedly took in about $10 billion. And it lost about $13.5 billion.',.55,[FY]),
 ('o4','So somebody else is paying for your answers. I wanted to know who.',None,.6,[])]),
('board','The board',[
 ('b1','So I followed the money. It took six hundred cards, and more than a thousand strings.','So I followed the money. It took 600 cards, and more than 1,000 strings.',.4,[]),
 ('b2','And the last string led somewhere I didn’t expect.',None,.5,[]),
 ('b3','One rule before we start. Every string on this board has a source. The link is below, so you can check me.',None,.45,[]),
 ('b4','This isn’t a crime. But it is a mystery.',None,.8,[])]),
('rich','Suspect 1: the billionaires',[
 ('r1','First suspects. The billionaires.',None,.4,[]),
 ('r2','December 2015. OpenAI starts out as a charity. Elon Musk, Sam Altman, Peter Thiel and others promise it one billion dollars.','December 2015. OpenAI starts out as a charity. Elon Musk, Sam Altman, Peter Thiel and others promise it $1 billion.',.35,['https://openai.com/index/introducing-openai/']),
 ('r3','So how much turned up? By OpenAI’s own count, less than forty-five million from Musk, and a bit over ninety from everybody else.','So how much turned up? By OpenAI’s own count, less than $45 million from Musk, and a bit over $90 million from everybody else.',.4,['https://openai.com/index/openai-elon-musk/']),
 ('r4','That’s about thirteen cents for every dollar they promised.','That’s about 13 cents for every dollar they promised.',.45,['https://openai.com/index/openai-elon-musk/']),
 ('r5','Remember that. A promise is not a payment. On my board, a solid string is money that moved. A dashed string is a promise. And there are a lot of dashed strings.',None,.5,[]),
 ('r6','So, not the billionaires. They only got it started.',None,.7,[])]),
('past','How it began',[
 ('p1','Nineteen fifty-five. A scientist called John McCarthy asks the Rockefeller Foundation for thirteen thousand five hundred dollars, for a summer workshop on something new. The proposal calls it artificial intelligence. They offer seven thousand five hundred.','1955. A scientist called John McCarthy asks the Rockefeller Foundation for $13,500, for a summer workshop on something new. The proposal calls it “artificial intelligence”. They offer $7,500.',.45,['https://resource.rockarch.org/?p=22217']),
 ('p2','For decades after that, it’s mostly governments who pay. When the results disappoint, they stop. People call those years the AI winters.',None,.45,['https://en.wikipedia.org/wiki/AI_winter']),
 ('p3','Then come three strange little bets.',None,.35,[]),
 ('p4','Nineteen eighty-seven. Taiwan’s government asks an engineer called Morris Chang to start a chip company. His idea is a factory that only makes other companies’ chips. Intel says no. Texas Instruments says no. So the government puts in almost half the money itself. Keep an eye on that one.','1987. Taiwan’s government asks an engineer called Morris Chang to start a chip company. His idea is a factory that only makes other companies’ chips. Intel says no. Texas Instruments says no. So the government puts in almost half the money itself. Keep an eye on that one.',.4,['https://en.wikipedia.org/wiki/TSMC']),
 ('p5','Nineteen ninety-three. Three engineers start a company with forty thousand dollars, to make graphics chips for video games. They call it Nvidia.','1993. Three engineers start a company with $40,000, to make graphics chips for video games. They call it Nvidia.',.4,['https://en.wikipedia.org/wiki/Nvidia']),
 ('p6','And in twenty twelve, two students in Toronto teach a computer to recognise pictures, on two of those gaming cards, in a bedroom. It beats everybody.','And in 2012, two students in Toronto teach a computer to recognise pictures, on two of those gaming cards, in a bedroom. It beats everybody.',.4,['https://en.wikipedia.org/wiki/AlexNet']),
 ('p7','That winter, their professor puts the three of them up for auction. By email. From a casino hotel at Lake Tahoe. Google pays forty-four million dollars, for a company with three people in it.','That winter, their professor puts the three of them up for auction. By email. From a casino hotel at Lake Tahoe. Google pays $44 million, for a company with three people in it.',.75,['https://www.wired.com/story/secret-auction-race-ai-supremacy-google-microsoft-baidu/'])]),
('tech','Suspect 2: big tech',[
 ('t1','Which brings us to suspect number two. Big tech.',None,.4,[]),
 ('t2','Microsoft has paid OpenAI twelve billion dollars. Amazon has put eighteen billion into its rival, Anthropic. Google bought thirty billion dollars’ worth of Anthropic this year alone.','Microsoft has paid OpenAI $12 billion. Amazon has put $18 billion into its rival, Anthropic. Google bought $30 billion worth of Anthropic this year alone.',.4,['https://www.sec.gov/Archives/edgar/data/789019/000119312526436133/R10.htm','https://www.sec.gov/Archives/edgar/data/0001018724/000101872426000040/amzn-20260930.htm','https://equibles.com/research/anthropics-s-1-checked-against-amazon-google-microsoft-and-broadcom-filings']),
 ('t3','But watch where the money goes next.',None,.4,[]),
 ('t4','Anthropic has promised to spend about a hundred and ten billion dollars with Amazon, on computing. And a hundred and twenty-one, with Google.','Anthropic has promised to spend about $110 billion with Amazon, on computing. And $121 billion with Google.',.35,['https://ppc.land/amazon-google-and-microsoft-hold-269bn-of-anthropic-compute-contracts/','https://sec-api.io/insights/anthropic-ant-ipo-83-00-a-share-81-3bn-offering-and-the-first-trading-hours-sec-filing-analysis']),
 ('t5','Nvidia put a reported thirty billion into OpenAI. And OpenAI runs on Nvidia’s chips.','Nvidia put a reported $30 billion into OpenAI. And OpenAI runs on Nvidia’s chips.',.35,['https://www.cnbc.com/2026/09/04/nvidia-ai-investments-99-billion.html']),
 ('t6','The string goes out, and it comes back. The one giving the money is also the shop.',None,.5,[]),
 ('t7','That’s not illegal. It’s not even new. Car makers lend you money to buy their cars. But it makes one question very hard to answer. How much of this comes from customers?',None,.7,[])]),
('claude','A conflict of interest',[
 ('c1','And here I have to stop, and tell you something.',None,.5,[]),
 ('c2','The research behind this board, and the words I’m saying, came from an AI called Claude. And Claude is made by this company. Anthropic.',None,.5,[]),
 ('c3','So that’s a conflict of interest. Check this part twice.',None,.8,[])]),
('debt','Suspect 3: the lenders',[
 ('d1','Suspect number three. The lenders.',None,.4,[]),
 ('d2','Even big tech can’t pay for all of this out of its own pocket. This year, five of the biggest borrowed almost two hundred and ninety billion dollars, by selling bonds.','Even big tech can’t pay for all of this out of its own pocket. This year, five of the biggest borrowed almost $290 billion, by selling bonds.',.4,['https://www.amcompute.com/insights/ai-bond-issuance-by-month']),
 ('d3','And then there are the promises. OpenAI’s computing deals were reported at about seven hundred and fifty billion dollars, up to twenty thirty. And Anthropic’s own filing says it has promised about nine hundred billion, over a longer time.','And then there are the promises. OpenAI’s computing deals were reported at about $750 billion, up to 2030. And Anthropic’s own filing says it has promised about $900 billion, over a longer time.',.4,['https://finance.yahoo.com/technology/ai/articles/openai-cash-burn-reportedly-set-203821451.html','https://www.sec.gov/Archives/edgar/data/2130357/000162828026073040/anthropicpbc-fwpxeeaprospea.htm']),
 ('d4','This is what Anthropic sold in the first nine months of this year. Thirty-three billion.','This is what Anthropic sold in the first nine months of this year. $33 billion.',.5,['https://www.sec.gov/Archives/edgar/data/2130357/000162828026073040/anthropicpbc-fwpxeeaprospea.htm']),
 ('d5','And this is what it promised.',None,3.3,[]),
 ('d6','To be fair, that’s spread over many years. Its sales are growing very fast. And it just raised about ninety billion by selling shares. But it has to keep growing.','To be fair, that’s spread over many years. Its sales are growing very fast. And it just raised about $90 billion by selling shares. But it has to keep growing.',.5,['https://www.sec.gov/Archives/edgar/data/2130357/000162828026073040/anthropicpbc-fwpxeeaprospea.htm','https://www.anthropic.com/news/ipo-close']),
 ('d7','Because this market is jumpy. In January twenty twenty-five, a small Chinese lab called DeepSeek showed the world a cheaper model. Nvidia lost almost six hundred billion dollars of value. In one day.','Because this market is jumpy. In January 2025, a small Chinese lab called DeepSeek showed the world a cheaper model. Nvidia lost almost $600 billion of value. In one day.',.7,['https://www.cnbc.com/2025/01/27/nvidia-sheds-almost-600-billion-in-market-cap-biggest-drop-ever.html'])]),
('gov','Suspect 4: governments',[
 ('g1','Suspect number four. Governments. They’re back.',None,.4,[]),
 ('g2','Washington swapped chip grants for shares, and now it owns a piece of Intel.',None,.3,['https://www.intc.com/news-events/press-releases/detail/1748/intel-and-trump-administration-reach-historic-agreement']),
 ('g3','China set up a chip fund of about fifty billion dollars. Its third.','China set up a chip fund of about $50 billion. Its third.',.3,['https://m.huxiu.com/article/3081683.html']),
 ('g4','And a fund from Abu Dhabi has money in OpenAI, in Anthropic, and in xAI. Three rivals. One investor.',None,.45,['https://www.cnbc.com/2026/07/01/mgx-ai-fund-uae-49-billion.html']),
 ('g5','And that factory in Taiwan? It’s called TSMC. It makes Nvidia’s AI chips. In its last quarter it sold almost forty-seven billion dollars’ worth of chips. And the government that said yes still owns six percent.','And that factory in Taiwan? It’s called TSMC. It makes Nvidia’s AI chips. In its last quarter it sold almost $47 billion worth of chips. And the government that said yes still owns 6%.',.75,['https://thenextweb.com/news/tsmc-q3-2026-record-profit-prudent-2027','https://investor.tsmc.com/static/annualReports/2025/english/pdf/2025_tsmc_ar_e_ch4.pdf'])]),
('vote','Who decides',[
 ('v1','So a lot of people are paying. Who decides?',None,.45,[]),
 ('v2','The companies and funds on this board employ about sixteen million people. Most of them don’t work on AI. The AI labs themselves have about forty-five thousand.','The companies and funds on this board employ about 16 million people. Most of them don’t work on AI. The AI labs themselves have about 45,000.',.4,['https://winner10to1.github.io/ai-money-map/#people']),
 ('v3','But look at ten of the biggest names. At six of them, the founders have more votes than everybody else put together. That’s fifteen people. You could fit them in a small bus.','But look at ten of the biggest names. At six of them, the founders have more votes than everybody else put together. That’s 15 people. You could fit them in a small bus.',.5,['https://the-ai-money-map.pages.dev/#votes']),
 ('v4','At SpaceX, which owns xAI, Elon Musk alone has about eighty-four percent of the votes. At Meta, Mark Zuckerberg has sixty-one. At Anthropic, seven founders have sixty-one between them.','At SpaceX, which owns xAI, Elon Musk alone has about 84% of the votes. At Meta, Mark Zuckerberg has 61%. At Anthropic, seven founders have 61% between them.',.4,['https://www.sec.gov/Archives/edgar/data/1326801/000162828026025532/meta-20260416.htm']),
 ('v5','At those companies, you can buy the shares. You can’t win the vote.',None,.8,[])]),
('why','The motive',[
 ('w1','Now, every case needs a motive. Why would anybody promise nine hundred billion dollars for this?','Now, every case needs a motive. Why would anybody promise $900 billion for this?',.45,[]),
 ('w2','Partly because customers want it now. But the big prize is what they hope is at the end of the string. An AI that’s good enough to build a better AI. And then that one builds a better one. It’s called recursive self-improvement.',None,.5,['https://www.anthropic.com/institute/recursive-self-improvement']),
 ('w3','Is it happening? Partly. Anthropic says its own AI wrote more than eighty percent of the code it added in May. OpenAI wants an automated AI researcher by March twenty twenty-eight.','Is it happening? Partly. Anthropic says its own AI wrote more than 80% of the code it added in May. OpenAI wants an automated AI researcher by March 2028.',.35,['https://www.anthropic.com/institute/recursive-self-improvement','https://openai.com/index/research-acceleration-view-inside-openai/']),
 ('w4','But people still make most of the big choices. And the researchers who checked say it doesn’t run by itself. Not yet.',None,.5,['https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment','https://forecastingresearch.org/research/recursive-self-improvement','https://arxiv.org/pdf/2609.15802']),
 ('w5','So what speeds it up? Smarter AI. More computers. More money. And work that a machine can check.',None,.4,[]),
 ('w6','What slows it down? It still needs human judgment. And a giant data centre takes about two years to build.',None,.4,['https://epoch.ai/trends']),
 ('w7','And then there’s the switch. A few people can speed this up, or slow it down.',None,.9,[])]),
('you','The last string',[
 ('y1','Which brings me back to where I started. Who’s paying?',None,.45,[]),
 ('y2','Big tech. Lenders. Governments. But they all got that money from somewhere. So I followed each string one step further.',None,.5,[]),
 ('y3','Big tech. From July to September, Meta took in sixty-three billion dollars from ads. And it put thirty-five billion into buildings and machines. So when you scroll past an ad, that’s part of where it goes.','Big tech. From July to September, Meta took in $63 billion from ads. And it put $35 billion into buildings and machines. So when you scroll past an ad, that’s part of where it goes.',0.3,['https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/default.aspx']),
 ('y3b','And free ChatGPT shows ads too now, in the United States, Britain and a few other countries.',None,.45,['https://openai.com/index/testing-ads-in-chatgpt/']),
 ('y4','The funds. In America, public pension funds, the kind that teachers and police pay into, had at least five hundred and seventy-eight billion dollars in AI-related companies. And the fund for teachers in Ontario owns a slice of Anthropic.','The funds. In America, public pension funds, the kind that teachers and police pay into, had at least $578 billion in AI-related companies. And the fund for teachers in Ontario owns a slice of Anthropic.',.45,['https://247wallst.com/investing/2026/11/06/state-pension-funds-have-at-least-578-billion-riding-on-tumbling-ai-stocks/','https://www.otpp.com/en-ca/about-us/news-and-insights/2026/ontario-teachers-announces-positive-2025-results/']),
 ('y5','Governments. That’s taxes. Texas alone is giving up three point two billion dollars of sales tax on data centres, over two years.','Governments. That’s taxes. Texas alone is giving up $3.2 billion of sales tax on data centres, over two years.',.45,['https://www.texastribune.org/2026/04/08/texas-data-centers-sales-tax-break-billion-dollars/']),
 ('y6','And the power. On America’s biggest grid, the independent watchdog puts twenty-nine billion dollars of charges down to data centres, spread over four years. The grid’s customers pay those.','And the power. On America’s biggest grid, the independent watchdog puts $29 billion of charges down to data centres, spread over four years. The grid’s customers pay those.',.6,['https://www.utilitydive.com/news/pjm-data-centers-capacity-auction-imm-bowring/825626/']),
 ('y7','There was one suspect I hadn’t looked at.',None,1.5,[]),
 ('y8','You.',None,1.6,[]),
 ('y9','You scroll for it. You save for it. You pay tax for it. You might even be paying its electricity bill.',None,.7,[]),
 ('y10','So AI isn’t free. You’ve just been paying somewhere else.',None,1.0,[])]),
('end','The case stays open',[
 ('e1','How much of it is yours? Nobody publishes that number. I looked.',None,.6,[]),
 ('e2','That doesn’t make it a scam. It could be the best money we ever spent. Or the worst. But if you’re paying, you get to ask questions.',None,.5,[]),
 ('e3','So ask. The whole board is public. And if you find a mistake, tell me.',None,.7,[]),
 ('e4','The case stays open.',None,2.2,[])])]
if __name__=='__main__':
    import json,re
    out=[]
    for sid,title,L in S:
        for i,say,cc,p,src in L:
            out.append({'scene':sid,'title':title,'id':i,'say':say,'cc':cc or say,'pause':p,'src':src})
    json.dump(out,open('script.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    w=sum(len(re.findall(r"[\w’'-]+",l['say'])) for l in out);print(len(out),'lines',w,'words, about',round(w/158*60+sum(l['pause'] for l in out)),'seconds')
