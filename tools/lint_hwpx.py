# -*- coding: utf-8 -*-
"""hwpx 구조 점검: 한글에서 어긋나는 것으로 확인된 구조가 남아 있는지 본다.
1) 표 안의 표  2) 폭 6mm 미만 칸의 글자  3) 칸 안쪽 너비보다 넓은 그림  4) 색 꼬리표 바로 뒤의 탭
python3 lint_hwpx.py file.hwpx"""
import sys, zipfile, re
from lxml import etree
z = zipfile.ZipFile(sys.argv[1])
x = etree.fromstring(z.read('Contents/section0.xml'))
ns = {'hp': 'http://www.hancom.co.kr/hwpml/2011/paragraph'}
hdr = z.read('Contents/header.xml').decode('utf-8')
shade = {m.group(1) for m in re.finditer(r'<hh:charPr id="(\d+)"[^>]*shadeColor="(?!none)[^"]*"', hdr)}
U = 283.465
bad = 0
tbls = x.findall('.//hp:tbl', ns)
nested = [t for t in tbls if any(a.tag.endswith('}tc') for a in t.iterancestors())]
print('표', len(tbls), '표 안의 표', len(nested)); bad += len(nested)
narrow = wide = 0
for tc in x.findall('.//hp:tc', ns):
    w = int(tc.find('hp:cellSz', ns).get('width')) / U
    m = tc.find('hp:cellMargin', ns)
    inner = w - (int(m.get('left')) + int(m.get('right'))) / U
    txt = ''.join(t.text or '' for t in tc.findall('.//hp:t', ns)).strip()
    if w < 6.0 and txt:
        narrow += 1; print('  좁은 칸 글자:', round(w, 1), repr(txt[:12]))
    for pic in tc.findall('.//hp:pic', ns):
        pw = int(pic.find('hp:sz', ns).get('width')) / U
        if pw > inner + 0.05:
            wide += 1; print('  칸보다 넓은 그림:', round(pw, 2), '>', round(inner, 2))
print('좁은 칸 글자', narrow, '칸보다 넓은 그림', wide); bad += narrow + wide
tabs = 0
for p in x.findall('.//hp:p', ns):
    runs = p.findall('hp:run', ns)
    for a, b in zip(runs, runs[1:]):
        if a.get('charPrIDRef') in shade and b.find('hp:t/hp:tab', ns) is not None:
            tabs += 1
print('색 꼬리표 뒤 탭', tabs); bad += tabs
print('OK' if not bad else 'FAIL')
