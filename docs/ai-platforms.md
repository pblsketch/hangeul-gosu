# 여러 AI에서 쓰기

엔진은 순수 파이썬이라 파이썬을 돌릴 수 있는 AI라면 어디서든 같은 한글 파일을 만든다. 쓰는 길은 셋이다: 파이썬 견본 복사, JSON 설계서([`spec.md`](spec.md)), MCP 도구(`tools/mcp_server.py`). 아래는 AI마다 가장 손이 덜 가는 방법이다.

| AI | 추천 방법 | 쪽 채움(렌더러) |
|---|---|---|
| Claude(claude.ai, 데스크톱 앱) | 스킬로 올리기 | 셸이 있는 환경이면 됨 |
| Claude Code | 스킬 폴더에 두기 또는 MCP | 됨 |
| ChatGPT(코드 실행, 맞춤 GPT) | 오프라인 묶음 + 지침 붙여 넣기 | 안 됨(한글에서 확인) |
| ChatGPT Codex | 저장소 연결(AGENTS.md를 읽는다) | 설치하면 됨 |
| Gemini CLI | GEMINI.md + MCP | 설치하면 됨 |
| Gemini 앱, 그 밖의 대화형 AI | JSON 설계서를 받아 내 컴퓨터에서 만들기 | 내 컴퓨터에서 |
| Cursor, VS Code(Copilot 에이전트) | AGENTS.md + MCP | 설치하면 됨 |

## Claude

- **claude.ai·데스크톱 앱**: [Releases](https://github.com/yoorrard/hangeul-gosu/releases)의 `hangeul-gosu.skill`을 스킬 설정에서 올린다(조직 설정에 따라 다를 수 있다). 부탁하면 `SKILL.md`의 작업 순서를 따른다. Canva 커넥터가 연결되어 있으면 그림까지 자동으로 넣는다.
- **Claude Code**: `git clone https://github.com/yoorrard/hangeul-gosu ~/.claude/skills/hangeul-gosu` 뒤 `pip install -r ~/.claude/skills/hangeul-gosu/requirements.txt`.
- **MCP로**(Claude Desktop의 `claude_desktop_config.json`, Claude Code의 `claude mcp add`):

```json
{ "mcpServers": { "hangeul-gosu": { "command": "python3", "args": ["/경로/hangeul-gosu/tools/mcp_server.py"] } } }
```

MCP 도구는 8개다.

| 도구 | 하는 일 |
|---|---|
| `get_guide` | 작업 순서와 규칙 문서(skill, content, design, writing, layout, official, spec, parts, images) |
| `list_parts` | 부품과 인자 목록 |
| `read_source` | 받은 자료 읽기(hwp·hwpx·pdf·docx·xlsx·pptx·csv·md·html·rtf·그림·zip). 엑셀은 보이는 수치 그대로 표로 |
| `build_document` | JSON 설계서 → HWPX, 바로 점검 |
| `check_document` | 전달 전 점검 |
| `image_prompts` | 빈 삽화 자리의 주문 글과 비율 |
| `fetch_images` | 내려받기 주소나 파일을 그림 자리에 넣기 |
| `render_pages` | 쪽 그림(PNG, 렌더러가 있을 때) |

## ChatGPT

### 코드 실행(일반 대화, 맞춤 GPT)

ChatGPT의 코드 실행 환경은 인터넷이 막혀 있어 꾸러미를 받을 수 없다. 그래서 필요한 꾸러미(wheel)를 함께 넣은 **오프라인 묶음**을 쓴다.

1. [Releases](https://github.com/yoorrard/hangeul-gosu/releases)에서 `hangeul-gosu-offline.zip`을 받는다(직접 만들려면 `python3 tools/make_bundle.py`).
2. 대화에 zip을 올리고 [`chatgpt-instructions.md`](chatgpt-instructions.md)의 지침을 붙여 넣은 뒤 부탁한다. 자주 쓰면 **맞춤 GPT**를 만들어 zip을 '지식'에 올리고, 지침을 '지침'에 붙이고, '코드 인터프리터'를 켠다.
3. ChatGPT가 만든 `.hwpx`를 내려받아 한글에서 연다.

렌더러(크롬)가 없어 쪽을 자동으로 채우지 못한다. 쪽 끝을 한글에서 보고, 넘치거나 비면 "2쪽이 넘쳐, 표 하나를 3쪽으로" 처럼 다시 부탁한다.

### Codex

저장소를 Codex에 연결하면 `AGENTS.md`를 읽고 그대로 작업한다. `pip install -r requirements.txt`와 `bash tools/setup_renderer.sh`가 되는 환경이면 쪽 채움까지 한다.

## Gemini

- **Gemini CLI**: 저장소 폴더에서 `gemini`를 실행하면 `GEMINI.md`(안에서 `AGENTS.md`를 불러온다)를 읽는다. MCP 설정은 `GEMINI.md`에 있다.
- **Gemini 앱**: 파이썬 꾸러미를 설치해 돌리기 어렵다. [`spec.md`](spec.md)를 대화에 붙이고 "이 꼴로 ○○ 계획서의 JSON 설계서를 써 줘"라고 부탁한 뒤, 받은 JSON을 내 컴퓨터에서 `python3 tools/build.py spec.json out.hwpx --check`로 만든다.

## Cursor, VS Code

저장소를 열면 `AGENTS.md`를 읽는다. MCP로 쓰려면 `.cursor/mcp.json`(Cursor)이나 VS Code의 MCP 설정에 위 Claude Desktop과 같은 꼴로 적는다.

## 그 밖의 AI

어떤 AI든 [`spec.md`](spec.md)와 [`parts.md`](parts.md)를 주고 JSON 설계서를 받으면 된다. 만들기와 점검은 내 컴퓨터에서 한다.

```bash
pip install -r requirements.txt
python3 tools/build.py spec.json out.hwpx --check
```

## 어디서든 같은 것

- 숫자·서지는 받은 자료의 것만 쓰고, 없으면 빨간 `[확인]` 표시로 남긴다.
- 점검(`tools/check_all.py`)에서 '고칠 것'이 0이 될 때까지 고친다.
- 마지막 확인은 한글에서 한다.
