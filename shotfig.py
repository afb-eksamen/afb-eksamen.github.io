import asyncio, json, sys
from playwright.async_api import async_playwright
figs = json.load(open("site/figs.json"))
ids = sys.argv[1:] or list(figs)
html = "<html><head><style>" + open("site/index.html").read().split("<style>")[1].split("</style>")[0] + "body{display:grid;grid-template-columns:repeat(2,420px);gap:10px;padding:10px}</style></head><body>" + "".join(f'<div class="fig"><p class="small">{i}</p>{figs[i]}</div>' for i in ids) + "</body></html>"
open("/tmp/figs.html","w").write(html)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width":880,"height":800})
        await pg.goto("file:///tmp/figs.html"); await pg.wait_for_timeout(300)
        await pg.screenshot(path="/home/claude/afb/figs.png", full_page=True)
        await b.close()
asyncio.run(main())
