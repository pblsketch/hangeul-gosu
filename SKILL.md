---
name: hangeul-gosu
description: 한글(HWPX) 계획서·보고서·가정통신문을 새로 만들거나 고칠 때, 받은 한글 양식에 내용을 채울 때 쓴다. 쪽수 제한과 양식이 있는 한국어 공문서형 문서를 조판하고(쪽 채움, 차례, 표, 그래프, 조직도), 문장·용어·수치·인용·표 선·꼬리 줄·인쇄 대비·개인정보를 점검한다. "한글 파일로", "hwpx", "계획서 만들어 줘", "보고서 조판", "양식에 채워 줘", "한글 문서 점검" 같은 요청에 쓴다.
---

# 한글 고수 (hangeul-gosu)

한글(HWPX) 계획서·보고서를 사람이 한글에서 만든 문서처럼 만들고 점검하는 도구 한 벌이다.
엔진(`engine/`)이 HWPX를 짜고, 프리셋(`presets/`)이 생김새를 정하고, 점검 도구(`tools/`)가 실수를 잡고, 규칙 문서(`rules/`)가 판단 기준을 준다.

## 작업 순서

1. **요구 조건을 받는다.** 문서 유형, 쪽수 제한, 정해진 목차·양식, 심사 기준, 글꼴·여백 제한, 제출 형식. 받은 조건은 `templates/doc.json`에 옮겨 적는다. 정해 주지 않은 것은 `refs/doc-profiles.md`의 기본값을 쓰고 무엇을 가정했는지 말한다.
2. **문서의 방향을 정한다.** 누가 읽는가, 무엇을 설득하는가, 어떤 인상이어야 하는가. 이에 따라 프리셋을 고른다: `formal`(격식), `refined`(정제), `casual`(캐주얼·창의). 색·글자 크기는 `Book(overrides=...)`로 문서마다 조정한다.
3. **근거와 용어를 먼저 정리한다.** 근거 대장(`templates/evidence-ledger.md`), 용어 근거표(`templates/terms-table.md`), 심사 기준 대응표(`templates/criteria-map.md`)를 만든다. 수치는 받은 자료에 있는 것만 쓴다. 없는 수치는 `b.unsure('○○')`로 빨갛게 남긴다. 지어내지 않는다.
4. **구성안을 쪽 단위로 짠다.** 쪽마다 무엇이 들어가는지, 어디서 쪽이 바뀌는지 먼저 정한다(`rules/layout.md`).
5. **내용 파일과 조판 코드를 나눠 쓴다.** 글은 내용 파일에, 조판은 `Book` 부품 호출로. 합의·확정된 문구는 `locked.txt`에 적어 두고 바꾸지 않는다.
6. **쪽을 맞춘다.** 쪽 구성을 정한 문서는 쪽마다 `b.page(n)`을 부르고 `tools/autofit.py`로 쪽을 채운다. 차례가 있으면 그다음에 `tools/toc.py`.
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

- 부품: `cover, toc, page, chapter, section, sub, para, line, bullets, table, keyvalue, callout, flow, cards, org, bars, note, caption, figure, references, gap, page_break`. 견본은 `samples/`(프리셋 3종 `make_samples.py`, 쪽 구성 `make_paged.py`, 보고서 `make_report.py`, 가정통신문 `make_letter.py`).
- `table(..., caption=, repeat_header=True)`: 캡션 개체, 쪽을 넘는 긴 표의 제목 줄 반복.
- 더 세밀한 조판(칸 합치기, 도형, 한 표로 묶은 틀)은 `hwpx.Doc`과 `shapes.Shapes`를 직접 쓴다. `Book.D`가 `Doc`, `Book.G`가 `Shapes`다(`samples/make_letter.py`의 신청서 표가 예).
- 줄 안 표기: `**굵게**`, `{c:RRGGBB:색 글자}`, `{b:RRGGBB:굵은 색 글자}`, `{h:RRGGBB:형광펜}`, `«이름표»`, `▸⇥`(글머리표 + 내어쓰기 탭), `⇢`(점선 채움 오른쪽 탭), `↵`(강제 줄 바꿈), U+00A0(묶음 빈칸).
- 이름표 색은 `hwpx.register_badges({'과제 1': '#17396B'})`, 그림 표지는 `hwpx.register_icons({'이름': '파일.png'})`로 문서마다 등록한다.
- 프리셋을 새로 만들 때는 `presets/*.json`을 복사해 `"extends": "formal"`처럼 바탕을 두고 바꿀 값만 적는다. 흰 글자를 올리는 색은 `tools/check_print.py`로 대비를 확인한다.

## 쪽 채움과 차례

```bash
bash tools/setup_renderer.sh                                 # 처음 한 번: 렌더러(rhwp) 준비
python3 tools/autofit.py build.py out/plan.hwpx --tails      # 쪽을 채우고 꼬리 줄을 정리한다
python3 tools/toc.py build.py out/plan.hwpx                  # 차례의 쪽 번호를 채운다(쪽 채움 뒤에)
```

- `build.py`는 `python3 build.py <출력 경로>`로 문서를 짓는 스크립트다. 쪽마다 `b.page(n)`을 불러야 한다.
- 결과는 `<출력>.fit.json`, `.tight.json`, `.toc.json`에 남는다. `Book(fit_state=, tight_state=, toc_state=)`로 넘겨 두면 렌더러 없이도 같은 모양으로 다시 짓는다.
- 기본값은 쪽 아래에 3~5mm를 남긴다. 한글과 렌더러의 쪽 높이가 내용에 따라 몇 mm 다르기 때문이다(`refs/calibration.md`). 쪽마다 한글에서 확인할 문서는 `--bottom 3.4,1.3,0.3`으로 더 채운다.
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
| `lint_style.py` | 문장: AI 말투, 번역 투, 풀어쓴 표현, 문장부호, 용어 흔들림, 끝맺음, 긴 문장(`--kind letter`는 가정통신문) |
| `check_numbers.py` | 수치: 인원과 비율의 짝, 표의 합계, 채우지 않은 자리(○○, [확인]) |
| `check_refs.py` | 본문 인용과 참고문헌의 짝, 연도, 확인 표시 |
| `check_locked.py` | 확정 문구가 그대로인가 |
| `check_official.py` | 항목 기호의 차례, 날짜·시간 표기, 공문의 금액·붙임·끝 표시 |
| `check_print.py` | 글자와 바탕의 대비, 작은 글자, 흑백에서 겹치는 바탕색, 쓰인 글꼴 |
| `check_privacy.py` | 주민등록번호·전화번호·전자우편·학년 반과 함께 적힌 이름, 문서에 든 그림 수 |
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
- 학생 개인정보를 넣지 않는다. 그림·글꼴은 출처와 이용 조건을 `templates/asset-ledger.md`에 적는다. 다른 기관 문서의 문장·그림을 옮겨 오지 않는다.
- 사용자가 지적한 것은 그 자리만 고치지 말고 규칙(`tools/style_rules.json`, `rules/checklist.md`)에 올려 같은 지적을 다시 받지 않게 한다.
- 한글 화면을 직접 조작해 확인할 때는 먼저 사용자에게 알리고, 사용자가 열어 둔 문서는 건드리지 않는다.

## 문서 안내

| 파일 | 내용 |
|---|---|
| `rules/writing.md` | 문장 규칙: 굳은 용어, 번역 투, AI 말투, 끝맺음, 표기 |
| `rules/terms.md` | 용어 원칙(출처 용어·의도 구분·확정 문구가 먼저) |
| `rules/layout.md` | 조판: 쪽 구성, 줄 나눔, 꼬리 줄, 표 선, 쪽 채움 |
| `rules/official-doc.md` | 공문서 표기: 항목 기호, 날짜·시간, 금액, 붙임, 끝 표시 |
| `rules/checklist.md` | 전달 전 점검표(반복 지적에서 나온 것) |
| `templates/` | 문서 설정(doc.json), 용어 묶음, 확정 문구, 근거 대장, 심사 기준 대응표, 용어 근거표, 그림·글꼴 대장, 삽화 요청 문구, 전달 메모 |
| `refs/hwpx-features.md` | HWPX 기능 목록: 되는 것, 안 되는 것, 한글에서 어긋나는 것 |
| `refs/hangul-check.md` | 한글에서 확인하는 순서와 판정 기준, 다른 환경에서 볼 것 |
| `refs/calibration.md` | 한글과 렌더러의 높이 차이를 잰 기록과 다시 재는 법 |
| `refs/faq.md` | 자주 생기는 문제와 고치는 법 |
| `refs/external-tools.md` | 렌더러, 다른 HWPX 라이브러리, 삽화·글꼴·아이콘과 라이선스 |
| `refs/doc-profiles.md` | 문서 유형별 기본값과 프리셋 고르기 |
| `refs/corpus-findings.md` | 연구학교 계획서 51편에서 뽑은 구성·표현 통계 |
| `REVIEW.md` | 검토 기록과 남은 한계 |
