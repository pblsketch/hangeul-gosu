# -*- coding: utf-8 -*-
"""행사 안내 자료 견본(전면 그림 표지 + 본문 2쪽, 캐주얼형). 소식지·안내 책자·홍보물처럼 보는 사람을 끌어야 하는 문서.
삽화가 있는 제호, 숫자 줄, 점선 격자, 연표, 그림 자리(외부 그림 연결), QR, 절취선과 회신서를 쓴다. 학교 이름과 일정·숫자는 지어낸 것이다.
python3 samples/make_guide.py out/guide.hwpx
python3 tools/autofit.py samples/make_guide.py out/guide.hwpx        # 쪽을 다시 채운다
python3 tools/images.py list out/guide.hwpx                          # 외부 도구로 만들 그림 주문서"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'engine'))
from gosu import Book

out = sys.argv[1] if len(sys.argv) > 1 else 'out/guide.hwpx'
b = Book(preset=os.environ.get('GOSU_PRESET', 'casual'), running_head='2026 가람 책 잔치 안내(견본)', fit_state=os.path.join(HERE, 'guide.fit.json'), tight_state=os.path.join(HERE, 'guide.tight.json'),
         images=os.environ.get('GOSU_IMAGES', os.path.join(HERE, 'images')))
b.cover('2026\n가람 책 잔치', subtitle='전교생 독서 행사 안내', org='가람초등학교', date='2026. 10. 23.(금)', tag='행사 안내(견본)', scene='school')

b.page(1)
b.hero('행사 일시·장소와 참가 방법', '체험 마당 여섯 곳, 가족 마당, 신청 방법을 안내합니다', tag='가람 책 잔치', scene='books', issue='2026. 10. 12. 가람초등학교 독서교육부')
b.para('가람 책 잔치는 한 해 동안 읽은 책을 학년끼리 소개하는 독서 행사입니다. 올해는 체험 마당을 여섯 곳으로 늘리고, 가족이 참여하는 마당을 새로 마련했습니다.')
b.tiles([('6', '개', '체험 마당'), ('24', '학급', '참여 학급'), ('2', '명', '초청 작가'), ('70', '분', '가족 마당')])
b.section(1, '일시와 장소')
b.info([('calendar-days', '일시', '2026. 10. 23.(금) 09:30~15:00'), ('map-pin', '장소', '가람초등학교 운동장, 도서관, 강당'),
        ('users', '대상', '전교생과 가족(가족 마당은 13:30부터)'), ('umbrella', '비가 오면', '운동장 마당은 강당과 복도로 옮겨 그대로 엽니다')])
b.section(2, '체험 마당')
b.icon_cards([('book-heart', '학급 추천 책 전시', '학급마다 고른 책을 전시합니다. 읽고 싶은 책에 붙임쪽지를 붙입니다.'),
              ('scissors', '책 속 장면 만들기', '종이와 점토로 책 속 장면을 만들어 강당에 전시합니다.'),
              ('mic', '작가와의 만남', '그림책 작가와 동화 작가가 학년군별로 강당에서 이야기를 들려줍니다.'),
              ('repeat', '책 바꿔 읽기 장터', '다 읽은 책을 가져와 다른 책으로 바꿔 갑니다. 한 사람이 세 권까지입니다.'),
              ('pencil-line', '한 줄 평 쓰기', '올해 읽은 책의 한 줄 평을 써서 도서관 앞 게시판에 붙입니다.'),
              ('heart-handshake', '가족 마당', '가족이 함께 책 한 권을 골라 소리 내어 읽고 사진으로 남깁니다.')], cols=3)
b.section(3, '하루 일정')
b.timeline([('09:30', '여는 마당', '운동장에 모여 학년별로 책을 한 권씩 소개합니다.'), ('10:00', '체험 마당', '학년군별로 마당 세 곳을 돌아가며 참여합니다.'),
            ('12:00', '점심과 책 바꿔 읽기 장터', '급식실에서 점심을 먹고, 장터는 중앙 현관에서 엽니다.'),
            ('13:30', '가족 마당과 작가와의 만남', '가족은 도서관으로, 학생은 학년군별로 강당에 모입니다.'), ('14:40', '닫는 마당', '학급별로 모여 소감을 나누고 정리합니다.')],
           art=('festival-day', ('scene', 'school')))
b.page(2)
b.section(4, '지난해 행사 모습')
b.gallery([('festival-booth', '책 소개 마당', ('scene', 'books')), ('festival-craft', '책 속 장면 만들기', ('spot', 'scissors')),
           ('festival-author', '작가와의 만남', ('spot', 'mic'))], cols=3, kind='photo')
b.quote('아이가 장터에서 바꿔 온 책을 그날 밤에 다 읽었습니다. 올해는 동생 책도 챙겨 보내려고 합니다.', by='지난해 책 바꿔 읽기 장터 참가 학부모 소감(견본)')
b.section(5, '참가 신청')
b.steps([('신청', '10. 16.(금)까지 신청서를 담임교사에게 내기'), ('확인', '10. 20.(화)에 학급 알림으로 마당 배정 안내'), ('준비', '바꿔 읽을 책과 실내화 챙기기'),
         ('당일', '학생은 09:20까지 교실로, 가족은 13:30까지 도서관으로')])
b.section(6, '준비물과 유의 사항')
b.checklist(['바꿔 읽을 책(세 권까지)', '실내화와 물병', '가족 마당에서 읽을 책 한 권', '주차 공간이 없으니 걸어서 오시기를 권합니다',
             '사진은 가족 마당과 닫는 마당에서만 찍습니다', '몸이 아픈 학생은 담임교사에게 미리 알려 주십시오'], cols=2)
b.section(7, '배치도와 추천 책 목록 보기')
b.qr('https://example.com/garam-bookfest', '학교 누리집 행사 안내', '휴대전화 카메라로 비추면 마당 배치도와 학년별 추천 책 목록으로 이어집니다(견본 주소).')
b.flex(1.0, base=0.5)
b.cutline()
b.slip('가람 책 잔치 가족 마당 참가 신청서', [('학년·반', '      학년       반'), ('학생 이름', ''), ('가족 마당', ['참가', '참가하지 않음']), ('참가 인원', '        명')],
       date_line=False, sign='보호자')
b.save(out)
print('saved', out)
