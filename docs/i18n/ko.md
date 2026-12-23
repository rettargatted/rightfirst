<!-- Made by scripts/build.py from packaging/i18n/ko.txt: edit that file -->
<p align="center"><img src="../../assets/cover-en.png" alt="taskoutfit" width="100%"></p>

<h1 align="center">taskoutfit</h1>

<p align="center"><b>AI 어시스턴트를 위한 품질 계층입니다. 과제를 명확히 하고, 해당 직업의 규칙을 적용하며, 완료를 알리기 전에 결과를 검증합니다.</b></p>

<p align="center" id="languages">
<a href="../../README.md">English</a> · <a href="../../docs/i18n/uk.md">Українська</a> · <a href="../../README.ru.md">Русский</a> · <a href="../../docs/i18n/zh.md">简体中文</a> · <a href="../../docs/i18n/es.md">Español</a> · <a href="../../docs/i18n/pt.md">Português (Brasil)</a> · <a href="../../docs/i18n/fr.md">Français</a> · <a href="../../docs/i18n/de.md">Deutsch</a> · <a href="../../docs/i18n/ja.md">日本語</a> · <b>한국어</b> · <a href="../../docs/i18n/hi.md">हिन्दी</a> · <a href="../../docs/i18n/it.md">Italiano</a>
</p>

<p align="center"><sub>핵심 내용의 번역입니다. 전체 최신 버전: <a href="../../README.md">English</a></sub></p>

## 설치

**Claude Code.** 터미널에서 다음 명령을 실행한 뒤 새 채팅을 여십시오. 첫 메시지와 함께 간단한 설정이 시작됩니다.

```bash
claude plugin install taskoutfit --marketplace rettargatted/taskoutfit
```

**다른 프로그램. 프로그램마다 별도의 플러그인이 있습니다:**

| 프로그램 | 설치 |
|---|---|
| GitHub Copilot CLI | `copilot plugin marketplace add rettargatted/taskoutfit`<br>`copilot plugin install taskoutfit@taskoutfit` |
| VS Code | Command Palette, **Chat: Install Plugin from Source**, `https://github.com/rettargatted/taskoutfit` |
| Codex | `codex plugin marketplace add rettargatted/taskoutfit`<br>`/plugins`, `/hooks` |
| Gemini CLI | `gemini extensions install https://github.com/rettargatted/taskoutfit --ref gemini` |
| Factory Droid | `droid plugin marketplace add https://github.com/rettargatted/taskoutfit`<br>`droid plugin install taskoutfit@taskoutfit --scope user` |
| OpenCode | `opencode plugin add 'github:rettargatted/taskoutfit::path:plugin'` |
| Cursor, Qwen Code, Google Antigravity | [명령 두세 개, 여기에서 확인](../PLUGINS.md#installation) |

필요 사항: Python 3.9 이상. 다른 의존성은 없습니다.

## 실제 차이

| 요청 | 규칙이 없을 때 흔한 결과 | taskoutfit 사용 시 |
|---|---|---|
| “우리 카페 페이지를 만들어 줘” | 페이지가 바로 나오지만 가격은 지어낸 것이고 휴대전화 확인이 없음 | 먼저 대상, 내용, 인수 기준을 정함. 휴대전화와 컴퓨터 너비에서 페이지를 확인하고 빠진 정보를 나열함 |
| “아직도 안 돼” | 또 다른 추측을 시도함 | 오류를 재현하고 원인을 찾아 고친 뒤 처음 상황을 다시 실행함 |
| “가격은 유로로, 전에 말했잖아” | 다음 채팅에서 지시가 사라짐 | 지시가 저장되어 이후 채팅에 적용됨 |
| “TCP와 UDP의 차이는?” | 답변 | 추가 절차 없는 답변 |

## 작동 방식

<p align="center"><img src="../../assets/demo-en.gif" alt="작동 방식" width="100%"></p>

요청마다 작업량과 오류의 대가에 따라 다섯 단계 중 하나가 정해집니다. 선택은 자동이며 명령이 필요 없습니다. 질문에는 추가 절차가 없습니다. 중요한 작업에는 직업 규칙과 독립적인 확인이 더해집니다. 매우 중요한 프로젝트에는 명세서, 작업과 검토와 테스트를 나누어 맡는 에이전트, 3인 협의가 더해집니다.

<p align="center"><img src="../../assets/levels-en.png" alt="질문부터 매우 중요한 프로젝트까지 다섯 단계" width="100%"></p>

Claude Code에서는 필수 확인이 끝나지 않으면 프로그램이 작업을 돌려보냅니다. 돌려보내는 횟수는 제한되며, 끝내지 못한 확인은 답변에 명시됩니다. [HOW-IT-WORKS](../HOW-IT-WORKS.md)

## 직업과 작업

142개 직업과 작업의 규칙, 426개 작업 방법, 13개 상세 기준이 있습니다. 요청마다 해당하는 규칙만 골라 불러오며, 나머지는 채팅 공간을 차지하지 않습니다.

<p align="center"><a href="../PROFESSIONS.md"><img src="../../assets/professions-en.png" alt="직업과 작업" width="100%"></a></p>

의료, 법률, 금융, 건설 카드는 일반적인 작업 규칙입니다. 자격을 갖춘 전문가를 대신하지 않습니다.

## 구성 요소

| 구성 요소 | 기능 |
|---|---|
| **checks** | 요청마다 확인의 깊이를 정함 |
| **briefs** | 짧은 요청을 명세서로 발전시킴 |
| **professional rules** | 해당 직업의 기준을 적용함 |
| **corrections** | 사용자의 수정 사항을 저장하고 이후에 적용함 |
| **working rules** | 추측 대신 확인을 요구하고 요청 범위를 넘는 변경을 하지 않음 |
| **planner** | 여러 채팅에 걸친 큰 프로젝트를 관리함 |
| **prompt writer** | 이미지, 영상, 음성, 코드 등 다른 AI 도구용 프롬프트를 작성함 |
| **strict check** | 건강, 돈, 법률, 되돌릴 수 없는 삭제를 더 엄격하게 검토함 |
| **tool offers** | 검토된 목록에서 도구를 추천함. 설치에는 승인이 필요함 |
| **my skills** | 이미 설치된 스킬을 고려함 |
| **model choice** | Claude Code에서 요청마다 알맞은 모델을 배정하며, 채팅에서 고른 모델보다 높이지 않음 |
| **command guard** | 작업물을 없앨 수 있는 명령을 동의할 때까지 멈춤 |
| **short output** | 테스트와 빌드의 긴 출력을 줄임. 오류는 그대로 남고 전체 내용은 파일에 보관됨 |
| **continuation** | 채팅이 멈춘 지점을 기록해 같은 폴더의 다음 채팅에서 이어 갈 수 있게 함 |
| **backups** | Claude 설정을 매주 로컬에 복사함 |

요청은 한국어로 쓰십시오. 답변도 한국어로 나옵니다. 명령은 모든 언어에서 같습니다:

| 메시지 | 효과 |
|---|---|
| `taskoutfit off briefs` / `taskoutfit on briefs` | 구성 요소 하나를 끄거나 켬 |
| `taskoutfit off` / `taskoutfit off everywhere` | 이 채팅 또는 모든 채팅에서 taskoutfit을 중지함 |
| `taskoutfit 1: …` | 단계를 0에서 4까지 직접 지정함 |
| `remember: …` | 이후 모든 채팅에 적용할 규칙을 저장함 |
| `continue the last chat` | 이 폴더의 이전 채팅이 멈춘 곳에서 이어 감 |
| `taskoutfit usage` | 최근 며칠의 사용량을 모델과 프로젝트별로 보여 줌 |
| `taskoutfit status` | 모델 호출 없이 자체 점검을 실행함 |

## 기존 설정

taskoutfit은 기존 설정과 함께 작동합니다. 요청하면 CLAUDE.md, 규칙, 스킬을 검토하고 개선안을 제안합니다. 모든 변경은 전체 내용을 보여 준 뒤 승인을 받아야만 이루어지며, 이전 버전은 보관되어 복원할 수 있습니다.

다른 프로젝트에서 옮겨 오는 경우, 잘 알려진 12개 프로젝트의 대응표를 참고하십시오. [SWITCHING](../SWITCHING.md)

## 호환성

| 프로그램 | 상태 | 모델 |
|---|---|---|
| Claude Code | **확인됨** | taskoutfit이 요청마다 선택 |
| Gemini CLI | **확인됨** | taskoutfit이 간단한 질문을 Pro에서 Flash로 옮김(실험적) |
| OpenCode | **확인됨** | taskoutfit이 간단한 질문을 같은 제공업체의 더 저렴한 모델로 옮김(실험적) |
| GitHub Copilot CLI, Codex | **확인됨** | 사용자가 고른 모델 |
| VS Code, Cursor, Qwen Code, Google Antigravity, Factory Droid | 실험적 | 사용자가 고른 모델 |

**확인됨**: 설치했으며 프로그램이 불러오는 것을 확인함. **실험적**: 프로그램의 공식 문서에 따라 만들었으나 해당 프로그램에서 아직 확인하지 않음. 플러그인이 모델을 바꿀 수 없는 프로그램에서는 이 기능만 빠집니다.

## 보안과 개인정보

- 서버, 계정, 원격 측정, 백그라운드 서비스가 없습니다
- 비밀번호나 키를 요구하지 않습니다
- 모든 데이터는 로컬에 저장되며 완전히 삭제할 수 있습니다

[SECURITY](../../SECURITY.md)

## 비용은 얼마입니까?

taskoutfit은 무료입니다. Opus를 쓰는 Claude Code 채팅에서 일반 요청의 사용량은 taskoutfit이 없을 때보다 45~61% 적었습니다. Sonnet이 답하기 때문입니다. 중요한 요청은 확인이 뒤따르므로 10~14% 많았습니다. Sonnet 채팅에서 간단한 질문의 사용량은 82~88% 적었습니다. Haiku가 답하기 때문입니다. 그곳에서 다른 요청은 더 저렴하지 않습니다. [MEASUREMENTS](../MEASUREMENTS.md#cost-since-080)

## 업데이트와 제거

| | Claude Code | 다른 프로그램 |
|---|---|---|
| 업데이트 | `claude plugin update taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |
| 제거 | `remove taskoutfit completely`, `claude plugin uninstall taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |

<sub>독립 프로젝트이며 Anthropic이나 다른 프로그램의 제작사와 관련이 없습니다. [MIT](../../LICENSE)</sub>
