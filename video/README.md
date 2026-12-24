# The film: "ChatGPT Is Free. So Who's Paying?"

Ten minutes, 24 pictures a second, all drawn by code. It tells the story of the map as a detective case.

- **Watch it:** https://the-ai-money-map.pages.dev/#film
- **Script and sources:** `script.py`. Each line lists the pages its figures come from.

Claude, an AI made by Anthropic, wrote the script and the code. Anthropic is one of the companies in the film, so check those parts with extra care. The voice is made by a computer. The detective is a drawing. There is no AI video in it.

## How it works

1. `voice/make.py` speaks the script line by line with [Kokoro](https://github.com/hexgrad/kokoro), an open voice model.
2. `voice/timeline.py` finds the time of every word with [faster-whisper](https://github.com/SYSTRAN/faster-whisper) and the mouth shapes with [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync). It writes `stage/timeline.js` and `stage/voice.wav`.
3. `stage/` is a web page that draws any moment of the film. Paper, string, camera and detective are canvas drawings, timed to the words. `stage/scenes1.js` and `stage/scenes2.js` hold the scenes. The board in the film is a photo of the real map.
4. `audio.py` makes the band and every sound effect from numbers, using the cue list in `stage/sfx.json`. `balance.py` mixes them with the voice.
5. `render.mjs` opens the page in a hidden Chrome and sends each picture to FFmpeg.

## Make it yourself

You need Node 22 or later, Chrome, FFmpeg, and Python 3 with `numpy` and `scipy`. For the voice you also need Kokoro, faster-whisper and Rhubarb.

```
node still.mjs stage.html look 42 188 563.9          # saves three single pictures
node render.mjs stage.html part.mp4 0 60 24          # draws the first minute, without sound
node dump.mjs                                        # writes the list of sound cues
python audio.py stage out && python balance.py out   # makes the sound (needs stage/voice.wav)
mkdir -p out/parts && bash full.sh && bash finish.sh  # draws the whole film in twelve parts, joins them and adds the sound
python verify.py out/yt.mp4 604.13                    # checks length, black or frozen pictures and loudness
```

One minute of film takes about six minutes to draw, so `full.sh` draws four parts at the same time. Each part needs about half a gigabyte of memory. `finish.sh` uses an Nvidia graphics card for the YouTube file; without one, change `h264_nvenc` to `libx264`.
