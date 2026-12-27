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

## Q50 · Layout: Mac and iPad Pages and Sidebar
**Render:** 27 Dec 2026, 15:55, Ivan: "fantastic, thats how i want it, render" · scope as below, with its defaults · **Build:** awaiting
For: Ivan · Builder: Claude · Repo: imperialfox/Suki, from 2.49 · Needs: nothing. · Effort: Heavy.
Prototype: [Suki on Mac and iPad](https://claude.ai/artifact/5GQBwgxuZvjjkLGLBzz3x1), version 1798386896-a06a: the real 2.49 app with new layouts on top ("New"; "Now" is 2.49). Its sources and checks are in the Suki project files, `mac-ipad-layouts/prototype/` (`layout.css` and `layout.js` hold every size and part).

**Goal:** on a Mac and an iPad, the five main pages use the width, share one grid and put things where you'd look for them, and the sidebar is a plain one.
**Agreed:**
1. **One grid** on SK-001 to SK-005: two equal columns, 24 pt apart (20 on an upright iPad), titles in the same place. What you do is on the left, what you check is on the right.
2. **Sidebar** (1100 pt and wider: Mac, and iPad on its side): flat, full height, one line at its edge, no glass. **Recent** sits under Search with up to 5 looked-up items; it folds, new ones go on top, one already listed stays where it is, and with none the heading is hidden. Rate history sits under Convert.
3. **Tools:** a row of six widgets, each card filled with its tool's colour, white icon at the top and name at the bottom, on Mac and iPad (Ivan: "fill the whoole cards with the colour of the icons so they look more like widgets"). A second line shows only where it fits. Then the top card beside Today (today, total and rate in one card), and Log a purchase beside Recent. Most used, the All tools heading and, beside the sidebar, the extra gear go. The backup reminder is one quiet line at the bottom. The top card is never Log a purchase, as that card is just below.
4. **Quick Till:** bill, cash, notes and drawer on the left; the change, large, and Log this bill on the right. Opening the drawer moves nothing on the right.
5. **Search:** box and chips across the top, the list left, the item right. It opens on the last item looked up, or on your price notes.
6. **Spending:** total and period across the top, purchases left, chart and categories right. A picked purchase takes the right side, with "Chart and categories" (or Esc) to go back.
7. **Convert:** the converter, copy and handy amounts left; the rate, Refresh, a month's chart and Rate history right.
8. On Search and Spending the two columns scroll by themselves and keep their place.
**Defaults if unanswered:** Recent is saved on this device only (a new key, `suki:recents`, item ids, not backed up, cleared by Erase all data), and so is whether it's folded. The prototype keeps both in memory only.
**Out of scope:** iPhone, upright or on its side, including its tool tiles (Ivan was asked if it should get the widgets and hasn't answered); Settings, Help and Rate history's own page, beyond the new sidebar beside them; the iPad's top tabs; Q40.
**Touches:** `js/screens.js`, `js/ui.js`, `js/history.js`, `js/events.js`, `js/gestures.js`, `js/storage.js`, `js/register.js`, `css/app.css`, `js/parts.settings.js` (the plain sidebar and the widgets are new decisions), the element sheet, MAINTAINING.md (with Saved data), README.md (layouts per device).
**Risks:** the prototype replaces whole screens from outside, so fold it into the app's own screen code, not a second copy. `drawerSet()` in `js/gestures.js` moves the change label, amount and small text for the phone; here they must stay still. Sideways iPhones share some of the wide rules. New sizes need names, or the values test fails. White text on orange, green and teal relies on the deeper shade at the bottom of each widget: measure its contrast.
**Done when:** it matches the prototype at 1440×900, 820×1180 and 1180×820 in light and dark; 700 pt wide still fits; iPhone screens match 2.49; no sideways scroll or page errors; Recent survives a reload; every sidebar row and widget works by keyboard and reads aloud; the full suite passes.
**Checks:** `test_layout.py`, `test_tools.py`, `test_till.py`, `test_drawer.py`, `test_doors.py`, `test_taps.py` and `test_values.py` while building, plus new ones for Recent and the two columns; before and after pictures of the iPhone; the full suite once. The prototype was only checked in Chrome's engine, so read GitHub's WebKit run closely.
**For your Mac and iPad:** Tools: the widgets and four cards line up, with nothing missing. Look up three prices, close Suki and open it again: they're under Search. Spending: click a purchase, then Esc. Till: pull the drawer open and the change stays put. Turn the iPad: tabs upright, sidebar on its side.
