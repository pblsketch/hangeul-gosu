# -*- coding: utf-8 -*-
"""hwpx 구조 점검: 한글에서 어긋나는 것으로 확인된 구조가 남아 있는지 본다.
1) 표 안의 표  2) 폭 6mm 미만 칸의 글자  3) 칸 안쪽 너비보다 넓은 그림  4) 색 꼬리표 바로 뒤의 탭
5) 시작하는 칸이 없는 표 줄(한글이 '파일을 읽거나 저장하는데 오류'로 파일을 열지 못한다)
6) 좌우 여백이 칸 너비보다 넓은 칸(한글이 칸을 넓혀 표가 오른쪽 끝선을 넘는다)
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
emptyr = 0
for t in tbls:
    for tr in t.findall('hp:tr', ns):
        if tr.find('hp:tc', ns) is None:
            emptyr += 1
    if int(t.get('rowCnt', '0')) != len(t.findall('hp:tr', ns)):
        emptyr += 1; print('  표 줄 수가 rowCnt와 다름:', t.get('rowCnt'), len(t.findall('hp:tr', ns)))
print('칸 없는 표 줄', emptyr); bad += emptyr
tightm = 0
for tc in x.findall('.//hp:tc', ns):
    w = int(tc.find('hp:cellSz', ns).get('width')) / U
    m = tc.find('hp:cellMargin', ns)
    if (int(m.get('left')) + int(m.get('right'))) / U > w - 0.5:
        tightm += 1
print('여백보다 좁은 칸', tightm); bad += tightm
print('OK' if not bad else 'FAIL')
