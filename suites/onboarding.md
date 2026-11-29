---
id: onboarding
title: Setup steps, choices and back navigation
start: store
platforms: android,ios
nightly: true
turns: 50
---
## Goal
The store exists and setup waits at its first question. Test each step's choices and rules (payment choices, the plan step, skip paths, going back) and finish setup.

## Steps
1. Sign in with e-mail. Setup opens on "What do you need help with?" ("Step 1 · One more tap").
2. Tap the back arrow ("Back"). On "What do you do?" change the tile to "I sell products", pick "Clothing & jewellery", keep the business name, tap "Continue".
3. Goal: tap nothing and look at "Continue". Then tap "Sell and take bookings", tap "Get more customers" too and read how "Your next steps" changes, untap "Get more customers", tap "Continue".
4. Plan step: wait for the cards. Tap a different card, then back to the first one, then tap "Start 14-day free trial" (Android) / "Start free trial" (iOS). Allowed here: nothing is charged.
5. "How do people buy from you?": untap every buying choice and look at "Continue". Tap "Pick & pay" again.
6. Payment: type "qa" in "Your UPI ID" and read the error. Then type "qa.test@okicici" and see the error go. Clear the UPI box again.
7. Turn "Cash on delivery" off (UPI empty) and look at "Continue". Turn it back on and tap "Continue".
8. "What do you sell?": tap "Add a product", type "QA Kurti", then tap "Remove" on that row. With an empty list, read the note under the button and tap "Continue" (skip path).
9. On "Let Pidi answer your WhatsApp" tap the back arrow twice and check your earlier choices on "How do people buy from you?" are kept. Go forward again with "Continue".
10. Tap "Use Pidiga's number for now". On "You're live!" read the rows and tap "Go to my home".

## Checks
- [onboarding-1] Setup opens on "What do you need help with?", not on the Home tab.
- [onboarding-2] The back arrow goes to "What do you do?" with the earlier tile and business name still filled.
- [onboarding-3] On the goal step "Continue" is disabled with nothing picked and shows "Pick at least one" in the next steps.
- [onboarding-4] The plan step shows at least one plan card that can be picked (radio changes), or moves on by itself; either way no payment screen opens.
- [onboarding-5] With no buying choice picked, "Continue" on "How do people buy from you?" is disabled.
- [onboarding-6] "qa" in "Your UPI ID" shows "That UPI ID looks off. It should look like name@okicici."
- [onboarding-7] With UPI empty and "Cash on delivery" off, "Continue" is disabled; with it on, Continue works.
- [onboarding-8] A disabled Continue explains why on screen (if not, report it: earlier runs found no explanation).
- [onboarding-9] With no products the items step shows "Nothing to add yet? Continue, and add them later in Products." and the button reads "Continue".
- [onboarding-10] Going back from the WhatsApp step keeps the earlier picks (Pick & pay on, Cash on delivery on).
- [onboarding-11] "You're live!" opens after "Use Pidiga's number for now" and "Go to my home" opens Home ("Today").
- [onboarding-12] The progress dots at the top never cut off at the right edge and the eyebrow reads "Step 2 of 4 · Shop" / "Step 3 of 4 · Shop" on those steps.

## Do not
- Never tap "Connect WhatsApp", "Continue on Facebook", "WhatsApp catalogue" or "Insta or web link".
- Do not finish with a UPI ID saved: clear it before leaving the payment step.
- On "You're live!" do not tap "Status", "Share link" or "QR poster".
