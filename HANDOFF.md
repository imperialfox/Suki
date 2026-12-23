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

## Q46 · Docs: Archive Finished Handoffs
**Render:** 22 Dec 2026, 22:53, Ivan: "render all of them and build them all in order 1 after another, ill let the coordinator spawn the right thread when appropriate" · scope as below, with the defaults written here · **Build:** go-ahead given in the same message, in order after Q45; not started
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: Q45 shipped. · Effort: Light.
Notes: [Suki speed: findings and render plan](https://claude.ai/artifact/Uk82hWTYvEiNzADeUkUDjU). *Default if unanswered:* no wireframe or prototype, as nothing new appears on screen (as Q42, Q43).

**Goal:** builds open a short handoff file.
**Agreed:**
1. Handoffs of shipped items move, word for word, to `HANDOFF_ARCHIVE.md`. `HANDOFF.md` keeps its opening lines and the work still to build, with a link to the archive.
2. Documentation only: no app version.
**Out of scope:** rewriting or shortening any handoff; `MAINTAINING.md`; the app.
**Touches:** `HANDOFF.md`, `HANDOFF_ARCHIVE.md`, and links to them in `RENDER_QUEUE.md` and other docs.
**Done when:** every handoff is in exactly one of the two files, unchanged, and every link works.
**Checks:** compare the two files with the old one block by block; the documentation checks only.
