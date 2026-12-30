# Rainforest — 2026 site

Static, no dependencies. Eight pages: `index`, `approach`, `capabilities`, `b2c`, `b2b`, `work`, `about`, `contact`.

## Preview
    python3 -m http.server 5173     # then open http://localhost:5173

## Editing
- Page content lives in `_src/pages/*.html` (title + description at the top, then the page body).
- Header, menu and footer are shared and live in `_src/build.py`.
- After editing either, run `python3 _src/build.py` to regenerate the root HTML files.
- Colours, type and spacing are tokens at the top of `styles.css` (`--signal`, `--blood`, `--ink`, `--paper`…).

## Artwork and video
- `assets/img/` holds the 3D artwork (1800px plus a 900px version for phones). To replace one, keep the same two file names.
- `assets/video/one-brand-nine-touchpoints.mp4` plays in the phone on the home page: nine scenes matching the nine step buttons under the text. A replacement should be about 720 x 1560 and silent; put the start time of each scene (in seconds) in the `data-start` of its button in `_src/pages/index.html`.
- Motion is switched off for visitors who ask their device for reduced motion; the video then waits for the play button.

## Before launch
- **Contact form** is front-end only (shows the thank-you state). Wire `#enquiry` in `script.js` to a real endpoint (Formspree, HubSpot, etc.).
- Privacy / Cookie Policy links are `#` placeholders. Telephone number is still to be confirmed.
