# AI money map

Who pays for AI, who decides, and who gets paid. It is a big pinboard of 623 people, companies, funds and governments, joined by 1,142 strings. Every fact and every string links to its source.

![The board: several hundred paper cards joined by red string](dev-site/img/board.jpg)

| | |
|---|---|
| **The map** | https://winner10to1.github.io/ai-money-map/ |
| **The story, on its own site** | https://the-ai-money-map.pages.dev/ |
| **The film, ten minutes** | https://the-ai-money-map.pages.dev/#film |
| **What drives AI that improves itself** | https://winner10to1.github.io/ai-money-map/rsi/ |

Figures are as of 23 December 2026. This is not investment advice.

## What is on the board

- The US labs, the big tech companies, the chip makers, the banks and funds that lend to them, Taiwan, China, Korea, Japan, Europe and the Gulf.
- Who owns the votes, who sits on which board, and what top people and staff are paid, where that is public.
- Headcounts for 280 organisations, with the date and the source. They are for the whole company, because almost nobody publishes how many people work on AI.
- Layers you can switch on and off, 12 money trails to follow step by step, a table of every payment, and a history from 1955 to 2026.
- A solid string is money paid, shares held or a rule in force. A dashed string is a promise, a plan, a maximum, a deal that was called off, or a claim someone disputes.

## How it was made, and how far to trust it

Claude, an AI made by Anthropic, did the research and built this. **Anthropic is on the board**, so check those parts with extra care.

- Every string says how good its evidence is: 428 are *confirmed* (a filing, or both sides said so), 602 are *reported* by the press, 101 are *announced*, and 11 are *disputed*.
- Other Claude agents opened the sources behind about 1,000 of the claims. A separate reviewer went over the board twice. What they found was corrected before it went public.
- No person has checked every line.
- These rest on one source or on thin ones, so treat them with care: SpaceX's plan to buy about $250B of Nvidia chips, OpenAI's $250B Azure promise, the shares held by Terry Gou and Barry Lam, the OpenAI Foundation's share today, and the strings for Thrive, Kioxia, Helix, Nscale, IREN, Vulcan, Temasek, Magnetar and Hua Hong.
- A lot is simply not public, such as how much each investor put into most funding rounds. The "How to read it" tab on the map lists the main gaps.

**Found a mistake?** Open an issue with a link to a better source.

## What is in this repo

| Folder | What it holds |
|---|---|
| `docs/` | The map. `data.json` is all the data, `index.html` is the whole page, with no libraries. The film is in `docs/video/`. |
| `docs/rsi/` | The page about AI that improves itself. |
| `dev-site/` | The front page of the second site. |
| `data/` | The same data as five spreadsheets (CSV): cards, facts, strings, headcounts, history. |
| `tools/` | Python scripts that build the pages, check the data and check the links. |
| `video/` | The film's script, drawings, music and sound, all as code. [How it was made](video/README.md). |

My raw research notes are not here, because they hold claims that were corrected later. Neither are saved copies of other people's pages.

## Run it yourself

You need Python 3. The link checker also needs `curl` and `pdftotext`.

```
python -m http.server -d docs        # then open http://localhost:8000
python tools/check_data.py           # finds broken links between cards, missing sources, odd wording
python tools/check_links.py          # opens every source and looks for the figures quoted from it
python tools/build_all.py            # rebuilds the pages and spreadsheets after you change docs/data.json
```

## Reuse

You may reuse all of this, also commercially, if you give credit.

- **Code** (the page code, `tools/`, and the scripts in `video/`): [MIT](LICENSE).
- **Data, text, pictures and the film** (`docs/data.json`, `data/`, the words on the pages, the film and its script): [CC BY 4.0](LICENSE-CC-BY-4.0.txt). Credit it as "AI money map by winner10to1", link to this repo, and say if you changed anything.

The facts themselves belong to nobody, and the links show where each one comes from. Company names, and the pages the sources link to, belong to their owners.
