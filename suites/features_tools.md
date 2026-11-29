---
id: features_tools
title: Tools, automations and ads screens
start: onboarded
platforms: android,ios
nightly: false
turns: 40
---
## Goal
Open every tool on the Tools page and judge whether each one explains itself to a small seller: a clear title, one line on what it does, and a sensible empty state. Look only; never connect or start anything.

## Steps
1. Sign in with e-mail. Tap "Tools". Read the groups and their subtitles, then scroll to "Add more tools".
2. Type "zzz" in "Find a tool", read the result, clear it. Type "Auto" and check Automations shows.
3. Press and hold "Products" and pin it ("Pin to Today"). Go to Home and find it under "Quick tools". Then unpin it from Tools the same way.
4. Open each of these if shown, read the first screen, scroll once, go back: "Automations", "Sales bot", "Follow-ups", "Broadcast", "Posters & reels", "Instagram", "Ads", "Ad wallet", "Payments", "Stats", "Money".
5. In "Ads", open "Turn on Ads" if shown and read the three steps. Stop before any button that accepts terms, connects a Page or adds money.
6. In "Automations", open one recipe and read it. Do not switch it on.
7. Tap "+" on the bottom bar, read "What do you want to make?", close it.

## Checks
- [features_tools-1] Tools groups read "Talk with customers", "Sell and get paid", "Grow get more buyers", "Know how it's going" (or the same words split into title and subtitle).
- [features_tools-2] Each tool row shows a name and a one-line description that is not cut mid-word (report every truncated one).
- [features_tools-3] "zzz" in "Find a tool" shows "No tool by that name".
- [features_tools-4] Press and hold shows "Pin to Today"; after pinning a toast says "Pinned to Today" and Products shows under "Quick tools" on Home; unpinning shows "Removed from Today".
- [features_tools-5] "Automations" opens with "Messages Pidi sends by itself" or a list of recipes, or "Nothing to set up here".
- [features_tools-6] "Broadcast" opens; with no customers it reads "No broadcasts yet" and says to add customers first.
- [features_tools-7] "Posters & reels" opens; with no posters it reads "No posters yet".
- [features_tools-8] "Ads" opens with "No ads running yet" or "Turn on Ads" / "Three things, one time". On iOS Ads may be missing: report whether it shows, not as a bug.
- [features_tools-9] "Ad wallet", "Payments", "Stats" and "Money" each open with a title and no error card.
- [features_tools-10] No tool opens "Coming to the new look soon" or "This page did not load" (report each that does).
- [features_tools-11] The "+" sheet lists things to create or says "Nothing to create here yet".

## Do not
- Never tap "Ask" under "Add more tools" (it sends a request to the Pidiga team).
- Never connect WhatsApp, Facebook, Instagram, an ad account, a payment gateway or a domain. Never accept ads terms, top up, start an ad or buy a plan.
- Never switch on an automation, follow-up, sales bot or broadcast. Never create a poster or reel.
