---
name: hangeul-gosu
description: 한글(HWPX) 계획서·보고서·가정통신문·소식지·행사 안내 자료를 새로 만들거나 고칠 때, 받은 한글 양식에 내용을 채울 때 쓴다. 문서 말투에 맞는 디자인(표지, 제호, 숫자 줄, 연표, 그래프, 삽화, 회신서)으로 조판하고, 쪽을 아래까지 채우며, 문장·용어·수치·인용·표 선·그림 비율·인쇄 대비·개인정보를 점검한다. "한글 파일로", "hwpx", "계획서 만들어 줘", "가정통신문 만들어 줘", "보고서 조판", "양식에 채워 줘", "한글 문서 점검" 같은 요청에 쓴다.
---

# 한글 고수 (hangeul-gosu)

한글(HWPX) 계획서·보고서를 사람이 한글에서 만든 문서처럼 만들고 점검하는 도구 한 벌이다.
엔진(`engine/`)이 HWPX를 짜고, 프리셋(`presets/`)이 생김새를 정하고, 점검 도구(`tools/`)가 실수를 잡고, 규칙 문서(`rules/`)가 판단 기준을 준다.

## 작업 순서

1. **요구 조건을 받는다.** 문서 유형, 쪽수 제한, 정해진 목차·양식, 심사 기준, 글꼴·여백 제한, 제출 형식. 받은 조건은 `templates/doc.json`에 옮겨 적는다. 정해 주지 않은 것은 `refs/doc-profiles.md`의 기본값을 쓰고 무엇을 가정했는지 말한다.
2. **문서의 방향과 말투를 정한다.** 누가 읽는가, 무엇을 설득하는가, 어떤 인상이어야 하는가. 그에 맞춰 프리셋을 고른다: `formal`(계획서·공문서형), `refined`(정책·연간 보고서), `casual`(가정통신문·소식지·행사 안내). 세 프리셋은 색만 다른 것이 아니라 글꼴, 표지, 제목, 표, 숫자 줄, 인용의 생김새가 모두 다르다. 디자인 판단은 `rules/design.md`를 따른다(색 띠 카드·그림자·무지개 색·광고 문구 투를 쓰지 않는다).
3. **근거와 용어를 먼저 정리한다.** 근거 대장(`templates/evidence-ledger.md`), 용어 근거표(`templates/terms-table.md`), 심사 기준 대응표(`templates/criteria-map.md`)를 만든다. 수치는 받은 자료에 있는 것만 쓴다. 없는 수치는 `b.unsure('○○')`로 빨갛게 남긴다. 지어내지 않는다.
4. **구성안을 쪽 단위로 짠다.** 쪽마다 무엇이 들어가는지, 어디서 쪽이 바뀌는지 먼저 정한다(`rules/layout.md`).
5. **내용 파일과 조판 코드를 나눠 쓴다.** 글은 내용 파일에, 조판은 `Book` 부품 호출로. 합의·확정된 문구는 `locked.txt`에 적어 두고 바꾸지 않는다.
6. **쪽을 아래까지 채우고 그림을 넣는다.** 쪽 구성을 정한 문서는 쪽마다 `b.page(n)`을 부르고 `tools/autofit.py`로 쪽을 채운다. 쪽 아래나 옆에 빈 자리가 남으면(`tools/check_blank.py`) 관련 그림·핵심 숫자·인용·확인 목록으로 메운다. 그림은 사용자가 준 것 → 연결된 이미지 생성 도구로 만든 것 → 내장 삽화 차례로 쓴다(아래 '그림').
7. **점검한다.** `python3 tools/check_all.py out.hwpx doc.json`. '고칠 것'이 0이 될 때까지 고치고, '살펴볼 것'은 하나씩 판단한다.
8. **한글에서 확인한다.** 렌더러로 본 것은 확인이 아니다. 한글에서 열어 쪽수, 쪽이 시작하는 자리, 줄 나눔을 본다(`refs/hangul-check.md`).
9. **전달한다.** 파일, 고친 곳 전후 목록(`tools/difftext.py`), 사람이 정해야 할 것과 채워야 할 것을 `templates/handoff.md` 꼴로 함께 준다.

받은 양식에 내용만 채우는 일은 1 → 3 → `tools/fill_form.py` → 7 → 8 → 9로 간다.

## 엔진 쓰는 법

```python
import sys; sys.path.insert(0, '<이 스킬 폴더>/engine')
from gosu import Book

b = Book(preset='formal', running_head='2027 ○○ 운영 계획서')
b.cover('문서 제목', subtitle='부제', org='기관 이름', date='2026. 12.')
b.toc()                                   # 차례(쪽 번호는 tools/toc.py가 채운다)
b.page(1)                                 # 1쪽을 여기서 시작(쪽 구성을 정한 문서)
b.chapter('Ⅰ', '운영의 개요')
b.section(1, '필요성')
b.para('줄글 문단.', footnote='각주 글')
b.bullets(['개조식 항목 하나', '개조식 항목 둘'])
b.table([27, 53, 100], ['구분', '구성', '역할'], [['운영 위원회', '교장, 교감', '계획 심의']], caption='<표 1> 추진 체계')
b.flow([('준비(3월)', '▸⇥현황 조사\n▸⇥기준 마련'), ('실행(4~10월)', '▸⇥운영')])
b.cards([('과제 1', '설명'), ('과제 2', '설명')])
b.org(('운영 위원회', '교장, 교감'), [('실행 팀', '▸⇥문고 정비'), ('지원 팀', '▸⇥도서 선정')])
b.bars([('3~4학년', [46.0, 63.0])], unit='%', series=['3월', '12월'])   # 값은 받은 자료의 숫자만
b.callout('운영 중점', '강조할 한 문장.')
b.keyvalue([('학생', '기대 효과'), ('교사', '기대 효과')])
b.note('참고 사항.')
b.references(['저자(2026). 제목. 발행처.', '저자(2025). 제목. ' + b.unsure('발행처 확인')])
b.save('out/plan.hwpx')
```

- 기본 부품: `cover, toc, page, chapter(lede=한 줄 요약), section, sub, para, line, bullets, table, keyvalue, callout, flow, cards, org, bars, note, caption, figure, references, gap, flex, page_break`.
- 디자인 부품(`engine/deco.py`): `hero`(제호), `tiles`(핵심 숫자), `icon_cards`, `steps`(번호 단계), `timeline`(연표), `compare`(앞뒤 비교), `quote`, `checklist`, `tags`, `donuts`, `linechart`, `info`(일시·장소 같은 안내 줄), `photo`, `gallery`, `spot_text`(그림 + 글), `calendar`, `qr`, `cutline` + `slip`(절취선과 회신서), `approval`(결재란), `sign`(발신 명의), `divider`. 생김새는 프리셋을 따르고 `style=`로 따로 고를 수 있다.
- 견본: 가정통신문 `samples/make_letter.py`(casual, 1쪽), 행사 안내 `make_guide.py`(casual, 표지 + 2쪽), 보고서 `make_report.py`(refined, 표지·차례 + 2쪽), 계획서 `make_paged.py`(formal, 2쪽), 부품 견본 `make_parts.py <프리셋>`(세 프리셋으로 같은 부품을 견줘 본다).
- `table(..., caption=, repeat_header=True)`: 캡션 개체, 쪽을 넘는 긴 표의 제목 줄 반복.
- 더 세밀한 조판(칸 합치기, 도형, 한 표로 묶은 틀)은 `hwpx.Doc`과 `shapes.Shapes`를 직접 쓴다. `Book.D`가 `Doc`, `Book.G`가 `Shapes`다(`samples/make_letter.py`의 신청서 표가 예).
- 줄 안 표기: `**굵게**`, `{c:RRGGBB:색 글자}`, `{b:RRGGBB:굵은 색 글자}`, `{h:RRGGBB:형광펜}`, `«이름표»`, `▸⇥`(글머리표 + 내어쓰기 탭), `⇢`(점선 채움 오른쪽 탭), `↵`(강제 줄 바꿈), U+00A0(묶음 빈칸).
- 이름표 색은 `hwpx.register_badges({'과제 1': '#17396B'})`, 그림 표지는 `hwpx.register_icons({'이름': '파일.png'})`로 문서마다 등록한다.
- 프리셋을 새로 만들 때는 `presets/*.json`을 복사해 `"extends": "formal"`처럼 바탕을 두고 바꿀 값만 적는다(색 `color`, 그림 색 `palette`·`pop`, 글꼴 `font`의 body·head·display·num·table, 표지·제목 모양). 흰 글자를 올리는 색은 `tools/check_print.py`로 대비를 확인한다.
- 글꼴은 이름으로 쓴다(`font='한컴 윤고딕 250'`). 한글 2022에 딸려 오는 글꼴만 쓰고, 굵은 글은 같은 집안의 굵은 글꼴로 바뀐다(`hwpx.BOLD_SIBLING`).

## 그림

```python
b.hero('제목', '한 줄 설명', tag='가정통신문', scene='books')          # 제호 오른쪽에 내장 삽화
b.timeline([...], art=('festival-day', ('scene', 'school')))            # 연표 오른쪽 빈 자리에 그림: 그림 자리 이름 + 대신할 그림
b.gallery([('booth', '책 소개 마당', ('scene', 'books')), ...])         # 그림 자리 셋
b.photo('photos/class.jpg', 80, 55, caption='아침 독서 시간')           # 받은 사진: 둥근 모서리로 잘라 넣는다
```

- 그림 자리(`b.slot`, `gallery`, `timeline(art=)`, `info(art=)`, `hero(art=)`)는 `images/<자리 이름>.png|jpg`가 있으면 그 그림을, 없으면 대신할 그림을 넣는다. 지을 때 `<출력>.images.json`에 자리 목록이 적힌다.
- **연결된 이미지 생성 도구가 있으면 묻지 말고 쓴다.** 순서: ① `python3 tools/images.py list out.hwpx`로 빈 자리와 주문 글(무슨 그림, 프리셋의 그림체, 비율, 글자 없음)을 받는다 ② 도구 목록에서 이미지를 만드는 도구(이름에 image·generate가 든 것, 예: Canva의 이미지 생성)를 찾아 자리마다 만든다 ③ 받은 파일을 `python3 tools/images.py place out.hwpx <자리> <파일>`로 넣는다 ④ 다시 짓고 `tools/images.py check`와 `tools/check_design.py`로 해상도·비율을 본다. 도구가 없거나 파일을 내려받을 수 없으면 대신할 그림(내장 삽화)을 그대로 두고, 무엇을 넣지 못했는지 사용자에게 알린다.
- 내장 그림 재료는 `engine/art.py`: 장면 삽화(`scene`: school, hills, books, team, growth, notice, desk, city), 아이콘(Lucide 2,500여 개, `b.ico('phone')`로 줄 안에), 도넛·선 그래프, 표지 그림, QR. 글자는 그림에 넣지 않는다.
- 그림 규칙(비율, 해상도, 칸 바탕 그림, 그림체 통일, 출처 기록)은 `rules/design.md` 5절.

## 쪽 채움과 차례

```bash
bash tools/setup_renderer.sh                                 # 처음 한 번: 렌더러(rhwp) 준비
python3 tools/autofit.py build.py out/plan.hwpx --tails      # 쪽을 채우고 꼬리 줄을 정리한다
python3 tools/toc.py build.py out/plan.hwpx                  # 차례의 쪽 번호를 채운다(쪽 채움 뒤에)
```

- `build.py`는 `python3 build.py <출력 경로>`로 문서를 짓는 스크립트다. 쪽마다 `b.page(n)`을 불러야 한다.
- 결과는 `<출력>.fit.json`, `.tight.json`, `.toc.json`에 남는다. `Book(fit_state=, tight_state=, toc_state=)`로 넘겨 두면 렌더러 없이도 같은 모양으로 다시 짓는다.
- 기본값은 렌더러 기준으로 쪽 아래 1~3mm까지 채운다. 줄 간격은 8%까지만 넓히고, 남는 높이는 장·절 제목 위와 `b.flex()` 자리에 나눠 넣는다(발신 명의나 회신서를 쪽 아래로 밀 때 `b.flex()`를 그 앞에 둔다).
- 한글은 글꼴에 따라 렌더러보다 쪽이 몇 mm 짧게 나올 수 있다. 한글에서 쪽 아래가 남으면 `python3 tools/nudge.py out.hwpx --page 1 --mm 4`로 그만큼 더하고 다시 지어 확인한다. 넘치면 음수로 준다.
- 쪽 아래나 옆이 크게 비면 간격으로 벌리지 말고 내용으로 메운다. `PNG=1 python3 tools/render.py out.hwpx out/r && python3 tools/check_blank.py out/r`가 쪽마다 가장 큰 빈 자리를 알려 준다.
- 배율이 한계에 닿았다는 알림이 나오면 내용이나 쪽 구성을 바꾼다. 줄 간격만으로 억지로 맞추지 않는다.

## 받은 양식 채우기

```bash
python3 tools/dumptext.py form.hwpx                          # 양식의 글을 보고 채울 자리를 찾는다
python3 tools/fill_form.py form.hwpx out.hwpx data.json      # 글만 바꾼다. 서식·그림·다른 파일은 그대로
```

`data.json`: `{"replace": {"{{학교명}}": "가람초"}, "cells": {"담당자": "홍길동"}, "below": {"운영 목표": "…"}}`. 못 찾은 항목이 있으면 알려 주고 종료 코드 1을 낸다. HWP(5.0) 양식은 한글에서 HWPX로 다시 저장한 뒤 쓴다.

## 점검

```bash
python3 tools/check_all.py out/plan.hwpx doc.json            # 아래를 한 번에. 자세한 결과는 out/plan.hwpx.check.txt
```

| 도구 | 보는 것 |
|---|---|
| `lint_hwpx.py` | 구조: 표 안의 표, 너무 좁은 칸, 칸보다 넓은 그림 |
| `lint_lines.py` | 표 선: 0.3~4mm 어긋난 세로선 |
| `lint_style.py` | 문장: AI 말투, 광고 문구 투, 번역 투, 풀어쓴 표현, 문장부호, 용어 흔들림, 끝맺음, 긴 문장(`--kind letter`는 가정통신문) |
| `check_numbers.py` | 수치: 인원과 비율의 짝, 표의 합계, 채우지 않은 자리(○○, [확인]) |
| `check_refs.py` | 본문 인용과 참고문헌의 짝, 연도, 확인 표시 |
| `check_locked.py` | 확정 문구가 그대로인가 |
| `check_official.py` | 항목 기호의 차례, 날짜·시간 표기, 공문의 금액·붙임·끝 표시 |
| `check_print.py` | 글자와 바탕의 대비, 작은 글자, 흑백에서 겹치는 바탕색, 쓰인 글꼴 |
| `check_privacy.py` | 주민등록번호·전화번호·전자우편·학년 반과 함께 적힌 이름, 문서에 든 그림 수 |
| `check_design.py` | 그림 비율(늘어난 그림), 해상도, 칸 바탕 그림의 비율·비침, 글꼴과 색 가짓수 |
| `check_blank.py` | 쪽마다 가장 큰 빈 자리(그림이나 보조 내용을 넣을 자리). 쪽 그림(PNG)이 있어야 한다 |
| `images.py` | 그림 자리 목록과 주문 글, 받은 그림 넣기, 넣은 그림의 해상도·잘림 |
| `render.py` + `tails.py` | 쪽수, 꼬리 줄(렌더러 필요) |
| `difftext.py` | 두 판의 전후 목록 |

- '고칠 것'은 0이어야 한다. '살펴볼 것'과 '용어 흔들림'은 하나씩 판단한다. **보고된 용어를 기계적으로 합치지 않는다**(`rules/terms.md`).
- 수치 점검은 틀렸다고 단정하지 않는다. 원자료와 대조할 곳을 알려 줄 뿐이다.
- 도구가 못 잡는 것은 `rules/checklist.md`로 눈으로 본다.
- 엔진이나 도구를 고친 뒤에는 `python3 tools/selftest.py`(렌더러까지는 `--render`)로 전체를 다시 확인한다.

## 지킬 것

- 수치·서지·인명은 받은 자료에 있는 것만. 확인 못 하면 빨간 `[확인]` 표시를 남긴다.
- 출처 용어는 출처대로, 뜻이 다른 말은 통일하지 않는다. 합의·확정 문구는 바꾸지 않고, 고칠 것이 보이면 목록으로 알린다.
- 꼬리 줄(한두 글자·한 낱말만 넘어간 줄), 낱말 가운데·괄호 안 줄 바꿈, 내어쓰기 어긋남, 이유 없이 어긋난 표 선은 오류로 다룬다.
- 상자는 구분에 꼭 필요한 곳에만. 표 안에 표를 넣지 않는다. 이모지·줄표·느낌표를 쓰지 않는다.
- 색 띠 카드, 그림자, 그러데이션 배너, 장마다 다른 색, 색 원 아이콘 격자처럼 화면용 꾸밈을 인쇄 문서에 올리지 않는다(`rules/design.md` 2절). 제목은 내용을 그대로 이름 붙이고 광고 문구 투를 쓰지 않는다.
- 쪽 아래를 비워 두지 않는다. 그림은 늘이지 않고, 글자를 그림에 넣지 않는다.
- 학생 개인정보를 넣지 않는다. 그림·글꼴은 출처와 이용 조건을 `templates/asset-ledger.md`에 적는다. 다른 기관 문서의 문장·그림을 옮겨 오지 않는다.
- 사용자가 지적한 것은 그 자리만 고치지 말고 규칙(`tools/style_rules.json`, `rules/checklist.md`)에 올려 같은 지적을 다시 받지 않게 한다.
- 한글 화면을 직접 조작해 확인할 때는 먼저 사용자에게 알리고, 사용자가 열어 둔 문서는 건드리지 않는다.

## 문서 안내

| 파일 | 내용 |
|---|---|
| `rules/writing.md` | 문장 규칙: 굳은 용어, 번역 투, AI 말투, 끝맺음, 표기 |
| `rules/terms.md` | 용어 원칙(출처 용어·의도 구분·확정 문구가 먼저) |
| `rules/layout.md` | 조판: 쪽 구성, 줄 나눔, 꼬리 줄, 표 선, 쪽 채움 |
| `rules/design.md` | 디자인: 문서 말투와 글꼴, AI 티가 나는 것과 대신 쓰는 것, 쪽 채움, 그림, 색, 그래프 |
| `rules/official-doc.md` | 공문서 표기: 항목 기호, 날짜·시간, 금액, 붙임, 끝 표시 |
| `rules/checklist.md` | 전달 전 점검표(반복 지적에서 나온 것) |
| `templates/` | 문서 설정(doc.json), 용어 묶음, 확정 문구, 근거 대장, 심사 기준 대응표, 용어 근거표, 그림·글꼴 대장, 삽화 요청 문구, 전달 메모 |
| `refs/hwpx-features.md` | HWPX 기능 목록: 되는 것, 안 되는 것, 한글에서 어긋나는 것 |
| `refs/hangul-check.md` | 한글에서 확인하는 순서와 판정 기준, 다른 환경에서 볼 것 |
| `refs/calibration.md` | 한글과 렌더러의 높이 차이를 잰 기록과 다시 재는 법 |
| `refs/faq.md` | 자주 생기는 문제와 고치는 법 |
| `refs/external-tools.md` | 렌더러, 그림 재료(resvg, Lucide 아이콘), 이미지 생성 도구 연결, 다른 HWPX 라이브러리, 라이선스 |
| `refs/doc-profiles.md` | 문서 유형별 기본값과 프리셋 고르기 |
| `refs/corpus-findings.md` | 연구학교 계획서 51편에서 뽑은 구성·표현 통계 |
| `REVIEW.md` | 검토 기록과 남은 한계 |
