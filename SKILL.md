---
name: hangeul-gosu
description: 한글(HWPX) 문서(보고서·계획서·제안서·공문·안내문·소식지·가정통신문·행사 안내)를 새로 만들거나 고칠 때, 받은 한글 양식에 내용을 채울 때 쓴다. 공공기관·기업·학교·단체 어디서든 쓴다. 문서 말투와 주제 색에 맞는 디자인(표지, 결재란, 제호, 숫자 줄, 연표, 그래프, 도식, 삽화, 회신서)으로 조판하고, 쪽을 아래까지 채우며, 문장·용어·수치·인용·표 선·그림 비율·인쇄 대비·개인정보를 점검한다. "한글 파일로", "hwpx", "보고서 만들어 줘", "계획서", "가정통신문", "양식에 채워 줘", "한글 문서 점검" 같은 요청에 쓴다.
---

# 한글 고수 (hangeul-gosu)

한글(HWPX) 보고서·계획서·안내문을 사람이 한글에서 공들여 만든 문서처럼 만들고 점검하는 도구 한 벌이다. 공공기관·기업·학교·단체 문서를 가리지 않는다.
주제 색은 `Book(theme=...)`: 32가지 이름(`THEMES`, 무리와 쓰임은 `THEME_INFO`, 견본 `samples/make_themes.py`)이나 `('#주색', '#강조색')`. 무리는 단정(`navy-amber`, `monochrome-blue`), 세련(`graphite-mint`, `nordic-sand`), 2026 흐름(`cool-persimmon`, `mocha-mousse`), 젊은(`mint-coral`, `citrus-pop`, `neo-mint`), 따뜻·자연(`forest`, `terracotta-sage`), 한국의 색(`dancheong`, `hanji-seal`). 두 색에서 표 머리·옅은 바탕·선·그래프·장 색인 탭 색을 끌어낸다. 장이 있는 격식형·정제형 문서는 쪽 바깥 여백에 장 번호 탭(한글 도형)이 붙는다(`tabs=False`로 끔).
글꼴 짝은 `Book(fonts=...)`: 13가지(`FONT_SETS`, 견본 `samples/make_fonts.py`)나 (본문, 제목, 표지, 숫자, 표) 다섯 글꼴. 모두 윈도용 한글에 딸려 오는 글꼴이고(`hwpx.HANGUL_FONTS`), 없는 곳에서는 함초롬으로 바뀌게 대체 글꼴을 적는다. 한컴독스 웹·맥·모바일에서 볼 문서는 `fonts='basic'`.
과제·영역은 4색으로 나눈다(`b.series(i)`): 과제 기둥(`pillars`), SWOT(`swot(style='circle')` 원형 4분할, `style='petal'` 꽃잎), 화살 띠(`chevrons`), 겹친 원(`venn`, 겹친 자리 이름 `overlaps=`), 조각 고리 모형(`ring`), 벌집 모형(`hexagons`), 방사형(`radial`, 설명이 있으면 가운데 원 + 양옆 카드를 화살표로 잇는다), 피라미드(`pyramid`), 결합 모형(`combine`, 색 낱자 로고 `logo=True`), 깔때기와 단계 막대(`funnel(kind='bars')`), 단계 로드맵(`roadmap`), 2×2 매트릭스(`matrix`, 설명을 아래 단으로 `side_pos='below'`), 한글 도형 막대·꺾은선 그래프(`colchart`), 구성비 띠(`stack`), 강조 열 표(`table(..., hl=[열])`), 말풍선 목소리(`voices`), 핵심 문장 띠(`keyline`), 프로그램 로고(`b.logo('READ')`, 표지 로고 `cover(mark=('READ', [뜻…]))`). 단계·과제가 여러 도식에 되풀이되면 `b.color_keys({'실습': 0, '고용': 1, …})`로 낱말마다 색을 문서 끝까지 고정한다. 쓰는 자리와 강조 규칙은 `rules/design.md` 2-1절.
엔진(`engine/`)이 HWPX를 짜고, 프리셋(`presets/`)이 생김새를 정하고, 점검 도구(`tools/`)가 실수를 잡고, 규칙 문서(`rules/`)가 판단 기준을 준다.

## 준비(처음 한 번)

엔진은 파이썬 3.10 이상과 꾸러미 몇 개(Pillow, lxml, resvg-py, qrcode, numpy, olefile, pypdf, xlrd)를 쓴다. `python3 -c "import lxml, PIL, resvg_py"`가 실패하면 이 스킬 폴더에서 `pip install -r requirements.txt`를 돌린다. 인터넷이 막힌 코드 실행 환경(ChatGPT 등)에서는 오프라인 묶음의 `pip install --no-index --find-links wheels -r requirements.txt`. 쪽을 아래까지 자동으로 채우는 렌더러는 셸과 인터넷이 있는 곳에서 `bash tools/setup_renderer.sh`로 한 번 준비한다(없으면 쪽 채움을 건너뛰고 한글에서 확인하라고 알린다).

## 작업 순서

1. **요구 조건을 받는다.** 문서 유형, 쪽수 제한, 정해진 목차·양식, 심사 기준, 글꼴·여백 제한, 제출 형식. 받은 조건은 `templates/doc.json`에 옮겨 적는다. 정해 주지 않은 것은 `refs/doc-profiles.md`의 기본값을 쓰고 무엇을 가정했는지 말한다.
2. **문서의 방향과 말투를 정한다.** 누가 읽는가, 무엇을 설득하는가, 어떤 인상이어야 하는가. 그에 맞춰 프리셋을 고른다: `formal`(계획서·공문서형), `refined`(정책·연간 보고서), `casual`(가정통신문·소식지·행사 안내). 세 프리셋은 색만 다른 것이 아니라 글꼴, 표지, 제목, 표, 숫자 줄, 인용의 생김새가 모두 다르다. 디자인 판단은 `rules/design.md`를 따른다(색 띠 카드·그림자·무지개 색·광고 문구 투를 쓰지 않는다).
3. **근거와 용어를 먼저 정리한다.** 근거 대장(`templates/evidence-ledger.md`), 용어 근거표(`templates/terms-table.md`), 심사 기준 대응표(`templates/criteria-map.md`)를 만든다. 수치는 받은 자료에 있는 것만 쓴다. 없는 수치는 `b.unsure('○○')`로 빨갛게 남긴다. 지어내지 않는다.
4. **구성안을 쪽 단위로 짠다.** 쪽마다 무엇이 들어가는지, 어디서 쪽이 바뀌는지 먼저 정한다(`rules/layout.md`). 갈래별 짜임과 쪽마다 형식을 섞는 기준은 `rules/content.md`를 따른다: 한 쪽에 형식 두 가지 이상(서술 + 표, 개조식 + 도식, 표 + 그래프, 사진 + 설명), 쪽마다 눈이 먼저 가는 것 하나, 그래프·표 뒤에는 해석 한두 줄.
5. **내용 파일과 조판 코드를 나눠 쓴다.** 글은 내용 파일에, 조판은 `Book` 부품 호출로. 합의·확정된 문구는 `locked.txt`에 적어 두고 바꾸지 않는다.
6. **쪽을 아래까지 채우고 그림을 넣는다.** 쪽 구성을 정한 문서는 쪽마다 `b.page(n)`을 부르고 `tools/autofit.py`로 쪽을 채운다. 쪽 아래나 옆에 빈 자리가 남으면(`tools/check_blank.py`) 간격으로 벌리지 말고 그 문서 갈래에 실제로 들어가는 내용(근거 상자, 시사점, 성과 지표, 일반화 계획, 사례 사진, 운영 예시 표)으로 메운다. 그림은 사용자가 준 것 → 연결된 이미지 생성 도구로 만든 것(문서의 그림 방향에 맞춰, 아래 '그림') → 내장 삽화 차례로 쓴다.
7. **점검한다.** `python3 tools/check_all.py out.hwpx doc.json`. '고칠 것'이 0이 될 때까지 고치고, '살펴볼 것'은 하나씩 판단한다.
8. **한글에서 확인한다.** 렌더러로 본 것은 확인이 아니다. 한글에서 열어 쪽수, 쪽이 시작하는 자리, 줄 나눔을 본다(`refs/hangul-check.md`).
9. **전달한다.** 파일, 고친 곳 전후 목록(`tools/difftext.py`), 사람이 정해야 할 것과 채워야 할 것을 `templates/handoff.md` 꼴로 함께 준다.

받은 양식에 내용만 채우는 일은 1 → 3 → `tools/fill_form.py` → 7 → 8 → 9로 간다.
받은 자료는 `python3 tools/extract.py 자료`로 읽는다(폴더·zip을 주면 안의 파일을 모두). 한글(hwp·hwpx), PDF, 워드·엑셀·파워포인트(docx·xlsx·pptx, 오픈오피스 포함), csv, md, txt, html, rtf, json, 그림을 읽고, 옛 형식(doc·xls·ppt)은 리브레오피스가 있으면 읽는다(`--formats`로 목록).
- **엑셀·csv는 수치의 원자료로 쓴다.** 자료가 말하려는 것에 맞춰 표(필요한 범위만), 그래프(흐름은 꺾은선, 비교는 막대, 구성비는 도넛), 핵심 숫자(숫자 줄·요약·문장) 가운데 고르거나 섞는다. 수치를 뽑고 계산하는 일은 코드로 한다: `sys.path.insert(0, 'tools'); from extract import data; d = data('대출.xlsx', sheet='월별', rng='A1:C13')` 뒤 `d.labels`, `d.nums('2026')`, `d.pairs('대출')`, `d.total()`, `d.change()`. 고르는 기준은 `rules/content.md` '엑셀·csv 자료 쓰기'. 값만 한글의 일반 표·도형으로 들어가므로 한글에서 고치기 쉽다(엑셀 수식은 따라오지 않는다). 엑셀 수치는 엑셀 화면에 보이는 모양(소수 자리, 쉼표, %)으로 읽히고, 날짜는 '2027. 3. 1.'로 바뀐다. 저장된 값 그대로가 필요하면 `--raw`.
- 그림 속 글자는 AI가 그림을 직접 보고 읽는다(tesseract와 한국어 데이터가 있으면 글자 인식 결과도 붙지만 틀릴 수 있다).
- 사진의 찍은 곳(GPS)·기기 정보는 엔진이 넣을 때 알아서 지운다(문서에 보이지 않는 정보라 지워도 잃는 것이 없다). 따로 할 일은 없다.
- 한셀(.cell)·한쇼(.show)는 읽지 않고 xlsx·pptx로 저장해 달라고 한다(형식 설명이 공개되지 않아 수치가 틀리게 읽힐 수 있다). 배포용·암호 HWP와 스캔 PDF(글자 인식 프로그램이 없을 때)는 못 읽는다고 알린다.
한글이 없는 사람에게 보여 줄 때는 `python3 tools/preview_pdf.py out.hwpx 미리보기.pdf`(렌더러 그림, 제출용 아님)를 함께 주고, 제출 PDF는 한글의 'PDF로 저장하기'로 만들라고 알린다. HWP(바이너리)로 직접 저장하지 않는다.

## 엔진 쓰는 법

코드 대신 JSON 설계서(`docs/spec.md`)로 만들 수도 있다: `python3 tools/build.py spec.json out.hwpx --check`. 부품 목록은 `docs/parts.md`(또는 `build.py --parts`). 다른 AI(ChatGPT, Gemini, Cursor)와 MCP 연결은 `docs/ai-platforms.md`, `AGENTS.md`, `tools/mcp_server.py`.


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

- 기본 부품: `cover(scene=), toc, page, chapter(lede=한 줄 요약), section, sub, para, line, bullets, table, keyvalue, callout, flow, cards, org, bars, note, caption, figure, references, gap, flex, page_break`.
- 계획서·보고서 부품(`engine/blocks.py`, 47편 분석에서 자주 나온 형식): `outline`(□ ○ - · 개조식, `numbers='①②③'`), `evidence`(필요성의 근거 숫자 + 출처), `summary`(요약 상자), `swot`(2×2 + SO·ST·WO·WT 전략), `system`(연구 체계도: 비전 → 주제 → 과제 → 실천 과제 → 기대 효과), `acronym`(머리글자 모형), `cycle`(순환 도식, 한글 도형 묶음), `gantt`(월별 추진 일정 막대표, 학기 머리), `likert`(5단계 응답 100% 막대), `prepost`(사전·사후 막대와 차이), `bar_table`(표 + 값 막대), `photo_story`(사진과 제목·설명), `task`(연구과제 머리, 차례에 오른다), `columns(n)`·`column_break()`(소식지 다단), `link_line`(누르면 열리는 주소).
- `table(..., unit='명, %', source='자료 출처', note='주', total=True, zebra=True, corner=('열 이름', '행 이름'))`: 단위, 자료·주, 합계 줄, 줄무늬, 대각선 머리칸. `header=[[…], […]]`로 두 줄 머리, 칸은 `(글, 가로 합칠 수, 세로 합칠 수)`.
- 디자인 부품(`engine/deco.py`): `hero`(제호), `tiles`(핵심 숫자), `icon_cards`, `steps`(번호 단계), `timeline`(연표), `compare`(앞뒤 비교), `quote`, `checklist`, `tags`, `donuts`, `linechart`, `info`(일시·장소 같은 안내 줄), `photo`, `gallery`, `spot_text`(그림 + 글), `calendar`, `qr`, `cutline` + `slip`(절취선과 회신서), `approval`(결재란), `sign`(발신 명의), `divider`. 생김새는 프리셋을 따르고 `style=`로 따로 고를 수 있다.
- 견본: 연구학교 계획서 `samples/make_plan.py`(formal, 표지·차례 + 8쪽: 필요성 근거부터 예산·참고문헌까지), 결과 보고서 `make_report.py`(refined, 표지·차례 + 6쪽), 소식지 `make_news.py`(casual, 두 단 2쪽), 가정통신문 `make_letter.py`(casual, 1쪽), 행사 안내 `make_guide.py`(casual, 표지 + 2쪽), 계획서 짧은 판 `make_paged.py`(formal, 2쪽), 부품 견본 `make_parts.py <프리셋>`, 과제 색 도식 모음 `make_diagrams.py`(refined, 표지 + 6쪽), 기관 내부 보고서 `make_memo.py`, 주제 색 32가지 `make_themes.py`, 글꼴 짝 13가지 `make_fonts.py`. 새 문서는 갈래가 같은 견본을 복사해 내용만 바꾸는 것이 가장 빠르다.
- `table(..., caption=, repeat_header=True)`: 캡션 개체, 쪽을 넘는 긴 표의 제목 줄 반복.
- 더 세밀한 조판(칸 합치기, 도형, 한 표로 묶은 틀)은 `hwpx.Doc`과 `shapes.Shapes`를 직접 쓴다. `Book.D`가 `Doc`, `Book.G`가 `Shapes`다(`samples/make_letter.py`의 신청서 표가 예).
- 줄 안 표기: `**굵게**`, `{c:RRGGBB:색 글자}`, `{b:RRGGBB:굵은 색 글자}`, `{u:RRGGBB:굵게 + 색 밑줄}`, `{m:RRGGBB:형광펜}`, `{d:RRGGBB:강조점}`, `{g:RRGGBB:고딕 굵은 색 글자(로고)}`, `{h:RRGGBB:바탕색 + 굵게}`, `«이름표»`, `▸⇥`(글머리표 + 내어쓰기 탭), `⇢`(점선 채움 오른쪽 탭), `↵`(강제 줄 바꿈), U+00A0(묶음 빈칸).
- 이름표 색은 `hwpx.register_badges({'과제 1': '#17396B'})`, 그림 표지는 `hwpx.register_icons({'이름': '파일.png'})`로 문서마다 등록한다.
- 프리셋을 새로 만들 때는 `presets/*.json`을 복사해 `"extends": "formal"`처럼 바탕을 두고 바꿀 값만 적는다(색 `color`, 그림 색 `palette`·`pop`, 글꼴 `font`의 body·head·display·num·table, 표지·제목 모양). 흰 글자를 올리는 색은 `tools/check_print.py`로 대비를 확인한다.
- 글꼴은 이름으로 쓴다(`font='한컴 윤고딕 250'`). 윈도용 한글에 딸려 오는 글꼴(`hwpx.HANGUL_FONTS`, 한글 2022에서 찍어 확인)만 쓰고, 굵은 글은 같은 집안의 굵은 글꼴로 바뀐다(`hwpx.BOLD_SIBLING`). 대체 글꼴은 함초롬바탕·함초롬돋움(`hwpx.fallback_font`)이라 한컴독스 웹·맥·모바일에서도 줄이 크게 틀어지지 않는다. 한글 판·환경별로 볼 것은 `refs/hangul-check.md` 4절.
- 문서 정보(한글의 파일 > 문서 정보)는 저장할 때 제목·장 제목·첫 장 요약으로 채운다. 따로 줄 때는 `b.doc_info(subject=, keywords=[...], description=, author=)`(지은이는 줄 때만 적는다).

## 그림

```python
b.art_direction('문서 주제', audience='읽는 사람', setting='한국 초등학교 교실과 도서관', mood='단정하고 차분한')   # 문서 전체 그림 방향
b.cover('제목', ..., scene=('cover', ('scene', 'books'), '표지에 들어갈 장면 한 문장'))     # (자리 이름, 대신할 그림, 주문 글)
b.timeline([...], art=('roadmap', ('scene', 'growth'), '연표 옆 장면 한 문장'))            # 글이 짧아 비는 오른쪽에 그림
b.photo_story([('rep-shelf', '제목', '설명', ('spot', 'library-big'))], kind='photo')   # 실적 사진 자리: 학교가 찍은 사진만
b.photo('photos/class.jpg', 80, 55, caption='아침 독서 시간')                             # 받은 사진
```

- 그림 자리는 `images/<자리 이름>.png|jpg`가 있으면 그 그림을, 없으면 대신할 그림(내장 장면 삽화 `('scene', 이름)`, 아이콘 판 `('spot', 아이콘)`)을 넣는다. 그림 폴더는 `Book(images=)`나 `GOSU_IMAGES`로 정한다.
- **연결된 이미지 생성 도구가 있으면 묻지 말고 쓴다.** Canva 커넥터가 있으면 이 순서로 사람 손 없이 끝까지 간다(자세한 것은 `refs/external-tools.md` '이미지 생성 도구 연결'):
  1. 문서를 만들고 `python3 tools/images.py prompts out.hwpx --json` → 자리마다 주문 글(그림 방향 + 그림체 + 팔레트 + 구도 + 피할 것)과 Canva 비율·형식
  2. 자리마다 `generate-image(prompt, aspectRatio)` → `get-generate-image-job`으로 media id
  3. 그림 하나에 디자인 하나씩 `create-design(references=[media id], format=…, brief='참조 그림 한 장을 여백 없이')` → `get-create-design-async-job` → `export-design(png, width)`(여러 장을 묶으면 그림이 되풀이되거나 차례가 바뀌는 일이 있다)
  4. `python3 tools/images.py fetch out.hwpx 자리 <주소…>`(빈 쪽은 걸러 냄) → 다시 만들기 → `images.py check`와 쪽 그림으로 그림체·해상도 확인. 생성 한도에 걸리면 만든 그림부터 넣고 나머지는 대신할 그림으로 둔다
- 다른 생성 도구도 같다: 주문 글로 만들고, 파일이나 주소를 `place`/`fetch`로 넣는다. 도구가 없거나 내려받을 수 없으면 대신할 그림을 그대로 두고 무엇을 못 넣었는지 알린다.
- 실적 사진(`kind='photo'`)은 생성 그림으로 채우지 않는다. 생성 그림을 넣은 문서는 그림·도구·주문 글을 `templates/asset-ledger.md`에 적는다.
- 내장 그림 재료는 `engine/art.py`: 장면 삽화(`scene`: school, hills, books, team, growth, notice, desk, city), 아이콘(Lucide 2,500여 개, `b.ico('phone')`로 줄 안에), 도넛·선 그래프, 표지 그림, QR. 글자는 그림에 넣지 않는다.
- 그림 규칙(비율, 해상도, 칸 바탕 그림, 그림체 통일, 출처 기록)은 `rules/design.md` 5절.

## 쪽 채움과 차례

```bash
bash tools/setup_renderer.sh                                 # 처음 한 번: 렌더러(rhwp) 준비
python3 tools/autofit.py build.py out/plan.hwpx --tails      # 쪽을 채우고 꼬리 줄을 정리한다
python3 tools/toc.py build.py out/plan.hwpx                  # 차례의 쪽 번호를 채운다(쪽 채움 뒤에)
```

- `build.py`는 `python3 build.py <출력 경로>`로 문서를 만드는 스크립트다. 쪽마다 `b.page(n)`을 불러야 한다.
- 결과는 `<출력>.fit.json`, `.tight.json`, `.toc.json`에 남는다. `Book(fit_state=, tight_state=, toc_state=)`로 넘겨 두면 렌더러 없이도 같은 모양으로 다시 만든다.
- 기본값은 렌더러 기준으로 쪽 아래 1~3mm까지 채운다. 줄 간격은 8%까지만 넓히고, 남는 높이는 장·절 제목 위와 `b.flex()` 자리에 나눠 넣는다(발신 명의나 회신서를 쪽 아래로 밀 때 `b.flex()`를 그 앞에 둔다).
- 한글은 글꼴에 따라 렌더러보다 쪽이 몇 mm 짧게 나올 수 있다. 한글에서 쪽 아래가 남으면 `python3 tools/nudge.py out.hwpx --page 1 --mm 4`로 그만큼 더하고 다시 만들어 확인한다. 넘치면 음수로 준다.
- 다단(`columns`)은 오른쪽 단을 시작할 자리에 `b.column_break()`를 둔다. 렌더러는 두 단 길이를 맞추는 배분 다단을 그리지 못하므로, 단마다 들어갈 내용을 정해 두는 쪽이 한글과 렌더러에서 같은 모양이 된다.
- 쪽 아래나 옆이 크게 비면 간격으로 벌리지 말고 내용으로 메운다. `PNG=1 python3 tools/render.py out.hwpx out/r && python3 tools/check_blank.py out/r`가 쪽마다 가장 큰 빈 자리를 알려 준다.
- 배율이 한계에 닿았다는 알림이 나오면 내용이나 쪽 구성을 바꾼다. 줄 간격만으로 억지로 맞추지 않는다.

## 받은 양식 채우기

```bash
python3 tools/dumptext.py form.hwpx                          # 양식의 글을 보고 채울 자리를 찾는다
python3 tools/fill_form.py form.hwpx out.hwpx data.json      # 글만 바꾼다. 서식·그림·다른 파일은 그대로
```

`data.json`: `{"replace": {"{{학교명}}": "한글초"}, "cells": {"담당자": "홍길동"}, "below": {"운영 목표": "…"}}`. 못 찾은 항목이 있으면 알려 주고 종료 코드 1을 낸다. HWP(5.0) 양식은 한글에서 HWPX로 다시 저장한 뒤 쓴다.

## 점검

```bash
python3 tools/check_all.py out/plan.hwpx doc.json            # 아래를 한 번에. 자세한 결과는 out/plan.hwpx.check.txt
```

| 도구 | 보는 것 |
|---|---|
| `lint_hwpx.py` | 구조: 표 안의 표, 너무 좁은 칸, 칸보다 넓은 그림, 시작하는 칸이 없는 표 줄(한글이 파일을 열지 못함), 여백보다 좁은 칸(표가 끝선을 넘음), 도형 묶음 안에서 겹치거나 묶음 밖으로 나간 글, 위쪽에 붙은 도형 글 |
| `lint_lines.py` | 표 선: 0.3~4mm 어긋난 세로선 |
| `lint_style.py` | 문장: AI 말투, 광고 문구 투, 번역 투, 풀어쓴 표현, 문장부호, 용어 흔들림, 끝맺음, 긴 문장(`--kind letter`는 가정통신문) |
| `check_numbers.py` | 수치: 인원과 비율의 짝, 표의 합계, 채우지 않은 자리(○○, [확인]) |
| `check_refs.py` | 본문 인용과 참고문헌의 짝, 연도, 확인 표시 |
| `check_locked.py` | 확정 문구가 그대로인가 |
| `check_official.py` | 항목 기호의 차례, 날짜·시간 표기, 공문의 금액·붙임·끝 표시 |
| `check_print.py` | 글자와 바탕의 대비, 작은 글자, 흑백에서 겹치는 바탕색, 쓰인 글꼴 |
| `check_privacy.py` | 주민등록번호·전화번호·전자우편·학년 반과 함께 적힌 이름, 문서에 든 그림 수, 찍은 곳 정보가 남은 사진(살펴봄) |
| `strip_exif.py` | 한글에서 바로 넣은 사진의 찍은 곳·기기 정보를 지운 사본(화질 그대로) |
| `check_design.py` | 그림 비율(늘어난 그림), 해상도, 칸 바탕 그림의 비율·비침, 글꼴과 색 가짓수 |
| `check_blank.py` | 쪽마다 가장 큰 빈 자리(그림이나 보조 내용을 넣을 자리). 쪽 그림(PNG)이 있어야 한다 |
| `images.py` | 그림 자리 목록, 문서 그림 방향을 담은 주문 글(`prompts`), 내려받아 넣기(`fetch`), 파일 넣기(`place`), 해상도·잘림(`check`) |
| `render.py` + `tails.py` | 쪽수, 꼬리 줄(렌더러 필요) |
| `difftext.py` | 두 판의 전후 목록 |
| `extract.py` | 받은 자료 읽기: hwp·hwpx·pdf·docx·xlsx·pptx·csv·md·html·rtf·그림·zip 등(`--json` 표, `--range` 범위, `--formats` 목록) |
| `preview_pdf.py` | 한글 없는 사람에게 보여 줄 미리 보기 PDF(제출용 아님) |
| `build.py`, `mcp_server.py` | JSON 설계서로 만들기, MCP 도구(다른 AI에서 쓰기) |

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
| `rules/content.md` | 내용 구성: 갈래별 짜임(계획서·보고서·1매 보고서·가정통신문·소식지·공문), 쪽마다 형식 섞기, 개조식 위계, 근거와 숫자, 표·그래프·도식·사진 쓰는 법 |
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
