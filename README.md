# 한글 고수 (hangeul-gosu)

한글(HWPX) 계획서·보고서·가정통신문을 만들고 점검하는 Claude 스킬입니다. 누구나 쓰고 고칠 수 있는 오픈소스(MIT)입니다.
연구학교 운영 계획서 한 편을 끝까지 만들면서 받은 지적과, 다른 학교 계획서 51편을 읽고 세운 규칙을 다른 문서에도 쓸 수 있게 묶었습니다.

![프리셋 세 가지](samples/preview.png)

같은 내용을 프리셋만 바꿔 만든 견본입니다(왼쪽부터 격식형, 정제형, 캐주얼형).

![보고서 견본](samples/preview_report.png)

차례, 조직도, 캡션 표, 막대 그래프, 각주를 쓴 보고서 견본입니다. 모두 한글 2022에서 열어 확인했습니다.

## 무엇을 하나

| 하는 일 | 도구 |
|---|---|
| HWPX 문서 만들기: 표지, 차례, 장·절 제목, 표, 흐름, 카드, 조직도, 막대 그래프, 각주, 참고문헌 | `engine/gosu.py`의 `Book` |
| 생김새 바꾸기: 격식형, 정제형, 캐주얼형. 색·글자 크기는 문서마다 조정 | `presets/*.json` |
| 쪽 채우기와 꼬리 줄 정리: 쪽마다 줄 간격을 조금씩 바꿔 쪽을 채우고, 한두 글자만 넘어간 줄을 없앰 | `tools/autofit.py` |
| 차례의 쪽 번호 채우기 | `tools/toc.py` |
| 받은 한글 양식에 내용만 채우기(서식 유지) | `tools/fill_form.py` |
| 전달 전 점검을 한 번에 | `tools/check_all.py` |

점검이 잡아 주는 것:

- 한두 글자만 넘어간 꼬리 줄, 0.3~4mm 어긋난 표 세로선, 표 안의 표, 너무 좁은 칸
- 줄표·이모지, AI 말투 낱말과 구문, 번역 투, 풀어쓴 표현, 날짜·쌍점 표기, 같은 대상을 여러 말로 부른 곳
- 인원과 비율이 맞지 않는 곳, 합계가 다른 표, 채우지 않은 자리(○○, [확인])
- 참고문헌에 없는 인용, 본문에서 부르지 않은 참고문헌
- 바뀐 확정 문구, 빠진 심사 기준, 쪽수 초과
- 글자와 바탕의 대비 부족, 작은 글자, 흑백으로 찍으면 같아지는 바탕색, 받는 쪽에 없을 수 있는 글꼴
- 주민등록번호·전화번호·전자우편, 학년·반과 함께 적힌 이름

## 써 보기

```bash
pip install pillow lxml
python3 samples/make_samples.py out            # 프리셋 견본 세 가지
python3 samples/make_report.py out/report.hwpx # 보고서 견본(차례, 조직도, 그래프, 각주)
python3 samples/make_letter.py out/letter.hwpx # 가정통신문 견본
python3 tools/check_all.py out/report.hwpx --no-render    # 점검 한 번에
python3 tools/selftest.py                      # 도구가 제대로 도는지 자체 시험
```

쪽수 세기, 쪽 채움, 차례 쪽 번호에는 렌더러가 있어야 합니다.

```bash
bash tools/setup_renderer.sh                   # rhwp(@rhwp/core)와 chromium 준비
python3 tools/autofit.py samples/make_paged.py out/paged.hwpx --tails
python3 tools/toc.py samples/make_report.py out/report.hwpx
```

Claude에서 스킬로 쓰려면 이 폴더를 zip으로 묶어 `hangeul-gosu.skill`로 올립니다. 작업 순서는 `SKILL.md`에 있습니다.

## 문서 만들기 맛보기

```python
import sys; sys.path.insert(0, 'engine')
from gosu import Book

b = Book(preset='formal', running_head='2027 ○○ 운영 계획서')
b.cover('문서 제목', org='기관 이름', date='2026. 12.')
b.chapter('Ⅰ', '운영의 개요', page_break=True)
b.section(1, '필요성')
b.para('줄글 문단.')
b.table([27, 53, 100], ['구분', '구성', '역할'], [['운영 위원회', '교장, 교감', '계획 심의']])
b.save('out/plan.hwpx')
```

## 폴더

| 폴더 | 내용 |
|---|---|
| `engine/` | HWPX를 직접 짜는 엔진(`hwpx.py`, `shapes.py`)과 문서 부품 모음(`gosu.py`) |
| `presets/` | 생김새 프리셋 세 가지 |
| `tools/` | 쪽 채움, 차례, 양식 채우기, 점검 도구, 자체 시험 |
| `rules/` | 문장, 용어, 조판, 공문서 표기 규칙과 전달 전 점검표 |
| `templates/` | 문서 설정, 근거 대장, 심사 기준 대응표, 용어 근거표, 그림·글꼴 대장, 삽화 요청 문구, 전달 메모 |
| `refs/` | HWPX 기능 목록, 한글에서 확인하는 법, 한글과 렌더러의 차이를 잰 기록, 자주 생기는 문제, 외부 도구 |
| `samples/` | 견본 문서와 만드는 코드, 점검 도구 시험용 글 |
| `template/` | 빈 문서 서식(A4, 좌우 여백 15mm, 맑은 고딕) |

## 원칙

- 수치·서지는 받은 자료에 있는 것만 씁니다. 확인하지 못한 것은 빨간 표시로 남깁니다.
- 출처의 용어는 출처대로 두고, 뜻이 다른 말은 통일하지 않습니다. 확정된 문구는 바꾸지 않습니다.
- 렌더러로 본 것은 초벌입니다. 마지막 확인은 한글에서 합니다.

## 한계

- 한글 2022(윈도우)에서만 확인했습니다. 다른 버전, 한컴독스, 맥용 한글은 확인하지 못했습니다(`refs/hangul-check.md`에 볼 것을 적어 두었습니다).
- 한글과 렌더러의 쪽 높이는 내용에 따라 몇 mm 다릅니다. 쪽 채움은 쪽 아래에 3~5mm를 남기고 채웁니다(`refs/calibration.md`).
- HWP(5.0) 파일은 다루지 않습니다. 한글에서 HWPX로 다시 저장해 씁니다.
- 떠 있는 개체, 수식, 차트 개체, 다단은 다루지 않습니다(`refs/hwpx-features.md`).
- 문장 규칙의 빈도 근거는 연구학교 계획서 갈래입니다. 다른 갈래는 그 갈래의 글로 다시 세어 고쳐 써야 합니다.
- 사람 전문가의 검토는 받지 않았습니다. 만든 쪽이 직접 검토한 기록은 `REVIEW.md`에 있습니다.

## 함께 고치기

고칠 것과 바라는 것은 이슈로 알려 주세요. 고친 코드는 `python3 tools/selftest.py`가 통과하는지 본 뒤 보내 주시면 됩니다(`CONTRIBUTING.md`).

## 라이선스

MIT. 렌더러 rhwp(`@rhwp/core`, MIT)와 글꼴은 들어 있지 않으며 각자의 라이선스를 따릅니다. 견본의 학교 이름과 수치는 지어낸 것입니다.
한글, 한컴오피스는 (주)한글과컴퓨터의 상표이며, 이 저장소는 한글과컴퓨터와 관계가 없습니다.

---

## English

**hangeul-gosu** is an open-source (MIT) Claude skill for composing and checking Korean HWPX (Hancom Hangul) plans, reports and school letters.

- A small HWPX generator (`engine/`) with document parts: cover, table of contents, headings, tables with captions and repeating header rows, flow, cards, organization chart, bar chart, footnotes, references.
- Three style presets (`presets/`): formal, refined, casual.
- Page fitting (`tools/autofit.py`), table-of-contents page numbers (`tools/toc.py`), and form filling that keeps the original formatting (`tools/fill_form.py`).
- Checks (`tools/check_all.py`): line breaks, table line alignment, Korean official-document style, number consistency, citations, locked text, print contrast, personal data.

Output was verified in Hancom Hangul 2022 on Windows only. Rendering for page fitting uses [rhwp](https://www.npmjs.com/package/@rhwp/core), which is not bundled. The documentation is in Korean.
