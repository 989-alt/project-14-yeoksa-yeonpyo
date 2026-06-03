# Bugs · Cycle 1 (2026-06-03)

## 결과
- **P0 버그**: 0건
- **P1 버그**: 0건
- Playwright e2e: **22/22 PASS**
- console errors: 0
- page errors: 0
- network failures: 0

## 스크린샷
- `tests/screenshots/01-home.png` — 초기 로드
- `tests/screenshots/02-detail-modal.png` — 사건 상세 모달
- `tests/screenshots/03-filter-joseon.png` — 조선 시대만 필터
- `tests/screenshots/04-add-form.png` — 사용자 추가 폼
- `tests/screenshots/05-ai-modal.png` — AI 추가 모달

## 검증한 사용자 시나리오
1. 페이지 로드 (events.json 27건)
2. 헤더·검색·필터·인쇄 버튼 노출
3. 시대 색띠 6구간, 시대 칩 6개, 분야 칩 5개
4. 27개 사건 카드 렌더 + 카운터 표시
5. 카드 클릭 → 상세 모달 (제목·시대·분야 배지)
6. ESC로 모달 닫기 + 포커스 복귀
7. 검색 "한글" → 훈민정음 카드 1건 필터링
8. 시대 칩 "조선" 단독 활성화 → 6건만 표시
9. 사용자 추가 폼 → 28건으로 증가
10. `prefers-reduced-motion`은 코드상 지원
11. 인쇄 미디어 emulate → controls 숨김 확인
12. ArrowRight 키 → 타임라인 가로 스크롤
13. AI 모달 열림 (실제 API 호출은 별도 — 헤드리스 환경에서 origin 차단)
14. localStorage 키 `vc.day14.userEvents.v1` 저장 확인

## 결론
**Ralph loop 종료**: P0/P1 버그 0건, e2e 통과. 배포 단계로 진행.
