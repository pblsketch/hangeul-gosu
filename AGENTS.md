# AGENTS.md — 한글 고수(hangeul-gosu) 작업 지침

이 저장소는 한글(HWPX) 계획서·보고서·안내문 같은 문서를 만들고 점검하는 도구 한 벌이다. ChatGPT(Codex·코드 실행), Gemini CLI, Cursor, GitHub Copilot 에이전트, Claude Code처럼 셸과 파이썬을 쓰는 AI 에이전트는 이 파일을 따른다. 더 자세한 작업 순서는 [`SKILL.md`](SKILL.md)에 있다(Claude 스킬용이지만 내용은 같다).

## 준비

```bash
python3 install.py                     # 꾸러미 설치 + Claude Code(~/.claude/skills)·Codex·Gemini CLI(~/.agents/skills) 스킬 폴더에 넣기
pip install -r requirements.txt        # 꾸러미만: Pillow, lxml, resvg-py, qrcode, numpy, olefile, pypdf, xlrd (파이썬 3.10 이상)
python3 tools/selftest.py              # 자체 시험
# 인터넷이 없으면: pip install --no-index --find-links wheels -r requirements.txt (오프라인 묶음의 wheels 폴더)
```

## 자료 읽기와 다른 형식

- 받은 자료 읽기: `python3 tools/extract.py 파일`(폴더·zip이면 안의 파일을 모두). 한글(hwp·hwpx), PDF, docx·xlsx·pptx(오픈오피스 포함), csv, md, txt, html, rtf, json, 그림을 읽는다(`--formats`). 엑셀·csv는 수치의 원자료다: 자료에 맞춰 표(필요한 범위만, `--range B2:F14`), 그래프(흐름·비교·구성비), 핵심 숫자 문장 가운데 고르거나 섞는다. 파이썬은 `from extract import data`(`d.labels`, `d.nums()`, `d.pairs()`, `d.total()`, `d.change()`), JSON 설계서는 `--json` 결과의 값을 쓴다. 계산은 코드로 하고, 표 모양은 문서에 맞게 다시 짠다(`rules/content.md` '엑셀·csv 자료 쓰기'). 한셀·한쇼 파일은 xlsx·pptx로 저장해 달라고 한다. 배포용·암호 HWP는 못 읽는다.
- 사진의 찍은 곳·기기 정보는 엔진이 넣을 때 지운다(따로 할 일 없음).
- 한글이 없는 사람에게 보여 줄 때: `python3 tools/preview_pdf.py out.hwpx 미리보기.pdf`(렌더러 그림 PDF, **제출용 아님**). 제출 PDF는 한글에서 'PDF로 저장하기'.
- HWP(바이너리)로는 저장하지 않는다. 한글에서 HWPX를 열어 HWP로 다시 저장한다. HWP 양식은 한글에서 HWPX로 저장한 뒤 `tools/fill_form.py`로 채운다.

## 문서를 만드는 세 가지 길

1. **파이썬**(쪽 채움까지 가장 정밀): 같은 갈래의 견본을 복사해 내용만 바꾼다.
   `samples/make_memo.py`(기관 내부 보고서), `make_diagrams.py`(과제 색 도식 모음: 시청 사업 계획, 표지 + 6쪽), `make_themes.py`(주제 색 32가지), `make_fonts.py`(글꼴 짝 13가지), `make_plan.py`(공모 계획서), `make_report.py`(결과 보고서), `make_news.py`(소식지), `make_letter.py`(가정통신문), `make_guide.py`(행사 안내).
2. **JSON 설계서**(코드 없이): [`docs/spec.md`](docs/spec.md) 꼴로 쓰고 `python3 tools/build.py spec.json out.hwpx --check`.
3. **MCP 도구**: `python3 tools/mcp_server.py`를 MCP 서버로 등록하면 도구 8개(`get_guide`, `list_parts`, `read_source`, `build_document`, `check_document`, `image_prompts`, `fetch_images`, `render_pages`)를 부른다([`docs/ai-platforms.md`](docs/ai-platforms.md)).

## 작업 순서

1. 요구 조건(문서 갈래, 쪽수, 정해진 목차·양식, 심사 기준)을 받는다. 정해지지 않은 것은 `refs/doc-profiles.md`의 기본값을 쓰고 무엇을 가정했는지 말한다.
2. 프리셋을 고른다: `formal`(계획서·공문서·기관 보고서), `refined`(결과·분석 보고서), `casual`(안내문·소식지·행사 안내). 주제 색은 `Book(theme='navy-amber')`처럼 이름(32가지, `engine/gosu.py`의 `THEMES`·`THEME_INFO`)이나 `('#주색', '#강조색')` 두 색으로 정한다. 글꼴 짝은 `Book(fonts='modern')`처럼 13가지(`FONT_SETS`)에서 고르고, 한컴독스 웹·맥·모바일에서 볼 문서는 `fonts='basic'`.
3. 근거를 먼저 정리한다. **숫자·서지·인명은 받은 자료에 있는 것만 쓴다.** 없으면 `b.unsure('○○')`(JSON은 `[[○○]]`)로 빨갛게 남긴다.
4. 쪽마다 무엇을 넣을지 짠다. 한 쪽에 형식 두 가지 이상(서술 + 표, 개조식 + 도식, 표 + 그래프), 그래프·표 뒤에 해석 한두 줄. 갈래별 짜임은 [`rules/content.md`](rules/content.md).
5. 만든다. 쪽 구성을 정한 문서는 쪽마다 `b.page(n)`을 부르고, 렌더러가 있으면 `python3 tools/autofit.py build.py out.hwpx --tails`로 쪽을 채운 뒤 `tools/toc.py`로 차례 쪽 번호를 채운다.
6. 그림: 사용자가 준 그림 → 연결된 이미지 생성 도구(문서 그림 방향 `b.art_direction()` + `tools/images.py prompts`) → 내장 삽화 차례. 실적 사진 자리(`kind='photo'`)는 생성 그림으로 채우지 않는다.
7. 점검: `python3 tools/check_all.py out.hwpx --no-render`. '고칠 것'이 0이 될 때까지 고친다. 도형(알약·원·카드·말풍선) 안 글이 밖으로 넘칠 수 있으면 구조 점검이 '도형 밖으로 넘칠 글'로 잡는다: 이름을 줄이거나 도형을 키운다.
8. 한글에서 열어 쪽수와 쪽 시작을 확인하라고 사용자에게 알린다(렌더러로 본 것은 확인이 아니다).

## 지킬 것

- 문장: AI 말투, 번역 투, 광고 문구 투, 문학적 수사, 이모지, 줄표(—, –)를 쓰지 않는다. 그 분야(행정·교육·법령·업계)에서 정해진 용어는 풀어 쓰지 않는다([`rules/writing.md`](rules/writing.md)).
- 공문서 표기: 날짜 `2026. 3. 2.`, 기간 `2026. 3. 2.~12. 31.`, 시간 `09:00`, 단위 `천 원`, 항목 기호 `□ ○ - ·`([`rules/official-doc.md`](rules/official-doc.md)).
- 디자인: 상자는 구분에 꼭 필요한 곳에만. 색 띠 카드, 그림자, 그러데이션, 무지개 색, 얼룩 바탕 아이콘 그림을 쓰지 않는다. 쪽 아래를 간격으로 벌리지 말고 내용으로 채운다([`rules/design.md`](rules/design.md)).
- 표 안에 표를 넣지 않는다. 한두 글자만 넘어간 꼬리 줄을 남기지 않는다.
- 개인정보(주민등록번호, 연락처, 학생·고객 정보)를 넣지 않는다. 다른 기관 문서의 문장·그림을 옮겨 오지 않는다. 생성 그림은 도구·날짜·주문 글을 `templates/asset-ledger.md`에 적는다.
- 엔진이나 도구를 고친 뒤에는 `python3 tools/selftest.py`를 돌린다.

## 폴더

`engine/`(HWPX 엔진과 부품), `presets/`, `tools/`(쪽 채움, 차례, 렌더러, 그림 자리, 점검, JSON 만들기, MCP 서버), `rules/`, `refs/`, `templates/`, `samples/`, `docs/`.
