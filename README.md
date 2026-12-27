# 나만의 AI 비서 만들기

**프롬프트 하나를 붙여 넣으면, 인터뷰부터 시작해 내 업무 비서를 만들어 줍니다.**

내 일과 말투를 알고, 어제 하던 일을 이어 가고, 메일 발송이나 삭제 같은 일은 하지 않도록 지침과 설정으로 막아 둔 비서를 [Claude](https://claude.ai)로 직접 만드는 안내서입니다. 코드를 쓸 줄 몰라도 됩니다.

### ▶ [안내 페이지에서 보기](https://dongjukim-79.github.io/my-ai-secretary-guide/) (그림 설명, 프롬프트 복사 단추)

<p>
<img src="docs/images/mobile_1_briefing.jpg" width="240" alt="아침 브리핑: 할 일 3건을 기한과 출처가 있는 표로 정리한 화면">
<img src="docs/images/mobile_2_advisor.jpg" width="240" alt="다른 관점: 다른 회사 모델이 놓친 점과 대안을 보탠 화면">
<img src="docs/images/mobile_3_approval.jpg" width="240" alt="승인 카드: 규칙 파일을 바꾸기 전에 거절과 승인을 묻는 화면">
</p>

위 화면은 제작자가 쓰는 비서 앱입니다. 시험 모드로 연출했고 내용은 지어낸 예시입니다. 이 저장소에 앱 코드는 없습니다. 여기 있는 것은 같은 생각으로 **자기 비서를 만드는 방법**입니다.

## 무엇부터 할까

| 프롬프트 | 이런 분께 | 필요한 것 | 나오는 것 | 시간 |
|---|---|---|---|---|
| **[A. 폴더 비서](prompts/A-폴더-비서.md)** (추천) | 내 파일을 보고 일하는 비서를 원할 때 | Claude 데스크톱 앱의 Code 탭(**유료 요금제**) | 지침·부서·기억·안전장치가 든 비서 폴더 | 30분~1시간 |
| **[D. Claude 앱 비서](prompts/D-Claude앱-비서.md)** | 설치 없이, 휴대폰에서도 쓰고 싶을 때 | Claude, Gmail, 노션 계정 | Claude 프로젝트 하나와 노션 비서 노트 | 1시간 |
| [B. 프로젝트 지침](prompts/B-프로젝트-지침.md) | 가볍게 말투와 형식만 맞춰 보고 싶을 때 | Claude 앱 | 프로젝트에 붙여 넣을 지침 글 | 10분 |
| [C. 웹앱 설계서](prompts/C-웹앱-설계서.md) | A를 한 달쯤 써 보고 앱으로 키우고 싶을 때 | A로 만든 비서 폴더 | 설계서(코드는 만들지 않음) | 1시간 |

## 빠른 시작 (프롬프트 A)

1. 홈 폴더 아래에 `비서`라는 **빈 폴더**를 만듭니다. 다른 프로젝트 폴더 안에는 만들지 마세요.
2. [Claude 데스크톱 앱](https://claude.ai/download)의 **Code** 탭에서 그 폴더를 엽니다. 유료 요금제(Pro 이상)가 필요합니다. 입력창 아래의 **권한 모드를 수동(Manual)으로** 두세요. 자동(Auto) 모드에서는 묻지 않고 진행하는 일이 있습니다.
3. [프롬프트 A](prompts/A-폴더-비서.md)를 복사해 첫 메시지로 보냅니다.
4. 묻는 말에 답합니다. 자주 하는 업무 5개를 미리 적어 두면 빠릅니다.
5. 설계안을 보고 승인하면 파일이 만들어집니다. **금지 목록은 꼭 직접 확인하세요.**
6. **새 대화**를 열어 "안녕, 너 누구야?"라고 물어봅니다. 비서 이름으로 답하면 성공입니다.

다 만든 모습이 궁금하면 [예시 비서 「도담」](examples/도담)을 보세요. 경영지원팀 직원을 가정해 만든 예시입니다.

<details><summary>예시 비서를 그대로 써 보려면</summary>

저장소 위쪽의 **Code → Download ZIP**으로 받아 압축을 풀고, `examples/도담` 폴더를 통째로 다른 곳에 복사한 뒤 Claude Code로 여세요(`.claude`는 숨김 폴더라 안 보일 수 있습니다). 처음 열 때 폴더를 신뢰하는지 물으면 허용해야 설정이 모두 적용됩니다. 날짜를 알려 주는 설정(`.claude/settings.json`의 훅)은 macOS·Linux와, Git Bash가 설치된 Windows에서 동작합니다.
</details>

## 비서를 이루는 네 가지

| 부품 | 하는 일 | 폴더 비서에서는 |
|---|---|---|
| 지침 | 누구이고 어떻게 일하는지 | `CLAUDE.md` |
| 도구 | 무엇을 보고 만질 수 있는지 | 커넥터, `.claude/agents/` |
| 기억 | 어제 하던 일을 이어 가기 | `notes/` |
| 안전장치 | 하면 안 되는 일을 막기 | `.claude/settings.json`의 allow·ask·deny |

## 맡기기 전에

- **개인정보와 비밀번호는 넣지 마세요.** 비서가 읽은 내용은 Claude 서버로 전송됩니다. 주민번호, 계좌, 인사 자료 원문, 토큰은 비서 폴더에 두지 않습니다. 개인 요금제는 Claude 설정의 개인정보 항목에서 **모델 개선에 내 대화를 쓰도록 허용했는지**도 확인하세요.
- **소속 기관의 보안 지침을 먼저 확인하세요.** 업무 메일을 외부 서비스로 전달하거나 업무 파일을 AI에 보여 주는 것이 금지된 곳이 있습니다.
- **발송·결재·삭제는 사람이 합니다.** 지침에 쓰는 것만으로는 부족하니 권한 설정에서도 막으세요. 명령 실행 도구(Bash)를 열어 두면 삭제나 읽기를 막아 둔 설정이 스크립트로 뚫릴 수 있어서, 예시 비서는 그 도구를 아예 막았습니다.
- **모르는 허용 창은 누르지 마세요.** 무엇을 하려는지 물어보고, 이해한 것만 허용하세요.
- 메뉴 이름과 요금제 조건은 2026년 11월 기준이며 바뀔 수 있습니다.

## 고쳐 쓰기

프롬프트는 [`prompts/`](prompts)가 원본입니다. 고친 뒤 `python3 tools/build_page.py`를 실행하면 안내 페이지(`docs/index.html`)에 반영됩니다.

## 라이선스

[MIT](LICENSE). 자유롭게 고치고 나눠 쓰셔도 됩니다. Anthropic이 만들거나 보증한 자료가 아닙니다.

<!-- family:start -->
## 함께 만든 도구

같은 제작자(Kim DongJu)가 만들어 공개한 도구입니다.

- **[UWIN MCP](https://github.com/dongjukim-79/uwin-mcp-dist)** — UWIN ERP 업무를 AI 앱에 말로 시키는 자동화 도구 — 품의·예산·출장 등 저장까지 · [소개 페이지](https://dongjukim-79.github.io/uwin-mcp-dist/intro.html)
- **[울산대 규정 MCP](https://github.com/dongjukim-79/uou-rule-mcp)** — 울산대학교 현행 규정 전체를 AI에서 조문 근거로 검색·인용하는 MCP 서버 · [소개 페이지](https://dongjukim-79.github.io/uou-rule-mcp/)
- **[가명화 MCP](https://github.com/dongjukim-79/pseudonymizer-mcp)** — 생성형 AI로 민감자료를 다룰 때 개인정보를 내 PC에서 가역 가명화하는 엔진 + MCP 서버 · [소개 페이지](https://dongjukim-79.github.io/pseudonymizer-mcp/)
- **[행사의 여왕](https://github.com/dongjukim-79/UOU_Event_Helper)** — 학교 행사(세미나·공유회·경진대회)의 행정 산출물을 계획부터 결과보고까지 만드는 로컬 웹앱
- **[주차등록 자동화 도우미](https://github.com/dongjukim-79/uou-parking-helper)** — QR로 모은 행사 참석자 차량번호를 nicepark 웹할인시스템에 일괄 등록하는 프로그램 · [소개 페이지](https://dongjukim-79.github.io/uou-parking-helper/)
- **[AI 에이전트 클러스터 시작 꾸러미](https://github.com/dongjukim-79/agent-cluster-kit)** — 여러 대의 컴퓨터에 있는 Claude를 지식 저장소와 작업 위임으로 묶는 설계서와 템플릿
- **[UOU 디자인 문법 (정본)](https://github.com/dongjukim-79/uou-design-md)** — 울산대 업무용 화면·문서·홍보물 디자인 규칙(DESIGN-UOU.md)과 학교 로고 SVG
- **[UOU 디자인 문법 · 울리니 공식형](https://github.com/dongjukim-79/uou-design-ulrinee-classic)** — 정본 디자인 문법 + 공식 마스코트 울리니(공식형)
- **[UOU 디자인 문법 · 울리니 모던형](https://github.com/dongjukim-79/uou-design-ulrinee-modern)** — 모던형 디자인 문법 + 공식 마스코트 울리니
<!-- family:end -->
