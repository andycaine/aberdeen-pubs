# Station to Pittodrie — Aberdeen Cosy-Ale Matchday Crawl

A single-page guide to a real-ale pub crawl from Aberdeen station up to Pittodrie,
built to share with the lads. Eight cask pubs, one walking route, one afternoon.

It's a plain static site — one `index.html`, no build step, no dependencies to install.
The pump-clip artwork is drawn in the page itself (SVG), so the design needs nothing external.

---

## Put it live on GitHub Pages

**Option A — GitHub website (no command line)**

1. Create a new repository on GitHub (public), e.g. `aberdeen-crawl`.
2. Click **Add file → Upload files**, and drag in `index.html` (and the `images/` folder if you've added photos — see below).
3. Commit.
4. Go to **Settings → Pages**.
5. Under **Build and deployment → Source**, pick **Deploy from a branch**.
6. Branch: **main**, folder: **/ (root)**. Save.
7. Wait ~1 minute. Your link appears at the top of the Pages settings:
   `https://<your-username>.github.io/aberdeen-crawl/`

**Option B — command line**

```bash
cd aberdeen-crawl
git init
git add .
git commit -m "Aberdeen matchday crawl"
git branch -M main
git remote add origin https://github.com/<your-username>/aberdeen-crawl.git
git push -u origin main
```
Then do steps 4–7 above.

That URL is the one to paste into the group chat.

---

## About the photos (optional, but nice)

The pub photos currently **hotlink from Google's image servers**, with the design's own
pump-clip artwork carrying the look regardless. That works out of the box, but those Google
URLs can expire over time. To make the site fully self-contained, bundle the images locally:

**Easy way — run the fetch script**

```bash
python3 fetch_images.py
```

It downloads one photo per pub straight into `images/` with the right filenames (Python 3.7+,
no packages to install). Re-run it any time, and commit the `images/` folder alongside `index.html`.

**Or do it by hand**

Save a photo for each pub into the `images/` folder using **exactly these names**:

   ```
   images/1-aitchies.jpg
   images/2-casc.jpg
   images/3-the-grill.jpg
   images/4-prince-of-wales.jpg
   images/5-ma-camerons.jpg
   images/6-old-blackfriars.jpg
   images/7-blue-lamp.jpg
   images/8-st-machar.jpg
   ```

Either way, the page loads a local image if it's there, and falls back to the Google link if it
isn't — no code changes needed.

Landscape shots at roughly 800×450 (16:9) look best. Your own pump-clip / bar photos from the
day would be a cracking swap-in.

---

## Editing

Everything lives in `index.html`. Pub blurbs, "what's on", review lines, walking times and map
links are all plain HTML you can tweak. The big amber button (top and bottom) is the whole
walking route in Google Maps — the coordinates are in the link if you ever reorder the stops.

Cheers, and pace yourselves. 🍺
