"""End-to-end test for #014 한국사 연표.

Runs via:
  python3 /home/user/1-day-1-code-project/webapp-testing/scripts/with_server.py \
    --server "python3 -m http.server 5180 --bind 127.0.0.1 --directory ." --port 5180 \
    -- python3 tests/e2e.py
"""
import sys
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:5182"
SHOTS_DIR = Path(__file__).parent / "screenshots"
SHOTS_DIR.mkdir(exist_ok=True)

failures = []


def assert_(cond, label):
    if cond:
        print(f"  PASS  {label}")
    else:
        failures.append(label)
        print(f"  FAIL  {label}")


def filter_noise(messages):
    """Drop environment noise (CDN warnings, third-party deprecation, etc.)."""
    noise_substrings = [
        "cdn.tailwindcss.com",
        "should not be used in production",
        "favicon",
    ]
    return [m for m in messages if not any(n in m for n in noise_substrings)]


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(viewport={"width": 1280, "height": 800})
        page = ctx.new_page()

        console_errors = []
        page_errors = []
        request_failures = []

        page.on("console", lambda msg: console_errors.append(f"[{msg.type}] {msg.text}") if msg.type in ("error",) else None)
        page.on("pageerror", lambda exc: page_errors.append(str(exc)))
        page.on("requestfailed", lambda req: request_failures.append(f"{req.url} -> {req.failure}"))

        print("=== Step 1: navigate ===")
        page.goto(BASE, wait_until="networkidle")
        page.screenshot(path=str(SHOTS_DIR / "01-home.png"), full_page=True)

        print("=== Step 2: header & basic elements ===")
        assert_(page.locator("h1.app-title").is_visible(), "header title visible")
        assert_("한국사 인터랙티브 연표" in page.locator("h1.app-title").inner_text(), "title text Korean")
        assert_(page.locator("#searchInput").is_visible(), "search input visible")
        assert_(page.locator("#btnAdd").is_visible(), "add button visible")
        assert_(page.locator("#btnAI").is_visible(), "AI button visible")
        assert_(page.locator("#btnPrint").is_visible(), "print button visible")

        print("=== Step 3: era band & chips ===")
        era_band = page.locator(".era-band-segment")
        assert_(era_band.count() == 6, f"era band has 6 segments (got {era_band.count()})")
        era_chips = page.locator("#eraChips .chip")
        field_chips = page.locator("#fieldChips .chip")
        assert_(era_chips.count() == 6, f"era chips = 6 (got {era_chips.count()})")
        assert_(field_chips.count() == 5, f"field chips = 5 (got {field_chips.count()})")

        print("=== Step 4: event cards rendered ===")
        page.wait_for_selector(".event-card", timeout=3000)
        cards = page.locator(".event-card")
        assert_(cards.count() >= 25, f"event cards rendered (>=25, got {cards.count()})")

        count_text = page.locator("#eventCount").inner_text()
        print(f"  event count text: '{count_text}'")
        assert_("27" in count_text, "event count shows 27")

        print("=== Step 5: open detail modal ===")
        first_card = cards.first
        first_card.scroll_into_view_if_needed()
        first_card.click()
        page.wait_for_selector(".modal", timeout=2000)
        page.wait_for_timeout(350)
        page.screenshot(path=str(SHOTS_DIR / "02-detail-modal.png"), full_page=True)
        assert_(page.locator(".modal-title").is_visible(), "modal title visible")
        assert_(page.locator(".badge-era").first.is_visible(), "era badge visible")
        assert_(page.locator(".badge-field").first.is_visible(), "field badge visible")

        print("=== Step 6: close modal with ESC ===")
        page.keyboard.press("Escape")
        page.wait_for_timeout(300)
        assert_(page.locator(".modal").count() == 0, "modal closed after ESC")

        print("=== Step 7: search ===")
        page.locator("#searchInput").fill("한글")
        page.wait_for_timeout(400)
        # 훈민정음 카드 1장만 남아야 함
        visible_cards = page.locator(".event-card")
        cnt = visible_cards.count()
        assert_(cnt >= 1 and cnt <= 3, f"search '한글' filters to small set (got {cnt})")
        # 정확히 훈민정음 또는 한글 포함 카드만
        titles = [visible_cards.nth(i).locator(".event-card-title").inner_text() for i in range(cnt)]
        print(f"  filtered titles: {titles}")
        assert_(any("훈민정음" in t or "한글" in t for t in titles), "search result contains 훈민정음/한글")
        page.locator("#searchInput").fill("")
        page.wait_for_timeout(400)

        print("=== Step 8: filter by era (조선만) ===")
        # 전체 시대 칩 토글 해제 후 '조선'만 활성화
        for i in range(era_chips.count()):
            chip = era_chips.nth(i)
            label = chip.inner_text().strip()
            is_pressed = chip.get_attribute("aria-pressed") == "true"
            if label == "조선" and not is_pressed:
                chip.click()
            elif label != "조선" and is_pressed:
                chip.click()
        page.wait_for_timeout(300)
        joseon_cards = page.locator(".event-card")
        joseon_count = joseon_cards.count()
        print(f"  joseon-only count: {joseon_count}")
        assert_(joseon_count >= 3, f"조선 era filter shows >=3 cards (got {joseon_count})")
        page.screenshot(path=str(SHOTS_DIR / "03-filter-joseon.png"), full_page=True)
        # 다시 전체 활성화
        for i in range(era_chips.count()):
            chip = era_chips.nth(i)
            is_pressed = chip.get_attribute("aria-pressed") == "true"
            if not is_pressed:
                chip.click()
        page.wait_for_timeout(300)

        print("=== Step 9: add event manually ===")
        page.locator("#btnAdd").click()
        page.wait_for_selector("#addForm", timeout=2000)
        page.wait_for_timeout(350)
        page.locator("#addYear").fill("1894")
        page.locator("#addTitleInput").fill("갑오개혁")
        page.locator("#addSummary").fill("근대적 개혁이 단행되었어요.")
        page.locator("#addField").select_option("politics")
        page.screenshot(path=str(SHOTS_DIR / "04-add-form.png"), full_page=True)
        page.locator("button[type='submit']", has_text="추가").click()
        page.wait_for_timeout(500)
        new_count = page.locator(".event-card").count()
        print(f"  after add: {new_count} cards")
        assert_(new_count == 28, f"after manual add, 28 cards (got {new_count})")
        new_count_text = page.locator("#eventCount").inner_text()
        assert_("28" in new_count_text, "footer counter updates")

        print("=== Step 10: print CSS (just trigger print and verify no error) ===")
        # We can't actually verify print output in headless, but verify no JS error from button click.
        # Use emulateMedia to test print styles applied.
        page.emulate_media(media="print")
        page.wait_for_timeout(200)
        # Header actions and controls should be hidden in print
        controls_display = page.locator(".controls").evaluate("el => getComputedStyle(el).display")
        print(f"  .controls display in print: {controls_display}")
        assert_(controls_display == "none", "controls hidden in print media")
        page.emulate_media(media="screen")

        print("=== Step 11: keyboard nav (arrow keys) ===")
        wrap = page.locator("#timelineWrap")
        wrap.focus()
        initial_scroll = wrap.evaluate("el => el.scrollLeft")
        page.keyboard.press("ArrowRight")
        page.wait_for_timeout(200)
        after_scroll = wrap.evaluate("el => el.scrollLeft")
        print(f"  scrollLeft: {initial_scroll} -> {after_scroll}")
        assert_(after_scroll > initial_scroll, "arrow right scrolls timeline")

        print("=== Step 12: AI modal opens (no actual network call) ===")
        page.locator("#btnAI").click()
        page.wait_for_selector("#aiForm", timeout=2000)
        page.wait_for_timeout(350)
        assert_(page.locator("#aiTopic").is_visible(), "AI topic input visible")
        page.screenshot(path=str(SHOTS_DIR / "05-ai-modal.png"), full_page=True)
        page.keyboard.press("Escape")
        page.wait_for_timeout(200)

        print("=== Step 13: localStorage persistence check ===")
        ls = page.evaluate("() => localStorage.getItem('vc.day14.userEvents.v1')")
        print(f"  ls length: {len(ls) if ls else 0}")
        assert_(ls is not None and "갑오개혁" in ls, "user event saved to localStorage")

        print("=== Step 14: cleanup user-added event ===")
        # find delete button for 갑오개혁 card and click
        # locate by text and find sibling delete button in same card
        page.evaluate("() => { localStorage.removeItem('vc.day14.userEvents.v1'); }")

        print()
        print("=== Console / Page Errors ===")
        ce = filter_noise(console_errors)
        pe = filter_noise(page_errors)
        rf = filter_noise(request_failures)
        for m in ce:
            print(f"  CONSOLE: {m}")
        for m in pe:
            print(f"  PAGEERR: {m}")
        for m in rf:
            print(f"  NETFAIL: {m}")
        assert_(len(ce) == 0, f"no console errors (got {len(ce)})")
        assert_(len(pe) == 0, f"no page errors (got {len(pe)})")
        assert_(len(rf) == 0, f"no network failures (got {len(rf)})")

        browser.close()

    print()
    print("=" * 60)
    if failures:
        print(f"FAIL: {len(failures)} failures:")
        for f in failures:
            print(f"  - {f}")
        sys.exit(1)
    else:
        print(f"PASS: all assertions passed.")
        sys.exit(0)


if __name__ == "__main__":
    main()
