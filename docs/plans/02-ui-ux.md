# UI/UX 설계 · #014 역사 연표 인터랙티브

> 디자인 브랜드: **Notion** (메인) · 보조 Mintlify. design.md > ui-ux-pro-max 가이드.

## 디자인 토큰

### 색 (Notion DESIGN.md 발췌 + 한국사 시대 색)
- `--canvas` `#ffffff`
- `--ink` `#0F172A` (텍스트 본문, slate-900)
- `--ink-muted` `#475569` (slate-600)
- `--hairline` `#E8E5E0`
- `--primary` `#5645d4` (Notion purple — 강조)
- `--primary-deep` `#3a2a99` (호버/포커스)
- 시대별 색띠 (Notion card-tint 팔레트):
  - 고조선·삼국 이전: `--era-gojoseon` `#f8f5e8` cream
  - 삼국·통일신라: `--era-samguk` `#d9f3e1` mint
  - 고려: `--era-goryeo` `#e6e0f5` lavender
  - 조선: `--era-joseon` `#fde0ec` rose
  - 근대(1876~1945): `--era-modern` `#ffe8d4` peach
  - 현대(1945~): `--era-contemporary` `#dcecfa` sky
- 시대 배지 텍스트 색은 모두 `--ink` (#0F172A) — 모든 배경에 대해 contrast > 12:1.

### 타이포 (Notion Sans → 한글은 `Pretendard, system-ui` fallback)
- `font-family-base`: `'Pretendard', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif`
- 본문: 16px / line-height 1.6 / weight 400
- 카드 제목: 18px / weight 600
- 카드 연도: 14px / weight 600 (모노 느낌 — `'SF Mono', 'JetBrains Mono', monospace`)
- 헤더 H1: 28px / weight 600
- 라벨/칩: 13px / weight 500

### 간격·라운드
- spacing scale: 4 / 8 / 12 / 16 / 24 / 32 / 48 / 64
- 라운드: 카드 12px, 모달 16px, 버튼 8px, 칩 999px (pill)
- 카드 그림자: `0 1px 2px rgba(15,23,42,.04), 0 1px 1px rgba(15,23,42,.06)` (Notion-like flat)

## 화면 구조

```
┌─────────────────────────────────────────────────────────────┐
│ Header                                                       │
│  📜 한국사 인터랙티브 연표         [Gemini로 추가] [내가 추가]│
│  검색: [_______________]   필터 시대 [고조선][삼국]...        │
│                          필터 분야 [정치][전쟁][문화]...      │
├─────────────────────────────────────────────────────────────┤
│ Era band  ← 시대 색띠 6개 가로로 배치, 위치/길이 = 시간폭   │
│ ░░░░██고조선██░░██삼국██░░░░██고려██░░██조선██░██근대████현대 │
├─────────────────────────────────────────────────────────────┤
│ Timeline (가로 스크롤)                                       │
│   ━━━━━━━━━━●━━━━━━━━━●━━━━━━━●━━━━━━━●━━━━━━●━━━━━━●     │
│             B.C.2333  -57   918   1392  1876  1945           │
│  ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐  │
│  │카드│ │카드│ │카드│ │카드│ │카드│ │카드│ │카드│ │카드│  │
│  └────┘ └────┘ └────┘ └────┘ └────┘ └────┘ └────┘ └────┘  │
├─────────────────────────────────────────────────────────────┤
│ Help footer: ← → 이동 · Enter 카드 보기 · 인쇄(P)            │
└─────────────────────────────────────────────────────────────┘
```

### 주요 컴포넌트
1. **Header bar** — 제목 + 액션 버튼 2개 (추가/AI)
2. **Search + filters** — 검색창 + 시대 칩 + 분야 칩 (멀티 토글)
3. **Era band** — 시대 색띠 (시각적 oriented)
4. **Timeline track** — 중앙 가로선 + 연도 눈금 + 카드들
5. **Event card** — 카드 (연도/제목/1줄 요약 + SVG 아이콘)
6. **Event modal** — 카드 클릭 시 큰 패널 (제목, 연도, 시대 배지, 분야 배지, 1줄 설명, AI 생성 표시)
7. **Add form modal** — 사용자 추가 폼
8. **AI form modal** — 시기/주제 입력 → Gemini 후보 카드 3개 → ✓/✗ 선택

## 인터랙션

- 카드 hover: 배경 살짝 진하게(`--era-* → mix with #00000010`), `transform: translateY(-2px)`, transition 200ms.
- 카드 focus: `outline: 2px solid var(--primary); outline-offset: 2px`
- 카드 클릭/Enter: 모달 오픈. ESC 닫기.
- 모달 backdrop: `rgba(15,23,42,.5)`. backdrop 클릭으로 닫기 가능.
- 필터 칩 토글: pressed 상태는 `background: var(--ink); color: white`.
- 검색 입력: 300ms debounce.
- 가로 스크롤: shift+휠 또는 본래 trackpad 가로 스와이프. 좌우 화살표 키로도 한 칸씩 이동.

## 접근성

- 모든 카드 `<button type="button">` 사용 → 키보드/스크린리더 기본 지원.
- 모달은 `role="dialog" aria-modal="true" aria-labelledby="..."`.
- 필터 칩은 `aria-pressed` 사용.
- 폼 input은 `<label for>` 연결.
- 색 대비:
  - 본문(#0F172A on #FFFFFF) → 17.8:1 ✓
  - 시대 배지 텍스트(#0F172A on 모든 card-tint) → 모두 4.5:1 이상 ✓
  - 주 버튼 텍스트(#FFFFFF on #5645d4) → 6.8:1 ✓
- focus state: 모든 인터랙티브 요소에 2px outline 표시.
- `prefers-reduced-motion: reduce` 호응 → transition 0ms.

## 인쇄 스타일

- A4 가로(landscape) 1매.
- Header/검색/필터 숨김. 시대 색띠 + 타임라인만.
- 카드 압축: 폰트 11px, 패딩 6px.
- `-webkit-print-color-adjust: exact; print-color-adjust: exact;` — 시대 색띠 인쇄 보장.

## 데이터 (events.json 초안)

20~30개 사건. 시대별 분포:
- 고조선·삼국 이전: 3 (단군 조선 건국, 부여, 위만조선)
- 삼국·통일신라: 5 (고구려 건국 BC 37, 백제, 신라, 광개토대왕, 신라 통일)
- 고려: 4 (고려 건국 918, 거란 침입, 무신정변, 몽골 항쟁)
- 조선 전기: 5 (조선 건국 1392, 한글창제 1443, 임진왜란 1592, ...)
- 조선 후기: 3 (병자호란, 영조·정조 탕평, 동학농민운동)
- 근대: 4 (강화도조약 1876, 갑오개혁, 을사조약, 3·1운동)
- 현대: 4 (광복 1945, 6·25 1950, 4·19, 6월항쟁)

각 사건: id, year, era, field, title, summary, icon (SVG path).

## ui-ux-pro-max 체크리스트 적용
- [x] 색 대비 4.5:1 이상
- [x] focus state visible
- [x] aria-label (icon-only 버튼)
- [x] keyboard nav (Tab 순서 = 시각 순서)
- [x] touch target 44x44px 이상 (카드 padding 16px 확보)
- [x] cursor-pointer on cards
- [x] 150-300ms transitions
- [x] reduced-motion 호응
- [x] SVG icons (not emoji)
- [x] viewport meta
- [x] readable font size (본문 16px)
