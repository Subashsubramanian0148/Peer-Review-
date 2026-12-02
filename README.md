<p align="center"><img src="app-icon.svg" width="96" alt="Weekly Review Log icon"></p>

# Weekly Review Log

Dump your week. Get what to say in your peer review.

Write everything you remember from your week, in any language, however messy. Weekly Review Log picks out the challenges you faced while doing your work and how you solved them, and turns them into simple points you can read out in your weekly peer review. Each week is saved, so you can look back anytime.

## How it works

1. Type or paste everything you remember from the week.
2. Press the arrow (or ⌘ + Enter). A spinner shows while your week is read.
3. A separate results page opens with a ready-to-read script:
   - **Start with** – an opening line, e.g. *"Hi everyone. This week I'll share two challenges I faced, and how I solved them."*
   - One card per point:
     - **The first challenge was:** what you were doing and the difficulty you faced
     - **To solve it:** what you did to get past it (or *I'm still working on this one*)
     - **Now,** the result – shown only when your notes mention one
   - **End with** – *"That's my update. Thank you."*
   - Speaking tips at the top: start each point a little higher, let each sentence fall to a firm end, pause instead of "uh".
4. On the results page:
   - **Copy** – copies the whole script, from the opening line to the closing line
   - **Try again** – goes back and runs the analysis again
   - **Reset** – clears everything and returns to an empty box
   - **← Back** (or the browser's back button) – returns to your notes
5. When you reopen the app, a **See this week's result →** link takes you back to this week's saved result.

## Run it on your own computer (free, with Groq)

The app works anywhere. Outside claude.ai it uses **your own Groq API key**.

1. Get a free key at [console.groq.com/keys](https://console.groq.com/keys).
2. Download this repo (Code → Download ZIP) and open `index.html` in your browser.
   Or open the hosted copy if this repo has GitHub Pages turned on.
3. Paste your key in the **Your Groq API key** box and press **Save**.
4. Type your week and press the arrow.

Your key is saved only in your browser and sent only to Groq. Your weeks are saved in that same browser, so they don't move to another device. Use **Change Groq key** to remove or replace the key.

On claude.ai the same page uses Claude instead, with no key needed.

## Files

- `index.html` – the ready-to-open app (built from `src/page.html`)
- `src/page.html` – the source; it is also what gets published to claude.ai
- `build.py` – run `python3 build.py` after editing `src/page.html` to rebuild `index.html`
- `app-icon.svg`, `app-icon.png` – app icon
