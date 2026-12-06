# -*- coding: utf-8 -*-
"""가정통신문 견본(1쪽, 캐주얼형). 학교 이름과 일정은 지어낸 것이다.
python3 samples/make_letter.py out/letter.hwpx"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from gosu import Book

out = sys.argv[1] if len(sys.argv) > 1 else 'out/letter.hwpx'
b = Book(preset=os.environ.get('GOSU_PRESET', 'casual'), page_number=False)
d, C = b.D, b.C
b.line('가람초등학교 가정통신문(견본)', align='CENTER', size=9, color=C['muted'])
b.chapter('안내', '「함께 읽는 교실」 학부모 공개의 날')
b.gap(1.5)
b.para('학부모님, 안녕하십니까? 가정에 건강과 평안이 함께하기를 바랍니다.')
b.para('본교는 올해 학급 문고를 새로 갖추고, 학생들이 읽은 책을 기록하며 이야기 나누는 「함께 읽는 교실」을 운영하고 있습니다. '
       '학생들이 책을 읽고 나누는 모습을 함께 보실 수 있도록 공개의 날을 마련하였으니, 아래 내용을 살펴보시고 많이 참여해 주시기 바랍니다.')
b.section(1, '일정과 장소')
b.keyvalue([('일시', '2026. 12. 17.(목) 10:00~11:30'), ('장소', '각 학급 교실, 2층 도서실'), ('대상', '전 학년 학부모'),
            ('내용', '함께 읽는 시간 참관, 학급 문고 둘러보기, 독서 기록 전시')])
b.section(2, '진행 순서')
b.flow([('맞이(10:00)', '▸⇥교실 입실\n▸⇥안내 자료 배부'), ('참관(10:10)', '▸⇥함께 읽는 시간\n▸⇥읽은 책 이야기'), ('둘러보기(10:50)', '▸⇥학급 문고\n▸⇥독서 기록 전시'),
        ('나눔(11:10)', '▸⇥담임교사와 이야기\n▸⇥의견 적기')])
b.section(3, '참가 신청')
b.bullets(['신청 기간: 2026. 12. 7.(월)~12. 11.(금)', '신청 방법: 아래 신청서를 담임교사에게 내거나 학교 누리집에서 신청', '준비물: 실내화'])
b.callout('알림', '주차 공간이 좁으니 대중교통을 이용해 주시기 바랍니다. 수업 장면의 사진 촬영은 삼가 주십시오.')
b.gap(6)
b.line('2026. 12. 4.', align='CENTER', size=11)
b.gap(2)
b.line('가 람 초 등 학 교 장', align='CENTER', size=16, bold=True, color=C['ink'])
b.gap(9)
# 자르는 선과 신청서: 선 종류(DASH)와 칸 합치기를 쓰는 예. 더 세밀한 표는 이렇게 Doc과 Cell로 직접 짠다.
from hwpx import Cell
cut = ('DASH', 0.3, C['muted'])
b.add(d.p_obj(d.table([b.W], [[Cell('자르는 선', bfid=d.bf(t=cut), align='CENTER', va='TOP', size=8, color=C['muted'], line=110, margin=(0, 0, 0.6, 0))]],
                      heights=[5], grid=False), pp=d.pp(align='LEFT', line=100)))
b.line('「함께 읽는 교실」 학부모 공개의 날 참가 신청서', align='CENTER', size=12, bold=True, color=C['ink'], nxt=1.5)
ln, th = ('SOLID', 0.12, C['line']), ('SOLID', 0.5, C['accent'])
lab = lambda t, top=False, bot=False: Cell(t, bfid=d.bf(fill=C['tint'], t=th if top else ln, b=th if bot else ln, r=ln), align='CENTER', va='CENTER', size=9.4,
                                           bold=True, color=C['ink'], line=120)
val = lambda t='', cs=1, top=False, bot=False, last=False: Cell(t, cs=cs, bfid=d.bf(t=th if top else ln, b=th if bot else ln, r=None if last else ln), va='CENTER',
                                                                 size=9.4, color=C['text'], line=120, margin=(2.4, 1.6, 0.8, 0.8))
b.add(d.p_obj(d.table([27, 63, 27, 63],
                      [[lab('학년·반', top=True), val('      학년       반', top=True), lab('학생 이름', top=True), val(top=True, last=True)],
                       [lab('참가 여부', bot=True), val('참가 (    )      참가하지 않음 (    )', cs=3, bot=True, last=True)]],
                      heights=[8.5, 8.5], grid=False), pp=d.pp(align='LEFT', line=100)))
b.save(out)
print('saved', out)
