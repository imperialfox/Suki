# Suki · Build handoffs, shipped

Every shipped item's handoff, word for word, in the order they were in [HANDOFF.md](HANDOFF.md), which holds the work still to build. The shared block that Q31 to Q40 point to ("Q31 to Q40 · shared") is just before Q40, near the end.

---

## Q01 · Fixes: confirm labels, search, swap, rate line
**Render:** 31 Oct 2026, 22:56, scope as below · **Build:** 31 Oct 2026 · shipped as 2.5
For: Ivan · Builder: Claude · Repo: imperialfox/Suki, from 2.4 · Needs: 2.4 live on `main`.

**Goal:** fix what's broken or misleading before the trip.
**Agreed:**
1. Red confirm buttons show their white label (`.red` no longer overrides `.cta.red`).
2. Search is stricter: short words must be nearly exact, and results far below the best match are dropped. "water" no longer shows Kwek-kwek.
3. The swap arrow is a button: it puts the other currency on top, focuses it, and the handy amounts follow (₱20 to ₱5,000 when pesos are on top).
4. The rate line says "Updated today / yesterday / 3 days ago / 22 Oct", with no clock time or second date.
5. Settings shows the rate with ₱; the example search is spelt "sinigang baboy".
**Out of scope:** new prices, layout changes.
**Done when:** all tests pass, including the new ones in `test_flows.py`. **Checks:** full suite.
**Debrief:** Built from the prototype commit unchanged. The swap trades the two boxes' places with a small slide (it fades with Reduce Motion). Tests: new checks for the button label colour, search not showing unrelated items, the swap and peso handy amounts, the plain rate line and ₱ in Settings.

## Q02 · Prices: a sourced price database and browsing by category
**Render:** 31 Oct 2026, 22:56, scope as below · **Build:** 31 Oct 2026 · shipped as 2.7 · Needs: Q01 (stricter search).

**Goal:** Search gives a real price, with its source, for what he'll actually buy and ride.
**Agreed:**
1. `js/typical.js`: 100 prices for 64 items (LTFRB fares after the 28 Sep 2026 rise, DTI suggested retail prices of 11 May 2026, supermarket and menu prices, telco promos, rough guides for street food and services), each with source, link and date. Never a guessed number.
2. 32 new catalogue items (transport, services, fast food, beer, pantry). No existing id changes.
3. Search: category chips (All, Transport, Food, Market, Drinks, Services, Essentials); All shows four per category with "Show all N", which selects that chip. Chips narrow a search too. The example chips go.
4. Item page: typical prices, then the DA card where there is one, then **You paid** (your logged purchases of it), **Log what you paid**, and price notes. The sheet is titled with the category.
**Out of scope:** Nueva Ecija-specific prices (none published).
**Done when:** tests pass; MAINTAINING.md says how to update `typical.js`.
**Debrief:** Built from the prototype unchanged, apart from merging the test lists with Q03's. Prices come from three research passes with sources (LTFRB via GMA, Philstar, Top Gear and SunStar; the DTI bulletin of 11 May 2026; Metro Supermarket; Jollibee and Mang Inasal menus; Globe; travel writers for rough guides). Nothing for San Jose City is published, so it isn't guessed. The jeepney fare rise was checked again against SunStar and GMA. Tests: browsing, Show all, chips narrowing a search, an item's typical prices and sources, You paid, and Log what you paid.

## Q03 · Spending: over time, calendar, Undo, Show more, new day
**Render:** 31 Oct 2026, 22:56, scope as below · **Build:** 31 Oct 2026 · shipped as 2.6.

**Goal:** see where the money went, day by day.
**Agreed:**
1. Range switch D · W · M · All (no 6M or Y: it's a trip) with a sliding glass knob; arrows step back through periods; the list follows the period.
2. A bar a day (a week each when All spans over two months), stacked by category, axis on the right, dotted gridlines. Tap or slide to read a day. Bars arrive in a small staggered ripple; nothing else new moves.
3. Breakdown by category with dots, share bars and percentages; tapping filters the list. Category colours checked with the palette validator, light and dark (Shopping is now purple).
4. Home's date and title open a month calendar; tap a day to see its purchases. Months step with motion that follows the direction of time.
5. Undo on deleting a purchase or price note. Rows show one detail (the place). Sideways chip rows fade at the edge with more.
6. *From the stress test (#10):* the list draws the newest 60 purchases, then a "Show 60 more" row; the total, chart and breakdown still count everything in the period.
7. *From the stress test (#7):* when the date changes (coming back to the app, or a check each minute), the screen redraws in place so "Today", the bars and the calendar move on. *Default if unanswered:* it waits while a sheet is open or a box has the cursor.
**Done when:** tests pass, including the new Spending, calendar, Show more and new-day ones.
**Debrief:** Built from the prototype, plus the two stress-test additions. Show more draws 60 at a time; with 3,000 purchases and the processor slowed 4×, Spending opens in 0.23 s (was about 2 s) and the filter keeps up at 70–140 ms a key. The new-day check runs every minute and on returning to the app, and waits while a sheet is open or a box has the cursor (the default). Tests: range switch, stepping, bar picking, breakdown filtering, calendar, Undo, Show more and the new-day redraw.

## Q04 · Look: soft-edge bar, dock position, tokens, Accessibility, item glyphs
**Render:** 31 Oct 2026, 22:56, scope as below · **Build:** 31 Oct 2026 · shipped as 2.8.

**Goal:** match the updated `ivan-app-look`.
**Agreed:**
1. Top bar has no card: a soft blurred edge from the top of the screen appears once you scroll, with the compact title.
2. Tab bar on iPhone upright sits 21pt from the bottom with 21pt sides (`--dockb`), still full size. Safe areas are `--sat/--sab/--sal/--sar`.
3. Apple's system colours as `--sys-*` tokens, light and dark; no hex in rules (a test checks). Font sizes on Apple's scale (a test checks).
4. Settings › This device › Accessibility: Reduce motion (Match iPhone, On, Off) and Slow motion. Device-only, never in backups. Reduce Motion is the `html.motion-reduced` class.
5. A glyph per catalogue item (34 glyphs). Shortcuts use Cmd on Apple devices, Ctrl elsewhere.
**Out of scope:** the tab bar collapsing (decided against, 31 Oct).
**Done when:** tests pass at every size, light and dark.
**Debrief:** Built from the prototype unchanged. Tests: font sizes on Apple's scale and no hex colours in rules (test_release), the tab bar 21pt from the bottom with 21pt sides, the soft edge appearing only after scrolling, distinct item glyphs, and Accessibility (on, back to Match iPhone, slow motion, and neither setting in backups).

## Q05 · Data: keep your data safe
**Render:** 31 Oct 2026, 22:56, scope as below (wireframe skipped by Ivan) · **Build:** 31 Oct 2026 · shipped as 2.9.

**Goal:** nothing he logged can vanish quietly. From the stress test, A2 (#1–4).
**Agreed:**
1. A backup with nothing usable in it (every record damaged) is refused, and nothing changes.
2. Before a restore or Erase, Suki keeps a safety copy of what's on the phone. Afterwards a message offers **Undo**, which puts it all back. *Default if unanswered:* the copy is kept until the next restore or erase.
3. Saved data Suki can't read, or records it has to drop, are copied somewhere safe **before** anything saves over them. Home shows a notice, and Settings › Your data gets a **Recovered data** row that saves the copy as a file. *Default if unanswered:* the copy is kept until he saves it, then he can clear it.
4. If the storage database won't open, Home says so. Purchases saved to the fallback spot are merged back in by id the next time the database opens, so none are hidden.
5. "Couldn't save" stays on screen until tapped, and an Undo message never hides it.
**Out of scope:** cloud backup, automatic backups.
**Done when:** tests reproduce each of the stress test's A2 cases and show them handled; full suite passes.
**Debrief:** Built as agreed, with the defaults: the safety copy is kept until the next restore or erase, and recovered data stays until it's saved and then cleared. Decided within scope: putting back swaps (what's there becomes the new safety copy), and money() reads ₱ and PHP so those records are kept instead of rescued. Tests reproduce each stress-test case: an all-damaged backup, an empty backup, restore and Erase with Undo and put-back, a string where purchases should be, an unreadable price note, storage that won't open then recovers (records merged, fallback cleared), and a failed save after a delete (the warning stays after Undo has gone).

## Q06 · Tidy-ups: amounts, backup values, rate timeout, long totals
**Render:** 31 Oct 2026, 22:56, scope as below (wireframe skipped by Ivan) · **Build:** 31 Oct 2026 · shipped as 2.10.

**Goal:** the small rough edges from the stress test, A3 (#5, #6, #8, #9).
**Agreed:**
1. Amounts: "12.50.5" asks you to check the amount; a pasted "1 000" reads as ₱1,000; anything that rounds to ₱0.00 is refused, on the form and in Quick Till.
2. Backups and saved data: a price above ₱10,000,000 or below ₱0.01 is treated as damaged; an impossible date like 30 Feb becomes today, like other bad dates.
3. With no signal, a rate refresh stops after two sources time out (about 12 seconds instead of 24), and doesn't try at all when the phone says it's offline. The saved rate keeps working.
4. Very long totals on Home's summary card step down a size instead of breaking across lines.
**Done when:** tests cover each case; full suite passes.

### For your iPhone (after the build)
1. Delete a purchase: the red button has words, and Undo brings it back.
2. Spending: slide your finger across the bars.
3. Scroll Search: the top edge blurs softly and the tab bar sits low like Music's.
4. Open a jeepney or beer price and tap a source link.
5. Settings › Accessibility › Reduce motion On: sheets fade instead of rising.

---
**Debrief:** Built as agreed. Decided within scope: a long total also moves Today under it, because shrinking the font alone wasn't enough on a 320-point screen. Also made one test steadier: it now reads the sheet's animation name rather than catching the fade mid-play. Tests: two dots, ₱0.00 on the form and in Quick Till, "1 000", out-of-range prices and 30 Feb in saved data, two timeouts stopping the refresh, and a ₱30,000,000 total on one line at 320 points.

## Q07 · Onboarding: welcome card, tips and Help
**Render:** 31 Oct 2026, 23:20, scope as below · **Build:** 1 Nov 2026 · shipped as 2.11.
For: Ivan, and anyone he shares Suki with on the trip · Builder: Claude · Repo: imperialfox/Suki · Needs: 2.10 (Q06) live on `main`. Prototype: [Onboarding prototype](https://claude.ai/artifact/FHaHJmMntjWM9eeDrrDkN9). Recon: Apple's [Onboarding guidance](https://developer.apple.com/design/human-interface-guidelines/onboarding).

**Goal:** someone new gets going without a tour; Ivan never sees it unless he asks.
**Agreed:**
1. **Safari sheet.** Opened in a browser tab (not from the Home Screen), Suki shows "Add Suki to your Home Screen" with three steps, **Got it** and **Not now**. It shows on each Safari open, never in the Home Screen app. *Default if unanswered:* the steps read "Tap ⋯ then Share · Choose Add to Home Screen · Open Suki from there" (check against iOS 26 Safari during Build).
2. **Welcome card.** On the first Home Screen launch with no saved data, after the launch screen: a tall sheet with the icon, "Welcome to Suki", three rows (Convert and count change, Look up fair prices, Track your spending), "Works with no signal once it's been opened" and **Continue**. It can't be dragged away. Shown once.
3. **Tips**, one at a time, next to what they explain: the Quick Till amount chips; pull to refresh on Home; swipe a purchase left on Spending; drag down on the first detail sheet. Each goes when you do it or tap ✕, and doesn't come back.
4. **Settings › Help**, its own row above About: **Show welcome** (plays it again), a **Show tips** switch (on for a fresh install, off when Suki already has data; turning it on shows every tip again), a Hidden gestures list, and the Add to Home Screen steps.
5. Seen-states and the switch are device-only, never in backups.
6. Motion as in the prototype: the welcome sheet rises after the launch fade, its rows 45 ms apart; tips fade and scale in on the gentle spring and leave quicker; Reduce motion gives fades only. Help is a push.
**Out of scope:** a multi-page tour, tips for buttons that already explain themselves, rating or permission prompts.
**Risks:** a tip must never cover a primary button or the tab bar; tips wait while a sheet is open.
**Done when:** tests cover each item, including an existing install never seeing the welcome card and a backup round trip leaving seen-states alone; full suite passes.
**Checks:** full suite; screenshots at 375 and 402 px, light and dark.
**Debrief:** Built from the prototype and the handoff. Checked within scope against iOS 26: Add to Home Screen sits under ⋯ → Share, and the new Open as Web App switch has to stay on for Suki to open on its own, so step 2 says so. The sheet's title is shortened to Add to Home Screen so it fits a 375-point screen. Help is pushed from Settings with a slide (a fade with Reduce Motion); it has no swipe-back, like Settings. A tip whose target is below the fold waits until it's scrolled into view. Tests: test_onboard.py (37 checks) covers the Safari sheet, the welcome card (fresh, locked, shown once, never on an existing install), each tip, tips waiting for sheets and staying clear of buttons and the tab bar, Help, and a backup round trip leaving onboarding alone. Every other fuzz run has tips on, and the layout check includes Help, the welcome and the Home Screen steps.


## Q08 · Navigation: missing doors
**Render:** 1 Nov 2026, 08:26, scope as below · **Build:** 1 Nov 2026, 10:04 · shipped as 2.12.
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: 2.11 live on `main`. Prototype: [Suki prototype · Q08–Q11](https://claude.ai/artifact/FeN6KP83zyBJrWmh2465Dt) (its last script before `boot.js` is the prototype layer). Recon: project doc `suki_navigation_audit_2026-11-01.md` (findings 1–4, 9) and `suki_visual_motion_audit_2026-11-01.md` (finding 8).

**Goal:** no dead ends. Every word that names a place is a door to it.
**Agreed:**
1. **Home's summary card is two doors.** Total spent opens Spending on All; Today opens Spending on D (today). Each caption ends in a small ›. With nothing logged, the card reads "Nothing spent yet" with one line under it.
2. **Spending's top bar gets a + circle** (only when there are purchases). It opens the same Log sheet as Quick Till's "Log this bill" and an item's "Log what you paid".
3. **Calendar:** a picked day (today or earlier) gets a row "Log a purchase on 28 Oct" ("on today" for today). It opens the Log sheet over the calendar with that date, and saving returns to the calendar.
4. **A purchase leads to its prices:** a row "Jeepney prices · Usually ₱14–17 · first 4 km ›" in its details, opening the item sheet over the purchase. *Default if unanswered:* the row shows only on a whole-word match (the item's name or English name, plurals allowed), so a loose match (quick-add Recon finding 5: Spaghetti → Massage) never offers the wrong prices.
5. **Words become doors:** Search's old-rate note "Refresh it on Convert" goes to Convert and refreshes; the empty Price notes sheet and its footer link to Search; Search with no match offers "Log "…" as a purchase", which opens the Log sheet with the name filled in and the cursor in the amount.
6. **Settings rows open things:** Last backed up → Export a backup; Saved exchange rate → Convert; About's Add to your Home Screen → the same steps sheet as Help (subtitle "The steps, for a new phone").
7. **Empty Spending:** no chart or range switch. One card: "No spending yet", one line, and a Log a purchase button.
**Out of scope:** links on every detail row, a Settings tab, a Notes tab, category names.
**Where to look:** `screens.js` (scrHome, scrSpending, purchaseDetail, staleRate, searchResults, scrSettings), `ui.js` (renderBar, sheetHTML calendar and notes), `events.js` (ACT).
**Risks:** each new sheet opened from a sheet must return to it (push). Q07's tips still find their targets.
**Done when:** a test per door, including the whole-word rule; full suite passes. **Checks:** full suite; screenshots at 375 and 402 px, light and dark.
**Debrief:** Built from the prototype and the handoff, with the whole-word default (item 4). Decided within scope:
- The whole-word rule is its own search over item names (`strictItemFor`): Suki's loose match didn't recognise "Jeepney to Cubao" or "Chickenjoy bucket" at all, so gating it would have hidden the row for the trip's most common purchases. The longest whole name wins. Aliases don't count, so "Water", "Coke" and "San Miguel" get no row yet.
- The Home Screen row in About opens the steps sheet with ✕ (not the locked Safari version).
- The empty Spending card is capped at phone width, so its button doesn't stretch across a Mac window.
Tests: `test_doors.py` (42 checks) covers each door, the whole-word rule (Spaghetti, Mangoes and Banana have loose matches but no row; plurals and longer names still match) and the iPad pane. The empty-Spending check in `test_flows.py` now expects the new card and checks the chart, range switch and + appear after the first purchase. Full suite: 341 checks, all passing (offline timed out once side by side on a 2-processor machine and passed alone, a known issue). Screenshots at 375 and 402 px, light and dark, plus iPad, Mac and landscape.
**For your iPhone:** (1) Tap the total and then Today on Home: each opens the right Spending. (2) The + beside Spending's large title feels natural. (3) Log on a past day from the calendar and land back on the calendar. (4) A jeepney purchase shows "Jeepney prices", the way you actually type it.
**Left for later:** "You paid" still uses the loose match (quick add Recon finding 5, fixed with Q14). Safe aliases (water, beer brand names) could join the whole-word rule.

## Q09 · Search: your records in results
**Render:** 1 Nov 2026, 08:26, scope as below · **Build:** 1 Nov 2026, 10:48 · shipped as 2.13 · Needs: Q08 (built first). Prototype and Recon as Q08 (navigation audit findings 5 and 7).

**Goal:** Search finds anything he's logged, not only the price list.
**Agreed:**
1. **With text:** Prices (catalogue matches, as now), then **In your purchases** (every word must appear in the item, place, where bought, category or notes; newest first; three rows, then "Show all N in Spending", which opens Spending on All filtered by the same words), then **In your price notes** (rows open the item).
2. **Nothing matches:** "No clear match…" and Q08's "Log "…" as a purchase". If only his own records match, the no-match message doesn't show; the Log row still does.
3. **Search's All view** starts with a "Your price notes · 2 notes from the trip ›" row opening the Price notes sheet. The Settings row stays as a second door.
4. The placeholder reads "Prices, your purchases, your notes".
**Out of scope:** the search circle beside the tab bar (still an idea), changes to Spending's filter.
**Done when:** tests for each group, Show all, and the notes row; full suite passes. **Checks:** full suite; screenshots at 375 px, light and dark.
**Debrief:** Built from the handoff and the prototype's Q09 layer. One question came up during the build:
- **Spending's filter now matches each word too** (Ivan, 1 Nov 2026, asked during the build, so it widens "Out of scope: changes to Spending's filter" by that one change). Before, it only found the words side by side, so "Show all" for "cubao jeepney" would have opened Spending showing nothing. Both now use one matcher (`matcher()`), with Spending's fields (how paid included), so the count always agrees. One-word filtering works as before.
Decided within scope: the category chips narrow the prices only, not his records (as the prototype). Each group's header shows its count. Price notes are newest first.
Tests: `test_search.py` (35 checks): each group, Show all landing on the same six in Spending, words in any order in both places, the no-match rules, the notes row (and not on a single category), hostile text, an empty app, and no sideways scroll. Full suite: 383 checks, all passing. Screenshots at 375 px, light and dark.
**For your iPhone:** (1) Search "jeepney" after a few rides: your rides show under the prices. (2) "Show all … in Spending" lands on the same purchases. (3) Search's All view starts with Your price notes.
**Left for later:** the search circle beside the tab bar (still an idea).

## Q10 · Spending: calendar and bar doors
**Render:** 1 Nov 2026, 08:26, scope as below · **Build:** 1 Nov 2026, 11:43 · shipped as 2.14 · Needs: Q09 (built first). Prototype and Recon as Q08 (navigation audit findings 6 and 8).

**Goal:** time is easy to move through, and the screen says one thing at a time.
**Agreed:**
1. **Spending's period label** ("Today", "This week", "October", "Since 23 Oct") becomes an accent button with a small calendar glyph. It opens the calendar on that period's month (All opens this month; D opens with that day picked).
2. **A picked bar narrows the list** to that day (or week), under a line "Showing Yesterday only · Show this week". Tapping a purchase in that list keeps the pick; tapping anywhere else clears it, as now.
3. **Help › Hidden gestures** adds "Tap Home's title · To open the calendar (Spending's date does too)".
**Out of scope:** a calendar tab, changing what the chart shows.
**Done when:** tests for the label door per range, the narrowed list, the kept pick and the Help row; full suite passes. **Checks:** full suite.
**Debrief:** Built from the handoff and the prototype's Q10 layer. Decided within scope:
- **With a day's bar picked,** the label reads that day, so its door opens the calendar with that day picked (as D does). A picked week opens on its Monday's month. The pick stays, so closing the calendar comes back to the same view.
- **The way back names the period properly:** "Show this week", "Show last week", "Show all of November", "Show all since 23 Oct". The prototype lowercased the whole label ("show october").
- **What keeps the pick:** a purchase row or Show more in the list, any sheet including tapping outside it to close, and the details pane on iPad and Mac (otherwise tapping Edit beside the list would have widened it).
- **Fixed on the way:** with a day picked, the list widened the moment a finger touched anything else, so the filter's ✕ (near the bottom of the page) and Export as CSV (under the list) jumped away and the tap was lost. Now the headline goes back at once and the list widens just after the tap lands.
- An empty picked day says "Nothing spent on this day." under the line.
Tests: `test_timedoors.py` (37 checks): the label door for All, W, an earlier week, M, D and yesterday, a picked day and a picked week; the narrowed list, its line and both ways back; the pick kept through ✕, tapping outside and the iPad pane; the filter and CSV working first time with a day picked; the Help row; no sideways scroll; screenshots at 375 px, light and dark. Full suite: 420 checks, all passing (run locally with the pinned Playwright 1.56 pointed at a newer Chromium, as before).
**For your iPhone:** (1) On Spending, tap "This week" under the total: the calendar opens on this month. (2) Tap yesterday's bar: the list shows only yesterday, and "Show this week" brings it all back. (3) Open a purchase from that list and close it: yesterday is still picked. (4) The blue date with its little calendar reads as tappable in sunlight.
**Left for later:** nothing new.

## Q11 · Motion: sheets and rows
**Render:** 1 Nov 2026, 08:26, scope as below · **Build:** 1 Nov 2026, 12:17 · shipped as 2.15 · Needs: Q10 (built first). Prototype as Q08. Recon: visual audit findings 1–3 and 9.

**Goal:** things arrive and leave, so he never has to re-read a screen to see what changed.
**Agreed:**
1. **Closing a sheet** slides it down off the screen while the page behind grows back, as one movement, quicker than the arrival (about 330 ms, `cubic-bezier(.3,0,.25,1)`); the dim fades. Going back to a sheet underneath: that sheet is simply there (no second rise) and the closing one slides off over it. iPad and Mac: shrink to .94 and fade (220 ms). Reduce Motion: a 200 ms fade. Every close path: ✕, Cancel, the dim, Escape, dragging down, and after a save or delete.
2. **"Settle"** is defined once in `motion.js`: a 12 px drop to place with opacity 0 → 1 on the `ripple` spring, rows 45 ms apart. Q13 (Quick Till) reuses it if it builds later.
3. **Rows:** a saved purchase settles into whatever list it lands in (Home's Recent, Spending, a calendar day); rows and headers below glide to their new place on `gentle`; a row that goes (deleted, or pushed out of Recent) fades and shrinks to .94 where it was (220 ms); Undo plays the arrival again.
4. **Saving on Home:** the button shows "✓ Saved" for about 1.4 s, then returns. "Purchase saved" gets **Undo**, which removes it again.
5. Slow motion also slows the page-behind scale (today it's a fixed 0.45 s in CSS).
6. **Kept still:** tabs switch instantly; figures never animate; Settings, Help and Convert don't move.
**Out of scope:** the Home week strip, the price range strip and calendar tints (visual audit Milestone B, not rendered).
**Risks:** redraws use innerHTML, so measure before and after the redraw (FLIP); the prototype wraps `render()`, but the build should do it where the change happens. Never block taps mid-animation, and a second close mid-way must still work.
**Done when:** motion-on tests: a closing sheet is still on screen mid-way and gone after, no stray copies left, a new row has a running animation, rows below move, Reduce Motion only fades; full suite passes. **Checks:** full suite; frames at 4× slow motion, light and dark.
**Debrief:** Built from the handoff and the prototype's Q11 layer, but where the change happens rather than by wrapping `render()`. Decided within scope:
- **Sheets:** `renderSheet()` spots a close (fewer sheets than before) and moves the old sheet into a new `#leaving` layer that can't be tapped, so every close path gets the exit with nothing extra, and the app has already moved on (tab bar back, the next tap works) while it slides. Ids are stripped from the copy.
- **Dragging down** now closes at once and the exit carries on from the finger's position (it used to slide to 110% and close 0.2 s later).
- **Back to the sheet underneath:** it also comes back scrolled where it was (the stack keeps its scroll), so "simply there" is literal.
- **Rows** use `rowsBefore()` / `rowsAfter()` around each change (save, delete, both Undos). Only a purchase that's new to the list settles, so a calendar coming back into view after logging on a day keeps its other rows still. Rows off screen don't move.
- **The tick** shows with motion off and with Reduce Motion too (it's feedback, not movement); only the tick's small pop is motion. Undo after a save says "Purchase removed".
- **Out of the agreed list:** editing a purchase ("Save changes") doesn't glide rows yet, and the chart bars keep their ripple (the audit's idea to switch them to settle wasn't in the handoff).
Tests: `test_motion.py` (63 checks): the exit mid-way and gone after for ✕, Escape, the dim, Cancel and dragging down (a short drag still springs back); the page behind on the quicker curve and slowed by Slow motion (1.8 s and 1.32 s at 4×, 0 s with motion off); back to the sheet underneath with no rise and its scroll kept; two quick closes and a tap mid-exit; settle on Spending, Recent and a calendar day, rows below moving, the row pushed out of Recent and a deleted row shrinking away, Undo settling it back; Saved and Undo on Home (and gone from storage); iPad's .94 shrink in 220 ms; Reduce Motion fades only (200 ms); tabs, Settings and Convert still; frames at 4× in light and dark. Full suite: 483 checks, all passing (pinned Playwright 1.56 pointed at a newer Chromium, as before).
**For your iPhone:** (1) Open a purchase and close it with ✕, then by dragging it down: it should slide away with the page growing back as one movement. (2) Log a purchase on Home: the button says "✓ Saved" and the row drops into Recent. (3) Delete a purchase on Spending, then Undo: it shrinks away, then drops back in. (4) Settings › Accessibility › Slow motion on, and watch a sheet close: does the drop feel like a coin landing? (5) Edit a purchase and close Edit: the purchase is just there, not rising again.
**Left for later:** rows gliding when an edit moves a purchase to another day; the chart bars switching from ripple to settle (visual audit finding 9).

## Q13 · Quick Till: bigger buttons and change as cash
**Render:** 1 Nov 2026, 09:45, scope as below · **Build:** 1 Nov 2026, 13:07, Ivan: "Q13 build" · shipped as 2.17 · Needs: Q11 (built first: reuse its "settle" from `motion.js`).
For: Ivan · Builder: Claude · Repo: imperialfox/Suki. Prototype: [Suki Quick Till prototype](https://claude.ai/artifact/1HLP63FZ3DXfqo7vTdEg8g) (locked in by Ivan, 1 Nov, 08:23). Full spec, tokens and the left-out list: project doc `q13_till_change-as-cash_spec.md`. Recon: visual audit findings 6 and 7.

**Goal:** at a counter, big targets, and change shown the way it will look in his hand.
**Agreed** (each as in the spec):
1. **Buttons:** Exact, 20, 50, 100, 500, 1000, all 44 pt on one row; ₱20 looks like the coin (nickel with a bronze ring). Labels match the notes ("1000"); VoiceOver says "Add a ₱1,000 note" / "Add a ₱20 coin". Clear becomes a ✕ inside the cash box.
2. **The change as cash** under the figure: notes largest first, fanned, number up the left edge; then coins in small piles (8 px overlap); the ₱20 coin two-tone and the ₱5 nine-sided.
3. **Bundles:** up to four of a note fan out; five or more become one bundle with "×34" on the front; fan, bundle and coins wrap, never cut off; the count changes without animating.
4. **Breakdown:** notes 1000, 500, 100, 50; coins ₱20, ₱10, ₱5, ₱1, 25¢, 5¢, 1¢ (no ₱200, no 50¢: 50¢ shows as two 25¢).
5. **Colours as tokens,** the same in light and dark (`--note-50` … `--coin-ring`, values in the spec).
6. **Motion:** new pieces settle 45 ms apart, removed ones shrink away in 160 ms, staying ones glide on `gentle`; the figure never animates; Reduce Motion fades only.
**Out of scope:** banknote artwork of any kind (BSP rules; see the spec), a coin row, buttons that change with the bill.
**Where to look:** `screens.js` (scrTill, the change block), `events.js` (till keys), `css/app.css`, `motion.js`. Keep the `.denoms` class (Q07's tip points at it); `.tillout` keeps a minimum height.
**Done when:** tests: the six buttons fit at 375 px, random amounts break down exactly, bundles at ₱34,750 and ₱999,999 stay inside the card, rapid taps leave no stray pieces, VoiceOver labels; full suite passes. **Checks:** full suite; screenshots at 375 and 402 px, light and dark.
**For your iPhone:** the settle at full speed; note colours against real notes in daylight; the edge numbers at a glance.
**Debrief:** Built from the locked prototype and the spec. Decided within scope:
- **Settle and leave are Q11's,** given an optional size: `MOTION.settle(el, i, 10)` for the 10 px drop and `MOTION.leave(g, 160, .6)` for the 160 ms shrink. Purchases still use 12 px and .94.
- **Only the cash row redraws.** Typing or a button changes the words in place and keeps each piece that stays (by its key), as the prototype did; a full redraw (switching tabs) draws it still. Removed pieces shrink away as copies, so switching tabs mid-way leaves nothing behind.
- **The buttons keep their actions** (`cashAdd`, `cashExact`, `cashClear`), so the tip and older tests still work. Labels are centred: the app's buttons inherit text alignment, which the prototype's didn't.
- **The ✕** doesn't take the cursor, so the keyboard stays up if it was (as in the prototype).
Tests: `test_till.py` (73 checks). Full suite: 597 of 600 side by side; the 3 were Q11 checks in `test_motion.py` timing out on this 2-processor machine (the known issue), and that file passed 63 of 63 on its own, before and after this change (pinned Playwright 1.56 pointed at a newer Chromium, as before). Also checked by eye: screenshots at 375 and 402 px, light and dark.
**For your iPhone:** (1) On Till, tap 500 then 1000 for a ₱789.50 bill: do the notes and coins drop in like coins on a counter? (2) Hold a real ₱100, ₱500 and ₱1,000 next to the screen in daylight: do the colours match? (3) Can you read the edge numbers on the fanned notes at a glance? (4) In a pile of 25¢ coins, the coins behind are partly covered: is that still clear? (5) Tap the ✕ while typing: the keyboard should stay up.
**Left for later:** nothing new. Q18 restyles these notes and coins.

## Q16 · Logging: location
**Render:** 1 Nov 2026, 08:26, scope as below · **Build:** 1 Nov 2026, 14:43, Ivan: "Q16 Build" · shipped as 2.18 · Needs: Q13 (built first; Q13 was slotted in after Q11 on 1 Nov, 09:45). Prototyped as "Q14" in the Q08–Q11 prototype (item 12); renumbered because the quick add Recon (`suki_quick_add_recon_2026-11-01.md`) suggests Q14 and Q15.

**Goal:** the place fills itself in, privately and offline.
**Agreed:**
1. **Default town:** a new purchase's Location starts as the place of the newest purchase that day that has one (today from Home or Spending's +; that day from the calendar). The label says "Location · from earlier today" or "· from that day". On Home it also shows beside "More details · Quezon City".
2. **An arrow inside Location** fills the nearest town, labelled "· near you", and the box tints briefly. iPhone's permission prompt comes on the first tap only, never at launch. Denied: "Location is off for Suki. Type the town, or allow it in Settings." No town within 40 km: "No town found near you. Type it in instead."
3. **The town list lives inside the app:** offline, and the position never leaves the phone. *Default if unanswered:* Philippine cities and municipalities with positions from GeoNames (CC BY 4.0), credited in Settings › About.
4. Typing in or clearing Location stops the filling for that purchase; the next purchase starts again. Editing an old purchase never changes its place.
5. Location gets the full width; Where bought goes underneath.
**Out of scope:** shop names, tracking in the background, prices by region (an idea).
**Risks:** the purchase log and quick add work (other chats) may replace Home's three fields with one box. *Default if unanswered:* if that lands first, the town default goes wherever that form shows the place, and the arrow stays in the Log sheet's Location. GeoNames may be blocked from the workspace: use a GitHub copy, or ask Ivan to attach the file.
**Done when:** tests for the defaults (today, that day, none), the arrow with a mocked position (allowed, denied, nothing near), typing stopping the fill, and no prompt at launch; full suite passes. **Checks:** full suite; screenshots at 375 px, light and dark.
**For your iPhone (after the build):** whether iPhone remembers Allow between launches.
**Debrief:** Built as prototyped, in `js/locate.js` (new), with the outlines in `js/towns.js` (made by `tools/towns.py`). Decisions within scope:
- **Town data:** not GeoNames (agreed 3's default). Its site is blocked from the workspace, and the GitHub copy of its city list misses San Jose City and a quarter of all towns. Used the outlines of all 1,642 cities and municipalities from PSA (NAMRIA and PSA, through OCHA's COD-AB, CC BY-IGO; PSGC Q3 2026, via faeldon/philippines-json-maps), credited in Settings › About. 133 KB, loaded with the app, read on the first tap.
- **Finding the town:** the outline the point is in; else the nearest outline within 40 km (beaches, boats). Better than the nearest centre point near borders: Cubao is Quezon City, Cebu IT Park is Cebu City. Names as people say them ("Makati", "Cebu City").
- **An auto-filled place is worked out again on every draw,** so it follows the data (a deleted purchase, a draft reloaded the next day). Where it came from is kept in the form state only (`locFrom`), never saved with the purchase.
- **One message the handoff didn't word:** when the phone gives no answer, "Couldn't find where you are. Type the town in instead."
- **The arrow is on every purchase form,** editing included: tapping it is his choice. Only the automatic fill is limited to new purchases.
- The risk didn't arise: Smart add (Q14) hasn't landed, so the town default sits in Home's form and the Log sheet.
Tests: `test_location.py` (46 checks, listed in `MAINTAINING.md`). Full suite: 645 of 646 side by side; the one was `test_data.py`'s "Export shows Preparing first", which passed 67 of 67 on its own, with and without this change (the known small-machine timing). Pinned Playwright 1.56 pointed at a newer Chromium, as before. Screenshots at 375 px, light and dark, checked by eye.
**For your iPhone:** (1) On the trip, tap the arrow: does iPhone ask once, and does it fill the right town? (2) Close and reopen Suki, tap again: does it remember Allow? (3) Try it with no signal. (4) After logging one purchase with a place, does the next one start there, with "from earlier today"? (5) On a beach or a boat, does it still find the nearest town?
**Left for later:** nothing new. Prices by region (already an idea) can use `townAt`.

## Q17 · Home: exchange rate card
**Render:** 1 Nov 2026, 09:33, scope as below · **Build:** 1 Nov 2026, 20:01, Ivan: "Suki Q17 Build" · shipped as 2.19 · Needs: Q16 (built first; Q08 changes the summary card under it).
For: Ivan, and family he shows Suki to · Builder: Claude · Repo: imperialfox/Suki. Prototype: [Smart add prototype](https://claude.ai/artifact/KmqSWPKWGBSEWDjMQEgCkF), switch "Rate above".

**Goal:** anyone glancing at Home sees today's rate first.
**Agreed:**
1. **A card above the total spent card:** "Exchange rate" (Footnote), **£1 = ₱76.12** (Title 2, bold, two decimals), then "Updated 2h ago" (relative times, then the date). The whole card is one button.
2. **Suki's icon colours, as a one-off:** the icon's navy gradient (`#173874` → `#06102b`) with its blue glow (`#4b84ff`, soft, top left), white text, radius 20, springy press. They go in as named tokens (`--suki-top`, `--suki-bottom`, `--suki-glow`), used here only. The style rules don't change.
3. **Tapping opens Convert.** *Default if unanswered:* no refresh on the tap; Convert's own refresh stays as it is.
4. **No saved rate yet:** the card reads "Exchange rate · Get today's rate on Convert". An old rate keeps its white text ("Updated 3 days ago"), never red.
5. iPhone on its side and iPad: the card heads the dashboard's left column, above the summary card.
**Out of scope:** the rate the other way round (₱100 = £…), a rate chart, alerts.
**Where to look:** `screens.js` (scrHome), `css/app.css` (tokens), `rate.js` (the saved rate and its time).
**Done when:** tests for the rate and its age, the door to Convert, and the no-rate card; white on both navy ends passes 4.5:1; full suite passes. **Checks:** full suite; screenshots at 375 and 402 px, light and dark.
**For your iPhone:** white on navy in bright sun.
**Debrief:** Built from the prototype's "Rate above" card. The default applied: tapping opens Convert with no refresh.
- **Decisions within scope:** the age reads "Updated just now", "5 min ago", "2h ago", then "yesterday", "3 days ago" and the date, and moves on in place every 30 s (no redraw). The label and age are white at 80%, not full white, as in the prototype; they still pass 4.5:1 (lowest 5.4:1 under the glow). The shadow, rim and softer white went in as tokens beside the three named ones, all used by this card only. With no rate the line is Headline weight. Convert's own rate line is unchanged.
- **Contrast:** white is 11.3:1 on the top navy, 18.8:1 on the bottom and 7.3:1 at the brightest spot of the glow.
Tests: `test_ratecard.py` (47 checks, listed in `MAINTAINING.md`). Full suite: 693 of 693 side by side, pinned Playwright 1.56 pointed at a newer Chromium, as before. Screenshots at 375 and 402 px, light and dark, plus on its side and iPad, checked by eye.
**For your iPhone:** (1) Pull down on Home to update: is the rate card at the top? (2) Is the white readable in bright sun? (3) Tap it: does Convert open? (4) Leave Home open a few minutes: does "Updated … ago" move on?
**Left for later:** nothing new.

## Q14 · Logging: Smart add
**Render:** 1 Nov 2026, 09:33, scope as below · **Build:** 2 Nov 2026, 00:04, Ivan: "Suki Q14 Build" · shipped as 2.20 · Needs: Q17 (built first; Q11's "Saved" button and settle, and Q16's town, are reused).
For: Ivan · Builder: Claude · Repo: imperialfox/Suki. Prototype: [Smart add prototype](https://claude.ai/artifact/KmqSWPKWGBSEWDjMQEgCkF) (the reader is inlined; its sample purchases are made up). Recon: project doc `suki_quick_add_recon_2026-11-01.md` (findings 1, 4, 5).

**Goal:** type, say or paste a purchase in one line, see what Suki understood, save in one tap. The form stays.
**Agreed:**
1. **Two sides of Home's Log card:** the form, as now, and Smart add. A pill on the "Log a purchase" heading switches them ("Smart add" ↔ "Full form"). Suki remembers the last side on this device (not in backups).
2. **Switching is a fade after iPhone Duo's fold:** the card stays put; the typing box is the hinge and slides between its two spots; everything else dissolves through a blur that grows with distance from it (cubic), rows 28 ms apart, and the new side resolves from blur and slight dimness, rows 45 ms apart. Reduce Motion: a plain crossfade. Interruptible.
3. **The reader** (new `js/reader.js`), word rules only, offline: amounts (₱, P, PHP, pesos, k; English and Tagalog number words; "one twenty"; "1:20 pesos"; £ at the saved rate, flagged), days (today, *kahapon*, *kanina*, weekdays, dates, nearest year), places (from X to Y, in, at, to), where bought, paid with, category (learned words → price list → clue words → shop → a tinted guess). Several at once: a new line, "also", or between two amounts; a day, place or "both by card" said once applies to the whole line.
4. **The preview** asks only what's missing (How much? · What was it?), an either/or for a tie, flags a future date and pounds. Save purchase / Save N purchases (with Undo). "Edit in the form" fills the form side. Batch rows open the usual Log sheet to check.
5. **It learns:** changing a category remembers the word. Settings › Your data › Words Suki has learned lists them, each removable. Kept in backups.
6. **Smart from the start:** *your usual* price (the middle of the last three of the same thing, same place first), editable; suggestions from his own purchases while typing words, before any number (three, tapping fills the line); a plain note "Within / More than / Less than the typical ₱x–y" on whole-word price-list matches only.
7. **His words are kept** with each purchase (`said`, shown as "You typed: …" in its details). A new field; older data and backups are unaffected.
8. **From the Recon:** P50, "50 pesos" and 2k also work in the form's amount box; logged purchases use the whole-word matcher Q08 adds (Search keeps its looser one). Q16's town fills Location when the line names no place.
**Out of scope:** the Siri inbox and multi-line paste detection (suggested Q15), any AI, a bottom sheet (turned down), the flip.
**Where to look:** `screens.js` (scrHome, purchaseForm, purchaseDetail), `events.js`, `catalog.js` (matching), `storage.js` and `backup.js` (`said`, learned words), `motion.js` (the fade), new `js/reader.js`.
**Risks:** the Recon's 136 test phrases weren't kept: write a synthetic phrase file (about 120, including every case named in the Recon) before the reader. Blur on a moving card can stutter on iPhone: blur only the card's rows, and fall back to the crossfade if frames drop at 4× slow motion.
**Done when:** the phrase tests pass; tests for the sides and the remembered side, each ask, the either/or and learning, batch save with Undo, Edit in the form, usual price, suggestions, the typical note, "You typed", and learned words through a backup round trip; a motion-on test that rapid switching leaves no stray copy; full suite passes. **Checks:** full suite; screenshots at 375 and 402 px, light and dark; frames at 4×.
**For your iPhone:** whether the keyboard hides the preview; whether Siri dictation reads well; whether the fade stays smooth.
**Debrief:** Built from the prototype, with the reader ported into `js/reader.js` and the side, preview and learning in `js/smart.js` (new); the fade is `MOTION.fold`. Decisions within scope:
- **Phrases:** the Recon's were lost, as warned. Wrote 123 made-up ones (135 purchases) in `tests/fixtures/smart_phrases.json`, covering every case the Recon names. Writing them found and fixed six reader slips the prototype had: "PHP 1,250" split at the comma, "sim card" read as paying by card, "jeep 14 november 21st" read as 14 Nov, "at the airport" kept "The", "limang daan hotel" ran into the next word, and an opening "On Tuesday at SM Megamall," didn't share the place.
- **Whole-word matching** (agreed 8): `wordMatch()` in `catalog.js` (the prototype's rule: names and other spellings as whole words, plurals, one-letter slips in long words). The reader, Your usual and **"You paid"** use it, since "You paid" was the one place logged purchases used the loose match (Recon finding 5). The prices row keeps Q08's `strictItemFor`, and Search its own.
- **Learned words** live in `D.learned` (IndexedDB key `learned`), in backups, the safety copy, Erase and the restore sheet. A backup or safety copy from before 2.20 leaves the phone's words as they are, rather than emptying them.
- **His words:** a line holding several purchases gives each its own part where the split is clear (`jeepney 14`, `water 25`), else the whole line. Editing a purchase, or saving it through Edit in the form, keeps them.
- **Usual price, town, check sheet:** as prototyped. A batch row opens the usual Log sheet titled "Check purchase" with Done, which puts the changes back in the list unsaved; a category changed there is learned too.
- **Left out:** the prototype's "Try" example chips (they'd put made-up purchases a tap from his real log; noted as an idea). The Shortcut time stamp is read for the day (`[2026-11-21 13:05] yesterday` is the 20th), but `saidAt` and "Already saved" are Q15's.
- **Blur:** only the rows blur, never the card. If two frames take over 120 ms in a fold, later folds that session are a crossfade.
Tests: `test_smart.py` (100 checks, listed in `MAINTAINING.md`). Full suite: 796 of 796 side by side, pinned Playwright 1.56 pointed at a newer Chromium, as before. Screenshots at 375 and 402 px, light and dark, and fade frames at 4×, checked by eye.
**For your iPhone:** (1) Tap "Smart add" on Home and type "jeep to cubao 14": does the keyboard leave the preview and Save in view? (2) Use the keyboard's mic and say a purchase the way you would at a counter: does it read right? (3) Switch sides a few times: is the fade smooth, or does it stutter? (4) Say "jeep" with no amount after logging one: does Your usual fill it? (5) Paste two or three lines from Notes: does it find each purchase?
**Left for later:** Q15 (the Siri inbox) is next and builds on the time stamps the reader already reads. The "Try" chips idea is in the queue's ideas.

## Q15 · Logging: the Siri inbox
**Render:** 1 Nov 2026, 09:45, scope as below · **Build:** 2 Nov 2026, 07:14, Ivan: "Suki Q15 Build" · shipped as 2.21 · Needs: Q14 (built first; live as 2.20, checked). Recon: project doc `suki_quick_add_recon_2026-11-01.md` (findings 2 and 3, the Shortcut steps), cut down because Smart add's box already keeps line breaks and reads the Shortcut's time stamps.

**Goal:** say a purchase to Siri anywhere, paste the whole inbox into Smart add later, and nothing is saved twice.
**Agreed:**
1. **Already saved:** a pasted line that starts with a Shortcut stamp (`[2026-11-21 13:05]`) and matches a saved purchase's words and stamp shows as "Already saved", greyed, and is left out of Save. The header reads "3 new · 2 already saved". Purchases keep the stamp as `saidAt` beside Q14's `said` (a new field; older data and backups are unaffected).
2. *Default if unanswered:* lines without a stamp are never skipped, so typing "jeep 14" twice in a day still saves twice.
3. **Help › Log by voice with Siri:** the six Shortcut steps from the Recon (Dictate Text, Format Date as `yyyy-MM-dd HH:mm`, Text, Append to Note "Suki inbox", Copy to Clipboard, Show Notification), how to run it (Hey Siri, the Action Button, a Lock Screen control), and that clearing the note is optional.
**Out of scope:** opening Suki from the Shortcut (`webapp://`), a Paste button, any server or AI tidying ("Use Model"), building the Shortcut itself (Ivan does that on his phone).
**Where to look:** `js/reader.js` (from Q14), the Smart add preview, `storage.js` and `backup.js` (`saidAt`), the Help screen from Q07.
**Done when:** tests: a stamped inbox saves once, pasting it again marks every line "Already saved", a mix saves only the new lines, unstamped duplicates still save, `saidAt` survives a backup round trip, the Help section lists the steps; full suite passes. **Checks:** full suite; screenshots at 375 px.
**For your iPhone:** the Shortcut runs from Siri and the Action Button; dictation works with no signal; pasting the note keeps its line breaks.
**Debrief:** Built as agreed. The default applied: lines without a stamp are never skipped. Decisions within scope:
- **The match** is the stamp plus his words for that purchase (`saidAt|said`, case and spacing aside), so a line holding two purchases matches each on its own part. The same words at another time are new; two identical stamped lines in one paste both save.
- **The preview:** already-saved rows are greyed `div`s, not buttons, with a plain grey "Already saved" badge (never the warning colour). The header reads "3 new · 2 already saved", "All 5 already saved" or "Already saved", and one already-saved line shows in the list style, with no Edit in the form.
- **Nothing new to save:** no Save button; a line says so, with "Clear the box" (added so the box isn't left full with nothing to do).
- **The stamp is checked:** an impossible one (30 Feb, 25:61) is ignored by the reader and dropped from saved data and backups; the rest of the purchase is kept.
- **Help:** a "Logging" group with "Log by voice with Siri", opening its own sheet (like the Home Screen steps). "Smart add" in it is a door to Home's Smart add, with the cursor in the box.
- **One gap:** a stamped line saved by 2.20 (before `saidAt` existed) has no stamp, so it can save once more. Noted in `MAINTAINING.md`.
Tests: `test_inbox.py` (56 checks, listed in `MAINTAINING.md`). Full suite: 852 of 852 side by side, pinned Playwright 1.56 pointed at a newer Chromium, as before. Screenshots at 375 px, light and dark, checked by eye.
**For your iPhone:** (1) Build the Shortcut from Settings › Help › Log by voice with Siri, then say "Hey Siri, Log to Suki": does the note get a line starting with the time? (2) Try it from the Action Button, and once with no signal. (3) Paste the note into Smart add: are the line breaks kept, and does it find each purchase? (4) Save, then paste the same note again: does every line show "Already saved"? (5) Check that Siri writes the time as `[2026-11-21 13:05]`, with the square brackets.
**Left for later:** nothing new.

## Q12 · Look: calendar tints and price range strip
**Render:** 1 Nov 2026, 09:56, scope as below · **Build:** 1 Nov 2026, 12:46, Ivan: "Q12 Build" · shipped as 2.16 · Needs: Q08's prices row and Q10's calendar door (both live). Queued after Q15, but built first at Ivan's word: it doesn't touch the parts Q13–Q17 change (the Till, the form, Home), and they keep their order.
For: Ivan · Builder: Claude · Repo: imperialfox/Suki. Prototype: [Q12 prototype](https://claude.ai/artifact/NFwAtWyj5ERxgyGifutbeS) (sample spending; typical prices from Suki's list). Recon: visual audit findings 4 and 5 (Milestone B), without the week strip.

**Goal:** a number next to something to compare it with, at a glance.
**Agreed:**
1. **Calendar tints:** a day with spending is tinted in three steps (`--tint-1`, `--tint-2`, `--tint-3` from the accent), by thirds of that month's spending days; fewer than three days get the middle step. A "Less ● ● ● More" key sits under the grid. Today keeps its outline; a picked day is solid ink (black, white in dark) so it never reads as a big day. Day labels for VoiceOver keep the amount. Tapping is unchanged.
2. **Price range strip** on the item sheet, at the foot of the typical-prices card: one band per typical price (two ranges never merge into one), a solid dot for each time he paid, a ring for each price note; same prices stack upwards; the axis shows a rounded low and high; a key (Typical · You paid · Price notes). Shown when the item has a typical price and at least one paid price or note.
3. **Dots and rows are linked:** tapping a dot lights its row in You paid or Your price notes, and tapping a row lights its dot, with a label ("₱50 · Yesterday · Bulakan to Barrio") kept inside the strip's edges. Tapping elsewhere clears it.
4. **No grading:** no good or bad words or colours. Nothing animates on the strip or the tints (kept still); the tints change with the month as the days do.
**Out of scope:** the Home week strip (left out), a strip on Search rows, budgets.
**Where to look:** `ui.js` (the calendar sheet), `screens.js` (itemDetail, typicalCard, paidFor), `css/app.css` (tint tokens, run through the dataviz palette check in light and dark).
**Done when:** tests for the three steps (and the under-three-days case), the key, the picked-day look, separate bands, stacked dots, the dot–row link both ways, the label staying inside at both ends; full suite passes. **Checks:** full suite; screenshots at 375 and 402 px, light and dark.
**For your iPhone:** whether the three tints are easy to tell apart in bright light; whether the strip reads without the key.
**Debrief:** Built from the handoff and the prototype. Decided within scope:
- **Tint colours changed from the prototype.** The handoff's palette check (dataviz validator, ordinal) failed the prototype's .12 / .32 / full tints: the lightest step was too close to the white card (1.14:1, floor 2:1), and on screen the top two steps looked alike. The shipped steps pass in light and dark: light goes light blue → the accent → a deeper blue; dark goes deep blue → the accent → a bright blue (dark grows brighter). The day number uses whichever ink reads best on each step. Tokens: `--tint-1/2/3`, `--tint-1-ink`, `--tint-3-ink`.
- **Thirds** are by rank, and days with the same amount share a step (a month of equal days sits in the middle). The key and the new footnote show only in a month with spending.
- **The strip** sits under the price rows, before the sources (the comparison next to the prices, the fine print last). Dots within about a dot's width stack (up to five levels); each dot's tap area is one level tall so stacked dots don't steal taps. Every time you paid gets a dot, though You paid lists five rows; a dot without a row still shows its label.
- **A You paid row still opens the purchase** (it's one of Q08's four doors to it), and lights its dot, which is still lit when you come back. Tapping elsewhere clears it, except on a sheet opened over the item. A price note row lights its ring; its bin is its own tap.
- **The label** is kept inside the strip by CSS alone (`left: x%` with `translateX(-x%)`), so nothing is measured.
Tests: `test_compare.py` (44 checks). Full suite: 527 checks, all passing (pinned Playwright 1.56 pointed at a newer Chromium, as before). Also checked by eye: the iPad pane.
**For your iPhone:** (1) Open the calendar on a busy month: can you tell the three blues apart in daylight, and in dark mode at night? (2) Pick a big day: it turns black (white in dark), not blue. (3) Open Jeepney or Tricycle after logging one: does the strip make sense without reading the key? (4) Tap a dot, then its row, then somewhere else: the light follows and clears. (5) Tap a You paid row, close the purchase: its dot is lit.
**Left for later:** nothing new.

## Q18 · Quick Till: note press
**Render:** 1 Nov 2026, 13:09, scope as below (with Q19–Q21) · **Build:** 4 Nov 2026, 08:31, Ivan: "Suki Q18 Build" · shipped as 2.24 · Needs: Q13 live (its buttons, change row and breakdown); checked: 2.17.
For: Ivan · Builder: Claude · Repo: imperialfox/Suki. Prototype: [Suki note press prototype](https://claude.ai/artifact/EsJMmBNf71Sm48FDttcpLS). Spec: project doc `idea_till_note-press_notes.md`; phases: `q18_till_drawer-and-note-press_blueprint.md`. Phase 1 of 4.

**Goal:** tapping a note feels like handing over cash.
**Agreed:**
1. **Finger tilt:** the six buttons tip towards the thumb while held and spring back on release.
2. **Fly** (the starting setting): the note arcs into the cash box; the ₱20 spins like a tossed coin.
3. **Slot:** the note slides up into a slot line under the cash box; the line fades in for the slot, out about a second later, and is hidden at rest.
4. **Setting:** Settings › Accessibility › "Note animation: Fly · Slot". Device-only, not in backups (like `suki:motion`).
5. **The amount updates when the note lands;** the change row settles in straight after. No counting up.
6. **New materials** for Q13's notes and coins (flying and in the change row): notes a block of paper, coins a hint of metal. Tokens only (`--dr-*`, `--coin-*`, `--ring-edge`), mixed from Suki's own; no hex in rules.
7. **Reduce Motion:** no tilt, no flight; the amount updates at once.
**Out of scope:** the drawer and the slot line as a handle (Q19); sounds; haptics (parked).
**Where to look:** `screens.js` (scrTill, the change block, Accessibility), `events.js` (till keys), `motion.js` (`settle`), `css/app.css`, `storage.js` (list the new device-only key). Keep `.denoms` and `.tillout`'s minimum height.
**Done when:** tests: each tap adds the right amount once, also when tapped fast; no stray flying notes after rapid taps or a redraw; the setting switches and survives a reload, and isn't in backups; Reduce Motion gives no flight; Q13's tests still pass; full suite passes. **Checks:** screenshots at 375 and 402 px, light and dark.
**For your iPhone:** the tilt under your thumb; Fly and Slot at full speed; the notes' new look in daylight.
**Debrief:** Built from the prototype (version 1793537229-9b73) and the spec, with the prototype's timings. Decided within scope:
- **What you did last wins.** Typing in the cash box, ✕ or Exact drop a note still in the air (nothing added); any redraw (another sheet, switching tabs) lands it at once, so each tap adds once and nothing is left on screen. The spec didn't say; this keeps the amount honest.
- **The slot line sits in the gap above the buttons,** absolutely placed, so Q18 moves nothing on the Till. It isn't a button yet; Q19 makes it the handle and gives it its VoiceOver label.
- **The drawer's `--dr-*` tokens wait for Q19,** the first phase that uses them. Q18 adds `--coin-hi`, `--coin-lo`, `--coin-edge` and `--ring-edge`.
- **The tilt covers all six buttons,** Exact included. Exact doesn't fly; it sets the amount at once, as before.
- **Q13's motion-on checks** in `test_till.py` now wait for the note to land before reading the change row; what they check is unchanged.
Tests: `test_notepress.py` (81 checks), `test_till.py` still 73 of 73. Full suite: 1,063 of 1,065 side by side; the 2 were fold checks in `test_smart.py`, which passed 100 of 100 on its own (Known test issues). Pinned Playwright 1.56 pointed at a newer Chromium, as before. Screenshots at 375 and 402 px, light and dark, and mid-flight, checked by eye.
**For your iPhone:** (1) Press and hold 500 near a corner: does it tip towards your thumb, and spring back when you let go? (2) Tap 1000 for a ₱789.50 bill: does the note arc into the box, and the change settle in as it lands? (3) Tap 20 a few times fast: does the coin spin, and does the amount end right? (4) Switch to Slot in Settings › Accessibility and tap a note: does the line show for it, then fade? (5) In daylight, do the notes read as paper and the coins as metal?
**Left for later:** nothing new. Q19 (the drawer) is next.
**Receipt:** Q18 · Light to medium → Light to medium · 63 steps · 47k written · 16.6M re-read · 1 full test run

### Q18 fix · only the two boxes can be selected (2.24.1)
**Render:** 4 Nov 2026, 10:27, Ivan: "render and build" · scope: as below, with its default · **Build:** 4 Nov 2026, 10:27, same message · Raised by Ivan, 4 Nov 2026, 10:23: "i keep having the trouble on the till page of highlighting the buttons". Folded into Q18 at his word (10:25) rather than a new item, so it ships as a patch, 2.24.1.
**Goal:** pressing anywhere on the Till never highlights text, except inside the two boxes.
**Why:** none of the Till's buttons are set as unselectable, so a long press (which the tilt invites) selects the button's number and can bring up the copy menu. Labels, the change figure and the cash row can be selected the same way.
**Agreed:**
1. On the Till page (`#app.tab-till`), no text selection and no long-press menu (`user-select: none`, `-webkit-touch-callout: none`) on everything: the six buttons, labels, the eyebrow and figure, the cash row, the foot lines and Log this bill.
2. Total bill and Cash handed over stay fully selectable (`-webkit-user-select: text` set back on the two inputs), so holding to move the cursor, selecting and pasting still work.
3. Taps, the tilt and the flights work as now.
**Out of scope:** other pages. Copying the change figure goes away; *default if unanswered:* that's fine.
**Where to look:** `css/app.css` (one rule near the Quick Till block). Add checks to `test_notepress.py`.
**Done when:** tests: after a long press on a button, a label and the figure, nothing is selected (`getSelection()` empty, computed `user-select` is `none`, `-webkit-touch-callout` is `none`); both boxes still select their text and take typing; Q13 and Q18 tests still pass; full suite passes. A patch version, 2.24.1, with its changelog section.
**Effort:** light.
**For your iPhone:** hold a note button for a second: no highlight and no copy menu; hold inside each box: the cursor and Select still work.
**Debrief:** shipped as 2.24.1. Built in the Q18 chat, at Ivan's word. One rule in `css/app.css` (`#app.tab-till` unselectable, its inputs selectable again), so anything added to the Till later is unselectable too unless it opts in; noted in `MAINTAINING.md`. The default applied: the change figure no longer copies. Tests: `test_notepress.py` section 7 (12 new checks: holding or triple-tapping a button, Exact, a label, the figure, the cash row and the title selects nothing; Log this bill is unselectable; both boxes select and take typing; other pages left alone; the long-press menu off), 93 of 93. Full suite: 1,076 of 1,077 side by side; the 1 was the known `test_smart.py` fold timing, 100 of 100 on its own.
**Receipt:** Q18 fix · Light → Light · 27 steps · 16k written · 9.5M re-read · 1 full test run · same chat as Q18, counted from where its receipt ended

## Q19 · Quick Till: till drawer
**Render:** 1 Nov 2026, 13:09, scope as below (with Q18, Q20, Q21) · **Build:** 4 Nov 2026, 12:38, Ivan: "Suki Q19 Build" · shipped as 2.25 · Needs: Q18 live (the slot line and materials); checked: 2.24.1.
For: Ivan · Builder: Claude · Repo: imperialfox/Suki. Prototype and spec as Q18 ("iOS way" feel; the Now/iOS toggle and slow-motion controls are prototype only). Phase 2 of 4.

**Goal:** a hidden drawer under the cash box that opens and shuts like a real one.
**Agreed:**
1. **The drawer:** a rigid tray 300 pt deep, tilted 26° in 3D, concentric corners (12 and 5 pt); opens from under the still cash box; the six buttons ride on its front; the cash box's shadow (`::after`, opacity follows `--open`) deepens as it opens; layout 3 + 8 compact (four note slots, five coin cups), empty here; open height 106 pt.
2. **Opening the iOS way:** follows the finger; on release it settles at whichever end it would coast to (`project(v)` with deceleration 0.99, past halfway); speed read over the last ~100 ms up to release; springs as length and bounce (open 0.45 s, a tap opens with no bounce, a flick gets up to 0.15; shut 0.35 s, no bounce, cut off at 0); past open it stretches with iOS's rubber band.
3. **Shutting as a chain:** a swipe up shuts it, then the rest of the same swipe scrolls the page; let go mid-flick and the page glides on (rAF, any new touch stops it). **The knock:** a hard shut nudges only the cash box up 1–2.2 pt at the instant it hits.
4. **Easter egg:** the line is hidden at rest (shows on touch, while open, and on keyboard or VoiceOver focus); no tip, not in Help. The line is a real button: "Open till drawer" / "Close till drawer".
5. **Starts closed every time;** closes on a new bill or when typing starts. A tap still types; only a drag past 6 pt is the drawer's.
6. **Devices:** iPhone upright only (on its side, only Q20's overload peek shows). iPad and Mac: the card's width; click, Space or Enter, or a mouse drag.
7. **Reduce Motion:** a 0.2 s fade; no spring, jiggle or knock.
**Out of scope:** contents and fullness (Q20); the haul and mark (Q21); haptics.
**Where to look:** `screens.js` (scrTill), the drawer's gesture code (in `gestures.js`, beside the other drags), `motion.js` (`spring(duration, bounce)`, `project`), `css/app.css`.
**Risks:** `render()` redraws must leave it shut with no stray listeners or frames; must not fight sheets, swipe to delete or Q11's motion; 3D smoothness on the phone.
**Done when:** motion-on tests: a 45 pt held pull shuts, 55 pt opens; a tiny flick shuts, a flick with a stalled last frame opens; a swipe up shuts then scrolls; the knock only on a hard shut; caught mid-movement; typing and a redraw leave it shut; Reduce Motion fades only; the button's labels; no sideways overflow; the fuzzer passes; full suite passes. **Checks:** screenshots open and shut, 375 and 402 px, light and dark, iPad and Mac.
**For your iPhone:** finding it with no hint; the open and shut feel; the scroll hand-off; the knock's timing; smoothness.
**Debrief:** shipped as 2.25, built in a fresh chat from this handoff. All seven agreed points as written, with the prototype's numbers (iOS way only; its Now code and toggle not built).
- **How:** markup `tillDrawer()` in `screens.js`; the gesture block at the end of `gestures.js` (all numbers in `DRAWER`); `MOTION.iosSpring`, `project` and `rubber` added to `motion.js`; `render()` calls `drawerReset()`. Details in `MAINTAINING.md` › The drawer (Q19).
- **Decided within scope:** (1) the handle is the old 14 px gap and `.denoms` lost its margin, so shut, the Till is pixel for pixel as before. (2) A drag that starts sideways, or after holding still 500 ms inside the box, is left to the text, so 2.24.1's cursor and Select keep working. (3) A tap in the cash box shuts the drawer (it types, and typing shuts it). (4) The compartments' labels wait for Q20, whose handoff lists them. (5) Not in the README either, so the Easter egg stays hidden. (6) Turning an iPhone on its side shuts it at once.
- **Tests:** new `test_drawer.py`, 82 checks (Done when, all covered). Touched files: till 73, notepress 93, flows 125, onboard 37, all passing. Full suite: 1,157 of 1,159 side by side; the 2 were the known timing checks in `test_smart.py` and `test_motion.py`, 100 of 100 and 63 of 63 on their own.
- **Left for later:** Q20 (contents, labels, the overload peek), Q21 (the haul).
**Receipt:** Q19 · Heavy → Light to medium · 57 steps · 69k written · 14.8M re-read · 1 full test run

## Q20 · Quick Till: drawer contents and fullness
**Render:** 1 Nov 2026, 13:09, scope as below (with Q18, Q19, Q21) · **Build:** 4 Nov 2026, 19:25, Ivan: "Suki Q20 Build" · shipped as 2.26 · Needs: Q19 live; checked: 2.25.
For: Ivan · Builder: Claude · Repo: imperialfox/Suki. Prototype and spec as Q18. Phase 3 of 4.

**Goal:** the open drawer shows roughly how much cash is in it.
**Agreed:**
1. **Notes land in their compartment** when the drawer is open; the ₱20 goes into its cup.
2. **A fullness gauge, not a count:** only the cash handed over decides how full it looks; full at ₱20,000.
3. **Contents:** notes stand on edge in each slot as a paper block, labels on each slot's front lip; coins lie in loose heaps in scooped cups that slope into a basin.
4. **Physics:** on open and close, coin heaps lag a frame and settle; notes sway about 1.6° and right themselves.
5. **Overloaded from ₱50,000:** notes tip out, coins spill; with the drawer shut, notes peek out from under the cash box; VoiceOver: "Till overloaded. Check the amount."
6. **Calm changes:** pieces fade over about 0.2 s; ✕ clears with a calm fade.
**Out of scope:** the haul and mark (Q21); the spec's "Apple-detail ideas not yet built".
**Where to look:** `screens.js` (tray contents, the fill), `css/app.css`, the landing target from Q18.
**Done when:** tests: fullness follows the amount; the peek at ₱50,000 and not below; the VoiceOver text; ✕ empties it; notes land in the right compartment; nothing overflows at ₱999,999; full suite passes. **Checks:** screenshots empty, half, full and overloaded, light and dark.
**For your iPhone:** whether fullness reads at a glance; the overload peek; smoothness with 40-odd notes.
**Debrief:** shipped as 2.26, built in a fresh chat from this handoff. All six agreed points as written, with the prototype's numbers (its fill curve, counts, heap and spill places, and timings).
- **How:** counts and places in `screens.js` (`drawerLevels`, `drawerCounts`, `sheetStyle`, `coinStyle`, all numbers in `TILL_FULL`), drawn still by `drawerFill()`; the fades in `fillDrawer()` in `events.js`, called from `updateTill`; the landing target in `noteFly`; `drawerJiggle` and the peek in `gestures.js`. Details in `MAINTAINING.md` › The drawer's contents (Q20).
- **Decided within scope:** (1) a note heads for its compartment only once the drawer is fully open (as the prototype); part-open, it goes to the cash box. (2) The compartment gives the nod instead of the cash box. (3) In Slot mode, landing in the drawer skips the slot line. (4) A hard shut also makes the coins jump with the knock (the spec's knock line). (5) Reduce Motion keeps the 0.2 s fades but has no jiggle. (6) The cash box got a wrapper (`.cwell`) so the peek can sit under it; nothing depended on its parent. (7) Q19's "empty" check now checks the nine labels.
- **Tests:** new `test_drawerfill.py`, 72 checks (Done when, all covered). Touched files: drawer 82, till 73, notepress 93, all passing. Full suite: 1,231 of 1,231 locally. On GitHub the first run failed the known fold check in `test_smart.py`; re-run once, 1,231 of 1,231.
- **Left for later:** Q21 (the haul and the mark). The spec's "Apple-detail ideas" stay unbuilt.
**Receipt:** Q20 · Medium → Light to medium · 62 steps · 45k written · 15.1M re-read · 1 full test run

## Q21 · Quick Till: the haul and maker's mark
**Render:** 1 Nov 2026, 13:09, scope as below (with Q18–Q20) · **Build:** 4 Nov 2026, 20:20, Ivan: "Suki Q21 Build" · shipped as 2.27 · Needs: Q20 live; checked: 2.26.
For: Ivan · Builder: Claude · Repo: imperialfox/Suki. Prototype and spec as Q18. Phase 4 of 4.

**Goal:** the Easter egg inside the Easter egg.
**Agreed:**
1. **Hand over hand:** with the drawer fully open, hold it with one finger and swipe down with another, swapping fingers while one stays down. One finger never starts it.
2. **Heavy and steady:** 0.035 pt per pt of finger travel, linear, hard stop at 120 pt past open (about ten long swipes). Downward movement from any finger adds; upward counts only once one finger is left.
3. **It stays where it's left.** A one-finger give springs back to that spot; a swipe up still shuts it from any depth.
4. **"Designed by Ivan"** at the very back: plain, Caption 2 (11 pt), regular, `--fg3`, 224 pt from the tray's front; peeks on the ninth swipe, whole on the tenth. `aria-hidden`.
**Out of scope:** anything else at the back of the drawer.
**Where to look:** the drawer's gesture code, `css/app.css`, `screens.js` (the mark). Zoom blocking in `events.js` must not swallow the second pointer.
**Done when:** tests with synthetic two-finger pointers: ten 350 pt swipes reach 120 pt; it stays when let go; one finger can't start it; the mark only at the end; a swipe up shuts it; full suite passes.
**For your iPhone:** whether ten swipes feels earned or a chore; whether the mark is readable but quiet, especially in dark mode.
**Debrief:** shipped as 2.27, built in a fresh chat from this handoff. All four agreed points as written, with the prototype's haul code (its `haulStart`, `haulMove`, `haulEnd` and snap target).
- **How:** `haulDown`, `haulMove`, `haulEnd` after `drawerEnd` in `gestures.js`, numbers in `DRAWER.haul` and `DRAWER.pull`; `DR.rest` holds where an open drawer sits, and `drawerSnap(open, v, at)` springs to it. The mark is `#tillMark.tmark` in `tillDrawer()`. Details in `MAINTAINING.md` › The haul and the maker's mark (Q21).
- **Decided within scope:** (1) a tap on a hauled drawer leaves it where it is (the prototype sprang it back to plain open; that broke "it stays where it's left"). (2) A slow one-finger push up that doesn't shut it keeps where the push ended, as in the prototype. (3) Shutting forgets the haul: it reopens to plain open. (4) For 300 ms after the last finger lifts, a click on the line is ignored and a focus in either box is blurred, so the lifting fingers can't shut it or leave the cursor in the box. (5) Two fingers on a drawer still springing open count only once it's at 105 pt or more. (6) With `bottom: 224px`, the mark measures 0 of itself showing on swipe 8, about a third on swipe 9 and all on swipe 10, matching the spec with no tuning.
- **Zoom blocking:** checked, not changed. Real two-finger touches (Chromium's touch input, through `events.js`'s pinch blocker) haul it, and nothing zooms.
- **Tests:** new `test_haul.py`, 54 checks (Done when, all covered). Drawer 82 and drawerfill 72 still pass. Full suite: 1,272 of 1,277 side by side; the 5 were the known Log-sheet timing checks in `test_motion.py` and a launch timeout in `test_offline.py`, 63 of 63 and 9 of 9 on their own (Known test issues). On GitHub: the first run timed out at launch in `test_offline.py`; the one re-run passed it, 1,284 of 1,285, failing only the known `test_smart.py` fold check, its third time, so fixing it is now in the queue's ideas. Pages deployed 2.27.
- **For your iPhone:** (1) Open the drawer, hold it with one finger and swipe down with another, swapping fingers: does it move a little each swipe, and does ten feel earned or a chore? (2) Lift both fingers halfway: does it stay put? (3) At the back, is "Designed by Ivan" readable but quiet, in daylight and in dark mode? (4) Swipe up from the back: does it shut in one go, and does the next open go to plain open? (5) Does the second finger ever zoom the page or leave the cursor in the cash box?
- **Left for later:** nothing new. The till drawer is complete; the spec's "Apple-detail ideas" stay unbuilt.
**Receipt:** Q21 · Light → Light to medium · 57 steps · 45k written · 13.2M re-read · 1 full test run

## Q22 · Spending: pounds at the rate you paid
**Render:** 2 Nov 2026, 18:22, scope as below (with Q23) · **Build:** 3 Nov 2026, 17:28, Ivan: "Suki Q22 Build" · shipped as 2.22, with 2.22.1 for the day's format · Needs: 2.21 live.
For: Ivan · Builder: Claude · Repo: imperialfox/Suki. Prototype: none (skipped at Ivan's word, like Q05 and Q06). Recon: project doc `idea_rate_history_notes.md` (Milestone A, and "A rate for one day").

**Goal:** every pound figure in Suki uses the rate of the day the money was spent.
**Agreed:**
1. **Totals in pounds add each purchase at its own rate** (`rateAtPurchase`): Home's summary card, Spending's total, and anywhere else "≈ £" sums purchases. A purchase with no rate counts at today's rate, and the total says so ("2 at today's rate").
2. **A purchase dated before today gets that day's ECB rate:** the last one published before that date, so a weekend or holiday takes the weekday before, and a Monday-morning purchase in Manila gets Friday's. This covers the form, logging from a calendar day, Smart add's dates ("yesterday", "on Friday") and changing a purchase's date. Today's and future dates keep today's saved rate, as now.
3. **Where that day's rate comes from, in order:** Frankfurter (ECB) for that date, v2 then v1; then Currency API's file for that date; otherwise today's saved rate, marked "estimated" on the purchase and corrected quietly the next time there's signal. *Default if unanswered:* if Currency API's dated address can't be confirmed at build, that step is left out. Every reply is checked against `RATE_RANGE`; a bad one is ignored.
4. **His data stays safe:** a correction only adds to a purchase (the rate, its source, its day, and "estimated" while it is). Price, date and words are never touched. Older purchases aren't rewritten in bulk; only "estimated" ones are corrected. The new fields survive editing, older versions and backups.
5. **The purchase's details** show the rate behind "In pounds then": "£1 = ₱83.11 · Thu 1 Oct · ECB", with "estimated" while it is.
**Out of scope:** the rate history page and its saved history (Q23); rewriting old purchases' rates in bulk; Convert.
**Where to look:** `events.js` (`submitForm`), `smart.js` (Smart add's saves), `rate.js` (a one-day lookup beside `rateFrom`), `storage.js` (`cleanPurchase` keeps the new fields), `screens.js` (Home's summary, Spending's totals, the purchase details), `backup.js`.
**Risks:** Save must never wait for the lookup: save first, then fill in the rate. Offline must still save at once.
**Done when:** tests: totals add each purchase's own rate; purchases with no rate are counted and labelled; a back-dated purchase gets that day's rate (Friday for a weekend, and for a Monday-morning purchase in Manila); offline gives "estimated", corrected after signal returns with nothing else changed; a bad reply is ignored; Save never waits; backups keep the new fields; full suite passes. **Checks:** screenshots at 375 and 402 px, light and dark.
**For your iPhone:** log something for yesterday and check "In pounds then"; in flight mode, log one, then reconnect and check it's no longer "estimated".
**Debrief:** Built as agreed. The default didn't apply: Currency API's dated address was confirmed at build (`currency-api@YYYY-MM-DD` on jsDelivr and `YYYY-MM-DD.currency-api.pages.dev`, both answering for 31 Oct 2026; older dates, such as 1 Mar 2024, don't answer, so it's simply skipped then). Frankfurter's dated v2 address answers a weekend with Friday (checked: 31 Oct → 30 Oct, ₱85.32). Decisions within scope:
- **Which day:** the purchase's date minus one, so the ECB answers with the last rate published before that day (Sunday and Monday both get Friday's). A reply for a later day, or more than 10 days earlier, is ignored, as is one outside `RATE_RANGE`.
- **Save first:** every save stamps a rate at once (today's, marked `rateEstimated` when the date is before today), then looks up the day's rate without being waited for. It runs again at launch, on going online and on coming back to the app. Only purchases marked estimated are ever corrected, and only their rate fields change.
- **The new fields:** `rateDate`, `rateSource` and `rateEstimated`. New purchases dated today also record today's rate's day and source, so their details can show the line. Older purchases show the rate without a day or source.
- **The note:** "2 at today's rate" for purchases with no rate, and "1 estimated" for ones still waiting, under Home's total and Spending's. While a bar is picked, Spending keeps the note's line (empty if need be) so clearing the pick doesn't move the list under the finger (the full suite caught this).
- **"You paid"** on an item's page now shows each purchase in pounds at its own rate, under the goal's "every pound figure". Catalogue prices and price notes still use today's rate, since they aren't money spent.
- **Tests' rate stand-in** (`rate_route`) now answers dated requests, with `days={…}` and a `log`.
- **2.22.1:** GitHub's Chromium wrote the day as "Fri, 30 Oct", so its run failed one check that passed here. The day is now written out by hand ("Fri 30 Oct") so every browser shows the same.
Tests: `test_rates.py` (44 checks, listed in `MAINTAINING.md`). Full suite: 896 of 896 side by side, pinned Playwright 1.56 pointed at a newer Chromium, as before; GitHub's run green on 2.22.1. Screenshots at 375 and 402 px, light and dark, checked by eye.
**For your iPhone:** (1) Log something for yesterday: does "In pounds then" show yesterday's day before, with "ECB"? (2) In flight mode, log one for yesterday: does it say "estimated", and does Home's total say "1 estimated"? (3) Turn flight mode off and reopen Suki: is "estimated" gone? (4) Does Home's total in pounds stay the same from one day to the next with no new spending?
**Left for later:** nothing new.

## Q23 · Convert: rate history
**Render:** 2 Nov 2026, 18:22, scope as below (with Q22) · **Build:** 3 Nov 2026, 18:10, Ivan: "Suki Q23 Build" · shipped as 2.23 · Needs: Q22 live (its one-day rate lookup is reused); 2.22.1 was live.
For: Ivan · Builder: Claude · Repo: imperialfox/Suki. Prototype: [Suki rate history prototype](https://claude.ai/artifact/PMTmqDCE7i2cXavLkqYekA) (version 1793642745-fdc9, on prototype kit 1.0.0; prototype only, the kit isn't built into Suki). Recon, findings 3–15 and the robustness plan: project doc `idea_rate_history_notes.md`.

**Goal:** see at a glance how the pound-to-peso rate has moved, and why.
**Agreed:**
1. **A Rate history page, pushed from Convert's rate row** (the rate text becomes the door; Refresh stays). Push on iPhone upright, zoom on iPad and Mac. Home's rate card still opens Convert.
2. **As prototyped:** range pill M · 6M · Y · 5Y · All (*default:* opens on Y); the big figure with its day; "£100 buys ₱…, ₱… more than a year ago"; the year strip ("Near the high of the year", low and high with dates); "Higher means your pound buys more pesos"; the line chart following the finger, snapping to a news dot within 12 pt and opening it on release; filled dots for peso news, hollow for pound news, in grey (no category colours); the "Why it moved" card, worked out from ECB pesos and dollars per pound, hidden if either end is missing; "What happened" (four rows, then Show all) and the news sheets with "£1 that week", "What's a central bank rate?" and the source link; a footer naming the sources and when rates arrive; no forecasts.
3. **Follows Convert's swap:** "₱100 = £…" and "Higher means your pesos buy more pounds".
4. **Every gap says why:** weekends, the Manila night gap (the ECB publishes about 23:00 there), offline, first open with no signal ("Connect once to load the history"), and a saved rate from Currency API, shown as its own hollow dot with its source.
5. **Since your trip started:** a faint line at the first purchase of the latest unbroken stretch (no gap of 14 days or more) and "Since <date>: ₱… more per £1". Hidden until there's a stretch.
6. **History in four layers:** saved on the phone in IndexedDB, asking only for missing days; Frankfurter's ECB series (v2, then v1), each reply checked whole (dates in order, inside `RATE_RANGE`, no day jumping more than about 5%); a snapshot from 2016 shipped with the app and cached by the service worker (about 42 KB); and Suki's own daily record from whichever source loaded today's rate, used only where the ECB has no figure. One year loads first; older years only when All is tapped. Not in backups. Bad saved history is thrown away and reloaded. If history can't load, the page says how far it goes and Settings › Last rate check says why.
7. **News notes:** one plain file: date, side, title, a short plain explanation, and a link to the official statement (bsp.gov.ph, bankofengland.co.uk or psa.gov.ph). 2026's notes from the prototype, linked to the official statements instead of press reports. *Default if unanswered:* the three older notes (2008, 2016, 2022) go in only with a reputable source found at build; otherwise they're left out. "News checked <date>", said plainly after a month, with the news lane greyed after that date.
8. **Help** gets "What's a central bank rate?", opened from the news sheets.
9. **VoiceOver** reads the chart as a sentence ("Up 10% in a year. High ₱85.35 on 26 October."). iPad and Mac show the chart and the news side by side.
**Out of scope:** comparing two dates, your real rate against the reference, copying a summary, rate alerts, forecasts, live news, news filters, a new tab; Q22's work; the prototype kit's tools.
**Where to look:** `rate.js`, `screens.js` (scrConvert's rate row and the new page), `events.js`, `gestures.js` (the chart's scrub beats swipe back), `storage.js` (IndexedDB), `sw.js` (the snapshot), `onboard.js` (Help), `css/app.css`, a new data file each for the snapshot and the news notes, and a `tools/` script to refresh the snapshot. `MAINTAINING.md` gets a "Rate history" section, including the monthly news upkeep.
**Risks:** the scrub must win over swipe back; a redraw mustn't snap the chart; the October dots sit close together.
**Done when:** tests: each history layer failing alone and all at once; a bad reply refused whole; the split card hiding with a missing end; the snapshot loading offline from the service worker; the news file's rules (a date, a side, a title under about 60 characters, an official link, no two on the same day and side, none in the future); the trip line rule; the swap followed; scrub, snap and open; swipe back; Reduce Motion; full suite and fuzzer pass. **Checks:** screenshots at 375 and 402 px, light and dark, plus on its side, iPad and Mac.
**For your iPhone:** dragging over the news dots, especially October's; reading the chart in sun; swipe back from the page; whether "Mostly the peso" answers why.
**Debrief:** Built as agreed, in `js/history.js` with two data files (`js/ratesnap.js`, `js/news.js`) and `tools/ratesnap.py`. Defaults used: the page opens on Y; the three older news notes went in, each with a Bank of England statement (2008: the 8 Oct rate cut after Lehman; 2016: the Governor's statement the day after the referendum; 2022: the 28 Sep gilt operation after the mini-budget). Decisions within scope:
- **Jump check at 10%, not "about 5%":** the real ECB series has a 6.8% day (24 Jun 2016), which 5% would refuse. A 20% jump is still refused. Recorded in the queue's Decided.
- **News links:** BSP notes link to BSP pages that state each decision (Monetary Policy Reports, the summary of decisions; for 22 Oct the BSP's indicators sheet until that meeting's highlights are out: swap it at the next news check). The 27 Oct note links to the BSP's daily peso–dollar rates. The prototype's 16 Oct note was left out: no BSP, Bank of England or PSA record says it (and October's dots are less crowded for it).
- **Where Frankfurter is asked:** v2 `/v2/providers/ecb/rates`, then v1 `/v1/a..b`, base GBP with PHP and USD, read from Frankfurter's own docs (the build workspace can't reach it, so the replies are the tests' stand-ins). Only missing days, at most every half hour. Nothing new is fetched at launch; it tops up when the page opens, on going online and on coming back to it.
- **The snapshot:** 2,773 weekdays, 4 Jan 2016 to 30 Oct 2026, 41 KB, made from the prototype's ECB series (Frankfurter was blocked here). Refresh with `python tools/ratesnap.py` from anywhere that can reach it. It's a normal versioned file, so the service worker already keeps it offline; `sw.js` didn't need changing.
- **First open with no signal:** the snapshot always shows, with "No signal. Connect once to load the history since 30 Oct." The empty "Connect once to load the history" card is only for no history at all.
- **The trip line** also needs the newest purchase to be under 14 days old, so a trip that ended months ago doesn't count as "your trip".
- **News sheets:** the header says Peso news or Pound news and the title sits in the body, so long titles wrap instead of being cut off. iPad and Mac open them as the usual centred sheet.
- **Swipe back** draws a still copy of Convert underneath while the finger moves. The page's text can't be selected (a mouse drag on selected text cancelled the swipe).
- **Not touched:** Q22's lookup still asks Frankfurter for a back-dated purchase even when the day is in the saved history; added to the queue's ideas.
- Suki has no screen IDs yet (its own idea in the queue), so none were added.
Tests: `test_history.py` (87 checks, listed in `MAINTAINING.md`), plus Rate history in `test_layout.py` (the page and both sheets at every size), `test_offline.py` (the page with no connection) and the fuzzer's taps. Full suite: 981 of 984 side by side on the pinned Playwright 1.56 pointed at a newer Chromium; the three were timing on this small machine (two Smart add fades and one history fade check), and passed on their own; the history check was then made timing-proof. Screenshots at 375 and 402 px, light and dark, on its side, iPad and Mac, checked by eye.
**For your iPhone:** (1) On Convert, tap the rate: does Rate history slide in, and swipe back from the middle of the page? (2) Drag along the chart over October's dots: can you pick each one, and does letting go open it? (3) Read the chart outside in the sun. (4) Does "Mostly the peso" answer why without reading the news? (5) In flight mode, open it: does it still draw, and say it's offline?
**Left for later:** back-dated purchases reading the saved history (queue idea 4); Rate history's later ideas (queue idea 14).

## Q24 to Q30 · shared: decisions and defaults

From the UI consistency audit of 2.27 (Recon, 5 Nov 2026: the Suki project notes `suki_ui_consistency_audit_recon_2026-11-05.md`, page "UI consistency audit · Suki 2.27") and its Blueprint (`suki_ui_consistency_blueprint.md`, draft 1). They replace the parts kit move blueprint of 4 Nov. Built one after another in Release order, each in a fresh chat with its own receipt, because each touches `css/app.css`, `js/ui.js` or `js/motion.js`.

**Decisions** (Suki's register: the project note `suki_parts_decisions.md`). Vocal Sessions' IDs where it's the same choice, S01 onwards for Suki's own. D01 tab bar never folds · D04 gallery segmented knob · D06 rows and card doors highlight · D08 yes or no questions are alerts, a delete is an alert then Undo · D14 sheets follow the finger, no shrink · D15 strong glass sheets · D16 toasts 3 s, Undo too · D17 sheets 46 corners on iPhone · D18 the kit runs the motion · D19 top bar buttons at Suki's own top area · D20 Reduce Motion fades 100 ms · D21 the page behind follows the sheet · D22 push 33% under, 10% dim · D23 Erase all data as a three-button alert · S01 iPad and Mac sheets stay centred, `--r-form` 28 · S02 Suki's settle becomes `MOTION.land`.

**Defaults, Rendered with the items:**
1. The kit move is two items, Q27 then Q28.
2. Kit version: the newest built when Q27 starts (1.3.0 if it's out, otherwise 1.2.0), pinned unchanged. On 1.2.0, Erase all data stays a sheet as a listed difference (S03) until 1.3.0 is copied in.
3. Sticky warnings ("Couldn't save" with OK) stay Suki's own (S04).
4. Details stay sheets on iPhone and panes on iPad and Mac (S05).
5. Text buttons, Cancel and word links fade to 35% while pressed, `--press-fade` (S06).
6. The tab bar stays under a sheet's dim instead of disappearing (with the kit's sheet, Q27).
7. The trip guard: Q27 and Q28 change every pop-up and button used abroad. Each Build tags the version before it (e.g. `suki-2.30`). If one isn't shipped and checked on the phone by the evening of 6 Nov, it waits until after the trip (from 3 Dec), and the items before it stay as they are.

**Out of scope for all seven:** any change to the parts kit itself; the Till, drawer, note press and haul, the calendar, charts, price strip, Smart add fold and swipe to delete keep their own motion (they only take named values and the kit's speed and Reduce Motion); the Mac sidebar stays Suki's own; new features. **Saved data:** one new key, `suki:screenIds` (Q25, device-only, not backed up); nothing renamed.

## Q24 · Navigation: Door Rules
**Render:** 5 Nov 2026, 09:17, Ivan: "Render for 1-7" · scope as below, with every default in the shared block above · **Build:** 5 Nov 2026, 09:33, Ivan: "Suki Q24 Build" · shipped as 2.28
For: Ivan · Builder: Claude · Repo: imperialfox/Suki, from 2.27 · Needs: 2.27 live on `main`. · Effort: Light to medium.
Findings: Recon 1, 2, 4, 5, 7, 8 and the delete wording in 6.

**Goal:** every door follows one rule, so the same page moves the same way from every door of the same shape, and Back returns to the tab you were on.
**Agreed:**
1. **Settings.** On iPhone the gear pushes Settings in and Back pops it, the same push as Help and Rate history (agreed 4). On iPad it zooms like Rate history. On Mac (`MQ.wide`) Settings is a sidebar section: it switches like a tab, only Settings is lit (not Home as well), and the bar shows no Back button. Help on Mac lights only Settings.
2. **Help on iPad and Mac** zooms in and out, the same lines as Rate history in `go()`.
3. **Home's "Show all" doors** (`.tbtn` and `.row.more` under Recent, `screens.js` 282 and 285) use `ACT.toSpend` with `all`, like Total spent, so they always open All with no category, filter or picked bar.
4. **The push shows the page underneath.** Tapped pushes (Settings, Help, Rate history) draw a still copy of the page being left, as `sbUnder()` already does for Rate history's swipe back, move it 33% left and dim it 10% (D22), both on the nav spring, and the pushed page slides in over it. Back runs the same in reverse. Rate history's swipe back lets go on the nav spring instead of its own 280 ms curve, with the same 33% and 10%. Vocal Sessions' `js/zoom.js` push layer (`.zm-under`, `.zm-dim`, `PUSH_UNDER`, `PUSH_DIM`) is the model; copy the idea, not the file.
5. **A sheet opened from a sheet** keeps the dim (no fade back from nothing) and the new sheet arrives over the old one, which stays in place behind it until it's covered. Going back is unchanged (Q11). Doors: purchase › pencil and prices row, item › Log what you paid, calendar › Log a purchase on … and its purchases, Price notes › a note, Delete from a sheet.
6. **The delete message** says what goes, with no promise about backups: "Chickenjoy bucket, ₱459.00." (and "Bigas, ₱52 on 3 Nov." for a price note). Still a sheet until Q27.
7. Reduce Motion: pushes and zooms are a short fade, as now. Motion off: everything at once, as now.

**Out of scope:** the sheet's own rise and leave, alerts, toasts, presses (Q27 and Q28); the zoom's look.
**Where to look:** `go()`, `renderBar()`, `renderSide()`, `tabButtons()`, `renderSheet()`, `sheetAway()` in `js/ui.js`; `sbUnder()`, `sbEnd()` in `js/history.js`; `ACT.delPurchase`, `ACT.delObs` in `js/events.js`; `screens.js` 282 and 285. MAINTAINING › Doors (Q08), Things arrive and leave (Q11), Rate history (Q23).
**Risks:** a still copy of a long page costs a frame on older phones (Vocal Sessions' Q44 found the same; take the still before the redraw). Swipe back on Rate history must still beat the chart's scrubbing.
**Done when:** every door in the Recon's Page transitions table marked Change for this item moves as agreed on iPhone, iPad and Mac; Back from Settings, Help and Rate history lands on the tab you came from; Home's Show all always opens All with every purchase; no sheet-over-sheet frame shows an undimmed page.
**Checks:** `test_doors.py` (Show all, the gear, Mac's Settings), `test_motion.py` (sheet over sheet keeps the dim at 4×), `test_history.py` (swipe back on the nav spring), `test_layout.py` (iPad and Mac), then the full suite. Six-frame strips at ×4 of the gear, Help and Rate history, compared with the Recon's.
**For your iPhone:** 1. The gear into Settings and Back. 2. Rate history's swipe back. 3. Edit from a purchase: no flash. 4. Home's Show all after leaving Spending on Day.

**Debrief (2.28, 5 Nov 2026):**
- **How:** a push is a still copy of the page left behind (`pageStill()`, cloned from `.wrap` before the redraw, ids and actions removed) in `#under`, with the pushed `.wrap` sliding in over it; a pop puts the copy of the page being left in `#over` on top. `PUSHES` and `doorKind()` in `ui.js` hold the rule; `pushClear()` ends one at once (every `go()`, and when a swipe back starts). Swipe back reuses `PUSH_UNDER` and `PUSH_DIM` and lets go through `MOTION.animate` on `nav`. Sheet over sheet moves the old scrim into `#leaving` as `.under` (z-index 39) until the new sheet has risen, with the new scrim `.still` and transparent meanwhile, so the dim never drops or doubles (`sheetUnderKeep()`, `sheetUnderGo()`).
- **Decided within scope:** a tab tapped on a pushed page pops it, as Rate history's Convert tab already did (Settings › Home tab now pops instead of cutting). Help › Home tab stays a cut (not in the Recon's table). The price note's delete message already read "Bigas, ₱52 on 3 Nov.", so only the purchase's changed. The dim is a new token, `--push-dim` (black, both modes), because the release test allows no hex in rules.
- **Seen, left for Q27:** in the first frames of a sheet over a sheet, the two sheets show through each other, because the sheet's own rise still starts see-through. Q27 replaces the rise.
- **Tests:** `test_doors.py` (Show all ×2 after Day, Transport, a filter and a bar; the gear, Help, Rate history and their Back; the delete message; Mac's section, one lit, no Back, no movement, Help zooming; iPad's zooms), `test_motion.py` (push and pop mid-way and after, Back mid-push, Reduce Motion, sheet over sheet at 4× in light and dark plus Log what you paid and Delete), `test_history.py` (the push over Convert, Convert's 33% and 10% under the finger, letting go on the nav spring). Full suite once: 1,340 of 1,341, the one being the hex rule above, then fixed and its file re-run. Six-frame strips at ×4 of the gear, Back, Help, Rate history, Edit from a purchase and iPad's Settings, looked at against the Recon's.
- **For your iPhone:** 1. The gear into Settings and Back: Home slides a little left and darkens. 2. Rate history's swipe back, short (springs back) and long. 3. Edit from a purchase: the dim stays, no flash. 4. Home's Show all after leaving Spending on Day: every purchase.
- **Left for later:** nothing new.
- **On GitHub:** the Tests run failed only the known `test_smart.py` fold check ("the side showing is fully there"), on the first run and on its one re-run; it passes 100 of 100 locally and Q24 doesn't touch Home's Log card. Pages deployed 2.28. The fix is queued (Ideas, 5).
- **Receipt:** Q24 · Light to medium → Light to medium · 68 steps · 56k written · 16.7M re-read · 1 full test run

## Q25 · Interface: Screen IDs
**Render:** 5 Nov 2026, 09:17, Ivan: "Render for 1-7" · scope as below, with every default in the shared block above · **Build:** 5 Nov 2026, 10:42, Ivan: "Suki Q25 Build" · shipped as 2.29
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: Q24 shipped. · Effort: Light to medium.
Findings: Recon 20.

**Goal:** every screen, sheet, main part and journey has a permanent ID, as Vocal Sessions has since Q36 and Q48, so plans, tests and the kit can point at them.
**Agreed:**
1. `js/register.js`: every screen and sheet as `SK-001` onwards (name, area, where in the code, aliases, docs link, status), in the order they were first built. About 40 entries (6 tabs, Help, Rate history and about 30 sheets).
2. `data-screen` on each screen's and sheet's root; `data-name` on its main parts (buttons, cards, controls), written `SK-004 › save-button`, following Vocal Sessions' nine naming rules (MAINTAINING › Screen IDs › Naming rules there).
3. Flows: `F-01` Log a purchase on Home, `F-02` Pay at the Till and log the bill, `F-03` Look up a price and add a note, `F-04` Check Spending for a day.
4. A Settings › Accessibility switch, Show screen IDs, off by default, device-only (`suki:screenIds` is the one new key; it's a developer view, not backed up).
5. `tests/test_screens.py`: the register matches the code (every screen the code can show has an entry, every Live entry exists, every docs link points at a real heading, every main button has a name).
6. `MAINTAINING.md` › Screen IDs; the changelog gets its Screens line from this version on.

**Out of scope:** anything you'd see, apart from the switch.
**Where to look:** every `scr*()` in `js/screens.js`, `sheetHTML()` in `js/ui.js`, `js/history.js`, `js/onboard.js`, `js/smart.js`. Vocal Sessions' `js/register.js` and `tests/test_screens.py` as the model.
**Risks:** none for you; a long list to get right. `suki:screenIds` gets its row in `MAINTAINING.md` › Where data lives.
**Done when:** the register test passes and every door in the Recon's table can be named by ID.
**Checks:** quick tests while building, the full suite once.
**For your iPhone:** 1. Turn on Show screen IDs and see one on Home and in a sheet.

**Debrief (2.29, 5 Nov 2026):**
- **How:** `js/register.js` (`REGISTER`, loaded first) holds 31 screens, SK-001 to SK-031, numbered in the order the changelog shows them first built: the 6 tabs, Help and Rate history, 20 sheets and 3 overlays (the toast, the tip, the launch screen). The handoff guessed about 40; the code has 18 kinds of sheet, and the one `confirm` sheet asks three questions, so each got its own ID (`sheet:confirm/<action>`: SK-011 delete a purchase, SK-012 delete a price note, SK-022 clear recovered data), ready to become separate alerts at Q27. `SCR` in `ui.js` (Vocal Sessions' model) stamps `data-screen` and `data-name` after `render()` and `renderSheet()`, and `SCR.mark()` does the toast, tip and launch screen. Flows F-01 to F-04 as agreed.
- **Decided within scope:** the register is `REGISTER`, because `SCREENS` already names the tab drawing functions. Every action in the code has a name (Vocal Sessions' Q48 level, not only the main buttons), since the test is what makes "every main button" checkable. A `MutationObserver` on `#app` and `#layer` names parts drawn in place without a redraw (Search's results, the Till's change, Smart add's preview), once per batch. Rule 2 gains four Suki kind words: `banner`, `chart`, `drawer`, `layer`. Settings' Last backed up row got `id="lastBackupRow"`, as it shares Export a backup's action. A push's still copy drops its `data-screen`. The switch sits under its own Screen IDs heading in Accessibility; the label is `#scrid`, 11 px grey on strong glass under the bar's right end.
- **Screens:** SK-019 (the switch). Every screen gained `data-screen` and `data-name` attributes, with nothing you'd see.
- **Tests:** `test_screens.py` (65 checks, listed in `MAINTAINING.md` › Tests). Full suite once: 1,405 of 1,406, the one being the known `test_smart.py` fold check (Known test issues, queue idea 5); `test_smart.py` then passed 100 of 100 on its own.
- **Every door in the Recon's table can be named:** Home SK-001, Till SK-002, Search SK-003, Spending SK-004, Convert SK-005, Settings SK-006, Purchase SK-007, Log sheet SK-008, Item SK-009, Price notes SK-010, the delete confirmation SK-011, Erase SK-013, Export a backup SK-014, Calendar SK-018, Accessibility SK-019, Add to Home Screen SK-023, Help SK-025, the toast SK-016, Rate history SK-029, News SK-030.
- **For your iPhone:** 1. Settings › Accessibility › Show screen IDs on: SK-001 under the gear on Home, and SK-001 · SK-007 with a purchase open.
- **Left for later:** nothing new.
- **Receipt:** Q25 · Light to medium → Light to medium · 84 steps · 67k written · 24.4M re-read · 1 full test run

## Q26 · Interface: Value Set and Test
**Render:** 5 Nov 2026, 09:17, Ivan: "Render for 1-7" · scope as below, with every default in the shared block above · **Build:** 5 Nov 2026, 14:24, Ivan: "Suki Q26 Build" · shipped as 2.30
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: Q25 shipped. · Effort: Light to medium.
Findings: Recon 18, 19, 22, part of 21.

**Goal:** every corner, press, curve and duration has a name from the kit's set, and a test stops new hand-written ones, as Vocal Sessions has since Q40.
**Agreed:**
1. A named value block at the top of `css/app.css`, using the kit's names (`--r-small` … `--r-sheet`, `--press`, `--press-row`, `--ease-*`, `--dur-*`, the three shadows) set to the kit's numbers, plus Suki's own: `--r-form` 28 (S01), `--press-fade` 0.35 (S06), and names for the Till's and the drawer's values where they're in CSS.
2. Every hand-written value that matches a name is replaced by it (no visible change). The ones that don't (about 36 corners, 9 curves, 13 durations, most shadows) go on the test's known list with a reason. The list can only shrink.
3. Every stylesheet duration follows the speed setting (`calc(… * var(--mspeed))` now, the kit's `--pk-speed` from Q27), so Slow motion slows the dim, the iPad sheet and the toast fade too, and motion off stops them.
4. `MOTION.EASE` (pop, knob, out) in `js/motion.js`, matching the CSS names.
5. `tests/test_values.py` checks the stylesheet **and** times and easings in `js/` (cubic-beziers, keyword easings, hard-set durations), each with its own known list. Vocal Sessions had to add the `js/` half later; Suki starts with it.
6. Retire the tab bar's padding transition and every `.glass` `max-width` and `height` transition (leftovers from a folding tab bar Suki never had).
7. `MAINTAINING.md` › Value set.

**Out of scope:** changing any value you'd notice; Reduce Motion lengths (they move to 100 ms with the kit in Q27).
**Where to look:** `css/app.css` (all), `js/motion.js`, the `js/` files the inventory lists (tools note `inventory.py`). Vocal Sessions' `tests/test_values.py` as the model.
**Risks:** a replaced value that looked the same but wasn't (a curve close to a name). Screenshots before and after, side by side.
**Done when:** the value test passes with its known lists written down with reasons; screenshots of every tab and three sheets look the same as 2.27's (or Q25's).
**Checks:** `test_values.py`, the full suite, the screenshots.
**For your iPhone:** 1. Turn on Slow motion and open a sheet: the dim fades slowly too.

**Debrief (2.30, 5 Nov 2026):**
- **How:** the set sits at the top of `css/app.css`'s `:root`, before the colours: the kit 1.2.0 defaults block's corners, presses, fixed curves, fixed durations and three shadows (same names, same numbers; its menu-only `lift-row`, `recede` and `morph` left out, as Suki has no menus), then Suki's own `--r-form` 28, `--press-fade` 0.35, `--r-till` 12 and `--r-cup` 85%. A one-off script swapped 59 declarations for their names (10 → `--r-small`, 20 → `--r-card`, 0.93 → `--press`, `cubic-bezier(0.3, 1.7, 0.45, 1)` → `--ease-pop`, 0.2 s → `--dur-fade` and so on) and wrapped every stylesheet duration that isn't a spring in `calc(… * var(--mspeed, 1))`. `MOTION.EASE` (pop, knob, out) is in `js/motion.js`; `MOTION.animate`'s default and the Smart add fold's new rows use `EASE.out` (the same curve). The tab bar's padding transition and its buttons' `max-width` and `height` transitions are gone.
- **Decided within scope:** (1) `--mspeed` is now the speed itself under Reduce Motion too (it was 0), so Reduce Motion's fades keep their 0.2 s at speed 1 and slow with Slow motion, instead of vanishing; only the page behind a sheet read it before, and Reduce Motion's blanket rule overrides that, so nothing changes at normal speed. (2) A raw value took a name by meaning as well as number: the 0.5 s press settle stays raw (the kit has no press settle; its springs replace it at Q28), the page behind's 0.45 s isn't the squish, the sheet's 34 isn't an alert (it goes to `--r-sheet` 46 at Q27), and the page behind's 28 isn't a form sheet. (3) Shadows are enforced with their own list (the handoff's "most shadows"); rings drawn with `box-shadow` (no offset, no blur) are outlines and exempt. (4) In code, a hard-set duration is a number after `duration:` or `ms:`; named constants (`PRESS`, `FLIGHT`, `DRAWER`, `FILL`) pass. (5) Delays stay exempt, as in Vocal Sessions (Suki has none in its stylesheet).
- **The lists:** `KNOWN` 16 corners, 1 press, 13 easings, 23 durations; `KNOWN_SHADOWS` 19; `KNOWN_JS` 5 curves, 21 keyword easings, 15 durations. Named uses: 20 corners, 4 presses, 13 easings, 23 durations.
- **Screens:** none.
- **Tests:** `test_values.py` (29 checks, in `MAINTAINING.md` › Tests). Full suite once: 1,434 of 1,435, the one being the known `test_smart.py` fold check (Known test issues, a seventh time; queue idea 5); `test_smart.py` then passed 100 of 100 on its own. Screenshots of every tab, Help, Rate history and four sheets and the toast at 402 px (and Home, Spending, Settings and a sheet on iPad), light and dark, against 2.29: the same, pixel for pixel, apart from Settings' Storage used figure (the bigger stylesheet).
- **For your iPhone:** 1. Turn on Slow motion and open a sheet: the dim fades in slowly too. 2. Close it: the page grows back as before.
- **Left for later:** nothing new. `--mspeed` becomes the kit's `--pk-speed` at Q27, and the lists shrink with Q27 and Q28.
- **Receipt:** Q26 · Light to medium → Light to medium · 62 steps · 60k written · 17.8M re-read · 1 full test run

## Q27 · Interface: Parts Kit Pop-ups
**Render:** 5 Nov 2026, 09:17, Ivan: "Render for 1-7" · scope as below, with every default in the shared block above · **Build:** 5 Nov 2026, 15:07, Ivan: "Suki Q27 Build" · shipped as 2.31, with 2.31.1
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: Q26 shipped; the parts kit version settled (shared default 2). · Effort: Medium.
Findings: Recon 3, 6, 10, 11, 12, 14, 21.

**Goal:** Suki loads the parts kit, the kit runs the motion, and every sheet, alert and toast is the kit's.
**Agreed:**
1. **Add the kit.** `css/parts-kit.css` and `js/parts-kit.js` pinned unchanged, its README, changelog, licence and checksums in `tools/parts-kit/`, loaded before `css/app.css` and before `js/motion.js` (`index.html`), cached by `sw.js`. `js/parts.settings.js` with one line per decision in the table above, each with its ID. Before the first change, tag the version before it.
2. **The kit runs the motion (D18).** `js/motion.js` keeps only Suki's helpers (`animate`, `spring`, `stagger`, `land`, `leave`, `fold`, `iosSpring`, `project`, `rubber`, `blur`) and reads springs, speed and Reduce Motion from `Parts.motion`. `MOTION.settle` becomes `MOTION.land` everywhere (S02). Settings › Accessibility still saves `suki:motion` and `suki:reduceMotion` on the device and hands them to the kit at start-up. Reduce Motion fades are the kit's 100 ms (D20): the blanket `!important` rule goes, and the 150, 180, 200 and 220 ms fades in `motion.js`, `gestures.js` and `events.js` read `--dur-reduced`.
3. **Sheets (kit part 41).** `renderSheet()` still decides which sheet is open and draws its content; the kit's sheet hosts it (as Vocal Sessions' `HOST` in `js/ui.js`): it rises from the bottom on the sheet spring, leaves in 350 ms speeding up, drags from its header or from its content at the top, closes on a flick past 700 pt/s, has 46 corners (D17), strong glass (D15), no shrink (D14), and stacks over a sheet underneath. The page behind follows it (D21). The tab bar stays under the dim (shared default 6). The welcome card stays locked. On iPad and Mac the centred sheet stays Suki's own (S01), named with `--r-form`, `--dur-appear` and `--dur-close`.
4. **Alerts (kit part 48, D08).** Delete purchase, delete price note, clear recovered data, Put back and Restore become alerts with Cancel and a red action, then Undo where there is one. Erase all data becomes the three-button alert (D23) on kit 1.3.0, or stays a sheet as S03 on 1.2.0. The handoff lists each before changing it.
5. **Toasts (kit part 49, D16).** Every `toast()` call is the kit's: in over 500 ms, out over 350 ms, 3 s with or without Undo. Sticky warnings stay Suki's own (S04).
6. `tests/test_parts.py`: the pinned copy and checksums, the settings and their IDs, the kit running the motion (speed, slow motion, forced Reduce Motion, a reload), `Parts.differences()` against Suki's list, every alert still doing what it did, toasts 3 s with Undo, sheets (46 corners, a flick, a pull from the content, stacking). `MAINTAINING.md` › Parts kit; `tools/parts-kit/REPLACED.md` lists every value and part this item dropped.

**Out of scope:** buttons, rows, controls and bars (Q28); the push (Q24); the Till and drawer, apart from reading speed and Reduce Motion from the kit.
**Where to look:** `index.html`, `sw.js`, `js/motion.js`, `js/ui.js` (sheets, toasts, `confirmBody`), `js/gestures.js` (sheet drag), `js/events.js` (every `openSheet('confirm'…)`, `toast(`), `js/backup.js`, `js/onboard.js`, `css/app.css` (old sheet and toast rules out). Vocal Sessions' MAINTAINING › Parts kit and its Q41 handoff as the model.
**Risks:** this changes every pop-up you'll use abroad (the trip guard). The Q11 tests on sheets leaving and rows are rewritten, not just re-run. The Till and drawer tests must pass unchanged.
**Done when:** the kit copy matches its checksums; the settings load with no problems; speed 0, Slow motion and forced Reduce Motion reach every part and survive a reload; every confirmation is an alert (or listed as S03) and does what it did; toasts stay 3 s and Undo works; every iPhone sheet has 46 corners, closes on a flick and stacks; `Parts.differences()` lists only Suki's IDs; the value test's known list only shrinks; the Till, drawer, haul and Smart add tests pass unchanged; the full suite passes at 375, 390 and 402 wide, on its side, iPad and Mac, locally and on GitHub.
**Checks:** quick tests per step, the full suite once, a backup export and import round trip, screenshots of every tab and four sheets in light and dark beside 2.27's, strips of a sheet opening and closing at ×4.
**For your iPhone:** 1. Delete a purchase: the alert, then Undo. 2. Open a sheet and flick it shut; drag one down from its content. 3. Edit from a purchase: the second sheet rises over the first. 4. Turn on Reduce Motion: quick fades. 5. The Till and drawer feel the same.

**Debrief (2.31, 5 Nov 2026):**
- **How:** kit 1.2.0 (1.3.0 isn't built, shared default 2), tagged `suki-2.30` before the first change. `css/parts-kit.css` and `js/parts-kit.js` pinned unchanged (checksums match), `tools/parts-kit/` with its README, changelog, licence, checksums and `REPLACED.md`; `js/parts.settings.js` has a line for every decision in the shared block (D01 … D23, S01 … S06), with `root: '#layer'`. `js/motion.js` keeps Suki's helpers and reads springs, speed and Reduce Motion from `Parts.motion` (`--mspeed` became `--pk-speed`); `MOTION.settle` is `MOTION.land`. `renderSheet()` works out the sheets on screen from `U.stack` and `U.sheet`; on iPhone `HOST` (ui.js) shows each in the kit's sheet, and they stack; on iPad and Mac `ownSheets()` keeps Suki's centred sheet in `#own` (S01, `--dur-appear`, `--dur-close`, `--r-form`). `ALERTS` (`confirm`, `putback`, `restore`) are the kit's alert everywhere, the action firing Suki's own button. `toast()` is `Parts.toast`, the sticky warning Suki's own. Details: MAINTAINING › Parts kit.
- **The confirmations, as listed before changing them:** SK-011 Delete this purchase? (from Spending's swipe and the purchase sheet), SK-012 Delete this price note? (from the item sheet and Price notes), SK-022 Clear recovered data? (over Recovered data), SK-021 Put back what was here? (Settings), SK-015 Restore this backup? (after picking a file). All five are alerts now, kind `Alert` in the register; Erase all data (SK-013) stays a sheet (S03).
- **Decided within scope:** (1) Reduce Motion's stylesheet rule kept its fades-only guard at the kit's 100 ms rather than going whole: taken away, presses and pages would have slid under Reduce Motion, which D20 is against. Its own forced 0.2 s is gone. (2) Restore's comparison table can't sit in an alert, so its message says it in words ("This device has 4 purchases, 2 price notes and a saved rate; the backup has …"). (3) A sheet under another, and one leaving, loses `.sheet` and is `inert` (`.sk-covered`), so code and tests that look for `.sheet` find the top one; a leaving sheet, alert or dim lets taps through (Q11). (4) When a restore or put back can't keep its safety copy, the alert closes before the warning (`safetyFailed()`), since an alert can't stay open behind it. (5) The Smart add fold's slow-frames crossfade uses the same 100 ms as Reduce Motion (it was 150 and 200 ms). (6) A toast sits above a sheet or alert opened after it (`z-index: 2`), as before. (7) The register's shared `confirm-button`, `cancel-button`, `dim-layer` and `grabber` also name the kit's parts.
- **Found in the kit:** with 1.2.0 a sheet that fits its content (every Suki sheet) is measured in place before it rises, so it simply appears; sheets with stops rise. `HOST.rise()` starts it again from below on the kit's own transition until a kit version fixes it (queue idea 15). Vocal Sessions has the same.
- **Screens:** SK-007 to SK-016, SK-018 to SK-024, SK-027, SK-028, SK-030, SK-031 (every sheet, the five alerts and the toast).
- **Tests:** new `test_parts.py` (80 checks); `test_motion.py`'s Q11 and Q24 sheet checks rewritten for the kit; the alert and sheet selectors in eight other files moved to the kit's; `test_values.py` on `--pk-speed` and the kit's springs; the known lists shrank (corners 16 → 15, easings 13 → 11, durations 23 → 18; in code curves 5 → 3, durations 15 → 11). The Till, drawer, haul and Smart add tests passed unchanged. Full suite once: 1,513 of 1,514, the one `test_offline.py` timing out at launch side by side (Known test issues, as Q21); it passed 9 of 9 on its own. Screenshots of every tab against 2.30: the same apart from Settings' version line; four sheets light and dark side by side; a strip of a sheet opening and closing at × 4.
- **For your iPhone:** 1. Delete a purchase: the alert, then Undo. 2. Open a sheet and flick it shut; drag one down from its content. 3. Edit from a purchase: the second sheet rises over the first. 4. Turn on Reduce Motion: quick fades. 5. The Till and drawer feel the same. Also worth a look: a sheet with the phone on its side (it's shorter now, the kit leaves 90 pt above it).
- **2.31.1:** GitHub's run of 2.31 failed one random-tap seed: the welcome card, opened from Help on a short screen (iPhone SE or on its side), is taller than the screen, so Continue sat below the edge. That was so in 2.30 too, but the kit's sheet takes a finger at the top of its content for dragging, and the welcome card can't be dragged, so it couldn't be scrolled either. Its content now scrolls the usual way (`touch-action: pan-y` on a locked sheet's body), and the random taps scroll a tall sheet before looking for something to tap.
- **Way back:** the version before Q27 is commit `9246418` (2.30). The tag `suki-2.30` was made but couldn't be pushed from Claude's workspace (as with Vocal Sessions' tags).
- **GitHub:** 2.31's run failed the random-tap seed above; 2.31.1's run passed 1,523 of 1,523, but was marked failed because GitHub couldn't take the screenshots upload (its artifact service answered with a web page). Pages published both.
- **Left for later:** queue idea 15 (the kit's rise fix). Q28 brings the buttons, rows, controls and bars.
- **Receipt:** Q27 · Medium → Medium · 203 steps · 173k written · 84.8M re-read · 1 full test run

## Q28 · Interface: Parts Kit Controls and Presses
**Render:** 5 Nov 2026, 09:17, Ivan: "Render for 1-7" · scope as below, with every default in the shared block above · **Build:** 5 Nov 2026, 18:40, Ivan: "Suki Q28 Build" · shipped as 2.32
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: Q27 shipped. · Effort: Medium.
Findings: Recon 9, 13, 15.

**Goal:** Suki's buttons, rows, controls and bars are the kit's, so pressing anything feels the same as in Vocal Sessions.
**Agreed:**
1. **Glass buttons (kit part 12):** the top bar circles, the sheet ✕ and pencil, the calendar arrows, swap, and the glass capsules (`.btn.glass`) grow 17 pt and light up, with the kit's press and release springs. Lift them above their neighbours; nothing may cut them off.
2. **Solid capsules (part 14):** Save purchase, Log this bill and the red ones shrink to `--press` and come back on the release spring.
3. **Rows and card doors (part 35, D06):** every row, Home's two figures and the rate card highlight while pressed; none shrinks.
4. **Chips (part 18).** **Segmented controls (part 23, D04):** the four (Spending's period, Rate history's range, Reduce motion, Note animation) take the gallery's knob, draggable, no squish. **Switches (part 21):** Slow motion and Show tips.
5. **Tab bar (parts 4 and 15, D01):** the kit's tab bar, its highlight sliding between tabs, buttons that only light up; on its side, the compact bar as now. **Top bar (parts 2 and 51):** the kit's soft edge, buttons at Suki's top area (D19). iPad's top tabs follow the tab bar.
6. The Till's notes and Exact keep their own press and tilt (Q18). The Mac sidebar stays Suki's own.
7. `test_parts.py` grows to the controls, rows and bars; `tools/parts-kit/REPLACED.md` and `MAINTAINING.md` › Parts kit updated.

**Out of scope:** tap areas and text-button presses (Q29).
**Where to look:** `css/app.css` (the press rules at 1369 to 1393, 799, 840, `.segc`, `.sw-ui`, `.tabbar`, `.toptabs`, `.bar`), `renderBar()`, `renderDock()`, `tabButtons()` in `js/ui.js`, `squish()` and the segment actions in `js/events.js`, `js/history.js` (range), `js/onboard.js` (Show tips).
**Risks:** a grown button clipped by a sheet's or card's edge (Vocal Sessions found several); a segmented drag fighting a scroll.
**Done when:** every family in the Recon's Buttons table marked Change for this item presses the kit's way; `Parts.differences()` lists only Suki's IDs; the value test's known list only shrinks; the full suite passes as in Q27.
**Checks:** as Q27, plus strips of a glass circle and a row pressed at ×4.
**For your iPhone:** 1. Press the gear and a sheet's ✕: they swell and light. 2. Press and hold a purchase row: it highlights. 3. Drag the knob on Spending's period control. 4. Switch tabs: the highlight slides.

**Debrief (2.32, 5 Nov 2026):**
- **How:** glass buttons (`.circ.glass`, `.btn.glass`, swap) carry the kit's `.pk-press`; their soft highlight moved from `.glass::after` into the background (`.glass.pk-press`) so the kit's light can use `::after`, and they look the same at rest. Solid capsules carry `.pk-press-solid`. Rows highlight with `--pk-row-press` by CSS `:active` (as Vocal Sessions), since the kit's `.pk-row` class would bring its own row styles. The four segmented controls are drawn by `segHTML()`, picked with `segPick()`; the tab bar and iPad's top tabs are `.pk-tabbar`; a tap's click reaches its button and a drag clicks where the knob settles (Vocal Sessions' bridge). `keepBars()` starts a redrawn knob or highlight where the old one was on screen, so it slides on. Switches keep Suki's checkbox (focus, `data-a`) with the kit's `.pk-switch` beside it. Details: MAINTAINING › Parts kit.
- **Decided within scope:** (1) Show screen IDs is the kit's switch too (the same part as Slow motion and Show tips). (2) Chips keep Suki's ink for the picked one, not the kit's accent, so they look the same at rest (queue idea 16). (3) The soft edge is the kit's text-heavy kind and reaches 20 pt below the bar as Suki's did: with the plain kind ending at the bar, the compact title sat over almost clear edge and was hard to read over a list. (4) Tabs are equal, as the kit's highlight needs: on its side and on iPad they're as wide as the widest, so the side bar may now be up to 640 pt. (5) The calendar's head got 6 pt of room above, so its arrows aren't cut off by the sheet's scrolling content when they grow. (6) Home's two figures highlight 8 pt round them, with margins taking that room back; the rate card lays the row press colour over its own colours.
- **Screens:** SK-001 to SK-010, SK-013, SK-014, SK-018 to SK-020, SK-023 to SK-025, SK-027 to SK-031 (the tab bar and top bar on every tab, every sheet's ✕, and the controls).
- **Tests:** `test_parts.py` grew three parts (`presses`, `controls`, `bars`: 47 checks); three tests read the knob's `--pk-i`; `test_values.py`'s known lists shrank (presses 1 → 0, durations 18 → 12, shadows 19 → 17, in code keywords 21 → 20 and durations 11 → 10), the speed check now finds 33 durations, and the tab bar check reads the kit's. Full suite once: 1,570 of 1,570. Screenshots of every tab and two sheets, light and dark, on its side and iPad, against 2.31.1: the same apart from the tab bar's highlight, the segmented knob, the switches and the edge.
- **For your iPhone:** 1. Press the gear and a sheet's ✕: they swell and light. 2. Press and hold a purchase row: it highlights. 3. Drag the knob on Spending's period control. 4. Switch tabs: the highlight slides. Also worth a look: the top bar's fade over a long list, now without the blur.
- **Way back:** the version before Q28 is commit `e060624` (2.31.1); the tag `suki-2.31.1` couldn't be pushed from Claude's workspace.
- **GitHub:** 1,570 of 1,570; Pages published 2.32.
- **Left for later:** queue idea 16 (chips' picked colour). Q29's tap areas can't use `::after` on glass buttons any more (MAINTAINING › Parts kit).
- **Receipt:** Q28 · Medium → Medium · 133 steps · 107k written · 44.3M re-read · 1 full test run

## Q29 · Interface: Presses and Tap Areas
**Render:** 5 Nov 2026, 09:17, Ivan: "Render for 1-7" · scope as below, with every default in the shared block above · **Build:** 5 Nov 2026, 19:42, Ivan: "Suki Q29 Build" · shipped as 2.33
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: Q28 shipped. · Effort: Light.
Findings: Recon 16, 17.

**Goal:** everything you can tap is at least 44 pt to the finger and answers when pressed.
**Agreed:**
1. A 44 pt tap area (an invisible `::after`, never a bigger button) round the sheet ✕ and pencil, the calendar arrows and days, Search's clear, chips, segments, "Show all", an item's "Add", Smart add's pill and word links. Neighbours' tap areas never overlap.
2. Text buttons, Cancel, word links and the bin and forget buttons fade to `--press-fade` while pressed (S06). Calendar days and Mac sidebar items highlight like rows.
3. A test: every button on every screen in the register has a tap area of at least 44 × 44 pt, or is on a known list with a reason (the Till's drawer handle, on purpose).

**Out of scope:** changing any button's look at rest.
**Where to look:** the Recon's census (tools note `census.py`), `css/app.css`.
**Done when:** the tap-area test passes at 375 and 402 wide; nothing moves at rest (screenshots).
**Checks:** the new test, the full suite.
**For your iPhone:** 1. Tap the sheet ✕ near its edge. 2. Press "Show all" and see it fade.

**Debrief (2.33, 5 Nov 2026):**
- **How:** an invisible `::after` at least 44 pt each way, centred, on `.tbtn`, `.tlink`, `.textlink`, `.link`, `.chip`, `.segc button`, `.sidepill`, `.dateline` and `.cday`. The glass circles (✕, pencil, calendar arrows) have both pseudo-elements taken (kit light, rim), so they carry a child `<span class="hit">` the same size; no button got bigger. Text families fade to `--press-fade` at once and come back over `--dur-fade`; calendar days lay the row press colour under the number (multiply, as the rate card); the Mac sidebar highlights like a row. Details: MAINTAINING › Parts kit › Tap areas and Text presses.
- **Decided within scope:** (1) The goal is "everything you can tap", so the test counts every button on every screen, and the census found a few small ones beyond the list in Agreed 1: Accessibility's two option controls, Rate history's range, Home's date line and the item sheet's DA report link. They got the same tap area. (2) Where something tappable sits right under a button (Show all and Add over their first row, the Smart add pill over the Log card, Search's chips over Price notes) the area reaches up instead of overlapping it; the Siri sheet's "Smart add" link, on the top line of a label that clips, reaches down. (3) The scrolling chip rows got 6 pt of room above inside the scroller (margins take it back, so nothing moves). (4) More details, Spending's period label, the DA report link, the "Edit in the form" and "Words Suki has learned" links and the Smart add pill fade too: they are text buttons that gave no feedback (finding 17). (5) The test measures how far a tap still lands on the button from its middle, up, down, left and right, rather than a fixed square: a square fails every round 44 pt button, as taps don't land in rounded corners. Text boxes are counted too, so no tap area steals a field's taps. (6) Home's date line and title open the same calendar, so they count as one door where their areas meet.
- **Screens:** SK-001 to SK-010, SK-013, SK-014, SK-018 to SK-020, SK-023, SK-025, SK-027 to SK-031 (the Mac sidebar is on every tab).
- **Tests:** new `test_taps.py` (17 checks): 44 × 44 at 375 and 402 wide with only the drawer handle known, the presses, screenshots. Before and after: every screen and sheet at 375, 402 light and dark and 1440, against 2.32: no size or position changed; differences are a clock tick on Put back, a faint edge on the calendar's picked day and text anti-aliasing of a few levels. Full suite once: 1,574 of 1,579 side by side, the five known small-machine timings (MAINTAINING › Known test issues), which passed 286 of 286 one at a time.
- **For your iPhone:** 1. Tap a sheet's ✕ just outside its circle: it closes. 2. Press and hold "Show all" on Home: it fades, and comes back when you let go. 3. Tap a chip on Search just above it. 4. Hold a calendar day: it greys.
- **Way back:** the version before Q29 is commit `05f8132` (2.32).
- **GitHub:** 1,587 of 1,587; Pages published 2.33.
- **Left for later:** a press for the kit's text button, so this fade can move into the kit (kit request, as the Recon said).
- **Receipt:** Q29 · Light → Light to medium · 79 steps · 70k written · 21.8M re-read · 1 full test run

## Q30 · Interface: Element Sheet
**Render:** 5 Nov 2026, 09:17, Ivan: "Render for 1-7" · scope as below, with every default in the shared block above · **Build:** 12 Nov 2026, 04:23 (Manila), Ivan: "Built Q30 now", overriding the trip rule's "from 3 Dec" for Q30 only · shipped as 2.41 (the version before it is commit `8e82592`, 2.40)
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: Q28 shipped (Q29 if it's in). · Effort: Medium.
Findings: Recon 20 (the element sheet).

**Goal:** one sheet lists every element in Suki with its kit part, spring, duration, corner, press and status, built from the code, as Vocal Sessions' Q55 does.
**Agreed:**
1. A script builds `reference/elements.md` from the register, the value set and `js/parts.settings.js`: one row per element with screen ID, part name, kit part (or Suki's own), spring, duration, corner, press, status (In use, Phasing out, Retired) and decision ID.
2. A test fails when an element has no row, no kit part and no reason, or uses a retired value.
3. `MAINTAINING.md` › Element sheet. Follow Vocal Sessions' Q55 handoff for the columns, so the two apps' sheets read the same.

**Out of scope:** a visual gallery page (later, if wanted).
**Done when:** the sheet builds with no gaps and its test passes.
**Checks:** the new test, the full suite once.
**For your iPhone:** nothing to check; it's a reference file.
**Order:** moved behind Q31 to Q38 by the 6 Nov Render (cross-audit order); from 3 Dec.

**Debrief (2.41):** No defaults needed. Ivan overrode the trip rule (shared default 1, "Q30 waits until 3 Dec") for Q30 only, as it changes no screen; Q39 and Q40 still wait. `tools/reference/elements.py` is a port of Vocal Sessions' Q55 script: it reads `REGISTER` and `js/parts.settings.js`, opens the app headless (sample data, motion off, clock fixed at 4 Nov 2026 12:00), reads every named part on every tab and screen, every sheet and alert in `test_screens.py`'s `SHEETS`, a toast and the sticky warning (iPhone), then iPad and Mac for parts the iPhone didn't show, and maps each value back to its name. Columns as Vocal Sessions' (Name, Found by, Kit part, Press, Corner, Motion, Reason, Status) plus Decision; Agreed 1's "spring" and "duration" are the one Motion column, as Q55's (decided within scope, RENDER_QUEUE › Decided). Suki has no `KITPRESS`, so a press is a kit class in the markup or one of `app.css`'s `:active` rules by what it uses (row press D06, text fade S06, the Till's notes' shrink, an own fill). Decisions come from four small maps in the script; the whole-app ones are in the sheet's Decisions section. Retired values (`RETIRED`) from `tools/parts-kit/REPLACED.md` and the value set. 105 of 141 parts read; 36 not reached, listed. 10 reasons for Suki's own parts. Screens: none. Saved data: none. Tests: `test_screens.py` › `reference` (13 checks: the sheet up to date, at least 100 read, kit part or reason, every named element in the register, no retired value, decisions, and the guard caught each on copies). Full suite side by side 1,825 of 1,829 locally; the four misses were the known launch timeout in `test_offline.py`, a `test_drawer.py` flick (both passed alone, 91 of 91) and random taps seed 13 (ideas list 21, a third time; passed alone). Playwright 1.56.0 with the workspace's Chromium. Left for later: reaching the 36 parts (Smart add's preview, cleared states, the Till's Clear); the tag `suki-2.40` couldn't be pushed, so the version before is the commit above. GitHub's run of `d084c80` sat queued for over 30 minutes and its Pages build failed to start (GitHub's side: its API also answered 502); this receipt's push starts Pages again. Receipt: Q30 · Medium → Light to medium · 65 steps · 51k written · 17.3M re-read · 1 full test run.

## Q31 · Data: Never Save Before Loading
**Render:** 6 Nov 2026, 10:46, Ivan: "Render", then "Phases 0 to 5" · scope as below, with every default in the shared block above · **Build:** 6 Nov 2026, 10:55, Ivan: "Suki Q31 Build" · shipped as 2.34
For: Ivan · Builder: Claude · Repo: imperialfox/Suki, from 2.33 · Needs: 2.33 live on `main`. · Effort: Light.
Findings: M01 (F1). Phase 0.

**Goal:** no save can replace the stored list before Suki has read it.
**Agreed:**
1. `save()` in `js/storage.js` writes nothing until `loadData()` has finished. A purchase logged before then is held and added to the loaded list, then saved. *Default if unanswered:* hold and add, not refuse.
2. While data is still loading after the launch screen, Home shows a loading line, not its empty state.
3. When the data lands, the open tab redraws (`boot()` in `js/boot.js` no longer leaves Home as first drawn after `BOOT.CAP`).
4. The audit's slow-storage test becomes permanent.
**Out of scope:** two windows (Q33); the backup reminder.
**Touches:** `js/boot.js`, `js/storage.js`, Home's empty state in `js/screens.js`, a new test.
**Done when:** with reads delayed 4 s, 4 saved purchases plus 1 logged during the delay are 5 after a reload; Home never shows the empty state while loading; the full suite passes.
**Checks:** the new test, the full suite once.
**For your iPhone:** restart the phone, turn on flight mode, open Suki: purchases show straight away. Log one, swipe Suki away, reopen: it's there.
**Debrief (2.34):** `save()` holds its keys until the first `loadData()` finishes (`READY`), then answers once the real save is done. Default used: hold and add, not refuse. Records added meanwhile (purchases, price notes, learned words, by id) and a newer rate join the loaded data (`adoptEarly`), then the held keys are saved once. Also within scope: a pull to refresh during a slow start keeps held records; a failed load keeps saves held (pull to refresh retries); `keepSafetyCopy()` refuses while loading, so Restore and Erase change nothing. Home (SK-001) shows "Loading your purchases…" on its card and in Recent; `dataLanded()` in `boot.js` redraws the open tab, waiting under a sheet or a box being typed in. Tests: new `test_slowstart.py` (21 checks), which reproduces the audit's loss on 2.33 (4 purchases became 1) and passes on 2.34 (5); full suite 1,605 of 1,605 locally. GitHub's first run failed one of the new checks: its slower machine ran out the 4 s before the check, so the test now also holds the reads until it releases them (fixed in this build, tests only); then three parallel local runs and GitHub passed. Receipt: Q31 · Light → Light to medium · 53 steps · 42k written · 11.8M re-read · 1 full test run. Screens: SK-001. Left for later: during the same few seconds the rate card shows its no-rate line ("Get today's rate on Convert") until the data lands; Q33's error notice could cover a failed load.

## Q32 · Tests: Safari Engine and a Steady Suite
**Render:** 6 Nov 2026, 10:46, Ivan: "Render", then "Phases 0 to 5" · scope as below, with every default in the shared block above · **Build:** 14 Nov 2026, 06:27 (Manila), Ivan: "Suki Q32 Build" · shipped with no app version (commit `f033762`)
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: nothing. · Effort: Light to medium. No app version: tests and GitHub only.
Findings: M08 (both audits ran Chrome only; `tests.yml` installs Chromium only), M17 (ideas list 5).

**Goal:** every build is tested in Safari's engine too, and a red run means a real fault.
**Agreed:**
1. `tests/run.py` takes a browser choice. GitHub runs the suite in Chromium and in WebKit.
2. A test that can't run in WebKit (for example Chrome's processor slow-down) is skipped there with its reason, listed in MAINTAINING.
3. A WebKit difference that's a test's fault is fixed. One that's Suki's fault is listed and goes to the ideas list, not fixed here.
4. `test_smart.py`'s fold check is made steady: find why it fails on its own and fix the test.
5. *Default if unanswered:* the full suite in WebKit. If that more than doubles GitHub's time, a named core set (storage, saves, amounts, layout at 375 and 402 pt, sheets) runs in WebKit instead.
**Out of scope:** any app change.
**Touches:** `.github/workflows/tests.yml`, `tests/run.py`, `tests/test_smart.py`, `MAINTAINING.md` › Tests.
**Done when:** both engines pass on GitHub three runs in a row with no re-run.
**Checks:** three GitHub runs.
**For your iPhone:** nothing; it's the tests.
**Debrief (no app version):** Default used: the full suite in WebKit (default 5). Its job takes 6 to 10 minutes beside Chromium's 5 to 6, run side by side, so a result takes less than twice as long. `run.py --browser webkit` (or `SUKI_BROWSER`), `harness.BROWSER`, `T.skip()` and `WEBKIT_SKIP` for a whole file; skips are listed under the totals. `tests.yml` runs both engines as a matrix, each with its own screenshots. WebKit runs one job per processor and draws at 1×, as it draws in software. WebKit can't be downloaded in Claude's workspace, so it was tried on GitHub from a side branch, squashed into one commit. **Test faults fixed** (MAINTAINING › Tests › Running in WebKit): service workers blocked in WebKit's pages (the tests couldn't answer the rate sources there: 114 failures down to 49); no clipboard permissions; made-up touches; iPhone Safari's touch points; Cmd on a Mac; page text, pickers, `webkitUserSelect` and `linear()` read WebKit's way; late-drawn transitions waited for. **Skipped in WebKit** (10, each with why): the drawer, drawer fill, haul and motion files and the note press's first three sections (timed frame by frame, and WebKit on GitHub draws glass a few frames a second); one Reduce Motion check in `test_till.py`; the element sheet's comparison (written from Chromium); the error log's words in `test_windows.py`. **Suki difference found** (Agreed 3, not fixed): Safari's error stack has no message, so `suki:errors` keeps "@" (ideas 24). **Agreed 4:** the fold checks reproduced (3 of 6 runs side by side) and fixed: Reduce Motion's check switches and looks in one step, and "fully there" waits for the fades to end; 8 of 8 runs side by side passed. **Beyond the Touches list**, as Done when needed them: the random taps' alert check (seed 13, out of date since Q27, not flaky; ideas 21); `harness.day()` taking the date when asked (a run at 00:00 UK failed two price checks); one more load for the offline helper (`test_offline.py`'s known launch timeout, seen once in WebKit); WebKit gets one more go at a file when the browser falls over by itself (twice in the runs, both while a toast came in), shown as a warning. Screens: none. Saved data: none. Tests: full suite locally 1,827 of 1,828 (the known `test_offline.py` launch timeout, since eased); GitHub: three runs in a row passed in both engines with no re-run (Chromium 1,836 of 1,836; WebKit 1,484 of 1,484 with 10 skipped), on the same tree as this commit. Left for later: ideas 24; WebKit's frame-timed checks if GitHub's machines ever draw faster; watch for the fall-over warning. Receipt: Q32 · Light to medium → Medium · 150 steps · 105k written · 43.6M re-read · 1 full test run · includes earlier work.

## Q33 · Data: Other Windows and an Error Notice
**Render:** 6 Nov 2026, 10:46, Ivan: "Render", then "Phases 0 to 5" · scope as below, with every default in the shared block above · **Build:** 9 Nov 2026, 05:48 (Manila), Ivan: "Suki Q33 Build" · shipped as 2.35 (the version before it is commit `109f3e9`, 2.34)
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: Q31. · Effort: Light to medium.
Findings: M02 (F2), M16 (F10), M15 (UX-04).

**Goal:** a second window can't wipe the first one's purchases, an unexpected error never fails silently, and the delete alerts read cleanly.
**Agreed:**
1. When another window or tab saves, this one reloads its data before it can save, with a toast ("Updated from another window"). Not a merge (shared default 4).
2. A global handler for unexpected errors shows Suki's sticky warning (S04): "Something went wrong. Your records are safe." The last 20 errors are kept under `suki:errors`, device-only.
3. The delete alerts' red buttons say "Delete" (`js/events.js` 643 and 702).
4. The audit's two-window test becomes permanent, plus a forced-error test.
**Out of scope:** sync between devices.
**Touches:** `js/storage.js`, `js/boot.js`, `js/ui.js`, `js/events.js`, tests, `MAINTAINING.md` › Saved data.
**Done when:** two windows each logging a purchase keep both; a forced error shows the notice and loses nothing; "Delete" fits one line at 375 and 402 pt; the full suite passes.
**Checks:** the new tests, the full suite once.
**For your iPhone:** swipe left on a purchase, tap Delete: the alert's red button says "Delete" on one line. Undo.
**Debrief (2.35):** Default used: other windows reload, no merge (shared default 4). Each save of `purchases`, `observations` or `learned` goes through `putChecked()`: it reads the key and writes in the same IndexedDB transaction only if it still matches what this window last read or wrote (`SEEN`), so nothing can slip in between. If another window saved first, `syncData()` reloads and keeps only the records this window added since (by id, against `KNOWN`, reusing Q31's `adoptEarly`), then saves; the third try writes unchecked. Every save posts its keys on `BroadcastChannel('suki')` and other windows reload at once with "Updated from another window" (records only; a newer rate is taken quietly); with no IndexedDB the `storage` event does it. Saves and reloads in one window take turns (`serial()`), pull to refresh's reload included. The error notice is `noteError()` in `ui.js` (`error` and `unhandledrejection`): the sticky warning (`.sk-error`) unless a sticky one is already up, the last 20 under `suki:errors` (repeats within 5 s counted as `n`), nothing else changed. The two delete alerts say "Delete". Screens: SK-011, SK-012, SK-016. Tests: new `test_windows.py` (37 checks); with the save check switched off, its missed-message case fails, so the check is what keeps both. `test_parts.py`'s two alert labels updated; `test_data.py`'s faked failed save now replaces `putChecked` too (saves no longer use `putKey`). Full suite 1,636 of 1,637 locally side by side; the one miss was the known launch timeout in `test_offline.py` (small machine), which passed 9 of 9 on its own. While building, the quick suite also showed the known `test_smart.py` fold check (Q32 fixes it). Receipt: Q33 · Light to medium → Light to medium · 55 steps · 46k written · 12.9M re-read · 1 full test run. Left for later: an edit or delete made in a window at the instant it's updated from another is lost to the reload (not a merge, by design); errors in files loaded before `ui.js` aren't caught; nothing in Settings shows `suki:errors` yet; Q31's trip rule asks for each build to be phone-checked before the next, and Q31's phone check isn't recorded here.

## Q34 · Rate: Sanity Check
**Render:** 6 Nov 2026, 10:46, Ivan: "Render", then "Phases 0 to 5" · scope as below, with every default in the shared block above · **Build:** 10 Nov 2026, 01:13 (Manila), Ivan: "Suki Q34 Build" · shipped as 2.36 (the version before it is commit `8fb25c8`, 2.35)
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: nothing. · Effort: Light.
Findings: M03 (F6).

**Goal:** a wrong live rate is never saved into purchases.
**Agreed:**
1. In `rateFrom` (`js/rate.js`), a live rate more than 10% from the saved one (Rate history's limit) is used only if a second source agrees within 1%.
2. Otherwise the saved rate stays, and the message says the new rate looked wrong so the saved one is still in use.
3. With no saved rate yet, the 30 to 120 range check stays as it is.
4. The audit's rate cases become permanent.
**Out of scope:** money changer or card rates.
**Touches:** `js/rate.js`, tests.
**Done when:** ₱119 against a saved ₱74.12 is refused unless a second source agrees; a 3% move updates; the 503, Wi-Fi login page, upside-down rate and timeout cases behave as today.
**Checks:** the rate tests, the full suite once.
**For your iPhone:** pull down on Home with signal: the rate updates as usual.
**Debrief (2.36):** No defaults needed. The check sits in `refreshRate`, right after `rateFrom` answers, not inside `rateFrom` itself: `rateFrom` also answers back-dated purchases (`dayRate`, Q22), which shouldn't be judged against today's rate. `sane()`: more than `RATE_JUMP` (10%) from the saved rate, `secondOpinion()` asks the first source of another name not already failed (Frankfurter's two addresses can't vouch for each other, nor Currency API's two; two timeouts in all still stop it); within `RATE_AGREE` (1%) it's taken, else the saved rate stays, nothing is saved, `histKeep` isn't called, `RATE_CHECK.fails` ends with why ("looked wrong: ₱119.00 against the saved ₱74.12, and Currency API said ₱74.12", shown in Settings › Last rate check) and a manual refresh says "The new rate looked wrong, so the saved rate is still in use". With no saved rate, the range check only. Screens: SK-005, SK-006 (the toast and the Last rate check line; no layout change). Tests: 15 new checks in `test_data.py` › Q34, including the audit's Wi-Fi login page; with 2.35's `rate.js` 10 of them fail. Touched files 301 of 301. Full suite side by side 1,656 of 1,661; the five misses were the known small-machine motion timing in `test_drawer.py` and `test_motion.py` (Known test issues), which passed 177 of 177 one at a time. GitHub's first run failed the random taps, seed 13 (a sheet left showing "confirm" after a purchase sheet, a tip and a resize to Mac size; no rate step); the re-run passed 1,661 of 1,661. Tests ran on Playwright 1.56.0 with the workspace's Chromium (GitHub's build couldn't be downloaded here). Left for later: a back-dated purchase's day rate (`dayRate`) still has only the range check; the trip rule asks for each build to be phone-checked before the next, and Q33's phone check isn't recorded here. Receipt: Q34 · Light → Light to medium · 57 steps · 29k written · 12.0M re-read · 1 full test run.

## Q35 · Prices: Data Checks, Age, Rail Fare and Units
**Render:** 6 Nov 2026, 10:46, Ivan: "Render", then "Phases 0 to 5" · scope as below, with every default in the shared block above · **Build:** 11 Nov 2026, 16:14 (Manila), Ivan: "Suki Q35 Build" · shipped as 2.37 (the version before it is commit `dc0bdd4`, 2.36)
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: nothing. · Effort: Light.
Findings: M12 (F9, F10), M04 (F5), the data half of M06 (F4).

**Goal:** every price has a real date, a secure link and one unit, its age shows, and the rail fares are the ones actually charged.
**Agreed:**
1. A data test fails on a missing or broken date, a non-https link, more than one unit in one Search range, a row copied across more than 2 items, or an unknown item id.
2. Fix what it finds: LRT-2's broken date; the 7 undated rows (dated from their source page, or removed if no date can be found); the 10 mixed-unit items, converted to one unit with a note (pandesal per piece from the pack of 10) or split into two items (SIM card, and Tourist SIM package).
3. MRT-3 and LRT-2 show the half fare as the headline. The note keeps the full fare and the date the discount began (23 Mar 2026). Recheck the DOTr or LRTA notice at Build.
4. Age on the item sheet: the DA card notes its age once its week is over 30 days old; typical rows over 90 days old show their month. The "Sources, checked 31 Oct" heading states the real range of dates.
5. MAINTAINING › Prices: how to add a price so the test passes.
**Out of scope:** the Search row's layout (Phase 6); new items (Q37, Q38).
**Touches:** `js/typical.js`, `js/prices.js`, `js/catalog.js` (only for the split), `itemDetail()` in `js/screens.js`, a new data test, `MAINTAINING.md`.
**Done when:** the data test passes; pandesal and the SIM show one unit each; MRT-3 and LRT-2 show the half fare; the full suite passes.
**Checks:** the data test, the full suite once.
**For your iPhone:** search "pandesal" and "MRT": one unit, half fare. Open the tricycle item: older prices show their month.
**Debrief (2.37):** No defaults needed. New `tests/test_prices.py` runs the check in the page over `sukiTypical` and `sukiPriceReferences`: a real date (`YYYY-MM-DD` or `YYYY-MM`, not in the future), https, a source, low ≤ high, a known kind and catalogue id, one `unit` per item word for word, one unit per item in the DA records, and no row (label, prices, unit, link) on more than 2 items. Agreed 1 against Q38's "no copied row": the carinderia row (14 items) sits on `KNOWN_COPIES` until Q38, and a line whose copies are gone fails, so the list only shrinks. It found the audit's 18: **units** jeepney and city bus (unit "first 4 km" / "first 5 km", the per-km rate to the note), tricycle ("shortest ride", the distance to the note), data ("per promo", the allowance in the label), Chickenjoy ("per meal"), halo-halo ("per serving"), soft drinks and beer ("per bottle/can"), pandesal (₱2.73 a piece from the ₱27.25 pack of 10, with a note), and the SIM split: new catalogue item `sim-tourist` · Tourist SIM, per package, the SIM's glyph, "tourist sim" moved to it. **Dates** LRT-2's "2023-08 (f…" replaced with the new source; Globe SIM, eSIM and GoPLUS99 and the Master Siomai menu have no date on the page and are the sellers' own live pages, re-read today with the same prices, so dated 11 Nov 2026; Smart Magic Data 99 dated March 2021 (the page's own upload date, matched by other launch reports); the two haircut guides (Visio AI) had no date anywhere and were removed, so Haircut shows no price until Q38. **Rail** LRTA's Tickets and fares page (read today) confirms 50% for all on LRT-2 and MRT-3 from 23 Mar 2026; the figures are Manila Bulletin's (19 Mar 2026): MRT-3 ₱6–14 (DZRH 26 Mar agrees), LRT-2 ₱8–18 single-journey; one report said LRT-2 "as low as ₱6.50", so the note says a beep card can be a little less. **Age** `daAge()` (over `AGE_DA` 30 days: "This week is N weeks old. Prices may have moved since."; months from 63 days), `oldMonth()` (over `AGE_ROW` 90 days, after the kind), `sourcesHead()` ("Sources dated November 2023 to November 2025:", or the one date); `periodEnd` added to `prices.js`; `checked` stays in the data, no longer shown. Saved data: none. Screens: SK-003 (row figures), SK-009 (the age text and sources line; no layout change). Tests: `test_prices.py` 35 checks, the check proven on twelve broken copies; on 2.36's data it fails. Touched files 533 of 533. Full suite side by side 1,695 of 1,696; the miss was the known `test_smart.py` Reduce Motion crossfade (Known test issues), which passed 100 of 100 on its own. Tests ran on Playwright 1.56.0 with the workspace's Chromium. GitHub's run passed 1,696 of 1,696 first time, and Pages deployed `b5c1ed8`. Left for later: rows whose unit differs from their item's (ideas 17); the tag `suki-2.36` couldn't be pushed, so the version before is the commit above; the trip rule asks for each build to be phone-checked before the next, and Q34's phone check isn't recorded here. Receipt: Q35 · Light → Light to medium · 63 steps · 49k written · 17.2M re-read · 1 full test run.

## Q36 · Search: Stricter Matching
**Render:** 6 Nov 2026, 10:46, Ivan: "Render", then "Phases 0 to 5" · scope as below, with every default in the shared block above · **Build:** 11 Nov 2026, 18:17 (Manila), Ivan: "Suki Q36 Build" · shipped as 2.38 (the version before it is commit `72edd7b`, 2.37)
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: Q35. · Effort: Light to medium.
Findings: M05 (F3).

**Goal:** Search never shows an unrelated priced item as the answer.
**Agreed:**
1. "mango", "medicine", "toll", "coconut", "load" and "kanin" show no unrelated priced item: nothing, or the right item. How is the builder's choice in `searchItems` (`js/catalog.js`).
2. Whole words, close misspellings, Tagalog and English names still match.
3. *Default if unanswered:* "kanin" stops matching uncooked rice. It shows no price yet, until a cooked rice price is added.
4. The audit's search cases become permanent.
**Out of scope:** new items (Q37); the row's layout.
**Touches:** `js/catalog.js`, other spellings in the catalogue if needed, the search tests.
**Done when:** the six searches pass; every existing search test passes unchanged.
**Checks:** the search tests, the full suite once.
**For your iPhone:** search "mango", "medicine" and "kanin".
**Debrief (2.38):** Default 3 used: "kanin" shows no price; its "kanin na hilaw" spelling left Bigas (a cooked rice item is ideas 18). Only `searchItems` changed (Search's Prices group; nothing else calls it). New rules in `catalog.js` › Search: a typed word fits a whole word, a plural, the start of a word while typing (4+ letters and half the word), or a one-letter slip from 5 letters (two from 8); never a word that only starts like a name, a word inside a longer one, or a slip in a short word. English names count only up to " in / with / on / and " (`headOf`), so coconut isn't laing and rice isn't Mang Inasal; the full English name typed whole still finds its item. Every word of a search must fit (still from 40), so "coconut oil" no longer finds cooking oil; the cost is that "jeepney to Cubao" shows no price (ideas 19). Joining words (to, from, at, in, sa…) joined `FILLER`. The old scoring stays as `itemFor()` / `looseScore()`, used by nothing in the app, so `test_doors.py`'s "the loose matches are real" check passes unchanged. Also gone: spaghetti, gin, ube (to UBE Express only), tollgate, megamall, ATM, egg, milk, vinegar, ice, uber, cab, loaf. Lost: 3-letter typing ("jee") and 4-letter slips ("kapi"). Saved data: none. Screens: SK-003 (results only, no layout change). Tests: `test_search.py` +55 checks (the six on screen, 21 loose matches, 26 that still work, every catalogue name and spelling finding its own item); on 2.37's search 26 fail. Every existing search test passed unchanged. Full suite side by side 1,750 of 1,750 (Playwright 1.56.0 with the workspace's Chromium). MAINTAINING › Search matching (Q36) is new; its Prices note now says "You paid" uses `wordMatch()`, not `itemFor()`. Left for later: ideas 18 and 19; Q35's phone check isn't recorded here either; the tag `suki-2.37` couldn't be pushed, so the version before is the commit above. GitHub's run passed 1,750 of 1,750 first time, and Pages deployed `f5d0eb6`. Receipt: Q36 · Light to medium → Light to medium · 56 steps · 37k written · 12.9M re-read · 1 full test run.

## Q37 · Prices: Expansion, Stage 1
**Render:** 6 Nov 2026, 10:46, Ivan: "Render", then "Phases 0 to 5" · scope as below, with every default in the shared block above · **Build:** 11 Nov 2026, 19:14 (Manila), Ivan: "Suki Q37 Build" · shipped as 2.39 (the version before it is commit `3a28041`, 2.38)
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: Q35, Q36. · Effort: Medium.
Findings: M07 (F7), stage 1 of the reliability report's section H.

**Goal:** Search answers the commonest market buys, basic medicine and the trip's own bus route, and says plainly what Suki doesn't keep.
**Agreed:**
1. From the latest DA-AMAS weekly bulletin: fish (bangus, tilapia and the other common ones listed), fruit, more vegetables and beef. The DA snapshot moves to that week.
2. A Health group: paracetamol, loperamide, oral rehydration salts and an antihistamine, from the DOH Drug Price Reference Index or DTI where listed.
3. The Cubao to San Jose City and Cabanatuan bus fare after the 28 Sep 2026 rise, from the LTFRB matrix, if it's published. If not, the row keeps its "before the rise" flag.
4. Searches for hotels, rooms, flights, and ferries or boats with no price say Suki doesn't keep these because they change daily, and still offer Log "x".
5. Every new row passes Q35's test. Official or first-hand sources only.
6. The audit's 85 realistic searches become a permanent test that tracks how many are priced.
**Out of scope:** stage 2 (Q38); the row's layout.
**Touches:** `js/catalog.js`, `js/typical.js`, `js/prices.js`, `js/reader.js` (words) if needed, tests, `MAINTAINING.md` › Prices.
**Done when:** at least 65 of the 85 searches are priced (59 today); bangus, mango and paracetamol return sourced prices; "hotel" gives the line in 4; the data test passes.
**Checks:** the data and 85-search tests, the full suite once, new prices checked against their source pages.
**For your iPhone:** search "bangus", "mango", "paracetamol" and "hotel".
**Debrief (2.39):** Ivan answered four questions at the start (19:15 to 19:26). **1 · the DA bulletin:** da.gov.ph refuses Claude's web tools (its robots rule), so Ivan downloaded the week of 26 Oct to 1 Nov 2026 and attached it; read from the PDF itself. The snapshot moved to that week (36 NCR markets, `periodEnd` 2026-11-01): the 12 existing records refreshed, 35 new, 47 on 33 items. New catalogue items: bangus, tilapia, pusit, baka, ampalaya, talong-gulay (the dish keeps `talong`), pechay, sitaw, kalabasa, repolyo, karot, sayote, habichuelas, sili, luya, mangga, saging, kalamansi, papaya, pakwan, suha, melon, abokado; galunggong, alumahan, tamban and tambakol went under Isda. Fruit uses a new fruit glyph, Market chip. **2 · the 65:** counted strictly (the top result has a price), 2.38 had 50, not the Blueprint's 59 (which counted any result, wrong ones too). Q37 reaches 59. Ivan: build as agreed; the test keeps 59 as a floor and Q38 carries on toward 70. **3 and 4 · medicines:** the DOH price index (dpri.doh.gov.ph) wouldn't open, so its 2026 prices couldn't be read or dated; Ivan chose PhilHealth's GAMOT fixed fees (Circular 2026-0018, Annex A.2: paracetamol 500 mg ₱2.25 a tablet, ORS ₱12 a sachet, cetirizine 10 mg ₱11.25 a tablet), kind `listed`, dated `2026-10` (no full date in the circular; reported 25 Oct, in force 1 Nov), each with "A pharmacy's own shelf price may be higher." Loperamide isn't on that list: listed, no price. A new pill glyph; group `Essentials / health`, so the Essentials chip (no new chip, no layout change). "medicine", "pharmacy", "gamot", "botika" show all four, paracetamol first. **Agreed 3:** no LTFRB fare for Cubao to San Jose City or Cabanatuan is published (only the per-km rates from 28 Sep), so the row keeps its "before the rise" flag, unchanged. **Agreed 4:** `NOT_KEPT` / `notKept()` in `catalog.js`; with no price, "Suki doesn't keep this. Hotel, flight and boat prices change daily…" (`#notKept`) replaces No clear match, Log row kept. **Within scope:** "milk" started finding Milkfish (a Q36-style loose match), so a typed word that is already a whole catalogue word no longer counts as the start of a longer one (`fitTyped`, `S_WORDS`); "tric" still finds tricycle. Q36's tests for mango and medicine, test_doors' Mangoes and Banana, and two Smart add phrases now expect their own new items (Q36 allowed "nothing, or the right item"); the old DA figures in test_flows, test_offline and test_layout moved to the new week. Saved data: none. Screens: SK-003 (the not-kept line, new results), SK-009 (new items' sheets; no layout change). Tests: new `test_coverage.py` (51 checks: the 85, 59 priced, the DA week, the medicines, the line on screen light and dark); full suite side by side 1,794 of 1,802, the 8 being the 4 old-figure checks (fixed, then 229 of 229 for those files and the layout sizes) and 2 known `test_motion.py` new-row checks (95 of 95 on its own). Left for later: ideas 20 (a pharmacy's own price, loperamide); Q38 for the rest of the 85; the tag `suki-2.38` can't be pushed, so the version before is the commit above. GitHub's first run failed the random taps, seed 13 (the two Q34 messages, a second time), and passed 1,802 of 1,802 on re-run; Pages deployed `7c62fb5`. Receipt: Q37 · Medium → Light to medium · 97 steps · 65k written · 32.7M re-read · 1 full test run.

## Q38 · Prices: Expansion, Stage 2 and Clean-up
**Render:** 6 Nov 2026, 10:46, Ivan: "Render", then "Phases 0 to 5" · scope as below, with every default in the shared block above · **Build:** 11 Nov 2026, 21:51 (Manila), Ivan: "Suki Q38 Build" · shipped as 2.40 (the version before it is commit `21fa675`, 2.39)
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: Q37. · Effort: Medium.
Findings: M07 (F7, stage 2), M13 (F8).

**Goal:** the everyday non-food needs are priced, and the price list's coverage is honest.
**Agreed:**
1. Toiletries: toilet paper, sunscreen, mosquito repellent, nappies, and a price for the listed shampoo (DTI bulletin, supermarket shelf).
2. Money costs: the ATM fee for a foreign card at the main banks, and how a money changer's margin works, from the banks' own fee pages.
3. Entrance fees from official sites. *Default if unanswered:* Intramuros and Fort Santiago only.
4. One "Carinderia plate" item replaces the 13 copied dish rows; the dishes point to it.
5. The two haircut rows from an AI app's blog are replaced from a better source, or removed.
6. Accommodation and Activities each have a priced item or a stated reason.
**Out of scope:** ferries off the plan; the row's layout.
**Touches:** `js/catalog.js`, `js/typical.js`, tests.
**Done when:** at least 70 of the 85 searches are priced, and all 85 give an honest answer; the data test passes with no copied row and no AI-blog row.
**Checks:** the data and 85-search tests, the full suite once, new prices checked against their source pages.
**For your iPhone:** search "sunscreen", "ATM" and "adobo".
**Debrief (2.40):** Ivan was away, so no questions were asked; nothing needed a default. **1 · toiletries:** from Watsons' own pages (read 11 Nov 2026, kind `listed`): toilet paper (`tisyu`, Orita, ₱12.92 to ₱20 a roll), sunscreen (₱239 to ₱678 a bottle), OFF! Overtime lotion (`repellent`, ₱146 and ₱219.25), nappies (`diaper`, EQ and Watsons, ₱8.58 to ₱15 a piece) and the shampoo (Dove and Palmolive sachets, ₱8.75 and ₱10.17; its unit is now `per sachet`). Packs are per roll, piece or sachet with the pack price in the note. Shop Suki was looked at and left out: a Mindanao chain, its listings out of date. The DTI bulletin couldn't be opened from here; its news coverage lists no toiletries but soap and detergent. **2 · money costs:** `atm-fee`, ₱250 at BDO (its ATM page) and Landbank (its fee list, 13 May 2025); BPI's pages give no number for foreign cards. `money-changer`: ₱200 per £100, from BPI's GBP rates on 11 Nov 2026 (buys ₱82.46, sells ₱86.46), with a note on how a margin works and how to check a changer against Convert. **3 · default used:** Intramuros and Fort Santiago only: `intramuros`, ₱75 (₱50 discounted) from the Intramuros Administration's own pages (Fort Santiago 21 May 2024, Casa Manila and Baluarte October 2022, so they show their month). **4:** the 13 dish rows are gone; `PLATE_DISHES` and `pricedAs()` in `catalog.js` give those dishes the `carinderia` row, now labelled "A carinderia plate: one ulam with rice" (item English name "Carinderia plate"); `KNOWN_COPIES` is empty. **5:** Q35 had already removed the two haircut rows (visioai.app); a barbershop's own booking page now prices it (₱500, Ortigas), and `BANNED_HOSTS` in `test_prices.py` keeps that site out. **6:** Activities has Intramuros (logged as Activities through `CAT_FOR`, under the Services chip); Accommodation keeps Q37's "Suki doesn't keep this". **Done when, short:** 67 of 85 are priced, not 70. Everything in the scope is priced; the other 18 are outside it (see Decided, 11 Nov, and ideas 22). All 85 answer honestly: a price, no result, or sisig's own item. **Within scope:** "atm" now finds the ATM fee (test_search expected nothing); the Smart add phrase "entrance fee 100 in intramuros" now reads as Activities instead of asking Activities or Other. New glyphs: roll, nappy, cash, ticket. Saved data: none. Screens: SK-003 (new results), SK-009 (new items' sheets; no layout change). Tests: `test_coverage.py` (67 priced, `UNPRICED`, the eight new searches, sources and figures, the plate, on screen), `test_prices.py` (no copy, no banned host); full suite side by side 1,822 of 1,823, the one the known `test_smart.py` Reduce Motion crossfade (100 of 100 on its own). Run on Chromium 153 with Playwright 1.56.0 (the pinned 141 couldn't be downloaded here). Left for later: ideas 22 (to 70) and 23 ("sabon" also lists Haircut); the tag `suki-2.39` can't be pushed, so the version before is the commit above. GitHub's test run (`5f3a530`) twice stopped before any test, when the runner couldn't reach Ubuntu's package servers to install Chromium; Pages deployed it. Receipt: Q38 · Medium → Light to medium · 100 steps · 65k written · 36.0M re-read · 1 full test run.

## Q39 · Interface: Spacing and Type Names
**Render:** 6 Nov 2026, 10:46, Ivan: "Render", then "Phases 0 to 5" · scope as below, with every default in the shared block above · **Build:** 21 Dec 2026, 12:06, Ivan: "okay build q39" · shipped as 2.43
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: Q30. From 3 Dec. · Effort: Medium.
Findings: M18 (UX-14, UX-07).

**Goal:** name the spacing and text sizes Suki already uses, so they can't drift.
**Agreed:**
1. The UX audit's names at the top of `css/app.css`, set to today's values: `--sp-gutter` 16, `--sp-text` 20, `--sp-inset` 16, `--sp-stack` 10, `--sp-section` 24, `--sp-header` 7, `--sp-foot` 8, `--sp-title` 10 on pages and 12 in sheets, `--sp-sheet` 24, `--sp-buttons` 10; `--t-large` 34, `--t-title1` 28, `--t-title2` 22, `--t-title3` 20, `--t-body` 17, `--t-callout` 16, `--t-sub` 15, `--t-foot` 13, `--t-cap1` 12, `--t-cap2` 11, `--t-till` 44. Rules use the names.
2. `test_values.py`'s "list only shrinks" guard covers padding, margin, gap and font-size. Gaps under 6 pt are exempt. The three drifted gaps (Erase buttons, price notes card, sheet titles) are listed exceptions until the screen round fixes them.
3. MAINTAINING: the names, and S08 (shared default 6) with a test.
4. The element sheet (Q30) gains spacing and type columns.
**Out of scope:** any visual change; the drifted gaps themselves.
**Touches:** `css/app.css`, `tests/test_values.py`, `MAINTAINING.md`, `reference/elements.md` and its script.
**Done when:** screenshots of all 31 screens match before and after; the guard and element sheet tests pass.
**Checks:** the screenshot comparison, the full suite once.
**For your iPhone:** nothing should look different.
**Debrief (2.43):** No defaults needed beyond S08 (shared default 6), written down as agreed. **1 · names:** the eleven spacing and eleven type names sit after Suki's own value set in `:root`, at 2.42's values. **Decided within scope:** `--sp-title` 10 (pages) and `--sp-title-sheet` 12 (the centred sheet's head) are two names, not one name changed inside sheets, so neither can move the other. Every `font-size` (150, and the one `font` shorthand) uses a `--t-` name. Spacing took a name only where it does that job (body's gutter, Search's chips bleeding back by the gutter, rows', cards', forms' and the Tools card's inset, section headers' 24/16/7, footnotes, cards stacked 10 apart, Recent's 24, the action buttons' 10, the centred sheet's 24 margin, 16 sides and 12 title gap, Search's 10 under its title): 33 uses. The rest, 278 one-part values (a button's padding, the Till's drawing, chart ticks), stay in pixels on `KNOWN_SPACE`. `--sp-text` (20) is defined but no rule writes 20 for it (it's the gutter plus the 4 px text margins). **2 · guard:** `test_values.py` reads padding, margin, gap and font-size (`space` and `type` kinds); 6 px and over must be a name or on `KNOWN_SPACE`, which only shrinks; names work inside `calc()` and `max()`. The pages' title gap (`h1`, 6 where `--sp-title` is 10, UX-16) is on that list. The three drifted gaps have no stylesheet value to list, so `DRIFTED` measures them on screen (Erase's buttons 0 pt apart, the price notes card −2 pt under the chips, sheet titles 16 to 43 pt) and fails when one is fixed. **3 · MAINTAINING:** new section Spacing and type names (Q39), with S08; Style's Type line, the element sheet and the Tests table updated. S08 has its line in `js/parts.settings.js` (`mainButton`) and `test_values.py` › `rhythm` checks every main button on every tab and sheet, light and dark (3 on pages ink, 4 in sheets blue). `test_release.py`'s scale check reads the `--t-` values now. **4 · element sheet:** Spacing and Type columns; each side's name is found by giving each `--sp-`/`--t-` name a value nothing else has in turn. **Screens:** none. Every screen in `test_screens.py`'s set (tabs, the item page, all 20 sheets and alerts, toast, tip) at five sizes (iPhone light and dark, iPhone on its side, iPad, Mac), 155 captures: every element's computed spacing and position identical before and after; pixels identical except Settings' version line (2.43) and Put back's "just now" time, which also differed between two runs before any change. The launch screen (SK-017) can't be held for a picture; its rules use the same names. **Saved data:** none. **Tests:** values 39 checks (was 29), parts (S08 in its decisions), release, screens › reference; full suite side by side 1,904 of 1,911; the seven misses were the Q34 rate sanity checks in `test_data.py`, which passed 83 of 83 on their own with and without this change (MAINTAINING › Known test issues). Playwright 1.56.0 on the workspace's Chromium. **For your iPhone:** 1. Open Suki after pulling down to update: Settings says 2.43. 2. Tools, Search, Spending and a sheet look exactly as before. **GitHub:** Chromium 1,911 of 1,911; WebKit 1,558 of 1,559 (10 known skips), twice: `test_offline.py`'s "no errors" caught a Rate history request to Frankfurter that WebKit blocked, which fails the same on the commit before (2.42's code), so it isn't Q39's (ideas list 25, Known test issues). Pages deployed `390f914`. The tag `suki-2.42` couldn't be pushed, as before, so the version before is `21ea278`. **Left for later:** ideas list 25; the three drifted gaps and the pages' 6 pt title gap (the screen round, Phase 6, with its wireframe); `KNOWN_SPACE` shrinks as parts get names. Receipt: Q39 · Medium → n/a · about 80 steps · tokens not available (this project thread has no usage report) · 1 full test run.

## Q41 · Home: Tools Page and Fast Launch
**Render:** 5 Dec 2026, 13:04, Ivan: "Render" · scope as below, as prototyped (v1), with the defaults written here · **Build:** 5 Dec 2026, 14:19, Ivan: "Build Q41" · shipped as 2.42 (the version before it is commit `caf6aa8`, 2.41)
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: nothing (2.41 is live). Can be built before Q39 and Q40. · Effort: Medium.
Prototype: [Suki · Tools page prototype](https://claude.ai/artifact/1ZMDWgHkDjZtBuJacMkDrH) (v1, version 1796465779-95f9, prototype kit 1.1.0). Notes: the Suki project note `idea_tools_page_notes.md` (Recon S1 to S4, decisions of 5 Dec).

**Goal:** Suki opens fast, straight onto one page of every tool, with the last or most used one ready to use.
**Agreed:**
1. SK-001 · Home becomes **Tools** (same ID; `home` and `Home` go in its aliases; the tab label and title read Tools, with a 2×2 grid glyph). It stays the first tab and the page Suki opens on (Ivan, 5 Dec 10:11).
2. Top of the page: the date line (still opens the calendar), the title, and the Settings gear as now.
3. **Top card.** "Carry on" with the last tool used, if used in the last 30 minutes, opened as it was left. Otherwise "Your go-to", the tool used most in the last 14 days. With no use recorded yet, "Start here" with Convert. *Default if unanswered:* 30 minutes and 14 days.
4. When the top card is Convert, it holds the converter itself (amount box, swap, answer, rate line), typing works in place. Other tools show a one-line state (Till: bill, paid, change; Search: the last words; Spending and Rate history: the period or range) and open as left.
5. **Most used:** the next two tools by use, as big tiles. **All tools:** six compact tiles in a fixed order that never changes: Convert, Quick Till, Log a purchase, Search prices, Spending, Rate history (three across on iPad and Mac).
6. **Log a purchase.** *Default if unanswered:* Home's Log card (form and Smart add) stays on the page under All tools, and the tile scrolls to it and puts the cursor in it. Not a sheet, following the decision of 1 Nov 2026 ("not a fan of it popping up from the bottom"). The prototype's "Tile opens a sheet" option is not built unless Ivan says so before Build.
7. Under it, as on Home now: the rate card (left out when the top card is Convert, which shows the rate), the totals card and Recent. Nudges (storage, rescue, backup) stay above the top card.
8. **Usage:** opening a tool (tab, tile, door) records it on the device: the last tool, when, its state, and a count per day kept for 14 days. Device-only, not in backups, one new key (`suki:tools`), listed under Saved data.
9. **Convert remembers** which way round it was and the last amount (S4), in the same key. A fresh install still starts with pounds on top.
10. **Fast launch.** S1: `sw.js` answers the page from the saved copy at once when there is one and fetches the new version in the background; an update shows on the next launch or pull to refresh, as now. S2: no minimum time for the launch screen when the data is already in; the fade becomes `--dur-fade` (200 ms). The 2.5 s cap (Q31) stays.
11. S3, loading `towns.js`, `history.js`, `ratesnap.js` and `news.js` only when first needed. *Default if unanswered:* measure the launch with and without it (4× slower CPU); keep it only if it saves 150 ms or more, else leave it out and note the figures.
**Out of scope:** new tools; changes inside Convert, Till, Search, Spending or Rate history beyond remembering their state; the search circle (ideas list 7); the prototype's controls; Vocal Sessions.
**Touches:** `sw.js`, `js/boot.js`, `js/screens.js` (`scrHome`), `js/helpers.js` (`TABS`, `TAB_TITLE`, `ICON`), `js/ui.js`, `js/events.js`, `js/rate.js`, `js/storage.js`, `js/register.js` (SK-001 renamed, its parts, F-01), `index.html`, `css/app.css`, tests, `MAINTAINING.md` (a Tools page section, Saved data, Offline), `README.md`.
**Done when:** a launch with the saved copy and slow network (4 s delay) shows Tools in under 1 s; Carry on, Your go-to and Start here each show when they should; the converter in the card converts and remembers; All tools never reorders; the register test and full suite pass at 375, 390 and 402 wide, iPhone landscape, iPad and Mac; an offline launch and an update by pull to refresh still work.
**Checks:** new tests for the top card's three states, usage counting over days, the converter card, the fixed grid, the saved-copy-first launch and the update; the service worker on a local server; the full suite once.
**For your iPhone:** 1. Open Suki on mobile data: Tools shows within a second. 2. Type a peso amount in Carry on, close Suki, open it again: the amount and direction are kept. 3. Use the Till, come back to Tools: Carry on shows the Till. 4. Tap Log a purchase: it jumps to the Log card. 5. Pull down after the next update: the new version loads.
**Debrief (2.42):** Ivan was away; every default was used as written: 30 minutes and 14 days; the Log card stays on the page and the tile jumps to it (no sheet); **S3 left out**: lazy-loading `towns.js`, `history.js`, `ratesnap.js` and `news.js` saved about 30 ms at 4× slower CPU (medians 170/207 ms with them, 144/174 ms without, to the launch screen going), under the 150 ms bar. **Built:** SK-001 keeps its ID and code key (`tab:home`, `U.tab` 'home'), renamed Tools with the 2×2 glyph; featured card (Carry on / Your go-to / Start here, `topTool()`), Convert's card with the converter in place, Most used, All tools in the fixed order (three across on iPad, Mac and iPhone on its side), then the Log card, rate card (left out under Convert), totals and Recent. `suki:tools` in `storage.js` (counts per day, last tool, states, Convert's memory), listed under Saved data; not in backups or Erase. S1 in `sw.js`: navigations get the saved copy at once and save the newest in the background; pull to refresh's check stays network-first and now answers only after saving, so its reload opens the new version. S2: no minimum, `--dur-fade` fade, 2.5 s cap kept. **Decisions within scope:** a tool's state (bill, search, period, range) is put back on launch only within the 30 minutes, so an old bill never returns; Convert's memory always. Rate history's tile opens on its last range with Back to Tools (as prototyped); Convert's door is unchanged (A year, Back to Convert), so `HIST_FROM` and two PUSHES lines were added and `history.js` touched for that. Typing in the Log card or the converter counts once per visit. Going to the background from Tools writes nothing, so another window's save isn't overwritten. Very long amounts in the card shrink, then stack. Help, the Siri steps, Spending's empty line and Settings' Back say Tools. **Register:** SK-001 renamed (aliases home, Home), new parts `featured-card`, `featured-button`, `converter-field`, `most-used-tile`, `tool-tile`; `home-tab` → `tools-tab` (`was`); F-01 renamed "Log a purchase on Tools". `tools/reference/elements.py` gained a Tools pass with the Till as go-to, so the rate card and Most used are still reached (110 of 147). **Screens:** SK-001, SK-004, SK-006, SK-017, SK-025, SK-028, SK-029. **Tests:** new `test_tools.py` (64 checks; the saved copy showed Tools in 0.13 s with the page held 4 s; the fade 220 ms). Changed for the agreed behaviour: ratecard and history (`GOTO_TILL`, Convert as Carry on), doors and motion (Back to Tools), drawerfill (ignores `suki:tools`), screens (flow name, `tools-tab`), values (two launch-screen strays gone), timedoors (Help wording). Also fixed: `test_history.py`'s news-age check, which failed on 2.41 too (date-driven, Known test issues). Full suite side by side 1,900 of 1,901 (the one my new launch-fade check, fixed and re-run three times). Playwright 1.56.0 on the workspace's Chromium. **For your iPhone:** 1. Open Suki on mobile data: Tools shows within a second. 2. Type a peso amount in the card, close Suki, open it: amount and direction kept. 3. Use the Till, come back to Tools: Carry on shows the Till. 4. Tap Log a purchase: it jumps to the Log card. 5. After the next update, pull down: the new version loads. **Left for later:** Q39 (spacing and type names) should cover the new Tools styles' raw spacing; the first launch after this update still waits for the network once, as the new offline helper takes over. GitHub's run passed first time: 1,901 of 1,901 in Chromium, 1,549 in WebKit (10 known skips); Pages deployed `c327903`. Receipt: Q41 · Medium → Medium · 127 steps · 96k written · 45.0M re-read · 3 full test runs.

## Q42 · Fixes: Things You'd Notice
**Render:** 21 Dec 2026, 12:01, Ivan: "lets render q42 and q43" · scope as below, with the defaults written here · **Build:** 22 Dec 2026, 22:53, Ivan: "render all of them and build them all in order 1 after another"; first in the order · shipped as 2.44 (the version before is 26fcd5b)
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: nothing (2.42 is live). Can be built before Q39 and Q40. · Effort: Light.
Notes: the Suki project notes `suki_gemini_audit_check_2026-12-21.md` (the audit, checked) and `suki_fixes_after_2.42_blueprint.md`. *Default if unanswered:* no wireframe or prototype, as nothing new appears on screen (as Q31–Q38).

**Goal:** four fixes Ivan would see on his phone.
**Agreed:**
1. B7 · Rate on wake: coming back to Suki from the background refreshes the rate if it's older than 12 hours (`RATE_STALE`), as launching does (`autoRate()` on `visibilitychange` to visible, beside `fixRates()`). Restoring a backup runs `fixRates()`, so its "estimated" purchases get their rate.
2. B2 · Swipe back from Rate history: opened from Tools (`HIST_FROM` is `home`), the page underneath is Tools (`scrHome()`, without `narrow`), not Convert.
3. B6 · Tools keeps time: `tickRateAge()` also updates the Convert card's rate line (`#tconvLine`) and Carry on's "Used … ago" (`#topWhy`). When Carry on's 30 minutes pass while Tools is open, the page redraws to its next top card, only when no box has the cursor and no sheet is open (as `dayCheck`).
4. B3 · Intramuros: "Log what you paid" picks its category with `catOf(it)`, so Intramuros logs under Activities.
**Out of scope:** the audit's speed items (P1–P9), parts kit items (PK1, PK2), feature ideas (F1–F7), B5.
**Touches:** `js/rate.js`, `js/backup.js`, `js/history.js`, `js/screens.js`, `js/events.js`, tests, `CHANGELOG.md`.
**Done when:** each fix has a test that fails on 2.42 and passes after; the full suite passes in Chromium and WebKit.
**Checks:** new checks in `test_rates.py` (wake refresh, restore), `test_history.py` (under-page from Tools and from Convert), `test_tools.py` (line ticks, Carry on expires), `test_doors.py` (Intramuros category); full suite once.
**For your iPhone:** 1. Leave Suki in the background overnight, open it: the rate says updated just now. 2. Tools → Rate history → swipe back: Tools slides in underneath. 3. Leave Tools open two minutes: the time moves on. 4. Intramuros → Log what you paid: Activities.

**Debrief (2.44):** The default was used: no wireframe or prototype. **1 · B7:** `visibilitychange` to visible runs `autoRate()` beside `fixRates()`, once the saved data is in (before that, `boot()` does both); `restoreYes()` ends with `fixRates()`. **2 · B2:** `sbUnder()` draws the page Back goes to (`HIST_FROM`). **3 · B6:** `tickRateAge()` also updates `#tconvLine` and calls the new `tickCarry()`. **4 · B3:** `logItem` uses `catOf(it)`. **Decided within scope:** Carry on's time goes by the tool on the card (`data-at` on `#topCard`), so using the Log card doesn't restart another tool's time; it never redraws while Suki is hidden. Swiping back to Tools marks Rate history as in use until then, so the still copy reads the same as the page it lands on. **Screens:** SK-001, SK-029, SK-008. **Saved data:** none. **Tests:** new checks in the four files named above; run against 2.43's code, each fix's checks fail (10 in all), and they pass now. Full suite in Chromium 1,924 of 1,924, first time. Playwright 1.56.0 on the workspace's Chromium. **GitHub:** passed first time: Chromium 1,924 of 1,924, WebKit 1,572 of 1,572 (10 known skips; `test_offline.py`'s "no errors", ideas list 25, passed this time). Pages deployed `c137d53`. **For your iPhone:** the four above. **Left for later:** Undo after a restore doesn't look up estimated days itself (the next return to Suki does). Receipt: Q42 · Light → n/a · about 25 steps · tokens not available (this project thread has no usage report) · 1 full test run.

## Q43 · Fixes: Safety Nets
**Render:** 21 Dec 2026, 12:01, Ivan: "lets render q42 and q43" · scope as below, with the defaults written here · **Build:** 22 Dec 2026, 22:53, Ivan: "render all of them and build them all in order 1 after another"; after Q42 · shipped as 2.45 (the version before is 7ba8e26)
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: Q42 (built first). · Effort: Light.
Notes: as Q42. *Default if unanswered:* no wireframe or prototype, as nothing new appears on screen.

**Goal:** rare failures can't happen any more, and the error log says what went wrong.
**Agreed:**
1. B1 · Update race: `savePage()` in `sw.js` keeps the files of the saved copy being replaced as well as the new one's, so a page still loading the old version never gets a new file under an old address. They're pruned by the next save.
2. B4 · Quick Till cap: cash or a bill over ₱10,000,000 (the purchase cap, Q06) shows "That amount looks too big. Check the number." in the till's line, with no change worked out, so a long typo can't freeze the app. `asCash()` is unchanged, as `test_till.py` expects.
3. Ideas list 24 · Safari errors: `noteError()` keeps the message first, then the stack, so entries on the iPhone say what went wrong; `test_windows.py` drops its NO_WORDS difference.
4. B8 · README: the price snapshot date reads 26 October – 1 November 2026, as `js/prices.js`.
**Out of scope:** an error log viewer (feature F5, wireframe first), smaller update downloads (P8), everything Q42 leaves out.
**Touches:** `sw.js`, `js/screens.js`, `js/ui.js`, `README.md`, tests, `CHANGELOG.md`.
**Done when:** each fix has a test; the full suite passes in Chromium and WebKit.
**Checks:** `test_offline.py` (a newer page saved while the old one loads keeps the old files), `test_till.py` (the cap), `test_windows.py` (message first); full suite once.
**For your iPhone:** 1. After the update lands, Suki opens normally with no signal. 2. Type 99999999999 into Cash handed over: a message, no freeze.

**Debrief (2.45):** The default was used: no wireframe or prototype. **1 · B1:** `savePage(res, old)` keeps the files of `old` too: for a launch, the saved copy that page opened with; otherwise the copy saved now. The cache keeps its name (`suki-v8`), as a new one would delete the old files at once. **2 · B4:** `TILL_MAX` and `big` in `tillState()`; `tillView()` gives the message before anything else, so it shows with only one box filled in. **3 · Ideas list 24:** `errorText()` in `ui.js`: name and message, then the stack, with nothing doubled where the stack already starts with them (Chrome). **4 · B8:** README's price week. **Decided within scope:** Tools' line for the Till shows no change either; Log this bill is unchanged, and its form still refuses a price that big. **Screens:** SK-001, SK-002. **Saved data:** none new (`suki:errors` keeps its shape). **Tests:** new checks in `test_offline.py`, `test_till.py` and `test_windows.py`; run against 2.44's code, ten fail across the first three fixes, and they pass now. `test_windows.py` no longer skips the error words in WebKit. Full suite in Chromium 1,937 of 1,937, first time. Playwright 1.56.0 on the workspace's Chromium. **For your iPhone:** the two above. **Left for later:** the update to 2.45 itself is still handled by 2.44's offline helper, so the first fix protects from the update after it. **GitHub:** passed first time: Chromium 1,937 of 1,937, WebKit 1,592 of 1,592 (7 skips, three fewer). Pages deployed `ad0a100`. Receipt: Q43 · Light → n/a · about 20 steps · tokens not available (this project thread has no usage report) · 1 full test run.

## Q44 · Launch: Converter First
**Render:** 22 Dec 2026, 22:53, Ivan: "render all of them and build them all in order 1 after another, ill let the coordinator spawn the right thread when appropriate" · scope as below, with the defaults written here · **Build:** go-ahead given in the same message, in order after Q43 · shipped as 2.46 (the version before is e62f788)
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: Q43 live (built after Q42). · Effort: Light to medium.
Notes: [Suki speed: findings and render plan](https://claude.ai/artifact/Uk82hWTYvEiNzADeUkUDjU). *Default if unanswered:* no wireframe or prototype, as nothing new appears on screen (as Q42, Q43).

**Goal:** the converter works within about half a second of the page starting, however slow the phone's storage is.
**Agreed:**
1. The last rate is also kept in localStorage as `suki:rateSeen`, written whenever a rate is loaded or saved, read at launch before IndexedDB answers and checked with `cleanRate()`. This device only, not in backups; listed under Saved data. Erase clears it with the rate.
2. The launch screen waits 0.25 s for the data (`BOOT.CAP`), not 2.5 s. Then Tools shows with the converter working, and purchases fill in when they land.
3. When they land, the totals and Recent update around the box being typed in, without moving the cursor. Today `dataLanded()` waits for as long as a box has the cursor.
**Out of scope:** joining files into one, lazy loading (Q41's S3), any new screen, control or wording.
**Touches:** `js/boot.js`, `js/storage.js`, `js/rate.js`, `js/screens.js`, tests, `MAINTAINING.md` (Saved data, Fast launch), `CHANGELOG.md`.
**Risks:** the copy must never replace a newer saved rate (`adoptEarly()` compares `cachedAt`), and nothing may save before loading (Q31).
**Found in the scratch copy:** with the rate already there, `autoRate()` no longer refetches and redraws, so `test_slowstart.py`'s "typing while the data lands" check timed out with "Loading your purchases…" still showing. Point 3 fixes the cause; don't loosen the test.
**Done when:** with storage held back 4 s, the converter gives the right answer within 0.5 s of the page starting (processor slowed 4×; the scratch copy took 0.44 s against 1.19 s with a 1 s delay); typing carries on while the data lands; every Q31 check still passes; the full suite passes in Chromium and WebKit.
**Checks:** new checks in `test_slowstart.py`; `test_tools.py`'s cap check changes from 2.5 s to 0.25 s; full suite once.
**For your iPhone:** 1. Restart the phone and open Suki: the converter is ready almost at once. 2. Your totals and Recent fill in by themselves.

**Debrief (2.46):** The default was used: no wireframe or prototype. **1:** `rateSeen()` and `keepRateSeen()` in `storage.js`; `boot()` starts `D.rate` from the copy. **2:** `BOOT.CAP` 250. **3:** `landHome()` in `screens.js` swaps only the totals, Recent and the converter's answer (`scrHome()` now draws the first two with `homeSums()` and `homeRecent()`), and the full redraw follows once the box is left; the test wasn't loosened. **Decided within scope**, because the launch screen now goes before the data on more starts: a copy with no readable date is ignored; the welcome (when not seen yet) and the first rate fetch (when there's no copy) wait for the data, at most 2.5 s as before (`BOOT.KNOW`); estimated purchases get their rate when the data lands, not only at launch; a backup's file waits for the data, so it can't be empty. **Screens:** SK-001, SK-014. **Saved data:** `suki:rateSeen`. **Measured** (Chromium, processor slowed 4×, storage held back 4 s, seven launches): right answer 0.38 to 0.46 s after the page starts, median 0.41 s. **Tests:** 38 new checks in `test_slowstart.py`; `test_tools.py` expects the 0.25 s cap; `harness.ready()` now waits for the data too. Full suite in Chromium 1,975 of 1,975, first time (Playwright 1.56.0 on the workspace's Chromium). **Left for later:** ideas list 26. **GitHub:** the release (`d1f0096`) passed in Chromium, 1,975 of 1,975; WebKit failed 2 of 1,630, both new checks that the converter box stays put when the data lands. They measured before typing, and in WebKit a longer amount's smaller size moves the box 2 px by itself; measured once typed (`e7f1ce7`, tests only) it doesn't move, and both engines pass: 1,975 and 1,630 (7 skips). Pages deployed 2.46. Receipt: Q44 · Light to medium → n/a · about 25 steps · tokens not available (this project thread has no usage report) · 1 full test run.

## Q45 · Motion: Lighter Sheets and Charts
**Render:** 22 Dec 2026, 22:53, Ivan: "render all of them and build them all in order 1 after another, ill let the coordinator spawn the right thread when appropriate" · scope as below, with the defaults written here · **Build:** go-ahead given in the same message, in order after Q44 · shipped as 2.47 (the version before is b2869d2)
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: Q44 live. · Effort: Medium.
Notes: [Suki speed: findings and render plan](https://claude.ai/artifact/Uk82hWTYvEiNzADeUkUDjU). *Default if unanswered:* no wireframe or prototype, as nothing new appears on screen (as Q42, Q43).

**Goal:** sheets start moving sooner, and the charts keep up with the finger.
**Agreed:**
1. Opening or closing a sheet draws only the sheet (`openSheet()`, `closeSheet()`), leaving the page behind alone. Saving, editing and deleting still redraw the page. Every caller is checked.
2. The tab bar is redrawn only when it changes, and `keepBars()` reads no positions with motion off.
3. Sliding along Spending's chart moves the highlight and keeps the chart. Rate history skips movements that stay on the same point.
4. Screen IDs and part names are stamped once per redraw, not twice (the observer's `takeRecords()` after `SCR.screen()` and `SCR.sheet()`).
**Out of scope:** parts kit changes (PK1, PK2), sorting and date caches, the look or timing of any movement.
**Touches:** `js/ui.js`, `js/events.js`, `js/history.js`, tests, `MAINTAINING.md`, `CHANGELOG.md`.
**Risks:** something behind a sheet not updating.
**Found in the scratch copy:** a sheet-only redraw skipped `tipsAfterRender()`, so `test_onboard.py`'s "the first details sheet shows the drag-down tip" failed. The tip must stay. `test_motion.py` wasn't finished on the scratch copy, so nothing is known about it yet.
**Done when:** on the same test (300 purchases, processor slowed 4×), opening a purchase from Spending takes at least 40% less time than on 2.43 (about 120 ms) and closing it at least 70% less (about 107 ms); pages match before and after with a sheet open and closed; the full suite passes in Chromium and WebKit, tips and motion included.
**Checks:** new checks that opening and closing a sheet leaves `#app`'s contents in place, that a save, edit and delete still update the page, and that the chart survives a slide; full suite once.
**For your iPhone:** 1. Open and close a few purchases quickly. 2. Slide along Spending's chart. 3. Edit a purchase: the list updates.

**Debrief (2.47):** The default was used: no wireframe or prototype. **1:** `openSheet()` and `closeSheet()` call `drawSheet()` in `ui.js`; `closeSheet(true)` also redraws the page, for the closes that change it (a new or edited purchase, a deleted price note, Done on a Smart add purchase, a saved backup, Continue on the welcome card). **2:** `drawTabs()`, for the tab bar, iPad's top tabs and the Mac sidebar; `keepBars()` measures nothing with motion off. **3:** `headChanged()` and `spendHead()`; `hPick()` stops when the day and the news dot are the same. **4:** `named()` in `SCR`. **Decided within scope:** the page is still redrawn when it would come out different (`pageStale()`: a new day, the pane on iPad and Mac, the Till with notes in the air or its drawer out); the box or button behind a sheet lets go of the cursor, as a redraw made it do, so the keyboard goes down; the bars' opacity transition in `app.css` is gone, because with the chart kept it would have started fading, and picking a bar has always been instant. **The two from the scratch copy:** the drag-down tip still shows (`test_onboard.py`, 37 of 37) and `test_motion.py` passes (95 of 95). **Screens:** none. **Saved data:** none. **Measured** (300 purchases, Chromium, processor slowed 4×, script time, medians of 8): opening a purchase 131 ms on 2.43 and 35 ms now (74% less); closing it 107 ms and 16 ms (85% less); each bar on the chart 37 ms and 24 ms. **Compared with 2.46:** 66 screenshots (iPhone light and dark, iPad, with a sheet open and closed) match to within a rounding of colour nobody could see (at most 4 in 255, in spots under 14 points wide). **Tests:** new `test_lighter.py`, 93 checks. Full suite in Chromium: all 1,975 existing checks passed first time; one new check timed out, because it typed into the Log sheet before the sheet had put its cursor in the first box (2.46 does the same when forced; too fast for a person). It now waits for the cursor. Playwright 1.56.0 on the workspace's Chromium. **For your iPhone:** the three above. **Left for later:** nothing. **GitHub:** the release (`c862cfc`) passed in WebKit, 1,723 of 1,723 (7 skips); Chromium failed one of 2,066, `test_windows.py`'s "delete a price note". An alert that's been cancelled stays in the page, unseen and letting taps through, for 30 ms with motion off; closing one is now quick enough that the test met the old and the new alert together. The test now looks past the leaving one (`28442c6`, tests only), and both engines pass: 2,068 and 1,723 (7 skips). Pages deployed 2.47. Receipt: Q45 · Medium → n/a · about 35 steps · tokens not available (this project thread has no usage report) · 1 full test run.

## Q46 · Docs: Archive Finished Handoffs
**Render:** 22 Dec 2026, 22:53, Ivan: "render all of them and build them all in order 1 after another, ill let the coordinator spawn the right thread when appropriate" · scope as below, with the defaults written here · **Build:** go-ahead given in the same message, in order after Q45 · shipped with no app version (commit `886708b`)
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

**Debrief (no app version):** The default was used: no wireframe or prototype. **1:** 45 of the 48 blocks moved to `HANDOFF_ARCHIVE.md` in their old order, and this one followed when it shipped, so 46 are there. `HANDOFF.md` keeps Q40 and the "Q31 to Q40 · shared" block it needs; it went from 205 KB to about 4 KB. **2:** the app, tests and `MAINTAINING.md` are untouched. **Decided within scope:** the shared block stays whole in `HANDOFF.md` until Q40 ships, and the archive's opening lines say where it is; past approvals in `RENDER_QUEUE.md` still say "as written in HANDOFF.md", with a note by the links that shipped ones are in the archive. **Checked:** compared with the old file block by block: every block is in exactly one of the two files, unchanged (this one gained only its Build stamp and this Debrief), and every link between the docs works. **For your iPhone:** nothing; no screen changed. **Left for later:** nothing. Receipt: Q46 · Light → n/a · about 15 steps · tokens not available (this project thread has no usage report) · no full test run (documentation only).

## Q47 · Fixes: Other Apps' Offline Copies
**Render:** 25 Dec 2026, 18:28, Ivan: "yes", asked whether to do this fix next · scope as below · **Build:** the same answer · shipped as 2.47.1 (the version before is ec0f110)
For: Ivan · Builder: Claude · Repo: imperialfox/Suki · Needs: nothing. · Effort: Light.

**Goal:** Lastlayer, and any other app at the same web address, still opens offline after Suki updates.
**Agreed:** `sw.js`, on taking over, deletes only caches whose name starts `suki-`, other than its own current one.
**Out of scope:** anything else in `sw.js`; the app.
**Done when:** a test fails on 2.47 and passes on this version; the full suite passes.

**Debrief (2.47.1):** One line in `sw.js`. All Suki's cache names, old ones too, start `suki-`, so they're still cleared. `test_offline.py` puts another app's cache beside an old Suki one and updates the helper: on 2.47 both went, now only Suki's does. Lastlayer had the same fault and fixed its half in 0.10.1. **For your iPhone:** nothing to see; open Suki once online to get it.

## Q48 · Interface: Plain Wording
**Render:** 27 Dec 2026, 13:25, Ivan: "im happy with the suggested on all of them, render it" · scope as below · **Build:** 27 Dec 2026, 13:38, Ivan: "build all thats rendered, dont wait for me" · shipped as 2.48 (the version before is 76a8843)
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

**Debrief (2.48):** All 41 lines are in as suggested, with the app's own counts, plurals and curly quotes. Row 16 uses its default: "this" for one purchase, "these" for several. **Decided within scope:** three of the longer lines were cut short in Settings at 375 px (Export a backup, Erase all data, Towns for Location), so those rows now wrap onto a second line with the `.wrap` style Last rate check already used. "Suki doesn't save these prices" stays a heading, so it has no full stop. **Tests:** the word-for-word checks now look for the new lines. The full suite passed, 2,069 of 2,069 in Chromium, and the changed screens were looked at at 375 px in light and dark. **Left for later, to ask Ivan:** the Export sheet's ready message still leaves out the learned words, and Rate history's no-signal line still says "Connect once to load the history since…" while the empty page now says "Go online once"; neither was on the list. **For your iPhone:** Settings, Rate history and Calendar: the new lines read well and none looks cramped.

## Q49 · Quick Till: Moving Paper and Real Coins
**Render:** 27 Dec 2026, 13:35, Ivan: "feels good, im happy with that, render it" · scope as below · **Build:** 27 Dec 2026, 13:38, Ivan: "build all thats rendered, dont wait for me" · shipped as 2.49 (the version before is 284ae7a)
For: Ivan · Builder: Claude · Repo: imperialfox/Suki, from 2.47.1 · Needs: nothing. · Effort: Medium to heavy.
Prototype: [Till paper and coins](https://claude.ai/artifact/UVUkqMuTBi7Akgeii7H9y8), version 1798378346-bf7a: the real 2.47.1 app with the new drawer on top. Its sources, the picture makers and the checks are in the Suki project files, `graphical-fidelity/moving-paper-prototype/` (`paper.js` holds every number).

**Goal:** the till's money looks and moves like real paper and metal, the page stays still when the drawer opens and shuts, and nothing hitches.
**Agreed:**
1. **Notes:** well-used paper under a brushed steel clip. They bend and settle with the drawer's speed and stops, and new cash drops onto the pile. Movement is Subtle (amount 0.5). Replaces the notes' and coins' `drawerJiggle` (Q20).
2. **Coins:** worn, dull metal, in the drawer and in the change row.
3. **Note buttons:** the slim weave (H2). The 20 keeps its clean shine and bronze ring, because it's a coin, not a note.
4. **Shutting has weight:** a steady 1,250 pt/s² push from 80 pt/s or the finger's own speed, landing with the cash box's knock. It can be caught mid-way. Replaces the 0.35 s shut; opening is unchanged.
5. **The page stays still:** opening moves nothing below the drawer's own area and never makes the page taller. The tray, handle and buttons move by transform; the change amount slides down to where the little notes were, and they fade while the drawer is open.
6. **Overflowing, from ₱50,000:** loose, angled notes, a thicker stack, mounded coins and one rolled out of its cup. Shut, real note ends show under the cash box instead of the flat strips (`#tillPeek`).
7. **Smoothness:** no layout work per frame, nothing drawn while hidden or settled, and typing only touches the change pieces that differ (`renderCash` re-adds them all today).
8. Reduce Motion: no paper or coin movement, only the fades. Dark mode matches light.
**Out of scope:** opening's spring, the fullness curve (`drawerLevels`), the note flights and their setting, wording (Q48), the Mac and iPad layouts, and the other fidelity findings.
**Touches:** `js/gestures.js`, `js/events.js`, `js/screens.js`, `css/app.css`, a new file for the paper, two pictures (about 220 KB together), `index.html` and `sw.js` (both saved for offline), the drawer tests, the element sheet, MAINTAINING.md (Q18 to Q21).
**Risks:** the prototype's note buttons stretch on iPad, so fix and show that. The two-finger haul and the maker's mark (Q21) must still work in the fixed 266 pt opening. A change row that wraps onto more lines still moves Log this bill. `zoom` keeps the tilted drawer sharp in Chromium only; Safari is unchecked. The pictures mustn't slow the start (Q44).
**Done when:** it matches the prototype at 375 and 402 px in light and dark; the page's height and Log this bill don't move between shut and open; no page errors; it works offline; button labels still read aloud; the full suite passes.
**Checks:** the changed test files while building, frame timing on a slowed browser against 2.47.1, the full suite once.
**For your iPhone:** open and shut the drawer slowly, then flick it: the notes shift a little and nothing below jumps. Type 60000: the till overflows, and shut, note ends show. The notes and coins look sharp, and typing stays quick.

**Debrief (2.49):** Built from the prototype's sources, with its numbers unchanged. The money lives in a new `js/paper.js`; the drawer is a fixed window moved by transforms. **Decided within scope:**
- The change row's note patterns are a third small picture (24 KB), so the three come to 250 KB. They load after the launch, and plain money shows without them.
- The 5¢ and 1¢ coins keep a number you can read.
- On a slow device the money is drawn less often, so the drawer itself keeps moving smoothly.
- Every shut now lands with a knock, gentle from a tap and harder from a flick. Before, only a hard shut did.
- iPad's note buttons repeat the weave instead of stretching it.
- The prototype's page also held other fidelity fixes (the Tools tiles, chevrons, sheet colour); they aren't in Q49, so they were left out.

**Tests:** `test_drawer.py`, `test_drawerfill.py` and `test_haul.py` describe the new drawer, including the page's height and Log this bill staying put on every frame, and `test_offline.py` checks the pictures with no connection. The screens were compared with the prototype at 375 and 402 px, light and dark, and looked at on iPad. On a browser slowed 4×, opening and shutting stay close to 2.48's speed, typing is much quicker, and the change from ₱5,000 to an overflowing till is a little slower. **Not checked:** how smooth and how sharp it is on a real iPhone. **For your iPhone:** open and shut the drawer slowly, then flick it: the notes shift a little and nothing below jumps. Type 60000: the till overflows, and shut, note ends show. The notes and coins look sharp, and typing stays quick.

## Q50 · Layout: Mac and iPad Pages and Sidebar
**Render:** 27 Dec 2026, 15:55, Ivan: "fantastic, thats how i want it, render" · scope as below, with its defaults · **Build:** 27 Dec 2026, 15:56, Ivan: "build all thats set for render, dont wait for me" · shipped as 2.50, fixes 2.50.1 and 2.50.2 (the version before is 213581e)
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

**Debrief (2.50):** All eight agreed points are in, folded into the app's own screen code, with the default for Recent (this device only, with its fold, not backed up, cleared by Erase all data). **Decided within scope:** the green, orange and teal widgets are a shade deeper than in the prototype, because white on them measured about 2.5 to 1; every widget is now 3 to 1 or more in light and dark. Storage and recovery warnings stay above the widgets, as they need seeing. New decisions S09 (the plain sidebar) and S10 (the tool widgets). **Screens:** SK-001 to SK-005, and SK-006, SK-025 and SK-029 for the sidebar beside them. **iPhone:** 114 pictures at 390 × 844, 375 × 667 and 852 × 393, light and dark, match 2.49 pixel for pixel. **Tests:** new `test_wide.py`; the full suite ran once in Chromium (2,151 passed); the seven checks that still expected the old iPad and Mac pages were updated, and their files then passed. The five pages were compared with the prototype at 1440 × 900, 820 × 1180 and 1180 × 820 in light and dark. **Not checked:** how it feels on a real iPad and in Safari on a Mac. **Left for later, to ask Ivan:** whether the iPhone's tool tiles become widgets too. **2.50.1:** GitHub's wider font showed "Rate history" running to the edge of its widget at 820 pt, in both engines (its only failure). Below 900 pt a long name took a second line. **2.50.2:** the same at every width, as 1100 beside the sidebar was as tight; `test_wide.py` checks seven widths from 700 to 1440 with much wider lettering too. **Receipt:** Q50 · Heavy → n/a (no usage report in this session) · ~80 steps · 1 full test run.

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
**Render (updated):** 27 Dec 2026, 18:51, Ivan: "okay render it and build" · scope: Q40 moved from kit 1.3.0 to kit 1.6.0 (it was named "Kit 1.3.0, Zoom and Contrast"), as written below, with its defaults · **Build:** asked for in the same message; starts in its own thread once kit 1.6.0 has shipped · shipped as 2.51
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

**Debrief (2.51):** All six agreed points are in, with both defaults (S11, the tab bar as it was; Export a backup first ends in Settings). 1.5.1's start-in-place highlight and Suki's own `BAR_SEL` code work side by side, so that code stays. **Decided within scope:** the cash box, the drawer and its handle still don't zoom, because two fingers push notes there. Row swipes and sheet drags wait while zoomed too. Under Increase Contrast the greys, the lighter tints and the glass also had to change to reach 4.5:1, and the change row's worn-coin pictures become plain coins with numbers. **Put right on the way:** if the safety copy couldn't be kept, Erase all data now closes its alert and says so. **Screens:** SK-013 is an alert; everything else looks the same unless Increase Contrast is on. **Tests:** new `test_access.py`; the ones that looked for the Erase sheet, its gap or the old pin were updated; the full suite ran once in Chromium (2,238 passed). **Not checked:** Safari on a real iPhone, VoiceOver, a real pinch. **Left for later:** following the iPhone's text size. **2.51.1:** GitHub's WebKit run read the picked tab's name at 4.45 to 1 in dark mode with Increase Contrast on, as light text passing under the bar showed through. The bar is solid there now (5.27 to 1) and the hint grey is lighter. It also read a heading at 4.43 while half under the bar's rim; the test now reads a line once it's clear of the bar. **Receipt:** Q40 · Light to medium → n/a (no usage report in this session) · ~100 steps · 1 full test run.
