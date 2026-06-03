# Fixes · Cycle 1 → 2

## P1: 필터/초기 로드 시 카드 위치 어긋남
**문제**: 타임라인이 4400+년을 선형 매핑하기 때문에, 시대 필터(예: 조선 단독) 활성화 시 카드는 1392년 좌표에 있는데 viewport는 0년 부근(왼쪽 끝)이라 빈 화면처럼 보임. 카운터는 "사건 6개"라고 표시.

**수정**: `renderTimeline()` 끝에 첫 보이는 카드(=최저 left)로 자동 스크롤. 검색·필터·초기 로드 모두 적용.

**적용 위치**: index.html `renderTimeline()` 내부.

```js
// 가장 왼쪽 카드 위치 계산 → wrap.scrollLeft 설정
const wrap = document.getElementById('timelineWrap');
const firstCard = track.querySelector('.event-card');
if (firstCard) {
  const cardLeft = parseFloat(firstCard.style.left) || 0;
  const target = Math.max(0, cardLeft - 80);
  wrap.scrollLeft = target;
}
```

또한 초기 로드 시 시각적으로 어떤 시점에서 시작하는지 사용자가 인식하도록, 도움말 footer에 별도 텍스트 없음 (스크롤 위치만으로 충분).
