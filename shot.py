import asyncio, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        errs=[]
        for w,name in [(1200,"wide"),(400,"phone")]:
            pg = await b.new_page(viewport={"width":w,"height":900})
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("console", lambda m: errs.append(m.text) if m.type=="error" else None)
            for h in sys.argv[1:]:
                await pg.goto(f"http://localhost:8765/#{h}"); await pg.wait_for_timeout(700)
                await pg.screenshot(path=f"/home/claude/afb/s_{h}_{name}.png", full_page=False)
        print("errors:", errs[:10])
        await b.close()
asyncio.run(main())
