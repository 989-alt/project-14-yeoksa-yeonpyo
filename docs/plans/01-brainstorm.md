# Brainstorm · #014 역사 연표 인터랙티브

> 무인 세션. AI 자체 판단으로 MUST / SHOULD / MUST NOT 결정. YAGNI 적용.

## 🎯 핵심 사용자 시나리오
1. **교실 TV 모드**: 교사가 가로 스크롤 연표를 띄워놓고 단원 핵심 사건을 손가락(또는 리모컨)으로 클릭. 카드가 확대되어 1줄 설명 + SVG 아이콘 표시. 학생 다 같이 본다.
2. **검색·필터**: "고려" 시대만 보거나 "전쟁" 분야만 필터. 시대별 색띠로 한눈에 시각화.
3. **수업 중 함께 추가**: "오늘 배운 사건"을 학생이 발표하면 교사가 즉시 카드 추가, localStorage에 저장.
4. **AI 카드 자동 생성**: "고려시대 / 외세 침입" 같은 키워드를 넣으면 Gemini가 3장의 후보 카드 제안. 교사가 검수해 채택.
5. **수업 결과물 PDF**: 단원 마무리에 인쇄용 가로 연표로 출력.

---

## ✅ MUST (꼭 필요한 기능) — 5개

1. **가로 스크롤 연표 + 시대 색띠**
   - 좌(고조선) → 우(현대)로 시간 흐름. 시대별 배경 색 구역.
   - 키보드 좌우 화살표·터치 드래그·마우스 휠로 이동.
2. **사건 카드 기본 표시 / 클릭 확대**
   - 카드: 연도, 제목, 1줄 설명, SVG 아이콘.
   - 카드 클릭 시 모달 또는 상세 패널 확대. ESC로 닫기.
3. **검색·필터 (시대 + 분야)**
   - 검색: 제목/설명 부분 일치. 시대 칩 토글 (고조선~현대). 분야 칩 토글 (정치/전쟁/문화/생활/외교).
4. **사용자 추가 사건 (localStorage)**
   - 빠르게 추가 폼: 연도·제목·시대·분야·1줄 설명. 저장 즉시 연표에 반영.
   - 삭제 가능 (사용자 추가 카드에만 'x' 표시).
5. **접근성: 키보드 탐색 + 색 대비 4.5:1 + aria-label**
   - 모든 카드 button 또는 role="button". 포커스 ring 명확.

## 👍 SHOULD (있으면 좋은 기능) — 3개

1. **Gemini 카드 자동 생성 (검수 후 채택)**
   - "시기·주제" 입력 → Gemini가 후보 3개를 JSON으로 제안. 교사가 ✓로 채택, ✗로 폐기. 채택 시 localStorage 저장.
2. **인쇄용 가로 연표 PDF (브라우저 인쇄)**
   - Print CSS: A4 가로 1매, 색띠·카드 위치 유지, 배경색 인쇄 강제(-webkit-print-color-adjust).
3. **카드 hover 미니프리뷰 (TV 환경에서 보조)**
   - 0.3초 hover시 1줄 설명 툴팁. 모바일에선 비활성.

## 🚫 MUST NOT (절대 금지 기능) — 3개

1. **위키피디아/외부 사이트 크롤링**
   - 원문 명시. CORS·저작권·외부 의존성 모두 회피.
2. **사용자별 서버 동기화 / 회원가입**
   - 원문 명시. 클래스에서 즉석 추가하고 다음 시간엔 reset이면 충분. 무회원·무서버.
3. **퀴즈·점수·랭킹**
   - 콘텐츠 토픽이 "연표 인터랙티브"이지 "퀴즈"가 아님. scope creep 회피. 별도 토픽 #013 (지도 퀴즈) 등과 책임 분리.
4. **로그인된 학생 사진·이름 외부 전송**
   - 보안 정책. localStorage 단독 저장만.

---

## 데이터 모델 결정

```ts
// events.json 또는 localStorage
type Event = {
  id: string;          // 'e-001' (built-in) or 'u-<timestamp>' (user)
  year: number;        // -2333 ~ 2025
  era: 'gojoseon' | 'samguk' | 'goryeo' | 'joseon' | 'modern' | 'contemporary';
  field: 'politics' | 'war' | 'culture' | 'life' | 'diplomacy';
  title: string;       // 짧게 12자 이내 권장
  summary: string;     // 1줄 50자 이내 권장
  icon?: string;       // SVG path 데이터 (built-in만)
  source: 'builtin' | 'user' | 'ai';
};
```

## 기술 결정 요약
- 단일 `index.html` + vanilla. 빌드 단계 없음.
- 데이터: `events.json` fetch. 사용자 추가는 `vc.day14.userEvents.v1` localStorage.
- 디자인: Notion 톤 (깨끗한 sans, 따뜻한 회색 톤, 강조 컬러는 시대별 파스텔).
- 외부 의존성: 0 (CDN 없음). 폰트는 시스템 ui-sans-serif.
