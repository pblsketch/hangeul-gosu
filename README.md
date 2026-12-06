# 한글 고수 (hangeul-gosu)

[![selftest](https://github.com/yoorrard/hangeul-gosu/actions/workflows/selftest.yml/badge.svg)](https://github.com/yoorrard/hangeul-gosu/actions/workflows/selftest.yml)
![version](https://img.shields.io/badge/version-3.1.0-1F3A5F)
![license](https://img.shields.io/badge/license-MIT-2E7D5B)
![Hangul 2022](https://img.shields.io/badge/%ED%95%9C%EA%B8%80%202022-%ED%99%95%EC%9D%B8-5A6577)

**한글(HWPX) 계획서·보고서·안내문 같은 문서를 사람이 공들여 만든 것처럼 제작하고, 전달 전에 점검하는 AI 도구입니다.**
Claude 스킬로 만들었지만 엔진이 순수 파이썬이라 ChatGPT, Gemini, Cursor 같은 다른 AI에서도 씁니다(JSON 설계서, MCP 서버, AGENTS.md). 누구나 쓰고 고칠 수 있는 오픈소스(MIT)입니다.

연구학교 운영 계획서를 끝까지 만들며 받은 지적, 연구학교 계획서·보고서 47편 전수 분석, 국립국어원·교육청·통계청의 보고서 작성 지침을 규칙과 부품으로 묶었습니다.
표·도식·그래프는 그림 한 장이 아니라 **한글의 표와 도형**으로 그려서, 받은 사람이 한글에서 글자 하나까지 고칠 수 있습니다.

![다섯 견본의 첫 쪽](docs/images/hero.png)

<sub>다섯 견본의 첫 쪽: 연구학교 운영 계획서, 운영 결과 보고서, 소식지, 가정통신문, 행사 안내. 모두 이 도구가 만든 HWPX를 렌더러로 그린 그림이고, 그림은 Canva AI로 생성해 도구가 자리에 넣었습니다. 가상의 '한글초등학교' 이야기이며 숫자는 견본 수치입니다.</sub>

## 무엇이 다른가

| | 일반 AI에게 "한글 문서 만들어 줘" | 한글 고수 |
|---|---|---|
| 구성 | 제목과 줄글, 글머리표 | 갈래별 짜임 규칙(47편 분석)에 따라 쪽마다 서술·표·도식·그래프·사진을 섞는다 |
| 도식·그래프 | 그림으로 붙이거나 생략 | 한글 표·도형으로 그린다(체계도, 순환도, 추진 일정, 리커트·사전사후 막대). 한글에서 바로 고친다 |
| 쪽 | 아래가 비거나 넘친다 | 렌더러로 쪽을 재며 아래까지 채우고, 한두 글자만 넘어간 꼬리 줄을 없앤다 |
| 숫자 | 그럴듯하게 지어낸다 | 받은 자료의 숫자만 쓴다. 없으면 빨간 `○○`, `[확인]`으로 남긴다 |
| 말투 | 번역 투, 광고 문구 투, 과장 | 공공언어 기준 문장 점검(AI 말투·번역 투·풀어쓴 표현·문장부호) |
| 그림 | 없거나 결이 제각각 | 문서의 그림 방향(주제·독자·분위기)에 맞춰 Canva 같은 생성 도구로 만들어 자동으로 넣는다 |
| 받은 자료 | 붙여 넣은 글만 읽는다 | hwp·hwpx·pdf·docx·xlsx·pptx·csv·그림·zip을 읽고, 엑셀 수치는 코드로 계산해 표·그래프·문장으로 고쳐 쓴다 |
| 점검 | 없음 | 표 선, 표 안의 표, 수치 합계, 인용, 대비, 개인정보 등 13가지를 한 번에 |

## 견본

다섯 견본은 한 학교의 한 해로 이어집니다. 한글초등학교가 2026년 독서교육 선도학교를 운영한 **결과 보고서**의 숫자(학생 562명, 대출 3,180권, 기록 응답 38% → 64%)가 2027~2028 **연구학교 계획서**의 '현재 값'과 문제 제기가 되고, 같은 해의 **소식지**, 공개의 날 **가정통신문**, 책 잔치 **행사 안내**가 같은 사실을 학부모와 학생의 말로 전합니다. 문서끼리 숫자와 이름이 맞는지까지 견본으로 보여 주려는 짜임입니다.

![연구학교 운영 계획서 견본](docs/images/plan.png)

<sub>연구학교 운영 계획서(격식형, 경기도 연구학교 계획서 목차, 표지·차례 + 본문 10쪽): 표지의 연구 영역·과제 번호 칸, 선도학교 결과 숫자 줄, 정책 연결 표, 이론적 기초와 머리글자 모형(READ), 선행 연구 분석, 기초조사(학년별 표, 5단계 응답 막대), SWOT, 용어 정의, 실행 목표와 처치·확인 자료, 연구 체계도, 대상·절차·조직·도구, 실행 목표별 계획(사진, 순환 도식, 교육과정 편성, 차시 구성, 월별 추진 일정), 성과 지표, 자료 처리, 예상 문제점과 극복 방안, 일반화, 예산, 참고문헌, 부록.</sub>

![결과 보고서 견본](docs/images/report.png)

<sub>운영 결과 보고서(정제형, 표지·차례 + 본문 7쪽): 표지 숫자, 운영 요약, 함께한 사람과 기관, 과제별 실적과 사진, 지표 달성 표(부분 달성 포함), 월별 추이, 학년별 막대 표, 사전·사후 비교, 대응표본 t검정과 효과 크기, 1~2학년 관찰, 질적 자료, 제한점, 성과와 보완 방향, 일반화·예산 집행 실적.</sub>

![소식지 견본](docs/images/news.png)

<sub>학교 소식지(캐주얼형, 두 단 2쪽): 제호, 숫자 줄, 두 단 기사, 이름표, 추천 책(제목·지은이) 표, 갈래별 막대, 인터뷰, 한 해 연표, 방학 달력, QR과 누르면 열리는 주소, 펴낸 곳.</sub>

![가정통신문과 행사 안내](docs/images/letter_guide.png)

<sub>가정통신문(1쪽)과 행사 안내 자료(표지 + 2쪽): 일시·장소·문의, 진행 순서, 마당별 장소·시간 표, 학년군별 오후 시간표, 하교·급식·돌봄 안내, 회신서(제출 기한, 날짜·서명, 받는 이)와 자르는 선.</sub>

견본의 그림은 Canva AI 이미지 생성으로 만들어, 이 도구의 그림 연결(`images.py prompts` → 생성 → `images.py fetch`)로 자리에 넣었습니다([출처](samples/images/CREDITS.md)). 견본이라 실적 사진 자리에도 생성 그림을 넣었지만, 실제 문서의 실적 사진 자리에는 학교가 찍은 사진만 넣습니다. 그림 없이 만들면(`GOSU_IMAGES=no_images`) 내장 삽화가 들어갑니다.

다섯 견본 모두 한글 2022에서 열어 쪽수(계획서 12쪽, 보고서 9쪽, 소식지 2쪽, 가정통신문 1쪽, 행사 안내 3쪽)와 장마다 쪽이 시작하는 자리를 확인했습니다.

## 빠르게 써 보기

| 쓰는 곳 | 방법 |
|---|---|
| Claude(claude.ai, 데스크톱, Claude Code) | 스킬로 올리기, 또는 MCP |
| ChatGPT | 오프라인 묶음 zip을 올리고 [지침](docs/chatgpt-instructions.md) 붙여 넣기(맞춤 GPT로 만들면 편함), Codex는 저장소 연결 |
| Gemini | Gemini CLI가 `GEMINI.md`를 읽음, MCP 연결 가능. Gemini 앱은 [JSON 설계서](docs/spec.md)를 받아 내 컴퓨터에서 만들기 |
| Cursor, VS Code, 그 밖의 에이전트 | `AGENTS.md`를 읽음, MCP 연결 가능 |

자세한 설정은 [docs/ai-platforms.md](docs/ai-platforms.md)에 있습니다.

### Claude에서 스킬로

1. [Releases](https://github.com/yoorrard/hangeul-gosu/releases)에서 `hangeul-gosu.skill`을 받거나, 이 저장소를 zip으로 묶어 이름을 `hangeul-gosu.skill`로 바꿉니다.
2. Claude의 스킬 설정에서 올립니다(조직 설정에 따라 다를 수 있습니다).
3. "연구학교 운영 계획서를 한글 파일로 만들어 줘", "이 자료로 가정통신문 만들어 줘", "이 hwpx 점검해 줘"처럼 부탁합니다. Claude는 `SKILL.md`의 작업 순서를 따릅니다.

### 명령으로

```bash
# 저장소 폴더에서
pip install -r requirements.txt                    # Pillow, lxml, resvg-py, qrcode, numpy, olefile, pypdf, xlrd
python3 samples/make_plan.py out/plan.hwpx         # 연구학교 운영 계획서(격식형, 표지·차례 + 10쪽)
python3 samples/make_report.py out/report.hwpx     # 운영 결과 보고서(정제형, 표지·차례 + 7쪽)
python3 samples/make_news.py out/news.hwpx         # 소식지(캐주얼형, 두 단 2쪽)
python3 samples/make_letter.py out/letter.hwpx     # 가정통신문(캐주얼형, 1쪽)
python3 samples/make_guide.py out/guide.hwpx       # 행사 안내(캐주얼형, 표지 + 2쪽)
python3 tools/check_all.py out/report.hwpx --no-render   # 점검 한 번에
python3 tools/selftest.py                          # 자체 시험
```

코드 없이 JSON 설계서로 만들거나, MCP 도구로 부를 수도 있습니다.

```bash
python3 tools/build.py samples/spec_letter.json out/letter.hwpx --check    # JSON 설계서 → HWPX(docs/spec.md)
python3 tools/mcp_server.py                                                # MCP 서버(표준 입출력, 바깥 꾸러미 없음)
python3 tools/extract.py 받은자료.hwp                                      # 받은 자료 읽기(hwp·pdf·docx·xlsx·pptx·csv·그림·zip 등)
python3 tools/extract.py 통계.xlsx --range B2:F14 --json                  # 엑셀 표의 필요한 범위를 행·열 그대로(수치를 손으로 옮기지 않게)
```

쪽 채움·차례 쪽 번호·쪽 그림·미리 보기 PDF에는 렌더러(rhwp)가 있어야 합니다.

```bash
bash tools/setup_renderer.sh                       # rhwp(@rhwp/core)와 chromium 준비
python3 tools/autofit.py samples/make_plan.py out/plan.hwpx --tails   # 쪽 채우기와 꼬리 줄 정리
python3 tools/toc.py samples/make_plan.py out/plan.hwpx              # 차례 쪽 번호
PNG=1 SCALE=1.6 python3 tools/render.py out/plan.hwpx out/r          # 쪽 그림
python3 tools/preview_pdf.py out/plan.hwpx out/plan_미리보기.pdf     # 한글 없는 사람에게 보여 줄 미리 보기 PDF(제출용 아님)
```

## 문서 만들기 맛보기

```python
import sys; sys.path.insert(0, 'engine')
from gosu import Book

b = Book(preset='formal', running_head='2027 ○○ 연구학교 운영 계획서')
b.art_direction('학급 독서 습관 연구학교', audience='교원과 심사위원', setting='한국 초등학교 교실과 도서관', mood='단정하고 차분한')
b.cover('「함께 읽는 교실」 운영을 통한\n초등학생의 읽기 습관 형성', subtitle='운영 계획서', org='○○초등학교', date='2026. 12.',
        scene=('cover', ('scene', 'books'), '학급 문고 앞에서 아이들이 각자 고른 책을 읽는 아침 장면'))
b.toc()
b.page(1)
b.chapter('Ⅰ', '연구의 개요')
b.section(1, '연구의 필요성')
b.evidence([('○○', '%', '읽은 책을 기록하는 학생')], title='본교 독서 실태', source='본교 학생 설문(2026. 3.)')
b.para('3~6학년 가운데 정해진 시간 밖에서도 책을 읽는다는 학생은 ' + b.unsure('○○%') + '이다.')      # 확인하지 못한 숫자는 빨간 표시로
b.outline([('읽기 환경', ['학년 교육과정에 맞게 학급 문고를 정비한다.']), ('읽기 습관', ['주 3회 아침 20분 함께 읽는다.'])])
b.page(2)
b.system([('비전', '스스로 읽고 함께 나누는 어린이'), ('연구 과제', ['과제 1. 읽기 환경', '과제 2. 함께 읽는 시간', '과제 3. 교과 연계']),
          ('실천 과제', [['권장 도서 선정', '학급 문고 80권'], ['주 3회 20분', '한 줄 기록'], ['수업 모형', '수업 공개']])])
b.gantt(['3', '4', '5', '6', '7'], [('문고 정비', ['3']), ('함께 읽는 시간', ['3', '4', '5', '6', '7'])])
b.table([40, 100, 40], ['항목', '내용', '금액'], [['도서 구입', '학급 문고 보충', '3,000'], ['계', '', '3,000']],
        aligns=['CENTER', 'LEFT', 'RIGHT'], unit='천 원', total=True)
b.save('out/plan.hwpx')
```

## 부품

| 무리 | 부품 |
|---|---|
| 뼈대 | `cover`(가운데 그림, 연구 영역·과제 번호 칸, 표지 숫자), `toc`, `page`, `chapter`(한 줄 요약), `section`, `heading`(번호 없는 제목: 참고문헌·부록), `sub`, `para`(각주), `bullets`, `outline`(□ ○ - · 개조식), `note`, `caption`, `references` |
| 표 | `table`(칸 너비 자동, 단위·자료·주·합계 줄·줄무늬·대각선 머리칸·두 줄 머리·같은 이름 칸 합치기·쪽 넘김 머리 반복), `keyvalue`, `bar_table`(표 + 막대) |
| 계획서·보고서 | `evidence`(근거 상자), `summary`(요약 상자), `swot`, `system`(연구 체계도), `acronym`(머리글자 모형), `cycle`(순환 도식), `gantt`(추진 일정), `task`(연구과제 머리), `flow`, `org`(조직도), `steps`, `timeline`, `compare` |
| 숫자·그래프 | `tiles`(핵심 숫자), `bars`, `likert`(5단계 응답), `prepost`(사전·사후), `donuts`, `linechart` |
| 안내·소식 | `hero`(제호), `info`, `icon_cards`, `checklist`, `tags`, `quote`, `calendar`, `qr`, `link_line`, `columns`·`column_break`(다단), `cutline`·`slip`(회신서), `approval`(결재란), `sign` |
| 그림 | `slot`(그림 자리), `photo`, `gallery`, `photo_story`, `spot_text`, 내장 장면 삽화 8종, Lucide 아이콘 2,506개 |

세 프리셋(`formal` 격식형, `refined` 정제형, `casual` 캐주얼형)은 색만이 아니라 글꼴, 표지, 장·절 제목, 표, 개조식 기호, 숫자 줄의 생김새가 함께 바뀝니다.

## 외부 이미지 자동 연결

문서마다 그림 방향(주제, 읽는 사람, 배경, 분위기)을 정해 두면, 그림 자리마다 그 방향과 프리셋의 그림체·팔레트를 담은 주문 글이 만들어집니다. Claude에 Canva 커넥터가 연결되어 있으면 사람 손 없이 이렇게 이어집니다.

```text
images.py prompts  →  Canva generate-image  →  create-design(그림마다 하나)  →  export-design(PNG)  →  images.py fetch  →  다시 만들기
```

- 그림 하나에 디자인 하나씩 만들어 내보내고, `fetch`가 빈 쪽을 거르고 여백을 잘라 자리에 넣습니다. 생성 한도에 걸리면 만든 그림부터 넣고 나머지 자리는 내장 삽화로 둡니다.
- 수업·행사 **실적 사진 자리는 생성 그림으로 채우지 않습니다**(`kind='photo'`). 학교가 찍은 사진만 넣습니다.
- 도구가 없으면 내장 삽화가 그대로 들어가 문서는 완성됩니다. 자세한 순서는 [`refs/external-tools.md`](refs/external-tools.md).

## 읽는 형식과 쓰는 형식

- **HWPX**로 만듭니다. 한글 2014 이후에서 바로 열리고, 한글에서 HWP나 PDF로 다시 저장할 수 있습니다.
- **받은 자료 읽기**: `tools/extract.py` 하나로 정책 문서, 다른 학교 보고서, 통계 엑셀, 회의록, 공문 첨부 압축 파일을 읽습니다.

  | 형식 | 읽는 것 |
  |---|---|
  | 한글 `.hwp` `.hwt` `.hwpx` | 문단 글, 표(HWPX는 행·열 그대로) |
  | `.pdf` | 쪽마다 글. 스캔 쪽은 tesseract(kor)가 있으면 글자 인식 |
  | 워드 `.docx` · 엑셀 `.xlsx` · 파워포인트 `.pptx` (오픈오피스 `.odt` `.ods` `.odp`) | 제목·문단·표, 시트별 표(엑셀에 보이는 수치 그대로), 슬라이드 글과 발표자 노트 |
  | `.csv` `.tsv` `.md` `.txt` `.json` `.html` `.rtf` | 글과 표. 한국어 엑셀이 저장한 CP949 csv도 읽음 |
  | 그림 `.jpg` `.png` `.gif` `.webp` 등 | 크기, 찍은 날. 그림 속 글자는 AI가 직접 보고 읽음(tesseract가 있으면 글자 인식도) |
  | `.zip` | 안의 파일을 차례로(윈도에서 만든 한국어 파일 이름 포함) |
  | 옛 형식 `.doc` `.xls` `.ppt` | 리브레오피스(xls는 xlrd)가 있으면 바꿔서 읽음 |
  | 한셀 `.cell` · 한쇼 `.show` | 읽지 않음: 형식 설명이 공개되지 않아 수치가 틀리게 읽힐 수 있어 xlsx·pptx로 저장해 달라고 안내 |

  엑셀·csv는 **수치의 원자료**로 씁니다. 자료에 맞춰 표(필요한 범위만), 그래프(월별 흐름은 꺾은선, 비교는 막대, 구성비는 도넛), 핵심 숫자와 문장 가운데 고르거나 섞습니다. 수치를 뽑고 계산하는 일은 코드가 하므로(`from extract import data`) 손으로 옮기다 틀리는 일이 없고, 값만 한글의 일반 표·도형으로 들어가 한글에서 고치기도 쉽습니다.
- **미리 보기 PDF**: `tools/preview_pdf.py`가 렌더러 그림으로 PDF를 만듭니다. 글꼴이 대체되므로 **제출용은 한글의 'PDF로 저장하기'** 로 만듭니다.
- **사진 정보**: 엔진은 사진을 넣을 때 문서에 보이지 않는 찍은 곳·기기 정보를 화질 손실 없이 떼어 내고, 세로 사진의 방향을 바로잡습니다.
- HWP(바이너리)로 직접 저장하지는 않습니다. 형식이 공개 문서만으로는 불완전해 깨질 위험이 크고, 한글이 HWPX를 HWP로 바꿔 저장할 수 있기 때문입니다. HWP 양식은 한글에서 HWPX로 저장한 뒤 `tools/fill_form.py`로 채웁니다.

## 점검

```bash
python3 tools/check_all.py out/plan.hwpx doc.json
```

- 꼬리 줄, 0.3~4mm 어긋난 표 세로선, 표 안의 표, 너무 좁은 칸
- AI 말투·번역 투·광고 문구 투·풀어쓴 표현, 줄표·이모지, 날짜·시간·항목 기호 표기, 용어 흔들림
- 인원과 비율의 짝, 표 합계, 채우지 않은 자리(`○○`, `[확인]`)
- 참고문헌에 없는 인용, 바뀐 확정 문구, 빠진 심사 기준, 쪽수 초과
- 글자와 바탕 대비, 작은 글자, 흑백 겹침, 받는 쪽에 없을 수 있는 글꼴
- 늘어나거나 흐린 그림, 쪽 아래·옆의 큰 빈 자리
- 주민등록번호·전화번호·전자우편, 학년·반과 함께 적힌 이름

소식지 견본을 점검한 실제 결과입니다(줄여 실음).

```text
점검: news.hwpx
  통과           구조(표 안의 표, 좁은 칸, 넓은 그림)
  통과           표 세로선 어긋남(0.3~4mm)
  통과           문장: 반드시 고침
  통과           수치: 인원·비율·합계
  통과           공문서 표기(항목 기호·날짜·시간)
  통과           인쇄: 글자와 바탕의 대비
  살펴볼 것 1      개인정보 흔적  [그림 4개: 동의·라이선스 확인]
  통과           쪽 어림(렌더러 없이 ±7%)  [1쪽 98%, 2쪽 89% · 한글에서 확인]
고칠 것 0 · 살펴볼 것 1
```

'고칠 것'은 0이 될 때까지 고치고, '살펴볼 것'은 사람이 보고 판단합니다. 위의 '살펴볼 것'은 소식지에 넣은 전화번호와 그림 4개의 출처를 확인하라는 뜻입니다.

## 할 수 없는 것과 확인할 것

- 쪽 채움은 렌더러(rhwp)로 잽니다. 한글과 줄 나눔이 조금 다를 수 있어 마지막에 한글에서 쪽수와 쪽 시작을 확인해야 합니다. 렌더러가 없으면 `tools/estimate.py`가 쪽마다 넘침과 빈자리를 어림합니다(±7%).
- HWP(바이너리)로 저장하지 않습니다. 배포용·암호 HWP와 한셀·한쇼 파일은 읽지 못합니다.
- 그림 생성은 연결된 도구(Canva 등)의 한도와 이용 조건을 따릅니다. 도구가 없으면 내장 삽화가 들어갑니다.
- 검토는 AI 검토자로 했습니다. 사람 전문가(심사위원, 편집 디자이너, 국어 전문가)의 검토는 아직입니다([REVIEW.md](REVIEW.md)).

## 지키는 원칙

- 숫자·서지·인명은 받은 자료에 있는 것만 씁니다. 확인하지 못한 것은 빨간 표시로 남깁니다.
- 출처의 용어는 출처대로 쓰고, 뜻이 다른 말을 기계적으로 합치지 않습니다. 합의된 문구는 바꾸지 않습니다.
- 상자는 구분에 꼭 필요한 곳에만 둡니다. 색 띠 카드, 그림자, 무지개 색처럼 화면용 꾸밈을 인쇄 문서에 올리지 않습니다.
- 학생 개인정보를 넣지 않고, 다른 기관 문서의 문장·그림을 옮겨 오지 않습니다. 생성 그림은 도구·날짜·주문 글을 기록합니다.

## 폴더

```text
SKILL.md        Claude가 따르는 작업 순서와 쓰는 법
AGENTS.md       다른 AI 에이전트(ChatGPT Codex, Cursor, Copilot 등)의 작업 지침
GEMINI.md       Gemini CLI용(AGENTS.md를 불러온다)
docs/           JSON 설계서(spec.md), 부품 목록(parts.md), 여러 AI에서 쓰기, ChatGPT 지침
engine/         HWPX 엔진(hwpx.py), 문서 만들기(gosu.py), 디자인 부품(deco.py), 계획서·보고서 부품(blocks.py), 도형(shapes.py), 그림 재료(art.py)
presets/        formal · refined · casual
tools/          쪽 채움, 차례, 렌더러, 그림 자리, 점검, JSON 만들기(build.py), MCP 서버, 자료 읽기(extract.py), 미리 보기 PDF, 배포 묶음, 자체 시험
rules/          문장, 용어, 내용 구성, 조판, 디자인, 공문서 표기, 전달 전 점검표
refs/           HWPX 기능 목록, 한글 확인 순서, 외부 도구, 문서 유형별 기본값, 참고 문서 분석
templates/      문서 설정(doc.json), 근거 대장, 심사 기준 대응표, 용어 근거표, 그림·글꼴 대장, 전달 메모
samples/        견본 만드는 스크립트와 쪽 채움 상태
```

## 라이선스와 출처

- 이 저장소: MIT([LICENSE](LICENSE)).
- Lucide 아이콘: ISC(`assets/LUCIDE-LICENSE.txt`). 렌더러 rhwp(@rhwp/core): MIT, 저장소에 싣지 않고 `setup_renderer.sh`가 받습니다.
- 의존 꾸러미: Pillow(HPND), lxml(BSD), resvg-py(MIT, 안에 든 resvg의 라이선스는 resvg 저장소 참고), qrcode(BSD), numpy(BSD), olefile(BSD), pypdf(BSD), xlrd(BSD). 선택: 리브레오피스(옛 형식 변환), tesseract와 한국어 데이터(글자 인식). 오프라인 묶음의 wheel은 PyPI의 것을 그대로 담았습니다.
- 글꼴 파일은 싣지 않습니다. 문서는 한글 2022에 딸려 오는 글꼴 이름을 씁니다.
- 참고 문서(다른 학교 계획서·보고서)의 본문과 그림은 싣지 않았고, 구성 통계와 규칙만 담았습니다.

## In English

**hangeul-gosu** is an open-source AI toolkit (packaged as a Claude skill, also usable from ChatGPT, Gemini, Cursor and any MCP client) that builds and checks Korean Hangul word-processor documents (HWPX): school research plans, result reports, newsletters, and parent letters. A pure-Python engine writes HWPX directly; diagrams and charts are drawn as native Hangul tables and shapes, so recipients can edit every word in Hangul. Rules come from a full analysis of 47 Korean research-school plans and reports plus public-sector writing guidelines. A renderer-driven autofit fills each page to the bottom and removes one-word widow lines, 13 checkers catch layout, number, citation, contrast and privacy problems, and an image pipeline turns a per-document art direction into prompts for a connected image generator (tested end to end with Canva). Numbers are never invented: missing figures stay as red placeholders. Other AIs can write a JSON document spec (`docs/spec.md`) and build it with `tools/build.py`, or call the dependency-free MCP server (`tools/mcp_server.py`); `AGENTS.md` and `GEMINI.md` carry the workflow. HWP and PDF source files can be read with `tools/extract.py`. All samples were opened and verified in Hangul 2022. MIT licensed.

## 기여

문제 알리기와 제안은 [Issues](https://github.com/yoorrard/hangeul-gosu/issues)에, 고친 코드는 끌어오기 요청으로 보내 주세요. 기여 방법은 [CONTRIBUTING.md](CONTRIBUTING.md)에 있습니다.
