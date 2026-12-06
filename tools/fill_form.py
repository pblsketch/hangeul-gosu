# -*- coding: utf-8 -*-
"""받은 HWPX 양식에 내용만 채운다. 서식(글꼴, 표, 여백)은 건드리지 않는다.

    python3 tools/fill_form.py form.hwpx out.hwpx data.json

data.json
{
  "replace": {"{{학교명}}": "가람초등학교", "○○○○. ○○.": "2026. 12."},   글 안의 표시를 찾아 바꾼다
  "cells":   {"학교명": "가람초등학교", "담당자": "홍길동"},                  이름 칸을 찾아 그 오른쪽 칸을 채운다
  "below":   {"운영 목표": "읽기와 쓰기가 이어지는 교실"}                     이름 칸을 찾아 그 아래 칸을 채운다
}

- 한 문단 안에서 표시가 여러 글자 모양으로 나뉘어 있으면 그 문단의 글을 첫 글자 모양으로 합쳐 넣는다(보고에 '합침'으로 나온다).
- 채운 문단의 줄 배치 정보는 지운다. 한글이 열 때 다시 계산한다.
- 못 찾은 항목은 끝에 알린다. 하나라도 있으면 종료 코드 1.
- HWP(5.0) 양식은 먼저 한글이나 pyhwpxlib로 HWPX로 바꾼다.
"""
import sys, re, json, zipfile, shutil
from lxml import etree

HP = '{http://www.hancom.co.kr/hwpml/2011/paragraph}'
norm = lambda s: re.sub(r'\s', '', s or '')


def flat(t):
    """글 요소 하나의 글. 안에 든 탭·묶음 빈칸·줄 바꿈은 빈칸으로 본다."""
    out = t.text or ''
    for ch in t:
        out += ' ' + (ch.tail or '')
    return out


def own_ts(p):
    """문단 바로 아래 run의 글 요소(칸 안 표·도형의 글은 뺀다)."""
    return [t for r in p.findall(HP + 'run') for t in r.findall(HP + 't')]


def set_ptext(p, text):
    ts = own_ts(p)
    if not ts:
        runs = p.findall(HP + 'run')
        run = runs[0] if runs else etree.SubElement(p, HP + 'run', charPrIDRef='0')
        ts = [etree.SubElement(run, HP + 't')]
    for t in ts:
        for ch in list(t): t.remove(ch)
        t.text = ''
    ts[0].text = text
    for ls in p.findall(HP + 'linesegarray'): p.remove(ls)


def cell_paras(tc):
    sl = tc.find(HP + 'subList')
    return sl.findall(HP + 'p') if sl is not None else []


def cell_text(tc):
    return norm(''.join(''.join(flat(t) for t in own_ts(p)) for p in cell_paras(tc)))


def fill_cell(tc, value):
    ps = cell_paras(tc)
    if not ps: return False
    lines = value.split('\n')
    for i, p in enumerate(ps):
        set_ptext(p, lines[i] if i < len(lines) else '')
    if len(lines) > len(ps):      # 줄이 남으면 마지막 문단에 이어 붙인다
        set_ptext(ps[-1], ' '.join(lines[len(ps) - 1:]))
    return True


def main():
    src, out, data = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3], encoding='utf8'))
    rep, cells, below = data.get('replace', {}), data.get('cells', {}), data.get('below', {})
    done, merged = {}, []
    zin = zipfile.ZipFile(src)
    zout = zipfile.ZipFile(out, 'w')
    for info in zin.infolist():
        raw = zin.read(info.filename)
        if re.match(r'Contents/section\d+\.xml', info.filename):
            root = etree.fromstring(raw)
            # 1) 글 안의 표시 바꾸기
            for p in root.iter(HP + 'p'):
                ts = own_ts(p)
                if not ts: continue
                whole = ''.join(flat(t) for t in ts)
                for k, v in rep.items():
                    if k not in whole: continue
                    hit = False
                    for t in ts:
                        if len(t) == 0 and t.text and k in t.text:      # 한 글 요소 안에 그대로 있는 경우: 그 자리만 바꾼다
                            t.text = t.text.replace(k, v); hit = True
                    if not hit:      # 표시가 여러 글자 모양이나 탭·묶음 빈칸에 걸쳐 있음 → 문단 글을 합쳐 넣는다
                        set_ptext(p, whole.replace(k, v)); merged.append(k)
                    for ls in p.findall(HP + 'linesegarray'): p.remove(ls)
                    done[k] = done.get(k, 0) + 1
                    ts = own_ts(p); whole = ''.join(flat(t) for t in ts)
            # 2) 이름 칸 옆·아래 칸 채우기
            for tbl in root.iter(HP + 'tbl'):
                grid = {}
                for tr in tbl.findall(HP + 'tr'):
                    for tc in tr.findall(HP + 'tc'):
                        a = tc.find(HP + 'cellAddr'); s = tc.find(HP + 'cellSpan')
                        grid[(int(a.get('rowAddr')), int(a.get('colAddr')))] = (tc, int(s.get('rowSpan')), int(s.get('colSpan')))
                for (r, c), (tc, rs, cs) in list(grid.items()):
                    label = cell_text(tc)
                    for k, v in cells.items():
                        if label == norm(k) and (r, c + cs) in grid and fill_cell(grid[(r, c + cs)][0], v):
                            done['칸:' + k] = done.get('칸:' + k, 0) + 1
                    for k, v in below.items():
                        if label == norm(k) and (r + rs, c) in grid and fill_cell(grid[(r + rs, c)][0], v):
                            done['아래:' + k] = done.get('아래:' + k, 0) + 1
            head = re.match(rb'\s*<\?xml[^>]*\?>', raw)      # XML 선언은 받은 파일의 것을 그대로 둔다
            body = etree.tostring(root, encoding='UTF-8')
            body = body[body.index(b'?>') + 2:].lstrip() if body.startswith(b'<?xml') else body
            raw = (head.group(0) if head else b'<?xml version="1.0" encoding="UTF-8" standalone="yes" ?>') + body
        zi = zipfile.ZipInfo(info.filename, date_time=info.date_time)
        zi.compress_type = zipfile.ZIP_STORED if info.filename == 'mimetype' else zipfile.ZIP_DEFLATED
        zi.external_attr = info.external_attr
        zout.writestr(zi, raw)
    zout.close()
    missing = [k for k in rep if k not in done] + [k for k in cells if '칸:' + k not in done] + [k for k in below if '아래:' + k not in done]
    for k, n in done.items(): print(f'  채움 {k} ({n}곳)')
    for k in sorted(set(merged)): print(f'  합침 {k}: 그 문단의 글자 모양이 첫 글자 모양으로 통일됨')
    for k in missing: print(f'  못 찾음 {k}')
    print(f'채움 {len(done)}종, 못 찾음 {len(missing)}종 → {out}')
    sys.exit(1 if missing else 0)


if __name__ == '__main__':
    main()
