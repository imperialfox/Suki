# Suki · Build handoffs

One block per queue item. Each fits on one screen; long notes are linked, not pasted. Handoffs carry no personal data.

Handoffs of shipped items move, word for word, to [HANDOFF_ARCHIVE.md](HANDOFF_ARCHIVE.md). A shared block stays here until the last item that needs it has shipped.

---

## Q31 to Q40 · shared: decisions and defaults

From the cross-audit Blueprint of 6 Nov 2026 (the Suki project note `suki_cross_audit_blueprint_2026-11-06.md`, doc "Suki · cross-audit Blueprint · remediation plan"), which merges the UX audit (UX-01 to UX-21) and the stability, accuracy and dataset audit (F1 to F10) of 2.33. Issue IDs M01 to M28 are that plan's. These ten items are its Phases 0 to 5; Q30 (Phase 4) was already approved.

**Defaults, Rendered with the items:**
1. The trip rule. Q31 to Q38 change no layout and may ship during the trip (7 Nov to 2 Dec), one at a time, each checked on the phone the same day before the next. Each Build tags the version before it. Q30, Q39 and Q40 wait until 3 Dec.
2. Q31 is built on 6 Nov only if it can be live and checked on the phone that evening. Otherwise it's the first build of the trip. Until it ships, back up before leaving and now and then.
3. Wireframes skipped for Q31 to Q38 at Ivan's word (6 Nov, 10:46), as for Q05 and Q06. Nothing moves on screen. The two new lines of text (a price's age, "Suki doesn't keep this") are checked on the phone.
4. Other windows reload when one saves; no merge engine (Q33).
5. Contrast: Apple's Increase Contrast colours only under `prefers-contrast: more`. The default colours are a written exception, S07 (Q40).
6. The main button rule is written down as S08: a page's main button is ink, a sheet's is blue (Q39).

**Out of scope for all ten:** screen layout changes (the plan's Phase 6: Search rows, small and sideways iPhones, gaps, Home's top, Settings, the item sheet's labels, the amount reader), which need a wireframe first; any change to the parts kit itself (kit 1.3.0 has its own Render in `imperialfox/parts-kit`); hotel and flight prices; new rough guides from blogs; a ₱200 button (turned down 1 Nov). **Saved data:** one new key, `suki:errors` (Q33, device-only, not backed up); nothing renamed.

## Q40 · Interface: Kit 1.6.0, Zoom and Contrast
**Render:** 6 Nov 2026, 10:46, Ivan: "Render", then "Phases 0 to 5" · scope as below, with every default in the shared block above
**Render (updated):** 27 Dec 2026, 18:51, Ivan: "okay render it and build" · scope: Q40 moved from kit 1.3.0 to kit 1.6.0 (it was named "Kit 1.3.0, Zoom and Contrast"), as written below, with its defaults · **Build:** asked for in the same message; starts in its own thread once kit 1.6.0 has shipped
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: Q39 (shipped as 2.43), and **parts kit 1.6.0 released** (Rendered the same day; its handoff is at the top of `HANDOFF.md` in `imperialfox/parts-kit`). · Effort: Light to medium.
**Why the kit changed:** kit 1.3.0 shipped on 9 Nov with only the three-button alert. The focus handling and the sheet rise fix items 1 and 3 need were in no version up to 1.5.1; 1.6.0 adds them. Prototype: [Parts kit 1.6](https://claude.ai/artifact/562kis6bavSwzD8VerdBnm). Plan and scratch diffs: project files, `parts-kit-1.6/`.
**Checked against:** Suki 2.50.2 (`96358de`) and kit 1.5.1, 27 Dec 2026.
Findings: M09 (UX-01), M10 (UX-02), M11 (UX-03), the Erase gap in M19 (UX-06), ideas list 15.

**Goal:** Suki works with a keyboard, VoiceOver, zoom and Increase Contrast.
**Agreed:**
1. Pin kit 1.6.0 unchanged (checksums match), from 1.2.0. Its focus handling covers every kit sheet and alert; Suki's own centred sheets on iPad and Mac (S01) use `Parts.focus.hold`. `openSheet()` and `closeSheet()` in `js/ui.js` pass the opener, so focus goes back to it. `drawSheet()` lets go of the page's focus before the kit sees it, so the opener is noted in `openSheet()`, as a function that finds it again after a redraw.
   - **The tab bar stays as it is:** `tabBar.bubble: false`, a new decision, S11. The kit's Liquid Glass bubble has been on by default since 1.4.0. It goes on `test_parts.py`'s `DIFFERENCES` and `DECISIONS`.
   - 1.5.1 also starts a new bar's highlight in place: check it against Suki's own `BAR_SEL` code in `js/ui.js`.
2. Erase all data becomes the kit's three-button alert (D23), on every device. S03 is retired. *Default:* Export a backup first closes the alert and opens the backup sheet; closing that goes back to Settings.
3. `HOST.rise()` goes, once the kit's sheets that fit their content rise on their own.
4. `index.html` line 5 drops `maximum-scale` and `user-scalable`, and `js/events.js` ("No zooming", lines 66 to 74) stops blocking pinches: with that block left in, nothing zooms. `touch-action: manipulation` stops double-tap zoom. While zoomed in, one finger pans the page, so the back swipe and pull to refresh wait until it's back to normal size.
5. Under `prefers-contrast: more`: blue #0040dd and red #d70015, dark #409cff and #ff6961. The default colours are S07 (shared default 5).
   - White on the dark mode pair is only 2.8:1, so words on a filled blue or red button turn black there (7.4:1). White on the light pair is 7.6 and 5.4.
   - The tool widgets on iPad and Mac (Q50, S10) hold white at 3:1. Under Increase Contrast they go deeper, to 4.5:1. Their normal colours don't change.
   - Also measure what came after this was written: the plain sidebar (S09) and the Till's paper, coins and note buttons (Q49).
6. Tests: focus over every sheet and alert kind, contrast with Increase Contrast on, `test_parts.py` on the new pin. These still look for the Erase sheet or its gap and need the alert: `test_data.py` 63, `test_inbox.py` 143, `test_smart.py` 230, `test_values.py` 905 (DRIFTED › erase comes off), `test_screens.py` (SK-013's part names, `js/register.js`), `test_taps.py` (Cancel's fade, S06). Rebuild `reference/elements.md`.
**Out of scope:** following the iPhone's text size; other kit changes; Vocal Sessions (its own Render).
**Touches:** `js/parts-kit.js`, `css/parts-kit.css`, `tools/parts-kit/` (`REPLACED.md` too), `js/parts.settings.js`, `js/ui.js`, `js/events.js`, `js/register.js`, `index.html`, `css/app.css`, `reference/`, the tests above, `MAINTAINING.md`.
**Done when:** focus enters, stays in and returns for every sheet and alert; every text pair is at least 4.5:1 with Increase Contrast on; the full suite passes.
**Checks:** the new tests, the full suite once.
**Already tried** (scratch copies of 2.50.2 and kit 1.5.1, Chromium, 402, 820 and 1440 wide): a purchase, Log a purchase, Erase and Delete each took focus, kept 14 of 14 Tabs and gave it back. The quick tests' only failures were the old pin, the bubble setting and the Erase ones listed above. Not tried: Safari, VoiceOver, pinching.
**For your iPhone:** VoiceOver on with a sheet open, swipe right: it stays in the sheet. Pinch on Home: it zooms. Turn on Increase Contrast: blue text is darker. Settings › Erase all data: the alert shows (tap Cancel).
