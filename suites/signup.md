---
id: signup
title: Sign up with e-mail to "You're live"
start: new
platforms: android,ios
nightly: true
turns: 50
---
## Goal
As a brand-new seller, sign up with the e-mail path and walk every setup step to "You're live!" and the Home tab, choosing the simple shop path.

## Steps
1. Sign in with e-mail (test e-mail, then the test password in the code boxes). This account has no store yet.
2. On "Welcome to Pidiga", read the three cards, then tap "Start new".
3. "What do you do?" (Step 1 of 4): tap "Food & bakes", check "Which fits best?" and pick "Bakery & home food". Business name: "QA Agent Bakes".
4. "Your WhatsApp number": if it is already filled, keep it. If it is empty, type the test phone number from `briefs/private.md`. If that file has no test phone number, stop here and report the step as blocked. Never invent a number.
5. Tap "Continue". On "What do you need help with?" tap "Sell and take bookings" only, read "Your next steps", tap "Continue".
6. Plan step ("Pick a plan" on Android, "Your free trial" on iOS): wait for the cards, keep the preselected one, tap "Start 14-day free trial" / "Start free trial". Nothing is charged; this is allowed in this suite only. If the step moves on by itself, note it.
7. "How do people buy from you?" (Step 2 of 4 · Shop): keep "Pick & pay" (and "Made to order" if preselected). Leave "Your UPI ID" empty, make sure "Cash on delivery" is on, tap "Continue".
8. "What do you sell?" (Step 3): tap "Add a product", type name "QA Plum Cake" and price "450". Tap the button that now reads "Use these 1 products" (note the wording).
9. "Let Pidi answer your WhatsApp" (Last step): tap "Use Pidiga's number for now".
10. "You're live!": read every row, then tap "Go to my home". If a sheet asks for a WhatsApp number, tap "Later".

## Checks
- [signup-1] A new account sees "Welcome to Pidiga" with "Start new", not the Home tab.
- [signup-2] Step 1 shows "What do you do?" with six tiles incl. "I sell products", "Food & bakes", "Salon & care", "Classes".
- [signup-3] "Continue" on step 1 stays disabled until a tile, a business name and a 10-digit number are in.
- [signup-4] After Continue the next screen is "What do you need help with?" with "Get more customers", "Sell and take bookings", "Run my academy".
- [signup-5] The plan step shows plan cards (or moves on by itself) with "14 days" free trial words, and no price is charged.
- [signup-6] "How do people buy from you?" shows "Pick & pay", "Made to order", "Book a time", "Ask, then quote" and a "Cash on delivery" switch.
- [signup-7] "What do you sell?" shows "Photos", "WhatsApp catalogue", "Insta or web link" and an "Add a product" row.
- [signup-8] The WhatsApp step shows "Connect WhatsApp" and "Use Pidiga's number for now"; no raw text such as "pending-…" shows.
- [signup-9] "You're live!" shows the store name "QA Agent Bakes" with "1 items" (or "1 item") and a "Go to my home" button.
- [signup-10] Home opens on "Today" and Tools → "Products" lists "QA Plum Cake" at ₹450.
- [signup-11] The whole flow never shows an error card or a blank screen; each Continue answers within 10 seconds.

## Do not
- Never tap "Connect WhatsApp", "Continue on Facebook", "Reconnect …", "WhatsApp catalogue" or "Insta or web link".
- On "You're live!" do not tap "Status", "Share link" or "QR poster".
- Do not pick "Get more customers" or "Run my academy" (ads and academy paths are not part of this suite).
