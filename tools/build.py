# -*- coding: utf-8 -*-
"""JSON 문서 설계서 → HWPX. 파이썬을 쓰지 않는 AI나 사람도 같은 엔진으로 문서를 짓게 한다.

    python3 tools/build.py spec.json out.hwpx            # 짓기
    python3 tools/build.py spec.json out.hwpx --check    # 짓고 바로 점검(tools/check_all.py --no-render)
    python3 tools/build.py --parts                        # 쓸 수 있는 부품과 인자 목록(docs/parts.md와 같다)

설계서 꼴(자세한 것은 docs/spec.md)
{
  "preset": "formal",                       # formal | refined | casual
  "running_head": "2027 ○○ 운영 계획서",
  "page_number": true,
  "images": "images",                        # 그림 자리 폴더(설계서 파일 기준 상대 경로)
  "art_direction": {"topic": "…", "audience": "…", "setting": "…", "mood": "…"},
  "blocks": [
    ["cover", {"title": "제목", "subtitle": "부제", "org": "기관", "date": "2026. 12."}],
    ["toc"],
    ["page", 1],
    ["chapter", "Ⅰ", "연구의 개요"],
    ["section", 1, "연구의 필요성"],
    ["para", "줄글. 확인 못 한 숫자는 [[확인: 출처]]처럼 적으면 빨간 표시가 된다."],
    {"type": "table", "cols": [40, 100, 40], "header": ["항목", "내용", "금액"], "rows": [["도서", "보충", "3,000"]], "unit": "천 원"}
  ]
}
- 블록은 ["부품 이름", 위치 인자…, {이름 인자}] 또는 {"type": "부품 이름", 이름 인자…} 꼴이다. 부품은 gosu.Book의 메서드다.
- 대신할 그림은 ["scene", "books"] · ["spot", "아이콘"]처럼, 그림 자리는 ["자리 이름", ["scene", "books"], "주문 글"]처럼 적는다.
- "[[확인]]", "[[확인: 발행 정보]]", "[[○○]]"는 빨간 확인 표시가 된다(숫자를 지어내지 않는다).
"""
import sys, os, json, re, inspect, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'engine'))

SKIP = {'add', 'save', 'unsure', 'hue', 'ico', 'slot', 'pp_body', 'pp_bul', 'pp_cell_bul'}
ART_KEYS = {'art', 'scene', 'fallback'}


def _book_cls():
    from gosu import Book
    return Book


def parts():
    """부품 목록: (이름, 인자, 첫 줄 설명)."""
    Book = _book_cls()
    out = []
    for name, fn in inspect.getmembers(Book, predicate=inspect.isfunction):
        if name.startswith('_') or name in SKIP:
            continue
        sig = str(inspect.signature(fn)).replace('(self, ', '(').replace('(self)', '()')
        doc = (inspect.getdoc(fn) or '').split('\n')[0]
        out.append((name, sig, doc))
    return out


def _mark(s):
    """[[확인]] · [[확인: …]] · [[○○]] → 빨간 확인 표시."""
    def rep(m):
        t = m.group(1).strip()
        if t.startswith('○'):
            return '{c:C00000:' + t + '}'
        mm = re.match(r'^확인\s*[:：]\s*(.+)$', t)
        if mm:
            t = mm.group(1).strip() + ' 확인'
        return '{c:C00000:[' + t + ']}'
    return re.sub(r'\[\[(.+?)\]\]', rep, s)


def _conv(x, key=None):
    """JSON 값을 엔진이 받는 꼴로: 문자열의 확인 표시, 대신할 그림·그림 자리의 리스트 → 튜플."""
    if isinstance(x, str):
        return _mark(x)
    if isinstance(x, dict):
        return {k: _conv(v, k) for k, v in x.items()}
    if isinstance(x, list):
        y = [_conv(v) for v in x]
        if len(y) == 2 and y[0] in ('scene', 'spot') and isinstance(y[1], str):
            return tuple(y)      # 대신할 그림
        if key in ART_KEYS:
            return tuple(y)      # 그림 자리 (이름, 대신할 그림[, 주문 글])
        return y
    return x


def build(spec, out, base=None):
    Book = _book_cls()
    base = base or os.getcwd()
    kw = {k: spec[k] for k in ('preset', 'running_head', 'page_number') if k in spec}
    if spec.get('images'):
        kw['images'] = os.path.join(base, spec['images'])
    for k in ('fit_state', 'tight_state', 'toc_state'):
        if spec.get(k):
            kw[k] = os.path.join(base, spec[k])
    b = Book(**kw)
    if spec.get('art_direction'):
        b.art_direction(**spec['art_direction'])
    names = {n for n, _, _ in parts()}
    for i, blk in enumerate(spec.get('blocks', [])):
        if isinstance(blk, dict):
            blk = dict(blk)
            name = blk.pop('type', None)
            args, kwargs = [], blk
        elif isinstance(blk, list) and blk:
            name, rest = blk[0], blk[1:]
            kwargs = rest.pop() if (rest and isinstance(rest[-1], dict)) else {}
            args = rest
        else:
            raise ValueError(f'블록 {i}: 꼴을 알 수 없습니다: {blk!r}')
        if name not in names:
            raise ValueError(f'블록 {i}: 없는 부품 "{name}". 쓸 수 있는 부품: python3 tools/build.py --parts')
        try:
            getattr(b, name)(*[_conv(a) for a in args], **{k: _conv(v, k) for k, v in kwargs.items()})
        except TypeError as e:
            sig = dict((n, s) for n, s, _ in parts())[name]
            raise ValueError(f'블록 {i} "{name}": 인자가 맞지 않습니다({e}). 꼴: {name}{sig}') from None
    b.save(out)
    return out


def main():
    a = sys.argv[1:]
    if not a or a[0] in ('-h', '--help'):
        sys.exit(__doc__)
    if a[0] == '--parts':
        for n, s, d in parts():
            print(f'{n}{s}\n    {d}')
        return
    spec_path, out = a[0], a[1]
    spec = json.load(open(spec_path, encoding='utf8'))
    build(spec, out, base=os.path.dirname(os.path.abspath(spec_path)))
    print('saved', out)
    if '--check' in a:
        r = subprocess.run([sys.executable, os.path.join(HERE, 'check_all.py'), out, '--no-render'], capture_output=True, text=True)
        print(r.stdout[-1500:])


if __name__ == '__main__':
    main()
