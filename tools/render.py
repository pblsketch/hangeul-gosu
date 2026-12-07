# -*- coding: utf-8 -*-
"""rhwp(공개 HWP/HWPX 렌더러, @rhwp/core, MIT)로 쪽수와 쪽 그림(SVG, PNG=1이면 PNG도)을 만든다.
python3 render.py file.hwpx outdir
준비: tools/rhwp_www 폴더에 @rhwp/core의 rhwp.js와 rhwp_bg.wasm, 그리고 화면용 글꼴 woff를 넣는다(refs/external-tools.md).
준비는 bash tools/setup_renderer.sh. 환경 변수: RHWP_WWW(기본 tools/rhwp_www), SCALE(쪽 그림 배율, 기본 1), CHROME(크롬 실행 파일. 없으면 playwright의 chromium). 한글과 줄 높이가 조금 다르므로 마지막 확인은 한글에서 한다."""
import sys, os, json, asyncio, shutil, subprocess, time
from playwright.async_api import async_playwright
src, out = sys.argv[1], sys.argv[2]
www = os.environ.get('RHWP_WWW', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rhwp_www'))
DOCN = 'doc.hwpx' if os.environ.get('RHWP_PORT', '8765') == '8765' else f"doc-{os.environ['RHWP_PORT']}.hwpx"      # 렌더러를 함께 돌릴 때 서로 다른 파일
shutil.copy(src, os.path.join(www, DOCN))
open(os.path.join(www, 'blank.html'), 'w').write('<html><body></body></html>')
os.makedirs(out, exist_ok=True)
PORT = os.environ.get('RHWP_PORT', '8765')      # 렌더러를 여러 개 함께 돌릴 때 서로 다른 번호를 준다
srv = subprocess.Popen([sys.executable, '-m', 'http.server', PORT, '-d', www], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
# 쪽 그림에서 굵은 제목 글꼴(한글에만 있는 글꼴)이 보통 굵기로 대신 그려지지 않게, 굵은 글꼴 이름은 굵은 화면 글꼴(ng700)로 잇는다.
# 렌더러의 줄 나눔·쪽 나눔은 글꼴과 상관없이 같다(그림의 글자 굵기만 한글에 가까워진다).
_HEAVY = ['한컴 윤고딕 250', '한컴 말랑말랑 Bold', '한컴 윤체 B', 'HY견고딕', 'HY헤드라인M', '휴먼둥근헤드라인', '휴먼엑스포',
          'HY울릉도B', '양재튼튼체B', 'HY엽서M', 'HY궁서B', 'HY견명조']
_LIGHT = ['한컴 윤고딕 230', '한컴 윤고딕 240', '한컴 윤고딕 720', '한컴 윤고딕 740', '한컴 윤고딕 760', '한컴산뜻돋움', '한컴 말랑말랑 Regular', '한컴 윤체 L', 'HY중고딕']
HEAVY_CSS = ''.join('@font-face{font-family:"%s";src:url(http://localhost:' % f + os.environ.get('RHWP_PORT', '8765') + '/ng700.woff2)}' for f in _HEAVY) + \
            ''.join('@font-face{font-family:"%s";src:url(http://localhost:' % f + os.environ.get('RHWP_PORT', '8765') + '/ng400.woff2)}' for f in _LIGHT)


async def main():
    async with async_playwright() as p:
        exe = os.environ.get('CHROME') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None)
        b = await p.chromium.launch(args=['--no-sandbox'], **({'executable_path': exe} if exe else {}))      # 크롬이 없으면 playwright의 chromium을 쓴다
        pg = await b.new_page(viewport={'width': 900, 'height': 1200}, device_scale_factor=float(os.environ.get('SCALE', '1')))      # SCALE=2면 쪽 그림을 두 배로
        pg.on('console', lambda m: print('console:', m.text[:200]) if (m.type == 'error' and 'Failed to load resource' not in m.text and 'Access to font' not in m.text) else None)      # 글꼴 파일이 없다는 알림은 넘긴다
        await pg.goto('http://localhost:' + PORT + '/index.html')
        await pg.wait_for_function('window.ready === true', timeout=20000)
        res = await pg.evaluate(f'run("{DOCN}")')
        print('pages', res['n'])
        for i, s in enumerate(res['svgs']):
            open(os.path.join(out, f'r{i:02d}.svg'), 'w').write(s)
        # svg → png
        for i in (range(res['n']) if os.environ.get('PNG') else []):
            await pg.goto(f'http://localhost:{PORT}/blank.html')      # 같은 출처에서 열어야 화면 글꼴(woff)을 불러온다(about:blank에서는 막힌다)
            svg = res['svgs'][i]
            await pg.set_content('<html><head><style>' + HEAVY_CSS + '@font-face{font-family:"함초롬돋움";src:url(http://localhost:' + PORT + '/hcrdotum-normal.woff)}@font-face{font-family:"HCR Dotum";src:url(http://localhost:' + PORT + '/hcrdotum-normal.woff)}@font-face{font-family:"HY헤드라인M";src:url(http://localhost:' + PORT + '/hcrdotum-normal.woff)}@font-face{font-family:"맑은 고딕";src:url(http://localhost:' + PORT + '/ng400.woff2);font-weight:400}@font-face{font-family:"맑은 고딕";src:url(http://localhost:' + PORT + '/ng700.woff2);font-weight:700}@font-face{font-family:"Malgun Gothic";src:url(http://localhost:' + PORT + '/ng400.woff2);font-weight:400}@font-face{font-family:"Malgun Gothic";src:url(http://localhost:' + PORT + '/ng700.woff2);font-weight:700}body{margin:0;background:#fff}</style></head><body>' + svg + '</body></html>')
            await pg.wait_for_timeout(300)
            el = await pg.query_selector('svg')
            await el.screenshot(path=os.path.join(out, f'r{i:02d}.png'))
        await b.close()
try:
    asyncio.run(main())
finally:
    srv.terminate()
