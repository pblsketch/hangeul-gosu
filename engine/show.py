# -*- coding: utf-8 -*-
"""과제·영역 색으로 나눈 도식들(Book이 물려받는다). 모두 한글 도형과 표라 받은 사람이 글자와 색을 고칠 수 있다.

학습한 계획서·보고서 47편에서 사람이 자주 쓰고 읽기 좋았던 꼴을 골랐다.
- pillars: 주제 띠 → 과제 기둥(큰 번호 원, 색 테 카드, 색 화살표, 결과 칸) → 성과 띠
- swot(style='petal'): 가운데로 모이는 꽃잎 네 장(큰 글자 S·W·O·T) + 색 머리 전략 칸
- chevrons: 화살 띠(옅은 색에서 짙은 색으로, 아이콘) + 띠 아래 항목
- venn: 겹친 원 두세 개(반투명) + 가운데 이름
- radial: 가운데 원을 둘러싼 영역 원(3~8개). 설명이 있으면 가운데 원 + 양옆 카드
- voices: 아이콘 얼굴 + 말풍선(설문·면담에서 들은 말)
- logo: 낱자마다 과제 색을 입힌 프로그램 이름(줄 안 표기)
- keyline: ★ 핵심 문장 띠
"""
import math
from hwpx import Cell
import shapes as S
from art import tint, shade, mix, ink_on


def _need(x, what, lo=1):
    if not x or len(x) < lo:
        raise ValueError(f'{what}: 항목이 {lo}개 이상 있어야 합니다')
    return x


class Show:
    # ------------------------------------------------------------------ 색
    def series(self, i):
        """i번째 과제·영역 색. 팔레트(4색)를 넘으면 두 칸 건너 색끼리 섞은 색을 이어 써서 이웃한 조각이 같은 색이 되지 않게 한다."""
        if not self._mh():
            return self.C['accent']
        P = self.P
        m = len(P)
        if i < m or m < 3:
            return P[i % m]
        from art import deepen
        j = i - m
        return deepen(mix(P[j % m], P[(j + 2) % m], 0.5))

    def logo(self, text, parts=None, bold=True):
        """프로그램 이름을 낱자(또는 parts로 나눈 조각)마다 과제 색으로. 줄 안 표기를 돌려준다: b.para(b.logo('READ') + ' 모형은 …')"""
        segs = parts or list(text)
        out, k = [], 0
        for s in segs:
            if not s.strip() or not s.isalnum():
                out.append(s)
                continue
            col = shade(self.series(k), 0.05)
            out.append(f'{{{"g" if bold else "c"}:{col[1:]}:{s}}}')
            k += 1
        return ''.join(out)

    def _balance(self, text, w, size, maxl=3):
        """좁은 자리(원·말풍선·띠 막대 이름)의 글을 어절 자리에서 고르게 나눈다(↵). 가장 긴 줄이 가장 짧아지는 자리를 고르고,
        한두 글자만 남는 줄과 '한 학기'처럼 붙어야 할 말이 갈리는 일을 줄인다. 띄어 쓰지 않은 '자문·일반화' 같은 말은 가운뎃점 뒤에서 나눈다."""
        import re as _re, itertools
        if '↵' in text or (' ' not in text and '·' not in text):
            return text
        est = lambda t: self.D.est_mm(t, size) * 1.04
        if est(text) <= w * 0.92:
            return text
        units, joins = [], []      # 나눌 수 있는 조각과, 나누지 않을 때 뒤에 붙일 것(띄어쓰기 또는 없음)
        for word in text.split(' '):
            pcs = _re.findall(r'[^·]+·?|·', word) or [word]
            for j, pc in enumerate(pcs):
                units.append(pc)
                joins.append('' if j < len(pcs) - 1 else ' ')
        if len(units) < 2:
            return text

        def join(a, b):
            return ''.join(units[i] + (joins[i] if i < b - 1 else '') for i in range(a, b))
        best = None
        for k in range(2, maxl + 1):
            for cut in itertools.combinations(range(1, len(units)), k - 1):
                parts = [join(a, b) for a, b in zip((0,) + cut, cut + (len(units),))]
                widths = [est(x) for x in parts]
                if max(widths) > w * 0.95:
                    continue
                short = min(len(x.replace(' ', '').replace('·', '')) for x in parts)
                score = (k, max(widths) - min(widths) + (8.0 if short <= 2 else 0.0)
                         + sum(30.0 for x in parts[:-1] if x.split(' ')[-1] in ('한', '두', '세', '네', '첫', '각', '및', '그', '이', '저', '새', '옛')))
                if best is None or score < best[0]:
                    best = (score, parts)
            if best:
                break
        return '↵'.join(best[1]) if best else text

    def _alpha(self, xml, a):
        """도형 채우기 투명도(0~255, 클수록 투명). 한글의 '채우기 투명도'와 같다."""
        return xml.replace('alpha="0"/></hc:fillBrush>', f'alpha="{int(a)}"/></hc:fillBrush>', 1)

    def _bul_ps(self, items, size, color=None, mark='·', line=None):
        d = self.D
        line = line or self.T['line']['table']
        return [d.p(f'{mark}⇥{x}', pp=d.pp(align='LEFT', line=line, left=2.6, indent=-2.6, tab=1, keep_word=True), size=size, color=color or self.C['text'],
                    font=self.F['table']) for x in items]

    def _bul_h(self, items, w, size, line=None):
        line = line or self.T['line']['table']
        return sum(self._th(x, w - 2.8, size, line) for x in items)

    # ------------------------------------------------------------------ ★ 핵심 문장 띠
    def keyline(self, text, mark='★', color=None, size=None, style=None):
        """핵심 문장 한 줄을 띠로 세운다. 한 문서에 한두 번만. style: star(격식형: 별 칸 + 옅은 바탕) | rule(정제형: 위아래 선 사이 굵은 글) |
        marker(캐주얼형: 형광 띠). 정하지 않으면 프리셋을 따른다."""
        d, C, F, G = self.D, self.C, self.F, self.G
        col = color or C['pop']
        size = size or self.Z['body'] + 0.4
        style = style or {'formal': 'star', 'refined': 'rule', 'casual': 'marker'}.get(self.look, 'star')
        if style == 'rule':
            h = round(max(self._th(text, self.W - 8.0, size + 0.6, 135) + 4.4, 10.0), 1)
            t = d.table([self.W], [[Cell(text, bfid=d.bf(t=('SOLID', 0.8, col), b=('SOLID', 0.25, col)), align='LEFT', va='CENTER', size=size + 0.6, bold=True,
                                         color=shade(col, 0.35), line=135, margin=(1.0, 1.0, 1.6, 1.6), font=F['head'], word=True)]], heights=[h], grid=False)
            return self._obj(t, prev=1.6, nxt=1.6)
        if style == 'marker':
            return self.para(f'{{m:{tint(col, 0.72)[1:]}:{text}}}', prev=1.2)
        w0 = 9.0
        h = round(max(self._th(text, self.W - w0 - 5.0, size, 135) + 3.0, 9.0), 1)
        if mark == '★':      # 글자(그림 문자) 대신 한글 도형으로 그린 별
            sp = [(2.5 + (2.5 if k % 2 == 0 else 1.05) * math.cos(math.radians(-90 + 36 * k)), 2.4 + (2.5 if k % 2 == 0 else 1.05) * math.sin(math.radians(-90 + 36 * k))) for k in range(10)]
            mk = Cell([d.p_obj(G.poly(sp, fill='#FFFFFF', line=S.NOLINE), pp=d.pp(align='CENTER', line=100))], bfid=d.bf(fill=col), va='CENTER', margin=(0, 0, 0, 0))
        else:
            mk = Cell(mark, bfid=d.bf(fill=col), align='CENTER', va='CENTER', size=size + 1.0, bold=True, color='#FFFFFF', margin=(0, 0, 0, 0))
        t = d.table([w0, self.W - w0], [[mk,
                                         Cell(text, bfid=d.bf(fill=tint(col, 0.9)), va='CENTER', size=size, bold=True, color=shade(col, 0.55), line=135,
                                              margin=(3.0, 2.0, 1.0, 1.0), font=F['head'], word=True)]], heights=[h], grid=False)
        self._obj(t, prev=1.2, nxt=1.2)

    # ------------------------------------------------------------------ 과제 기둥형 모형
    def pillars(self, items, top=None, bottom=None, size=None, gap=3.0, arrow=True, mono=False):
        """주제 띠 → 과제 기둥 → 성과 띠. items = [(제목, 부제, [항목…], 결과), …](2~4개).
        부제는 영문 이름이나 한 줄 풀이(없으면 ''). 결과는 기둥 아래 색 칸의 글. top·bottom은 위아래 띠의 글.
        mono=True면 기둥을 주색 하나로 칠한다(과제가 색으로 갈릴 까닭이 없는 결재 문서 등)."""
        d, C, F, G = self.D, self.C, self.F, self.G
        n = len(_need(items, 'pillars', 2))
        size = size or self.Z['table']
        if top:
            self._band(top, C['accent'], '#FFFFFF', size + 1.6, nxt=0.4)
        w = round((self.W - gap * (n - 1)) / n, 2)
        ws = []
        for i in range(n):
            ws += [w] + ([gap] if i < n - 1 else [])
        ws[-1] = round(self.W - sum(ws[:-1]), 2)
        dn = 11.0
        r0, r1, r2, r3, r4 = [], [], [], [], []
        hh = hb = hr = 0.0
        for i, it in enumerate(items):
            title, sub, bl, res = (list(it) + ['', [], ''])[:4]
            col = C['accent'] if mono else self.series(i)
            ln = ('SOLID', 0.5, col)
            tp = d.p(f'{i + 1}', pp=d.pp(align='CENTER', line=100), size=15, bold=True, color='#FFFFFF', font=F['num'])
            circ = G.el('ellipse', dn, dn, text=tp, fill=col, line=('SOLID', 0.9, '#FFFFFF'), margin=(0, 0, 0, 0))
            r0.append(Cell([d.p_obj(circ, pp=d.pp(align='CENTER', line=100))], va='BOTTOM', margin=(0, 0, 0, 0)))
            ps = [d.p(title, pp=d.pp(align='CENTER', line=118, keep_word=True), size=size + 1.8, bold=True, color=shade(col, 0.1), font=F['head'])]
            if sub:
                ps.append(d.p(sub, pp=d.pp(align='CENTER', line=115, prev=0.4, keep_word=True), size=size, color=mix(col, C['muted'], 0.4), font=F['table']))
            r1.append(Cell(ps, bfid=d.bf(fill=tint(col, 0.9), t=ln, l=ln, r=ln, b=('SOLID', 0.2, tint(col, 0.5))), va='CENTER', margin=(1.6, 1.6, 1.4, 1.2)))
            hh = max(hh, self._th(title, w - 3.2, size + 1.8, 118) + (self._th(sub, w - 3.2, size, 115) + 0.4 if sub else 0) + 2.8)
            r2.append(Cell(self._bul_ps(bl, size + 0.4), bfid=d.bf(l=ln, r=ln, b=ln), va='TOP', margin=(2.2, 1.8, 1.4, 1.2)))
            hb = max(hb, self._bul_h(bl, w - 4.0, size + 0.4) + 2.8)
            if arrow:
                r3.append(Cell([d.p_obj(G.poly([(0, 0), (8.0, 0), (4.0, 4.4)], fill=tint(col, 0.25), line=S.NOLINE), pp=d.pp(align='CENTER', line=100))],
                               va='CENTER', margin=(0, 0, 0, 0)))
            r4.append(Cell(res, bfid=d.bf(fill=col), align='CENTER', va='CENTER', size=size + 0.2, bold=True, color='#FFFFFF', line=125, margin=(1.6, 1.6, 1.0, 1.0),
                           font=F['head'], word=True))
            hr = max(hr, self._th(res, w - 3.2, size + 0.2, 125) + 2.4)
            if i < n - 1:
                for r in (r0, r1, r2, r3, r4):
                    r.append(Cell(''))
        rows = [r0, r1, r2] + ([r3] if arrow else []) + [r4]
        hs = [dn + 0.6, round(hh, 1), round(hb, 1)] + ([6.4] if arrow else []) + [round(max(hr, 8.0), 1)]
        self._obj(d.table(ws, rows, heights=hs, grid=False), prev=0.6 if top else 1.0, nxt=0.4 if bottom else 1.0)
        if bottom:
            self._band(bottom, tint(C['accent'], 0.88), shade(C['accent'], 0.35), size + 0.8, line=('SOLID', 0.4, C['accent']), prev=0.6)

    def _band(self, text, fill, color, size, line=None, prev=0.6, nxt=0.6, h=None):
        """가로 띠(둥근 판) 한 줄: 주제·비전·성과."""
        d, F, G = self.D, self.F, self.G
        h = h or round(max(self._th(text, self.W - 12.0, size, 120) + 3.2, 8.6), 1)
        tp = d.p(text, pp=d.pp(align='CENTER', line=120, keep_word=True), size=size, bold=True, color=color, font=F['head'])
        shp = G.el('rect', self.W, h, text=tp, fill=fill, line=line or S.NOLINE, round_=50, margin=(5.0, 5.0, 0.6, 0.6))
        self.add(d.p_obj(shp, pp=d.pp(align='CENTER', line=100, prev=prev, nxt=nxt, keep_next=True)))

    # ------------------------------------------------------------------ 꽃잎형 SWOT
    def swot_petal(self, S_=(), W_=(), O_=(), T_=(), strategy=None, size=None, labels=None):
        """가운데로 모이는 꽃잎 네 장(S·W·O·T 큰 글자) + 양옆 항목 + 색 머리 전략 칸."""
        d, C, F, G = self.D, self.C, self.F, self.G
        size = size or self.Z['table']
        labels = labels or {'S': ('강점', 'Strength'), 'W': ('약점', 'Weakness'), 'O': ('기회', 'Opportunity'), 'T': ('위협', 'Threat')}
        cols = {'S': self.series(0), 'W': self.series(1), 'O': self.series(2), 'T': self.series(3)}
        P, g = 22.0, 1.2
        tw = round((self.W - 2 * P - g) / 2, 2)
        R, r = 9.0, 1.6
        rad = {'S': (R, R, r, R), 'W': (R, R, R, r), 'O': (R, r, R, R), 'T': (r, R, R, R)}

        def petal(k):
            tp = d.p(k, pp=d.pp(align='CENTER', line=100), size=30, bold=True, color='#FFFFFF', font=F['num'])
            shp = G.poly(S.g_round(P, P, rad[k], n=8), text=tp, fill=cols[k], line=S.NOLINE, margin=(0, 0, 0, 0))
            return Cell([d.p_obj(shp, pp=d.pp(align='CENTER', line=100))], va='CENTER' if False else ('BOTTOM' if k in 'SW' else 'TOP'), margin=(0, 0, 0, 0))

        def txt(k, xs, right):
            col = cols[k]
            ko, en = labels[k]
            ps = [d.p(f'{{b:{shade(col, 0.1)[1:]}:{ko}}} {{s:{mix(col, C["muted"], 0.5)[1:]}:{en}}}', pp=d.pp(align='LEFT', line=115, nxt=0.8),
                      size=size + 1.4, bold=True, font=F['head'], color=C['ink'])]
            ps += self._bul_ps(xs, size + 0.4)
            ln = ('SOLID', 0.4, col)
            return Cell(ps, bfid=d.bf(fill=tint(col, 0.93), t=ln, b=ln, l=None if right else ln, r=ln if right else None), va='CENTER',
                        margin=(2.4, 2.4, 1.2, 1.2) if not right else (2.4, 2.4, 1.2, 1.2))

        def hgt(a, b):
            return round(max(P, max(self._lh(size + 1.4, 115) + 0.8 + self._bul_h(x, tw - 4.8, size + 0.4) + 2.6 for x in (a, b))), 1)
        sp = Cell('')
        rows = [[txt('S', S_, False), petal('S'), sp, petal('W'), txt('W', W_, True)],
                [Cell(''), Cell(''), Cell(''), Cell(''), Cell('')],
                [txt('O', O_, False), petal('O'), sp, petal('T'), txt('T', T_, True)]]
        # 꽃잎은 오른쪽 위·왼쪽 위·오른쪽 아래·왼쪽 아래 칸 끝에 붙어 가운데에서 만난다
        self._obj(d.table([tw, P, g, P, round(self.W - tw - 2 * P - g, 2)], rows, heights=[hgt(S_, W_), g, hgt(O_, T_)], grid=False), prev=1.0,
                  nxt=2.4 if strategy else 1.0)
        if strategy:
            self._swot_strategy(strategy, cols, size)

    def _swot_strategy(self, strategy, cols, size):
        """SO·WO·ST·WT 전략 칸(색 머리 + 옅은 바탕). cols = {'S': 색, …}."""
        d, C, F = self.D, self.C, self.F
        keys = [k for k in ('SO', 'WO', 'ST', 'WT') if k in strategy]
        half = round((self.W - 3.0) / 2, 2)
        sub = {'SO': '강점으로 기회를 살림', 'WO': '기회로 약점을 메움', 'ST': '강점으로 위협을 막음', 'WT': '약점과 위협을 줄임'}
        for a in range(0, len(keys), 2):
            pair = keys[a:a + 2]
            hdr, body, hb = [], [], 0.0
            for j, k in enumerate(pair):
                col = {'SO': cols['S'], 'WO': cols['W'], 'ST': cols['O'], 'WT': cols['T']}[k]
                hdr.append(Cell(f'{k} 전략  {{s:FFFFFF:{sub[k]}}}', bfid=d.bf(fill=col), va='CENTER', size=size + 0.6, bold=True, color='#FFFFFF', margin=(2.4, 1.0, 0.6, 0.6),
                                font=F['head']))
                body.append(Cell(strategy[k], bfid=d.bf(fill=tint(col, 0.94), b=('SOLID', 0.3, col)), va='TOP', size=size, color=C['text'], line=135,
                                 margin=(2.4, 2.0, 1.2, 1.2)))
                hb = max(hb, self._th(strategy[k], half - 4.6, size, 135) + 2.6)
                if j == 0 and len(pair) == 2:
                    hdr.append(Cell(''))
                    body.append(Cell(''))
            ws = [half, 3.0, round(self.W - half - 3.0, 2)] if len(pair) == 2 else [self.W]
            self._obj(d.table(ws, [hdr, body], heights=[7.0, round(hb, 1)], grid=False), prev=0.0 if a == 0 else 1.6, nxt=1.0 if a + 2 >= len(keys) else 0.0)


    @staticmethod
    def _sector(cx, cy, R, r0, a0, a1, step=3.0):
        """고리 조각(바깥 반지름 R, 안 반지름 r0, 각도 a0→a1, 도)의 둘레 점."""
        k = max(2, int(abs(a1 - a0) / step) + 1)
        outer = [(cx + R * math.cos(math.radians(a0 + (a1 - a0) * i / k)), cy + R * math.sin(math.radians(a0 + (a1 - a0) * i / k))) for i in range(k + 1)]
        if r0 <= 0:
            return [(cx, cy)] + outer
        inner = [(cx + r0 * math.cos(math.radians(a1 - (a1 - a0) * i / k)), cy + r0 * math.sin(math.radians(a1 - (a1 - a0) * i / k))) for i in range(k + 1)]
        return outer + inner

    # ------------------------------------------------------------------ 고리 모형
    def ring(self, items, center='', side=None, size=None, dia=None, inner=0.5, sub=''):
        """조각 고리 모형: 가운데 원(이름) 둘레를 영역 조각이 감싼다. items = [(이름, 짧은 글), …](3~8개).
        조각 안에 이름(흰 글자)을 조각 가운데에 맞춰 넣는다. side=[(머리, 글), …]이면 오른쪽에 번호 매긴 설명.
        학습한 계획서에서 교수·학습 모형, 운영 체계를 보일 때 가장 많이 쓴 꼴이다."""
        d, C, F, G = self.D, self.C, self.F, self.G
        n = len(_need(items, 'ring', 3))
        size = size or self.Z['table']
        D = dia or (min(self.W * 0.47, 82.0) if side else min(self.W * 0.6, 100.0))
        pad = 2.6
        R = D / 2
        r0 = R * inner
        cx = cy = R + pad
        Wg = Hg = D + 2 * pad
        kids = [G.el('ellipse', D + 4.0, D + 4.0, fill=None, line=('DOT', 0.3, tint(C['accent'], 0.4)), at=(cx - R - 2.0, cy - R - 2.0), level=1)]
        span = 360.0 / n
        gap = 1.4
        base = -90 - span / 2
        labels = []
        for i, it in enumerate(items):
            col = self.series(i)
            a0, a1 = base + i * span + gap / 2, base + (i + 1) * span - gap / 2
            kids.append(G.poly(self._sector(cx, cy, R, r0, a0, a1), fill=col, line=S.NOLINE, at=(0, 0), level=1))
            am = math.radians((a0 + a1) / 2)
            rm = (R + r0) / 2
            mx, my = cx + rm * math.cos(am), cy + rm * math.sin(am)
            chord = 2 * rm * math.sin(math.radians(span / 2)) * 0.86
            band = (R - r0) * 0.92 / max(abs(math.cos(am)), 0.35)      # 가로 글 상자가 고리 띠 안에 들게(가운데 원·바깥 둘레를 넘지 않게)
            bw = max(min(chord, band), 12.0)
            name = it[0]
            short = it[1] if len(it) > 1 else ''
            ns = size + (1.2 if n <= 5 else 0.6)
            nm = self._balance(name, bw, ns)
            tp = d.p(nm, pp=d.pp(align='CENTER', line=112), size=ns, bold=True, color=ink_on(col), font=F['head'])
            bh = self._th(nm, bw, ns, 112)
            if short and n <= 6:
                sh = self._balance(short, bw, size - 0.6)
                tp += d.p(sh, pp=d.pp(align='CENTER', line=112, prev=0.3), size=size - 0.6, color=ink_on(col), font=F['table'])
                bh += self._th(sh, bw, size - 0.6, 112) + 0.3
            labels.append(self._tbox(tp, bw, bh + 0.8, mx - bw / 2, my - (bh + 0.8) / 2))
        kids += labels
        cd = 2 * r0 - 3.0
        tp = d.p(self._balance(center.replace('↵', ' '), cd * 0.7, size + 2.0) if '↵' not in center else center, pp=d.pp(align='CENTER', line=112),
                 size=size + 2.0, bold=True, color=C['ink'], font=F['head'])
        if sub:
            tp += d.p(sub, pp=d.pp(align='CENTER', line=112, prev=0.4), size=size - 0.4, color=C['muted'], font=F['table'])
        kids.append(G.el('ellipse', cd, cd, text=tp, fill='#FFFFFF', line=('SOLID', 0.8, tint(C['accent'], 0.25)), margin=(1.0, 1.0, 0.4, 0.4),
                         at=(cx - cd / 2, cy - cd / 2), level=1, valign='CENTER'))
        grp = G.group(Wg, Hg, kids)
        if not side:
            return self.add(d.p_obj(grp, pp=d.pp(align='CENTER', line=100, prev=1.2, nxt=1.2)))
        self._with_side(grp, Wg, Hg, side, size, numbered=True)

    def _with_side(self, grp, Wg, Hg, side, size, numbered=False):
        """왼쪽 도식 + 오른쪽 설명(색 점 또는 색 번호 + 머리 + 글). 설명은 도식 높이 가운데에 맞춘다."""
        d, C, F = self.D, self.C, self.F
        tw = self.W - Wg - 5.0
        ps = []
        for i, (hd, body) in enumerate(side):
            col = self.series(i)
            mark = f'{{g:{col[1:]}:{i + 1:02d}}}' if numbered else f'{{c:{col[1:]}:●}}'
            ps.append(d.p(f'{mark} {{b:{shade(col, 0.1)[1:]}:{hd}}}', pp=d.pp(align='LEFT', line=120, prev=0 if i == 0 else 2.0, keep_word=True),
                          size=size + 0.8, bold=True, color=C['ink'], font=F['head']))
            ps.append(d.p(body, pp=d.pp(align='LEFT', line=145, prev=0.5, left=5.4 if numbered else 4.2, keep_word=True), size=size + 0.4, color=C['text'],
                          font=F['body']))
        t = d.table([Wg + 5.0, tw], [[Cell([d.p_obj(grp, pp=d.pp(align='LEFT', line=100))], va='CENTER', margin=(0, 0, 0, 0)),
                                       Cell(ps, va='CENTER', margin=(2.0, 0.6, 0.6, 0.6))]], heights=[Hg + 1.0], grid=False)
        self._obj(t, prev=1.0, nxt=1.0)

    # ------------------------------------------------------------------ 벌집 모형
    def hexagons(self, items, center=None, size=None, hx=None, side=None):
        """벌집 모형: 가운데 육각형(center = (이름, 짧은 글)) 둘레에 영역 육각형 2~6개. items = [(이름, 짧은 글), …].
        육각형마다 이름과 짧은 글을 가운데에 맞춘다. 가운데는 짙은 주색, 둘레는 과제 색."""
        d, C, F, G = self.D, self.C, self.F, self.G
        n = len(_need(items, 'hexagons', 2))
        size = size or self.Z['table']
        Rh = hx or (17.0 if side else 19.0)
        gap = 1.2
        dist = math.sqrt(3) * Rh + gap
        cells = [((0.0, 0.0), center, C['ink'])] if center else []
        angs = [-90 + 60 * k for k in range(6)]      # 위부터 시계 방향(둘레 자리)
        for i, it in enumerate(items[:6]):
            a = math.radians(angs[i] + 30)      # 뾰족 위 육각형의 이웃 방향(0°+60°k): 변끼리 마주 본다
            cells.append(((dist * math.cos(a), dist * math.sin(a)), it, self.series(i)))
        xs = [c[0][0] for c in cells]
        ys = [c[0][1] for c in cells]
        pad = 1.2
        hw = Rh * math.sqrt(3) / 2      # 뾰족 위 육각형: 가로 반폭 √3/2·R, 세로 반높이 R
        ox, oy = -min(xs) + hw + pad, -min(ys) + Rh + pad
        Wg = max(xs) - min(xs) + 2 * hw + 2 * pad
        Hg = max(ys) - min(ys) + 2 * Rh + 2 * pad
        kids, texts = [], []
        for (x, y), it, col in cells:
            px, py = x + ox, y + oy
            pts = [(px + (Rh - gap / 2) * math.cos(math.radians(30 + 60 * k)), py + (Rh - gap / 2) * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
            is_c = center is not None and it is center
            fill = col if is_c else tint(col, 0.86)
            kids.append(G.poly(pts, fill=fill, line=('SOLID', 0.6, col) if not is_c else ('SOLID', 0.8, '#FFFFFF'), at=(0, 0), level=1))
            name, short = it[0], (it[1] if len(it) > 1 else '')
            bw = Rh * 1.38
            tc = '#FFFFFF' if is_c else shade(col, 0.35)
            ns = size + (2.0 if is_c else 1.2)
            nm = self._balance(name, bw, ns)
            tp = d.p(nm, pp=d.pp(align='CENTER', line=112), size=ns, bold=True, color=tc, font=F['head'])
            bh = self._th(nm, bw, ns, 112)
            if short:
                sh = self._balance(short, bw, size - 0.4)
                tp += d.p(sh, pp=d.pp(align='CENTER', line=115, prev=0.4), size=size - 0.4, color=tc if is_c else shade(col, 0.55), font=F['table'])
                bh += self._th(sh, bw, size - 0.4, 115) + 0.4
            texts.append(self._tbox(tp, bw, bh + 0.8, px - bw / 2, py - (bh + 0.8) / 2))
        grp = G.group(Wg, Hg, kids + texts)
        if not side:
            return self.add(d.p_obj(grp, pp=d.pp(align='CENTER', line=100, prev=1.2, nxt=1.2)))
        self._with_side(grp, Wg, Hg, side, size)

    # ------------------------------------------------------------------ 원형 SWOT
    def swot_circle(self, S_=(), W_=(), O_=(), T_=(), strategy=None, size=None, labels=None, center='SWOT'):
        """원을 넷으로 나눈 SWOT(조각마다 큰 글자) + 양옆 항목 칸 + 전략 칸. 항목은 원 쪽으로 붙어 읽는 차례가 원과 같다."""
        d, C, F, G = self.D, self.C, self.F, self.G
        size = size or self.Z['table']
        labels = labels or {'S': ('강점', 'Strength'), 'W': ('약점', 'Weakness'), 'O': ('기회', 'Opportunity'), 'T': ('위협', 'Threat')}
        cols = {'S': self.series(0), 'W': self.series(1), 'O': self.series(2), 'T': self.series(3)}
        D = 50.0
        pad = 1.0
        R = D / 2
        cx = cy = R + pad
        kids = []
        quad = {'W': (-90, 0), 'T': (0, 90), 'O': (90, 180), 'S': (180, 270)}
        for k, (a0, a1) in quad.items():
            kids.append(G.poly(self._sector(cx, cy, R, R * 0.36, a0 + 1.2, a1 - 1.2), fill=cols[k], line=S.NOLINE, at=(0, 0), level=1))
            am = math.radians((a0 + a1) / 2)
            mx, my = cx + R * 0.68 * math.cos(am), cy + R * 0.68 * math.sin(am)
            tp = d.p(k, pp=d.pp(align='CENTER', line=100), size=24, bold=True, color=ink_on(cols[k]), font=F['num'])
            kids.append(self._tbox(tp, 12.0, 11.0, mx - 6.0, my - 5.5))
        cd = R * 0.72 - 2.0
        tp = d.p(center, pp=d.pp(align='CENTER', line=100), size=size + 0.6, bold=True, color=C['ink'], font=F['head'])
        kids.append(G.el('ellipse', cd, cd, text=tp, fill='#FFFFFF', line=('SOLID', 0.6, tint(C['accent'], 0.3)), margin=(0, 0, 0, 0),
                         at=(cx - cd / 2, cy - cd / 2), level=1, valign='CENTER'))
        Wg = Hg = D + 2 * pad
        grp = G.group(Wg, Hg, kids)
        tw = round((self.W - Wg - 6.0) / 2, 2)

        def txt(k, xs, right):
            col = cols[k]
            ko, en = labels[k]
            ps = [d.p(f'{{b:{shade(col, 0.1)[1:]}:{ko}}} {{s:{mix(col, C["muted"], 0.5)[1:]}:{en}}}', pp=d.pp(align='LEFT', line=115, nxt=0.8),
                      size=size + 1.4, bold=True, font=F['head'], color=C['ink'])]
            ps += self._bul_ps(xs, size + 0.2)
            ln = ('SOLID', 0.5, col)
            return Cell(ps, bfid=d.bf(fill=tint(col, 0.94), t=ln, b=None, l=None, r=None), va='CENTER', margin=(2.0, 2.0, 1.2, 1.2))

        hh = max(Hg / 2 - 0.5, max(self._lh(size + 1.4, 115) + 0.8 + self._bul_h(x, tw - 4.0, size + 0.2) + 2.6 for x in (S_, W_, O_, T_)))
        rows = [[txt('S', S_, False), Cell([d.p_obj(grp, pp=d.pp(align='CENTER', line=100))], rs=2, va='CENTER', margin=(0, 0, 0, 0)), txt('W', W_, True)],
                [txt('O', O_, False), txt('T', T_, True)]]
        self._obj(d.table([tw, round(self.W - 2 * tw, 2), tw], rows, heights=[round(hh, 1), round(hh, 1)], grid=False), prev=1.0, nxt=2.4 if strategy else 1.0)
        if strategy:
            self._swot_strategy(strategy, cols, size)

    # ------------------------------------------------------------------ 100% 띠 막대
    def stack(self, items, total=None, unit='', h=9.0, size=None, label='', fmt='{:,.0f}'):
        """구성비 띠 막대(가로 100%): items = [(이름, 값), …](2~6개). 칸 너비가 값에 비례하는 한 줄 표라 한글에서 숫자와 색을 고친다.
        아래 줄에 이름·값·비율을 같은 너비로 단다. 값은 받은 자료의 숫자만."""
        d, C, F = self.D, self.C, self.F
        n = len(_need(items, 'stack', 2))
        size = size or self.Z['table']
        tot = total or sum(v for _, v in items)
        lw = 0.0
        if label:
            lw = 24.0
        avail = self.W - lw
        mw = max([self.D.est_mm(x, size) for nm, _ in items for x in nm.replace('·', '· ').split()] +
                 [self.D.est_mm(fmt.format(v) + unit, size) for _, v in items]) + 4.0      # 이름의 가장 긴 어절과 값이 한 줄에 들어가는 너비
        ws = [max(avail * v / tot, min(mw, avail / n * 0.9), 14.0) for _, v in items]      # 작은 조각도 이름·값이 세로로 갈리지 않을 만큼
        k = avail / sum(ws)
        ws = [round(w * k, 2) for w in ws]
        ws[-1] = round(avail - sum(ws[:-1]), 2)
        r0, r1 = [], []
        if label:
            r0.append(Cell(label, align='CENTER', va='CENTER', size=size, bold=True, color=C['ink'], font=F['head'], word=True))
        for i, ((name, v), w) in enumerate(zip(items, ws)):
            col = self.series(i)
            pct = v / tot * 100
            r0.append(Cell(f'{pct:.1f}%'.replace('.0%', '%') if w >= 12 else '', bfid=d.bf(fill=col, r=('SOLID', 0.6, '#FFFFFF')), align='CENTER', va='CENTER',
                           size=size + 0.6, bold=True, color=ink_on(col), margin=(0.4, 0.4, 0, 0), font=F['num']))
            txt = self._balance(name, w - 2.4, size)
            r1.append(Cell(f'{{b:{shade(col, 0.15)[1:]}:{txt}}}↵{fmt.format(v)}{unit}', bfid=d.bf(t=('SOLID', 0.6, col)), align='CENTER', va='TOP', size=size,
                           color=C['text'], line=125, margin=(1.0, 1.0, 1.0, 0.4)))
        h1 = max(self._th(self._balance(name, w - 2.4, size), w - 2.4, size, 125) + self._th(fmt.format(v) + unit, w - 2.0, size, 125)
                 for (name, v), w in zip(items, ws)) + 1.6
        if label:
            r1.insert(0, Cell('', margin=(0, 0, 0, 0)))
        self._obj(d.table(([lw] if label else []) + ws, [r0, r1], heights=[h, round(h1, 1)], grid=False), prev=1.2, nxt=1.0)

    # ------------------------------------------------------------------ 화살 띠
    def chevrons(self, items, icons=None, size=None, h=13.0, shades=None):
        """화살 띠: items = [(이름, [항목…] 또는 글), …](3~5개). 띠는 옅은 색에서 짙은 색으로 간다. icons=['book-open', …]이면 띠 안에 아이콘."""
        d, C, F, G = self.D, self.C, self.F, self.G
        n = len(_need(items, 'chevrons', 2))
        size = size or self.Z['table']
        w = round(self.W / n, 2)
        ws = [w] * (n - 1) + [round(self.W - w * (n - 1), 2)]
        base = C['accent']
        shades = shades or [mix(tint(base, 0.6), base, i / max(n - 1, 1)) for i in range(n)]      # 옅은 칸은 짙은 글자, 짙은 칸은 흰 글자(ink_on)
        tip = min(5.0, h * 0.4)
        r0, r1, hb = [], [], 0.0
        for i, it in enumerate(items):
            name, body = it[0], it[1]
            col = shades[i]
            cw = ws[i] - 0.8
            pts = S.g_chevron(cw, h, tip) if i else S.g_home(cw, h, tip)
            txt = ''
            if icons and i < len(icons) and icons[i]:
                ip = self.A.icon(icons[i], color=ink_on(col), size=6.0, stroke=2.2)
                txt += d.p_obj(self._pic(ip, 5.6, 5.6, alt='아이콘입니다.'), pp=d.pp(align='CENTER', line=100))
            txt += d.p(f'{i + 1}. {name}', pp=d.pp(align='CENTER', line=112, prev=0.4 if icons else 0, keep_word=True), size=size + 0.6, bold=True, color=ink_on(col),
                       font=F['head'])
            shp = G.poly(pts, text=txt, fill=col, line=S.NOLINE, margin=(tip + 0.6 if i else 1.0, tip + 0.6, 0.4, 0.4))
            r0.append(Cell([d.p_obj(shp, pp=d.pp(align='LEFT', line=100))], va='CENTER', margin=(0, 0, 0, 0)))
            if isinstance(body, (list, tuple)):
                r1.append(Cell(self._bul_ps(body, size), bfid=d.bf(t=('SOLID', 0.4, col)), va='TOP', margin=(1.6, 1.6, 1.6, 0.6)))
                hb = max(hb, self._bul_h(body, ws[i] - 3.2, size) + 2.4)
            else:
                r1.append(Cell(body, bfid=d.bf(t=('SOLID', 0.4, col)), va='TOP', size=size, color=C['text'], line=132, margin=(1.6, 1.6, 1.6, 0.6), word=True))
                hb = max(hb, self._th(body, ws[i] - 3.2, size, 132) + 2.4)
        self._obj(d.table(ws, [r0, r1], heights=[h + 0.4, round(hb, 1)], grid=False), prev=1.0, nxt=1.0)

    # ------------------------------------------------------------------ 겹친 원
    @staticmethod
    def _mul(a, b):
        """두 색을 겹쳐 칠한 색(곱하기 섞기): 반투명 색을 겹친 것처럼 보인다."""
        ra, rb = [int(a[i:i + 2], 16) for i in (1, 3, 5)], [int(b[i:i + 2], 16) for i in (1, 3, 5)]
        return '#%02X%02X%02X' % tuple(round(x * y / 255) for x, y in zip(ra, rb))

    @staticmethod
    def _blend(cols, light):
        """겹친 곳 색: 색상은 두(세) 색의 색상환 가운데, 맑기는 조금 낮추고, 밝기는 light. 곱하기 섞기처럼 회갈색으로 탁해지지 않는다."""
        import colorsys
        hs, ss = [], []
        for c in cols:
            r_, g_, b_ = (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))
            h_, l_, s_ = colorsys.rgb_to_hls(r_, g_, b_)
            hs.append(h_); ss.append(s_)
        x = sum(math.cos(2 * math.pi * h_) for h_ in hs); y = sum(math.sin(2 * math.pi * h_) for h_ in hs)
        hm = (math.atan2(y, x) / (2 * math.pi)) % 1.0
        sm = min(0.5, sum(ss) / len(ss) * 0.66)
        r_, g_, b_ = colorsys.hls_to_rgb(hm, light, sm)
        return '#%02X%02X%02X' % (round(r_ * 255), round(g_ * 255), round(b_ * 255))

    def _tbox(self, tp, w, h, x, y):
        """글 상자(테두리·바탕 없음). 글은 상자 가운데에 가로·세로로 맞춘다."""
        return self.G.el('rect', w, h, text=tp, fill=None, line=S.NOLINE, margin=(0, 0, 0, 0), at=(x, y), level=1, valign='CENTER')

    def venn(self, items, center='', side=None, size=None, dia=None, overlaps=None):
        """겹친 원(2~3개): items = [(이름, 짧은 글), …]. center는 가운데 겹친 곳의 이름.
        overlaps = [두 원이 겹친 곳의 말, …](차례: 1·2, 1·3, 2·3). side=[(머리, 글), …]이면 오른쪽에 설명.
        원 안에는 이름과 짧은 글을 함께 둔다(비어 보이지 않게). 겹친 곳은 두 색을 곱해 반투명 색을 겹친 것처럼 칠한다."""
        d, C, F, G = self.D, self.C, self.F, self.G
        n = len(_need(items, 'venn', 2))
        size = size or self.Z['table']
        wbox = self.W * (0.58 if side else 0.8)
        D = dia or min(wbox * (0.6 if n == 3 else 0.6), 56.0)
        pad = 1.2      # 테두리 선이 묶음 끝에서 잘리지 않게 둘레를 띄운다
        if n == 3:
            pos = [(D * 0.5, D * 0.5), (D * 1.16, D * 0.5), (D * 0.83, D * 1.07)]
            Wg, Hg = D * 1.66, D * 1.57
        else:
            pos = [(D * 0.5, D * 0.5), (D * 1.22, D * 0.5)]
            Wg, Hg = D * 1.72, D
        pos = [(x + pad, y + pad) for x, y in pos]
        Wg, Hg = Wg + 2 * pad, Hg + 2 * pad
        kids = []
        r = D / 2
        fills = [tint(self.series(i), 0.8) for i in range(n)]
        for i, (cx, cy) in enumerate(pos):      # 바탕 원(불투명)
            kids.append(G.el('ellipse', D, D, fill=fills[i], line=S.NOLINE, at=(cx - r, cy - r), level=1))
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        groups = pairs + ([(0, 1, 2)] if n == 3 else [])
        cents = {}
        for g_ in groups:
            pts = self._lens([pos[k] for k in g_], r)
            if len(pts) >= 3:
                f = self._blend([self.series(k) for k in g_], 0.82 if len(g_) == 2 else 0.75)      # 겹친 곳: 색상환의 가운데 색(탁하지 않게)
                kids.append(G.poly(pts, fill=f, line=S.NOLINE, at=(0, 0), level=1))
                cents[g_] = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts), f)
        for i, (cx, cy) in enumerate(pos):      # 테두리는 맨 위에
            kids.append(G.el('ellipse', D, D, fill=None, line=('SOLID', 0.7, self.series(i)), at=(cx - r, cy - r), level=1))
        gx, gy = sum(p[0] for p in pos) / n, sum(p[1] for p in pos) / n
        for i, (it, (cx, cy)) in enumerate(zip(items, pos)):
            name, desc = it[0], (it[1] if len(it) > 1 else '')
            col = self.series(i)
            bw = D * 0.56
            vx, vy = cx - gx, cy - gy
            L = math.hypot(vx, vy) or 1.0
            k = 0.2 if n == 3 else 0.2
            tx, ty = cx + vx / L * D * k, cy + vy / L * D * k
            ns = size + 1.8
            nm = self._balance(name, bw, ns)
            tp = d.p(nm, pp=d.pp(align='CENTER', line=115), size=ns, bold=True, color=shade(col, 0.32), font=F['head'])
            bh = self._th(nm, bw, ns, 115)
            if desc:
                ds = self._balance(desc, bw, size)
                tp += d.p(ds, pp=d.pp(align='CENTER', line=122, prev=0.6), size=size, color=shade(col, 0.55), font=F['table'])
                bh += self._th(ds, bw, size, 122) + 0.6
            bh += 1.0
            kids.append(self._tbox(tp, bw, bh, tx - bw / 2, ty - bh / 2))
        for k, g_ in enumerate(pairs):      # 두 원이 겹친 곳의 말
            if overlaps and k < len(overlaps) and overlaps[k] and g_ in cents:
                ox, oy, f = cents[g_]
                if n == 2 and center:      # 두 원: 가운데 이름표와 겹치지 않게 겹친 곳의 위쪽에
                    oy -= D * 0.2
                if n == 3:      # 셋째 원 밖에 있는, 두 원만 겹친 곳의 가운데(격자 점들의 평균)
                    t = [k for k in range(3) if k not in g_][0]
                    sx = sy = cnt = 0
                    for gi in range(60):
                        for gj in range(60):
                            x = gi / 59 * Wg
                            y = gj / 59 * Hg
                            if all((x - pos[k][0]) ** 2 + (y - pos[k][1]) ** 2 <= r * r for k in g_) and (x - pos[t][0]) ** 2 + (y - pos[t][1]) ** 2 > (r + 1.0) ** 2:
                                sx, sy, cnt = sx + x, sy + y, cnt + 1
                    if cnt:
                        ox, oy = sx / cnt, sy / cnt
                ow = D * (0.26 if n == 3 else 0.32)      # 겹친 곳은 좁다: 두 줄로 나눠 테두리 선을 넘지 않게
                tp = d.p(self._balance(overlaps[k], ow, size - 0.4), pp=d.pp(align='CENTER', line=112), size=size - 0.4, bold=True, color=shade(f, 0.74), font=F['head'])
                oh = self._th(self._balance(overlaps[k], ow, size - 0.4), ow, size - 0.4, 112) + 0.8
                kids.append(self._tbox(tp, ow, oh, ox - ow / 2, oy - oh / 2))
        if center:
            cx, cy = (cents[(0, 1, 2)][:2] if (n == 3 and (0, 1, 2) in cents) else (gx, gy))
            cw = max(13.0, min(D * 0.34, self.D.est_mm(center, size + 0.2) + 4.6))      # 셋이 겹친 곳 안에 들게(원 테두리를 덮지 않게)
            tp = d.p(center, pp=d.pp(align='CENTER', line=110, keep_word=True), size=size + 0.2, bold=True, color='#FFFFFF', font=F['head'])
            kids.append(G.el('rect', cw, 6.6, text=tp, fill=C['ink'], line=('SOLID', 0.6, '#FFFFFF'), round_=50, margin=(0.4, 0.4, 0, 0), at=(cx - cw / 2, cy - 3.3), level=1,
                             valign='CENTER'))
        grp = G.group(Wg, Hg, kids)
        if not side:
            return self.add(d.p_obj(grp, pp=d.pp(align='CENTER', line=100, prev=1.2, nxt=1.2)))
        tw = self.W - Wg - 5.0
        ps = []
        for i, (hd, body) in enumerate(side):
            col = self.series(i)
            ps.append(d.p(f'{{c:{col[1:]}:●}} {{b:{shade(col, 0.1)[1:]}:{hd}}}', pp=d.pp(align='LEFT', line=120, prev=0 if i == 0 else 2.0, keep_word=True),
                          size=size + 0.8, bold=True, color=C['ink'], font=F['head']))
            ps.append(d.p(body, pp=d.pp(align='LEFT', line=145, prev=0.5, left=4.2, keep_word=True), size=size + 0.4, color=C['text'], font=F['body']))
        t = d.table([Wg + 5.0, tw], [[Cell([d.p_obj(grp, pp=d.pp(align='LEFT', line=100))], va='CENTER', margin=(0, 0, 0, 0)),
                                       Cell(ps, va='CENTER', margin=(2.0, 0.6, 0.6, 0.6))]], heights=[Hg + 1.0], grid=False)
        self._obj(t, prev=1.0, nxt=1.0)

    @staticmethod
    def _lens(cs, r, m=160):
        """원들(같은 반지름 r)이 모두 겹친 곳의 둘레 점(볼록 다각형)."""
        pts = []
        for (cx, cy) in cs:
            for k in range(m):
                a = 2 * math.pi * k / m
                x, y = cx + r * math.cos(a), cy + r * math.sin(a)
                if all((x - ox) ** 2 + (y - oy) ** 2 <= r * r + 1e-6 for (ox, oy) in cs if (ox, oy) != (cx, cy)):
                    pts.append((x, y))
        if len(pts) < 3:
            return []
        mx, my = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
        return sorted(pts, key=lambda p: math.atan2(p[1] - my, p[0] - mx))

    # ------------------------------------------------------------------ 방사형 모형
    def radial(self, center, items, side=None, size=None, box=None):
        """가운데 원을 둘러싼 영역 원: center = 이름(↵로 줄 나눔), items = [(이름, 짧은 글), …](3~8개).
        side=True면 오른쪽에 영역별 설명(items의 셋째 값)을 붙인다."""
        d, C, F, G = self.D, self.C, self.F, self.G
        n = len(_need(items, 'radial', 3))
        size = size or self.Z['table']
        if side:      # 설명이 있으면 가운데 원 + 양옆 카드(한쪽이 비지 않게 높이를 맞춘다)
            return self._spokes(center, items, size)
        Sz = box or min(self.W * 0.66, 96.0)
        d0 = Sz * 0.3
        dn = Sz * (0.27 if n <= 5 else 0.23)
        R = (Sz - dn) / 2.0
        cx = cy = Sz / 2.0
        kids = []
        ang = [(-90 + 360.0 * i / n) for i in range(n)]
        for i, a in enumerate(ang):
            col = self.series(i)
            x1, y1 = cx + d0 / 2 * math.cos(math.radians(a)), cy + d0 / 2 * math.sin(math.radians(a))
            x2, y2 = cx + (R - dn / 2) * math.cos(math.radians(a)), cy + (R - dn / 2) * math.sin(math.radians(a))
            x0, y0 = min(x1, x2), min(y1, y2)
            kids.append(G.el('line', max(abs(x2 - x1), 0.2), max(abs(y2 - y1), 0.2), line=('SOLID', 0.6, tint(col, 0.3)), p1=(x1 - x0, y1 - y0), p2=(x2 - x0, y2 - y0),
                             at=(x0, y0), level=1))
        ring = G.el('ellipse', d0 + 4.0, d0 + 4.0, fill=None, line=('DOT', 0.3, C['line']), at=(cx - d0 / 2 - 2.0, cy - d0 / 2 - 2.0), level=1)
        kids.append(ring)
        tp = d.p(center, pp=d.pp(align='CENTER', line=112, keep_word=True), size=size + 1.6, bold=True, color='#FFFFFF', font=F['head'])
        kids.append(G.el('ellipse', d0, d0, text=tp, fill=C['ink'], line=('SOLID', 1.0, '#FFFFFF'), margin=(1.0, 1.0, 0.4, 0.4), at=(cx - d0 / 2, cy - d0 / 2), level=1))
        for i, (it, a) in enumerate(zip(items, ang)):
            name, desc = it[0], it[1]
            col = self.series(i)
            x, y = cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a))
            tp = d.p(self._balance(name, dn * 0.78, size + 0.6), pp=d.pp(align='CENTER', line=110), size=size + 0.6, bold=True, color=shade(col, 0.2), font=F['head'])
            if desc:
                tp += d.p(self._balance(desc, dn * 0.8, size - 1.4), pp=d.pp(align='CENTER', line=115, prev=0.3), size=size - 1.4, color=shade(col, 0.5), font=F['table'])
            kids.append(G.el('ellipse', dn, dn, text=tp, fill=tint(col, 0.86), line=('SOLID', 0.7, col), margin=(0.8, 0.8, 0.3, 0.3), at=(x - dn / 2, y - dn / 2), level=1))
        grp = G.group(Sz, Sz, kids)
        return self.add(d.p_obj(grp, pp=d.pp(align='CENTER', line=100, prev=1.2, nxt=1.2)))

    def _spokes(self, center, items, size):
        """가운데 원 + 양옆 카드(설명이 있는 방사형). 카드마다 가운데 원 둘레로 곧게 뻗는 연결선(카드 쪽 점, 원 쪽 화살촉)을 긋는다.
        모두 한 묶음 도형이라 한글에서 글자·색·자리를 고칠 수 있다. 양쪽 카드 수가 달라도 양쪽 높이가 같다."""
        d, C, F, G = self.D, self.C, self.F, self.G
        n = len(items)
        L = (n + 1) // 2
        left, right = items[:L], items[L:]
        R = len(right)
        W = self.W
        hub = 36.0
        cw = round((W - hub - 2 * 15.0) / 2, 2)      # 카드 너비(연결선 자리 15mm씩)
        gap = 3.0

        def card_h(it):
            name, short = it[0], (it[1] if len(it) > 1 else '')
            desc = it[2] if len(it) > 2 else ''
            h = self._lh(size + 0.8, 118)
            if desc:
                h += self._th(desc, cw - 7.0, size, 135) + 0.8
            return h + 5.0

        hl = sum(card_h(x) for x in left) + gap * (L - 1)
        hr = (sum(card_h(x) for x in right) + gap * (R - 1)) if R else 0.0
        H = max(hl, hr, hub + 14.0)
        hx, hy = W / 2, H / 2
        kids = []
        halo = hub + 7.0
        kids.append(G.el('ellipse', halo, halo, fill=tint(C['accent'], 0.88), line=('SOLID', 0.3, tint(C['accent'], 0.6)), at=(hx - halo / 2, hy - halo / 2), level=1))
        conns, cards = [], []

        def side_cards(its, x0, k0, right_side):
            m = len(its)
            if not m:
                return
            ch = (H - gap * (m - 1)) / m      # 한쪽 카드는 높이를 같게(한쪽이 비지 않게)
            for j, it in enumerate(its):
                i = k0 + j
                col = self.series(i)
                name, short = it[0], (it[1] if len(it) > 1 else '')
                desc = it[2] if len(it) > 2 else ''
                y0 = j * (ch + gap)
                tp = d.p(f'{{b:{shade(col, 0.12)[1:]}:{name}}}' + (f'  {{s:{mix(col, C["muted"], 0.45)[1:]}:{short}}}' if short else ''),
                         pp=d.pp(align='LEFT', line=118, keep_word=True), size=size + 0.8, bold=True, color=C['ink'], font=F['head'])
                if desc:
                    tp += d.p(desc, pp=d.pp(align='LEFT', line=135, prev=0.8, keep_word=True), size=size, color=C['text'], font=F['table'])
                cards.append(G.el('rect', cw, ch, text=tp, fill=tint(col, 0.94), line=('SOLID', 0.5, col), round_=8, margin=(3.5, 3.5, 1.6, 1.6),
                                  at=(x0, y0), level=1, valign='CENTER'))
                ex = x0 + cw if not right_side else x0
                ey = y0 + ch / 2
                vx, vy = hx - ex, hy - ey
                Lv = math.hypot(vx, vy) or 1.0
                qx, qy = hx - vx / Lv * (halo / 2 + 0.6), hy - vy / Lv * (halo / 2 + 0.6)      # 바깥 둘레 바로 앞에서 멈춘다
                conns.append((ex, ey, qx, qy, col))

        side_cards(left, 0.0, 0, False)
        side_cards(right, W - cw, L, True)
        for ex, ey, qx, qy, col in conns:
            x0, y0 = min(ex, qx), min(ey, qy)
            w_, h_ = max(abs(qx - ex), 0.3), max(abs(qy - ey), 0.3)
            kids.append(G.el('line', w_, h_, line=('SOLID', 0.7, col), p1=(ex - x0, ey - y0), p2=(qx - x0, qy - y0), at=(x0, y0), level=1,
                             head='NORMAL', tail='ARROW', hsz='MEDIUM_MEDIUM'))
        kids += cards
        for ex, ey, qx, qy, col in conns:      # 카드 쪽 점은 카드 테두리 위에
            kids.append(G.el('ellipse', 2.8, 2.8, fill=col, line=('SOLID', 0.5, '#FFFFFF'), at=(ex - 1.4, ey - 1.4), level=1))
        tp = d.p(self._balance(center.replace('↵', ' '), hub * 0.62, size + 1.8) if '↵' not in center else center,
                 pp=d.pp(align='CENTER', line=112), size=size + 1.8, bold=True, color='#FFFFFF', font=F['head'])
        kids.append(G.el('ellipse', hub, hub, text=tp, fill=C['ink'], line=('SOLID', 1.2, '#FFFFFF'), margin=(1.0, 1.0, 0.4, 0.4),
                         at=(hx - hub / 2, hy - hub / 2), level=1, valign='CENTER'))
        grp = G.group(W, H, kids)
        self.add(d.p_obj(grp, pp=d.pp(align='CENTER', line=100, prev=1.2, nxt=1.2)))

    # ------------------------------------------------------------------ 말풍선 목소리
    def voices(self, items, cols=2, size=None, icon_bg=None):
        """설문·면담에서 들은 말: items = [(아이콘 이름, 누구, 말), …]. 얼굴 자리는 아이콘 원, 말은 말풍선 도형(고칠 수 있다)."""
        d, C, F, G = self.D, self.C, self.F, self.G
        _need(items, 'voices')
        size = size or self.Z['table']
        g = 4.0
        cw = (self.W - g * (cols - 1)) / cols
        aw = 15.0
        bw = cw - aw - 1.0
        rows, hs = [], []
        for a in range(0, len(items), cols):
            row, hmax = [], 0.0
            for j in range(cols):
                if a + j >= len(items):
                    row += [Cell(''), Cell('')] + ([Cell('')] if j < cols - 1 else [])
                    continue
                ico, who, say = items[a + j]
                col = self.series(a + j)
                ip = self.A.icon(ico, color='#FFFFFF', size=10.0, bg=col, shape='circle', stroke=1.8)
                av = [d.p_obj(self._pic(ip, 9.6, 9.6, alt='아이콘입니다.'), pp=d.pp(align='CENTER', line=100)),
                      d.p(who, pp=d.pp(align='CENTER', line=110, prev=0.6, keep_word=True), size=size - 1.2, bold=True, color=shade(col, 0.15), font=F['head'])]
                th = self._th(say, bw - 7.0, size, 135) + 4.2
                tp = d.p(say, pp=d.pp(align='LEFT', line=135, keep_word=True), size=size, color=C['ink'], font=F['body'])
                body = [(x + 3.2, y) for x, y in S.g_round(bw - 3.2, th, (2.0, 2.0, 2.0, 2.0), n=5)]
                # 왼쪽 변(아래에서 위로 닫히는 변)에 꼬리를 끼운다
                poly = body + [(3.2, 6.8), (0.0, 5.2), (3.2, 3.6)]
                bub = G.poly(poly, text=tp, fill=tint(col, 0.9), line=('SOLID', 0.3, tint(col, 0.45)), margin=(5.6, 2.6, 1.6, 1.6), valign='CENTER')
                row += [Cell(av, va='TOP', margin=(0, 0, 0.4, 0)), Cell([d.p_obj(bub, pp=d.pp(align='LEFT', line=100))], va='TOP', margin=(0.6, 0, 0, 0))]
                if j < cols - 1:
                    row.append(Cell(''))
                hmax = max(hmax, th, 9.6 + self._lh(size - 1.2, 110) + 0.8)
            rows.append(row)
            hs.append(round(hmax + 1.6, 1))
        ws = []
        for j in range(cols):
            ws += [aw, round(cw - aw, 2)] + ([g] if j < cols - 1 else [])
        ws[-1] = round(self.W - sum(ws[:-1]), 2)
        self._obj(d.table(ws, rows, heights=hs, grid=False), prev=1.0, nxt=1.0)
