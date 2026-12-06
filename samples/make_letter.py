# -*- coding: utf-8 -*-
"""가정통신문 견본(1쪽, 캐주얼형): 그림 배너, 아이콘 안내, 번호 단계, 확인 목록, 절취선과 회신서. 학교 이름과 일정은 지어낸 것이다.
python3 samples/make_letter.py out/letter.hwpx
python3 tools/autofit.py samples/make_letter.py out/letter.hwpx      # 내용을 바꿨으면 쪽을 다시 채운다"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'engine'))
from gosu import Book

out = sys.argv[1] if len(sys.argv) > 1 else 'out/letter.hwpx'
b = Book(preset=os.environ.get('GOSU_PRESET', 'casual'), page_number=False, fit_state=os.path.join(HERE, 'letter.fit.json'), tight_state=os.path.join(HERE, 'letter.tight.json'), images=os.path.join(HERE, 'images'))
b.page(1)
b.hero('「함께 읽는 교실」 학부모 공개의 날 안내', '2026. 12. 17.(목) 10:00, 각 학급 교실과 2층 도서실', tag='가정통신문(견본)', scene='books', issue='2026. 12. 4. 가람초등학교')
b.para('학부모님, 안녕하십니까? 가정에 건강과 평안이 함께하기를 바랍니다.')
b.para('본교는 올해 학급 문고를 새로 갖추고, 학생들이 읽은 책을 기록하며 이야기 나누는 「함께 읽는 교실」을 운영하고 있습니다. '
       '학생들이 책을 읽고 나누는 모습을 함께 보실 수 있도록 공개의 날을 마련하였으니, 아래 내용을 살펴보시고 많이 참여해 주시기 바랍니다.')
b.section(1, '일정과 장소')
b.info([('calendar-days', '일시', '2026. 12. 17.(목) 10:00~11:30'), ('map-pin', '장소', '각 학급 교실, 2층 도서실'),
        ('users', '대상', '전 학년 학부모'), ('book-open', '내용', '함께 읽는 시간 참관, 학급 문고 둘러보기, 독서 기록 전시'),
        ('phone', '문의', '담임교사 또는 교무실(학교 누리집의 연락처)')])
b.section(2, '진행 순서')
b.steps([('맞이 10:00', '교실 입실, 안내 자료 받기'), ('참관 10:10', '함께 읽는 시간, 읽은 책 이야기'), ('둘러보기 10:50', '학급 문고, 독서 기록 전시'),
         ('나눔 11:10', '담임교사와 이야기, 의견 적기')])
b.section(3, '참가 신청과 유의 사항')
b.checklist(['신청 기간: 2026. 12. 7.(월)~12. 11.(금)', '신청 방법: 아래 신청서를 담임교사에게 내거나 학교 누리집에서 신청', '준비물: 실내화',
             '주차 공간이 좁으니 대중교통을 이용해 주십시오', '수업 장면의 사진 촬영은 삼가 주십시오', '궁금한 점은 담임교사에게 물어 주십시오'], cols=2)
b.flex(1.0, base=1.0)
b.sign('가 람 초 등 학 교 장', date='2026. 12. 4.')
b.flex(1.0, base=1.0)
b.cutline()
b.slip('「함께 읽는 교실」 학부모 공개의 날 참가 신청서', [('학년·반', '      학년       반'), ('학생 이름', ''), ('참가 여부', ['참가', '참가하지 않음']), ('참가 인원', '        명')],
       date_line=False, sign='보호자')
b.save(out)
print('saved', out)
