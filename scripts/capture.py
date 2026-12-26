"""Capture public read-only views. Run from the profile repository root."""
from io import BytesIO
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

root = Path('assets')
root.mkdir(exist_ok=True)
routes = [
    [0, 2, 3],
    [0, 2, 1, 4],
    [0, 1, 3, 6],
    [0, 1, 3, 5],
    [0, 5, 8, 2],
    [0, 8, 'rule', 'mask'],
    [0, 4, 7, 9],
    [0, 12, 16, 32],
    [0, 1, 7, 36],
    [0, 1, 3, 6]
]
questions = [
    "Check the initial hold|Find the cross-record match|Review the recovery run",
    "Check intake totals|Distinguish missing scans from zero alerts|Inspect the case queue|Check response times",
    "Read plan payments|Separate enrollment from cost|Check utilization|Inspect data quality",
    "Review intake|Follow the request|Check FHIR linkage|Trace issues to tickets",
    "Inspect the batch|Locate an incident|Review the recovery drill|Reconcile the payments",
    "Open the catalog|Inspect the hold on AR-001|Supply the missing rule|Fail the independent test",
    "Review matching outcomes|Compare evidence for a pair|Inspect the review desk|Examine golden records",
    "Read the decision|Inspect calibration|Compare subgroups|Check available review slots",
    "Review Connecticut|Compare state benchmarks|Inspect payment gaps|Check hospital rating coverage",
    "Read the ledger|Trace the lake layers|Inspect exceptions|Review release controls"
]
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 21)


def frame(page, i, j, label):
    page.evaluate('window.scrollTo(0,0)')
    page.wait_for_timeout(480)
    shot = Image.open(BytesIO(page.screenshot(animations='disabled'))).convert('RGB')
    if j == 0:
        shot.save(root / f'p{i}.png', optimize=True)
    img = Image.new('RGB', (1080, 768), '#0b2036')
    img.paste(shot.resize((1080, 712), Image.Resampling.LANCZOS), (0, 56))
    pen = ImageDraw.Draw(img)
    pen.text((20, 15), f'YH   /   {i:02d}', fill='#66ebce', font=font)
    pen.text((165, 15), label, fill='white', font=font)
    pen.text((990, 15), f'{j+1} / {len(routes[i-1])}', fill='#9fcadd', font=font)
    return img.quantize(192, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)


def record(browser, project):
    i = project['id']
    page = browser.new_page(viewport={'width':1440,'height':950})
    errors = []
    page.on('pageerror', lambda exc: errors.append(str(exc)))
    page.set_default_timeout(15000)
    response = page.goto(project['dashboard'],wait_until='domcontentloaded',timeout=60000)
    assert response.ok
    nav = page.locator('nav a' if i == 1 else 'nav button')
    nav.first.wait_for()
    frames, texts = [], []
    for j, (route, label) in enumerate(zip(routes[i-1],questions[i-1].split('|'))):
        if route == 'rule':
            page.select_option('#lab_stage','Remediated')
            assert 'Approved' in page.inner_text('#verdict')
        elif route == 'mask':
            page.select_option('#lab_env','Test')
            page.select_option('#lab_mask','Fail')
            assert 'Hold' in page.inner_text('#verdict')
        elif route:
            nav.nth(route).click()
        frames.append(frame(page, i, j, label))
        texts.append(page.inner_text('body'))
    assert len(set(texts)) == len(routes[i-1]) and not errors, (i, errors)
    dest = root / f'p{i}.gif'
    frames[0].save(dest, save_all=True, append_images=frames[1:], duration=3100, loop=0)
    page.set_viewport_size({'width':390,'height':844})
    page.goto(project['dashboard'],wait_until='domcontentloaded')
    nav.first.wait_for()
    page.wait_for_timeout(400)
    print('CAPTURE',i,dest.stat().st_size,'bytes',len(frames),'views, mobile width',page.evaluate('document.documentElement.scrollWidth'),flush=True)
    assert page.inner_text('body').strip() and not errors
    page.close()


if __name__ == '__main__':
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel='chrome')
        for project in json.loads(Path('projects.json').read_text()):
            record(browser,project)
        browser.close()
