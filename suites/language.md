---
id: language
title: App language: Malayalam and Hindi
start: onboarded
platforms: android,ios
nightly: false
turns: 30
---
## Goal
Many Pidiga sellers read Malayalam first. Switch the app language to Malayalam, then Hindi, and check the main screens are translated, fit on screen and switch back cleanly to English.

## Steps
1. Sign in with e-mail. Open the avatar (top right) → "Settings" → "Language".
2. Under "App language" tap "മലയാളം". Do not touch "WhatsApp messages to you".
3. Go back to Home. Look at the bottom bar, the circles and the cards.
4. Open "Tools" (now "ടൂളുകൾ"), then "Products", then the avatar → Settings. One screenshot each.
5. Note every English word left on these screens (product names and "Pidiga"/"Pidi" are fine) and every label that is cut or overlaps.
6. Go back to Language and tap "हिन्दी". Repeat steps 3–5 more briefly (Home and Tools only).
7. Go back to Language and tap "English". Check Home is English again.
8. Close the app fully and reopen it (iOS: `gesture.sh relaunch`; Android: open recent apps and swipe it away, then open Pidiga from the launcher). Check the language stayed English.

## Checks
- [language-1] "Language" shows "App language" with "English", "മലയാളം" and "हिन्दी", the current one ticked.
- [language-2] After picking മലയാളം the bottom bar reads "ഹോം", "ചാറ്റ്" and "ടൂളുകൾ" without leaving the screen.
- [language-3] Home headings and the four circles' labels are in Malayalam.
- [language-4] Settings' title reads "ക്രമീകരണങ്ങൾ" and "Business details" reads "ബിസിനസ് വിവരങ്ങൾ".
- [language-5] No Malayalam label is cut off or runs into another element (report each one with its screen).
- [language-6] After picking हिन्दी the bottom bar reads "होम", "चैट" and "टूल्स".
- [language-7] After picking English every screen visited is English again.
- [language-8] The chosen language is kept after the app is closed and reopened.

## Do not
- Do not change "WhatsApp messages to you" (it changes messages sent to the store's phone).
- Leave the app in English at the end.
- Do not edit products, settings or store text in this suite.
