---
id: smoke
title: Quick tour of every tab
start: onboarded
platforms: android,ios
nightly: true
turns: 20
---
## Goal
A cheap health check: sign in, open every bottom tab and the You page once, and confirm each one loads without a crash, an error page or a blank screen.

## Steps
1. Sign in with e-mail as the base brief says (the test e-mail, then the test password in the 6 code boxes).
2. On Home ("Today" at the top), wait for the four circles to load.
3. Tap the bottom tab "Chats", then the next tab after "+" (its label is the store's main tool, usually "Orders"), then "Tools".
4. Tap "+" in the middle of the bottom bar, look at the sheet, close it.
5. Back on Home, tap the round avatar at the top right ("You: plan, team, settings").
6. On the You page, open "Settings", then go back to Home.
7. Write the report. One screenshot per screen is enough: do not explore deeper.

## Checks
- [smoke-1] After "Verify & sign in", Home opens and shows "Today" without asking for setup again.
- [smoke-2] Home shows the circles "Need you", "Sales today", "New leads" and "Pidiga replied" with numbers (0 is fine).
- [smoke-3] The bottom bar shows "Home", "Chats", a "+" button, a main tool tab and "Tools", none cut off.
- [smoke-4] "Chats" opens with the tabs "All" and "Needs you" (an empty "No chats yet" is fine).
- [smoke-5] The main tool tab opens its list (for Orders: "No orders yet" or a list of orders).
- [smoke-6] "Tools" opens with the title "Tools" and a "Find a tool" search box.
- [smoke-7] "+" opens a sheet titled "What do you want to make?" and it closes again.
- [smoke-8] The You page lists "Team", "Settings", "Delete account", "Sign out" and a "Version" line.
- [smoke-9] "Settings" opens and shows "Business details".
- [smoke-10] No screen shows "This page did not load", "Something went wrong" or a spinner for more than 10 seconds.

## Do not
- Do not create, edit or delete anything in this suite. Do not tap "Sign out" or "Delete account".
- Do not tap any card on Home that starts a setup task (Connect WhatsApp, ads, Instagram).
