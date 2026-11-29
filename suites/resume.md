---
id: resume
title: Leave the app and come back
start: onboarded
platforms: android,ios
nightly: false
turns: 30
---
## Goal
Sellers get interrupted by calls and WhatsApp all day. Leave the app in the middle of tasks, come back, and close it fully, and check nothing is lost or broken.

## Steps
1. Sign in with e-mail. Open "Tools" → "Products" → add button → "Type it in".
2. Type "QA Resume Test" in "Name" and "250" in "Price". Do not save.
3. Android: go to the home screen with `adb shell input keyevent KEYCODE_HOME` and wait about 20 seconds. iOS: the tools have no Home gesture, so skip steps 3–4 and say so.
4. Android: come back with `adb shell input keyevent KEYCODE_APP_SWITCH` and tap the Pidiga card. Look at the form.
5. Save the product if the fields are still there; if not, note it and add it again. Then remove "QA Resume Test" (press and hold → "Remove product" → "Remove").
6. Close the app fully (iOS: `gesture.sh relaunch`; Android: recent apps, swipe Pidiga away, open it from the launcher).
7. Check where it opens. Open "Chats", the main tool tab and "Tools" once each.
8. On Home pull down to refresh (Android: first leave and come back once more as in steps 3–4).

## Checks
- [resume-1] Android: coming back after 20 seconds shows the same "New product" form, not the sign-in screen.
- [resume-2] Android: the typed name and price are still in the form (report if they were cleared).
- [resume-3] Saving after coming back shows "Product added" and the product is in the list.
- [resume-4] "QA Resume Test" is removed at the end with the toast "QA Resume Test removed".
- [resume-5] After closing the app fully it reopens signed in, on Home ("Today"), without asking for a code.
- [resume-6] Chats, the main tool tab and Tools load after the restart without an error card.
- [resume-7] Coming back to Home and pulling down refreshes the circles without a blank screen.

## Do not
- Remove only "QA Resume Test". Do not edit or remove other products.
- Do not sign out or change settings in this suite.
