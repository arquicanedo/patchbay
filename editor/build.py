from pathlib import Path
h = Path('app.html').read_text()
h = h.replace('/*DATA*/', Path('data.js').read_text()).replace('/*APP*/', Path('app.js').read_text())
TITLE = 'Patchbay: aircraft position reports, played as music'
DESCRIPTION = 'A block editor in the browser that turns recorded ADS-B aircraft position reports into sound. Connect the blocks, then play real traffic around New Jersey.'
URL = 'https://labs.sector.mx/patchbay/'
# labs only rewrites the page itself, so the share image is served from GitHub Pages.
IMAGE = 'https://arquicanedo.github.io/patchbay/editor/og.png'
meta = f'''<title>{TITLE}</title>
<meta name="description" content="{DESCRIPTION}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Sector.mx Labs">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESCRIPTION}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{IMAGE}">
<meta property="og:image:width" content="2400">
<meta property="og:image:height" content="1260">
<meta property="og:image:alt" content="The Patchbay editor: blocks joined by cables beside a radar scope">
<meta name="twitter:card" content="summary_large_image">
'''
head = '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' + meta + '</head><body style="margin:0">'
h = head + h + '</body></html>'
Path('pitchaxis-patchbay.html').write_text(h)
print(f"{len(h)/1e6:.2f} MB")
