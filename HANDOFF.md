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

## Q40 · Interface: Kit 1.3.0, Zoom and Contrast
**Render:** 6 Nov 2026, 10:46, Ivan: "Render", then "Phases 0 to 5" · scope as below, with every default in the shared block above · **Build:** awaiting
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: Q39, and parts kit 1.3.0 built (its own Render in `imperialfox/parts-kit`, not yet given). From 3 Dec. · Effort: Light to medium.
Findings: M09 (UX-01), M10 (UX-02), M11 (UX-03), the Erase gap in M19 (UX-06), ideas list 15.

**Goal:** Suki works with a keyboard, VoiceOver, zoom and Increase Contrast.
**Agreed:**
1. Pin kit 1.3.0 unchanged (checksums match). Its focus handling covers every sheet and alert. `openSheet()` and `closeSheet()` in `js/ui.js` pass the opener, so focus goes back to it.
2. Erase all data becomes the kit's three-button alert (D23). S03 is retired.
3. `HOST.rise()` goes, once the kit's sheets that fit their content rise on their own.
4. `index.html` line 5 drops `maximum-scale` and `user-scalable`. `touch-action: manipulation` stops double-tap zoom.
5. Under `prefers-contrast: more`: blue #0040dd and red #d70015, dark #409cff and #ff6961. The default colours are S07 (shared default 5).
6. Tests: focus over every sheet and alert kind, contrast with Increase Contrast on, `test_parts.py` on the new pin.
**Out of scope:** following the iPhone's text size; other kit changes; Vocal Sessions (its own Render).
**Touches:** `js/parts-kit.js`, `css/parts-kit.css`, `tools/parts-kit/`, `js/parts.settings.js`, `js/ui.js`, `index.html`, `css/app.css`, `tests/test_parts.py`, `MAINTAINING.md`.
**Done when:** focus enters, stays in and returns for every sheet and alert; every text pair is at least 4.5:1 with Increase Contrast on; the full suite passes.
**Checks:** the new tests, the full suite once.
**For your iPhone:** VoiceOver on with a sheet open, swipe right: it stays in the sheet. Pinch on Home: it zooms. Turn on Increase Contrast: blue text is darker. Settings › Erase all data: the alert shows (tap Cancel).

## Q48 · Interface: Plain Wording
**Render:** 27 Dec 2026, 13:25, Ivan: "im happy with the suggested on all of them, render it" · scope as below · **Build:** awaiting
For: Ivan · Builder: Claude · Repo: imperialfox/Suki, from 2.47.1 · Needs: nothing; can go before Q40. · Effort: Light to medium.
Detailed findings: the Suki project note `q48_interface_plain-wording_spec.md`, which holds every line word for word, and the doc Ivan read, [Suki wording, before and after](https://claude.ai/artifact/2vATzaGMeW3DApbNLaGk18).

**Goal:** the lines that sounded like AI, or were wrong, read plainly.
**Agreed:**
1. All 41 lines change to the list's "Suggested" wording, with the app's curly quotes and its own counts and plurals.
2. Rows 1 to 4 are mistakes. Rate history's time becomes 3 pm UK, 10 or 11 pm in Manila (the ECB publishes at about 16:00 CET), in the status line and in row 21's footer. "They pulled in opposite directions" goes, as it also shows when both currencies rose or both fell. Export and Erase in Settings name the learned words.
3. *Default if unanswered:* row 16 says "You've already saved this." for one purchase and "You've already saved these." for several.
**Out of scope:** page names, tabs, buttons, field labels, error messages, item names, prices, sources and their notes; "Till overloaded"; any layout change. The ready message in the Export sheet also leaves out the learned words, but wasn't on the list: raise it with Ivan at Build.
**Where to look:** `js/screens.js`, `js/ui.js`, `js/smart.js`, `js/history.js`, `js/onboard.js`, `js/news.js`, `js/backup.js`. Screens: SK-001 to SK-006 (the tabs and Settings), SK-009 (Item), SK-015 (Restore), SK-018 to SK-025 (Calendar to Help) and SK-027 to SK-031 (Words learned to Central bank rate), less any the Build finds unchanged.
**Risks:** tests check some of these lines word for word (`test_data`, `test_smart`, `test_history`, `test_till`, `test_inbox`, `test_location`, `test_compare`, `test_coverage`). Rows 7, 19, 21, 28 and 34 grow, so look at them at 375 px. The till drawer and the Mac and iPad layouts, neither rendered yet, may touch the same files.
**Done when:** every "Suggested" line is in the app and no "Now" line is left; nothing is cut off at 375 px in light and dark; the full suite passes.
**Checks:** the changed test files while building, the full suite once.
**For your iPhone:** Settings, Rate history and Calendar: the new lines read well and none looks cramped.
