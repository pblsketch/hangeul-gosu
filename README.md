# 한글 고수 (hangeul-gosu)

한글(HWPX) 계획서·보고서·가정통신문을 만들고 점검하는 Claude 스킬입니다. 누구나 쓰고 고칠 수 있는 오픈소스(MIT)입니다.
연구학교 운영 계획서 한 편을 끝까지 만들면서 받은 지적과, 다른 학교 계획서 51편을 읽고 세운 규칙을 다른 문서에도 쓸 수 있게 묶었습니다.

![행사 안내와 가정통신문](samples/preview.png)

캐주얼형 견본입니다. 왼쪽 셋은 행사 안내 자료(표지와 본문 2쪽), 오른쪽은 1쪽 가정통신문입니다.

![보고서와 계획서](samples/preview_report.png)

정제형 보고서(표지와 본문 2쪽)와 격식형 계획서(2쪽)입니다.

![부품 견본](samples/preview_parts.png)

같은 내용을 프리셋만 바꿔 지은 부품 견본입니다(캐주얼형, 정제형, 격식형 차례로 앞의 두 쪽씩). 색만이 아니라 글꼴, 제목, 숫자 줄, 표, 인용의 생김새가 함께 바뀝니다.
모든 견본은 한글 2022에서 열어 쪽수와 쪽 채움을 확인했습니다. 학교 이름과 수치는 지어낸 것입니다.

## 무엇을 하나

| 하는 일 | 도구 |
|---|---|
| HWPX 문서 만들기: 표지, 차례, 장·절 제목, 표, 흐름, 카드, 조직도, 막대 그래프, 각주, 참고문헌 | `engine/gosu.py`의 `Book` |
| 디자인 부품: 제호, 핵심 숫자, 번호 단계, 연표, 앞뒤 비교, 인용, 확인 목록, 도넛·선 그래프, 사진·삽화, 달력, QR, 절취선과 회신서, 결재란 | `engine/deco.py` |
| 그림 재료: 장면 삽화, 표지 그림, 아이콘(Lucide), 그래프 그림, 사진 다듬기 | `engine/art.py` |
| 바깥에서 만든 그림 잇기: 그림 자리와 주문 글, 받은 그림 넣기 | `tools/images.py` |
| 문서 말투 고르기: 격식형, 정제형, 캐주얼형. 글꼴·표지·제목·표·숫자 줄이 함께 바뀐다 | `presets/*.json`, `rules/design.md` |
| 쪽을 아래까지 채우기와 꼬리 줄 정리: 줄 간격과 제목 위 간격을 조금씩 바꿔 쪽을 채우고, 한두 글자만 넘어간 줄을 없앰 | `tools/autofit.py`, `tools/nudge.py` |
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
- 늘어나거나 흐린 그림, 칸 크기와 맞지 않는 바탕 그림, 쪽 아래와 옆의 큰 빈 자리
- 제목과 소제목의 광고 문구 투(한눈에 보기, 초대합니다, 세 마디 표어)
- 주민등록번호·전화번호·전자우편, 학년·반과 함께 적힌 이름

## 써 보기

```bash
pip install -r requirements.txt                 # Pillow, lxml, resvg-py, qrcode, numpy
python3 samples/make_letter.py out/letter.hwpx  # 가정통신문(캐주얼형, 1쪽)
python3 samples/make_guide.py out/guide.hwpx    # 행사 안내 자료(캐주얼형, 표지 + 2쪽)
python3 samples/make_report.py out/report.hwpx  # 보고서(정제형, 표지·차례 + 2쪽)
python3 samples/make_paged.py out/plan.hwpx     # 계획서(격식형, 2쪽)
python3 samples/make_parts.py refined out/parts.hwpx     # 부품 견본(프리셋 이름을 바꿔 지어 본다)
python3 tools/images.py list out/guide.hwpx     # 바깥에서 만들 그림의 자리와 주문 글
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
| `engine/` | HWPX를 직접 짜는 엔진(`hwpx.py`, `shapes.py`), 문서 부품(`gosu.py`), 디자인 부품(`deco.py`), 그림 재료(`art.py`) |
| `presets/` | 문서 말투 프리셋 세 가지(색, 글꼴, 표지·제목·표의 모양) |
| `assets/` | Lucide 아이콘 묶음과 그 라이선스 |
| `tools/` | 쪽 채움, 차례, 양식 채우기, 점검 도구, 자체 시험 |
| `rules/` | 문장, 용어, 조판, 디자인, 공문서 표기 규칙과 전달 전 점검표 |
| `templates/` | 문서 설정, 근거 대장, 심사 기준 대응표, 용어 근거표, 그림·글꼴 대장, 삽화 요청 문구, 전달 메모 |
| `refs/` | HWPX 기능 목록, 한글에서 확인하는 법, 한글과 렌더러의 차이를 잰 기록, 자주 생기는 문제, 외부 도구 |
| `samples/` | 견본 문서와 만드는 코드, 점검 도구 시험용 글 |
| `template/` | 빈 문서 서식(A4, 좌우 여백 15mm) |

## 원칙

- 수치·서지는 받은 자료에 있는 것만 씁니다. 확인하지 못한 것은 빨간 표시로 남깁니다.
- 출처의 용어는 출처대로 두고, 뜻이 다른 말은 통일하지 않습니다. 확정된 문구는 바꾸지 않습니다.
- 렌더러로 본 것은 초벌입니다. 마지막 확인은 한글에서 합니다.

## 한계

- 한글 2022(윈도우)에서만 확인했습니다. 다른 버전, 한컴독스, 맥용 한글은 확인하지 못했습니다(`refs/hangul-check.md`에 볼 것을 적어 두었습니다).
- 한글과 렌더러의 쪽 높이는 내용과 글꼴에 따라 몇 mm 다릅니다. 쪽 채움은 렌더러 기준으로 쪽 아래 1~3mm까지 채우고, 한글에서 남은 만큼은 `tools/nudge.py`로 더합니다(`refs/calibration.md`).
- 프리셋의 글꼴은 한글 2022에 딸려 오는 것입니다. 한컴독스나 다른 버전에서 같은 글꼴이 있는지는 확인하지 못했습니다. 없으면 한글이 다른 글꼴로 바꿔 보입니다.
- 내장 삽화는 8종뿐이고 평평한 그림체 한 가지입니다. 내용에 꼭 맞는 그림은 사진이나 바깥 도구로 만든 그림을 그림 자리에 넣어 씁니다. 이미지 생성 도구에서 파일을 내려받는 단계는 도구에 따라 사람 손이 필요합니다(`refs/external-tools.md`).
- HWP(5.0) 파일은 다루지 않습니다. 한글에서 HWPX로 다시 저장해 씁니다.
- 수식, 차트 개체, 다단은 다루지 않습니다. 떠 있는 개체는 표지 바탕과 쪽 장식에만 씁니다(`refs/hwpx-features.md`).
- 문장 규칙의 빈도 근거는 연구학교 계획서 갈래입니다. 다른 갈래는 그 갈래의 글로 다시 세어 고쳐 써야 합니다.
- 사람 전문가의 검토는 받지 않았습니다. 만든 쪽이 직접 검토한 기록은 `REVIEW.md`에 있습니다.

## 함께 고치기

고칠 것과 바라는 것은 이슈로 알려 주세요. 고친 코드는 `python3 tools/selftest.py`가 통과하는지 본 뒤 보내 주시면 됩니다(`CONTRIBUTING.md`).

## 라이선스

MIT. 아이콘은 Lucide(ISC, 일부 MIT)를 `assets/lucide.json`에 실었고 그 라이선스 글을 `assets/LUCIDE-LICENSE.txt`에 두었습니다. 렌더러 rhwp(`@rhwp/core`, MIT), resvg, 글꼴은 들어 있지 않으며 각자의 라이선스를 따릅니다. 견본의 학교 이름과 수치는 지어낸 것입니다.
한글, 한컴오피스는 (주)한글과컴퓨터의 상표이며, 이 저장소는 한글과컴퓨터와 관계가 없습니다.

---

## English

**hangeul-gosu** is an open-source (MIT) Claude skill for composing and checking Korean HWPX (Hancom Hangul) plans, reports and school letters.

- A small HWPX generator (`engine/`) with document parts: cover, table of contents, headings, tables with captions and repeating header rows, flow, cards, organization chart, bar chart, footnotes, references.
- Design parts (`engine/deco.py`) and generated art (`engine/art.py`): masthead, key-number strip, steps, timeline, comparison, quote, donut and line charts, photos and illustrations, calendar, QR code, cut line with reply slip. Image slots let externally generated images drop in by name (`tools/images.py`).
- Three design languages (`presets/`): formal, refined, casual. They differ in typefaces, cover, headings, tables and number strips, not only in colour.
- Page fitting to the bottom of each page (`tools/autofit.py`, `tools/nudge.py`), table-of-contents page numbers (`tools/toc.py`), and form filling that keeps the original formatting (`tools/fill_form.py`).
- Checks (`tools/check_all.py`): line breaks, table line alignment, Korean official-document style, number consistency, citations, locked text, print contrast, personal data; plus image distortion and resolution (`tools/check_design.py`) and large blank areas (`tools/check_blank.py`).

Output was verified in Hancom Hangul 2022 on Windows only. Rendering for page fitting uses [rhwp](https://www.npmjs.com/package/@rhwp/core), which is not bundled. The documentation is in Korean.
