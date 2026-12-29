# Nurexs

A static, single-page site. No dependencies, build step, cookies or external resource requests.

## Run

From this folder:

```sh
python3 -m http.server 4321 --bind 127.0.0.1
```

Open http://127.0.0.1:4321. Email links open your email app; the WhatsApp link opens WhatsApp.

## Swap the display font

Add a local font file and its `@font-face` rule in `styles.css`, then change `--font-display` in `:root`. `--font-body` controls body text independently. Both currently use the supplied Inter variable font. Check headline wrapping after a font change.

## Replace videos

Place silent, seamless, 30 fps H.264 MP4 loops at:

- `assets/motion/hero.mp4` (848 × 1060)
- `assets/motion/camera.mp4` (848 × 1060)
- `assets/motion/clips.mp4` (900 × 600)
- `assets/motion/product.mp4` (900 × 600)
- `assets/motion/auto.mp4`, `landing.mp4`, `seo.mp4`, `geo.mp4` (900 × 600)

Keep the matching JPGs as posters. Video sources load within 250px of the viewport and play only while visible. They pause when the tab is hidden. The floating motion button controls all page motion, with no saved preference or storage. Reduced-motion visitors receive posters only, with no MP4 source assigned. Missing or unsupported videos leave the artwork visible. Browsers without IntersectionObserver receive static posters.

## Layout and verification

Planned widths: 320, 390, 820, 1440 and 1920px. Phone layouts stack; tablet service cards put artwork beside text; desktops show three service columns. Content is capped at 1152px.

Reviewed in Chrome at 320, 390, 820, 1440 and 1920px.

## Pages, SEO and GEO

Service, market, guide and about pages are generated. Edit `tools/content.py` (services, countries) or `tools/guides.py` (guides, about), then run `python3 tools/build.py`. It rewrites those pages, the homepage footer and structured data, `sitemap.xml` and `llms.txt`.

After publishing new pages, tell Bing and other IndexNow engines with the key file `cc7c3004970d15c336caf741568e4760.txt`.
