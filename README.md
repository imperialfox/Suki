# Suki

![Version 2.51.1](https://img.shields.io/badge/version-2.51.1-blue)

**Current version: 2.51.1 · 27 Dec 2026.** See the [changelog](CHANGELOG.md) for what's new.

Suki is a personal travel companion for the Philippines. It checks your change, converts pounds and pesos, looks up prices and keeps track of what you spend. It's a Home Screen web app for iPhone, iPad and Mac, and works offline.

## What it does

- **Log what you spend** in a few taps, or in one line with Smart add ("jeep to cubao 14"), with categories, places and notes, and see it by day and by category. The place starts as the town you were in earlier that day, and an arrow fills the town you're in, worked out on your phone.
- **Check your change** before you walk away from the till.
- **Convert pounds and pesos** with a reference rate, even offline.
- **Look up prices**: official weekly averages from the Department of Agriculture (DA-AMAS) for selected groceries in Metro Manila (NCR) markets, plus your own price notes. Search understands Tagalog, English, misspellings and phrases like "1 kilo bigas".

The official prices are a snapshot for 26 October – 1 November 2026, bundled with the app so they work offline. They cover NCR markets only and aren't a live feed. Your own price notes are kept separate and are never treated as market averages.

## Tabs

- **Tools** (Home until 2.41): every tool on one page, where Suki opens. At the top, **Carry on** shows the tool you used in the last half hour, ready to pick up where you left off; after that it's **Your go-to**, the one you've used most in the last two weeks, and on a new phone **Start here** with Convert. When it's Convert, the card holds the converter itself, so you can type an amount straight away; Convert remembers which way round it was and the last amount. Under it: your two **Most used** tools, then **All tools**, six tiles that always stay in the same order (Convert, Quick Till, Log a purchase, Search prices, Spending, Rate history). Then a card to log a purchase (the form, or Smart add: type, say or paste a purchase in one line and check what Suki understood before saving; a note from the Siri Shortcut in Settings › Help can be pasted again and again, since lines already saved are skipped), today's exchange rate (tap it to open Convert; left out when Convert is at the top), your total and today's spending (tap either to open it in Spending) and your recent purchases. The gear opens Settings.
- **Till** (Quick Till): enter the bill, then type or tap the notes and ₱20 coins you hand over, to see the change due (shown as the notes and coins to expect) or what's still to pay. "Log this bill" saves it as a purchase. Each note you tap tips under your thumb and flies into the cash box (or slides into a slot: Settings › Accessibility › Note animation).
- **Search**: the official prices and the catalogue, plus your own purchases and price notes. Open an item for its official price, a link to the DA report and your price notes. Where there's a typical price, a strip under it shows it as a band, with a dot for each time you paid and a ring for each price note. All starts with a door to every price note.
- **Spending**: every purchase grouped by day, with category chips, a filter, details, editing, deleting (swipe left or from the details) and CSV export. Totals in pounds add each purchase at the rate of the day it was made. The + logs a purchase. A purchase that names a catalogue item links to that item's prices. The period's name opens the calendar, where days are tinted in three steps by how much you spent, and tapping a bar shows just that day.
- **Convert**: linked pound and peso boxes, handy amounts, and Refresh for the latest reference rate. Tap the rate for **Rate history**: how the pound-to-peso rate has moved (a month to all years since 2005), where today sits in the year, why it moved (the peso or the pound, against the dollar) and the news behind it, each note linked to the BSP's or the Bank of England's own record. No forecasts.
- **Settings**: backup and restore, price notes, the words Smart add has learned, storage, Erase all data, Accessibility (Reduce motion, note animation, Slow motion and Show screen IDs) and information about the app.

## Layouts

- **iPhone upright**: a floating tab bar at the bottom that stays full size, with the end of every page clear of it.
- **iPhone on its side**: a compact tab bar with icons beside their labels, All tools three across, and two columns under it on Tools.
- **iPad and Mac**: Tools, Till, Search, Spending and Convert are two equal columns, with what you do on the left and what you check on the right. On Tools the six tools are coloured widgets across the top. Search and Spending show details beside the list, and each column scrolls by itself. Sheets open in the middle of the screen.
- **iPad upright, or a narrower Mac window**: tabs at the top.
- **Mac, or iPad on its side**: a plain sidebar with every section and Settings. Under Search it lists the last five items you looked up (this device only), and under Convert it has Rate history.
- On a keyboard, Cmd (or Ctrl) + 1–5 switches sections and Esc closes a sheet.
- Light and dark appearance follow your device. Reduce Motion is respected: things fade instead of moving. With Increase Contrast on, colours are deeper so every word is easier to read.
- Pinch to zoom in on any page. Sheets and alerts work with a keyboard and VoiceOver.

## Offline

Open Suki once while online. After that it opens straight away from the copy saved on your phone, even with no signal or a weak one, and fetches any new version in the background for next time. Everything works offline except refreshing the exchange rate (the last saved rate is used). Rate history works offline too: rates from 2016 come with the app, and the newer days it has loaded are kept on your phone. When you're online, pull down on Tools or Spending to load an update straight away.

## Add it to your Home Screen

**iPhone or iPad**
1. Open the Suki website in Safari.
2. Tap the Share button (the square with an arrow).
3. Tap **Add to Home Screen**, then **Add**.

**Mac**
1. Open the Suki website in Safari.
2. Choose **File › Add to Dock**.

## Changing the icon safely

iOS only reads the icon and launch screen when the app is added to the Home Screen. To pick up a new icon without losing anything:
1. In Suki, go to **Settings › Export a backup** and save it to Files.
2. Remove Suki from your Home Screen.
3. Add it again from Safari (steps above).
4. Go to **Settings › Restore a backup** and choose the file.

The launch images in `splash/` are made from `icon-512.png` by `python tools/splash.py`.

## Your data and privacy

- Everything you enter stays on your device, in the browser's storage. There's no account, server or cloud sync.
- iOS can clear a website's storage if it isn't opened for a few weeks, so export a backup now and then. Suki reminds you after two weeks.
- Backups are JSON files named by month and device (for example "Suki backup · 2026-10 · iPhone.json"), so backing up again in the same month replaces that month's file in Files.
- Smart add reads what you type on your phone, with word rules. Nothing you type is sent anywhere, and no AI is involved.
- Location's arrow reads your position once, when you tap it (iPhone asks first). It's matched against the town outlines kept inside the app, so it works offline and is never sent anywhere. Suki doesn't track you in the background, and never asks when it opens.
- Refreshing the exchange rate contacts Frankfurter for the European Central Bank's rate (`api.frankfurter.dev`, then `api.frankfurter.app`). If neither answers, it falls back to the Currency API (`cdn.jsdelivr.net`, then `currency-api.pages.dev`). A new rate more than 10% from your saved one is only taken if the other service agrees, so it may ask both. Only the currencies are sent, never your records. A purchase logged for an earlier day asks the same services for that day's rate, sending only the date.
- Rate history asks Frankfurter (`api.frankfurter.dev`) only for the days it's missing, and keeps them on your phone, apart from your records and out of backups (they can be downloaded again). Only the currencies and dates are sent.
- This repository and its website are public. Don't add private or licensed content.

## Adapting it

- The catalogue (names, English names, other spellings) is in `js/catalog.js`.
- The official price snapshot is in `js/prices.js`. Item ids must match the catalogue.
- The town outlines for Location are in `js/towns.js`, made by `tools/towns.py` (see MAINTAINING.md).
- Categories, places and payment methods are at the top of `js/storage.js`.
- See [MAINTAINING.md](MAINTAINING.md) for how the code fits together, the tests and releasing.

## Stack and licence

Vanilla HTML, CSS and JavaScript with no frameworks or build step, a web app manifest and a service worker, hosted on GitHub Pages. It shares its foundations (offline support, layouts and tests) with Vocal Sessions, and since 2.31 its sheets, alerts, toasts and motion come from the same parts kit, [imperialfox/parts-kit](https://github.com/imperialfox/parts-kit) 1.2.0 (MIT, its licence in `tools/parts-kit/`), whose numbers follow [sdegenaar/liquid_glass_widgets](https://github.com/sdegenaar/liquid_glass_widgets) (MIT). Licensed under MIT; see [LICENSE.txt](LICENSE.txt).
