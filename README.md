# Day 14 · 한국사 인터랙티브 연표

> 1일 1바이브코딩 챌린지 · #014 역사 연표 인터랙티브 (사회)

초등학교 5~6학년 사회 단원 보조용. 한국사 주요 사건 27건을 **가로 스크롤 연표**로 띄워두고, 교실 TV 앞에서 학생들과 함께 클릭·검색·추가하면서 수업할 수 있습니다.

![한국사 인터랙티브 연표 — 사건 상세 모달](./screenshot.png)

## 🎯 핵심 기능

| 영역 | 기능 |
|---|---|
| **연표** | 시대별 색띠 6구간(고조선·삼국·고려·조선·근대·현대) + 가로 스크롤 타임라인 |
| **사건 카드** | 27개 기본 사건 (B.C. 2333 고조선 건국 ~ 2002 한일 월드컵 4강) |
| **상세 모달** | 카드 클릭 시 시대·분야·연도 배지와 SVG 일러스트 표시 |
| **검색** | 제목·설명 부분 일치 (debounced) |
| **필터** | 시대 6개 + 분야 5개(정치/전쟁/문화/생활/외교) 멀티 토글 |
| **사용자 추가** | 수업 중 즉석 추가, `localStorage` 저장 (`vc.day14.userEvents.v1`) |
| **AI 추가** | Gemini로 시기·주제 입력 → 카드 3개 후보 제안 → ✓/✗ 검수 채택 |
| **인쇄** | A4 가로 1매 PDF 출력 (`P` 키 또는 인쇄 버튼) |

## 🚀 실행 방법

### 정적 서버로 로컬 실행

`index.html`은 `fetch('./events.json')`을 호출하므로 `file://`이 아닌 HTTP 서버가 필요해요.

```bash
git clone https://github.com/989-alt/project-14-yeoksa-yeonpyo.git
cd project-14-yeoksa-yeonpyo
python3 -m http.server 5180 --bind 127.0.0.1
```

브라우저에서 http://127.0.0.1:5180/ 접속.

### 또는 GitHub Pages

배포된 페이지에서 바로 사용할 수 있어요 → **https://989-alt.github.io/project-14-yeoksa-yeonpyo/**

## ⌨️ 키보드

| 키 | 동작 |
|---|---|
| `←` `→` | 타임라인 좌우 스크롤 |
| `Tab` | 다음 카드/버튼으로 이동 |
| `Enter` | 카드 상세 보기 |
| `Esc` | 모달 닫기 |
| `P` | 인쇄 |

## 🤖 Gemini AI 사용 안내

- 모든 Gemini 호출은 **공용 프록시**(`https://gemini-proxy.1d1v.workers.dev`)를 경유합니다.
- **API 키는 코드·.env·로그 어디에도 포함되지 않습니다.** Cloudflare Workers Secret에만 보관.
- 모델: `gemini-2.5-flash` (thinkingBudget=0, 단순 카드 생성용)
- 분당 12회 / 일일 3000회 사용량 제한.

## 🛡 안전·개인정보 정책

- 학생 사진·이름·번호 등 개인정보 외부 전송 **절대 없음**
- 사용자 추가 데이터는 브라우저 `localStorage`에만 저장 (서버 동기화 없음)
- 위키 등 외부 사이트 크롤링 없음

## 🎨 적용한 디자인

| 항목 | 선택 |
|---|---|
| **메인 브랜드** | **Notion** (`design-md/notion/DESIGN.md`) — 콘텐츠 톤, 깨끗한 타이포·여백, card-tint 파스텔 팔레트 |
| **보조 브랜드** | Mintlify (`design-md/mintlify/DESIGN.md`) — 필터 칩 / 검색 박스 톤 |
| **시대 색띠** | Notion card-tint: cream / mint / lavender / rose / peach / sky |
| **강조 컬러** | Notion purple `#5645d4` |
| **타이포** | Pretendard → system-ui fallback (Notion Sans 의도 차용) |

## 🧰 적용한 skill

이 프로젝트는 1일 1바이브코딩 챌린지의 4-role ralph-loop 자동화로 만들어졌어요.

| 역할 | 사용한 skill |
|---|---|
| Brainstormer | `brainstorming/SKILL.md` |
| UI/UX Designer | `ui-ux-pro-max/SKILL.md` |
| Full Stack Dev | `senior-devops/SKILL.md` (코드 품질 원칙만, CI/CD 제외) |
| Tester | `webapp-testing/SKILL.md` (Playwright Python) |

## 🛠 기술 스택

- **HTML + CSS + Vanilla JS** (단일 `index.html`, 외부 CDN 의존 0)
- **데이터**: `events.json` (정적 fetch) + `localStorage` (사용자/AI 추가)
- **AI**: 공용 Gemini 프록시 (`https://gemini-proxy.1d1v.workers.dev`)
- **테스트**: Playwright Python (`tests/e2e.py`, 22개 assertion)

## 📁 구조

```
.
├── index.html          # 앱 본체 (HTML+CSS+JS)
├── events.json         # 27개 한국사 사건 데이터셋
├── gemini.js           # 공용 프록시 클라이언트 헬퍼
├── screenshot.png      # README hero 이미지
├── docs/plans/         # 단계별 기획서 / 버그 로그 / 디자인 토큰
└── tests/e2e.py        # Playwright e2e 테스트
```

## 📜 라이선스

MIT.
