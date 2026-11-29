---
id: offboarding
title: Sign out, sign back in, delete account
start: onboarded
platforms: android,ios
nightly: true
turns: 40
---
## Goal
Sign out and back in, then walk the whole delete-account flow. The final delete is confirmed only on a throwaway pool account; the account is recreated nightly.

## Steps
1. Sign in with e-mail. Note the store name on Home.
2. Open the avatar (top right) → "Sign out". In the sheet tap "Cancel" first and check you stay signed in.
3. Tap "Sign out" again and confirm with "Sign out".
4. On "Sign in to Pidiga" sign in again with e-mail (test e-mail, test password).
5. Check Home shows the same store, and Tools → "Products" still lists the 2 "QA" products.
6. Open the avatar → "Delete account". Read every card. Tap "Only want to close … ? Delete just this store", read that screen, and use "Go to Delete account" (or Back) to return.
7. Look at "Delete my account" before typing. Then type "delete" (lower case) in the box "Type DELETE to turn on the button below".
8. Tap "Delete my account". A sheet "Delete this account?" opens.
9. Decide: confirm with "Delete for good" ONLY if the test e-mail you signed in with starts with "qa-agent-". In every other case tap "Cancel", report that you stopped, and skip step 10.
10. After deleting: check the app returns to "Sign in to Pidiga". Sign in once more with the same e-mail and code, and check the app treats you as new ("Welcome to Pidiga"). Stop there: do not tap "Start new".

## Checks
- [offboarding-1] "Sign out" opens a sheet "Sign out of Pidiga on this phone?" with "Sign out" and "Cancel".
- [offboarding-2] "Cancel" closes the sheet and the You page stays.
- [offboarding-3] Confirming "Sign out" shows "Sign in to Pidiga" within 5 seconds.
- [offboarding-4] Signing back in opens Home with the same store name; no setup screens appear again.
- [offboarding-5] The 2 "QA" products are still in Products after signing back in.
- [offboarding-6] "Delete account" shows "Close your Pidiga account and every store you own." and a card naming the store that is deleted.
- [offboarding-7] "Delete just this store" says the store is your only store and offers "Go to Delete account".
- [offboarding-8] iOS only: if the plan is billed by Apple, a card "Cancel your App Store subscription first" shows (report whether it shows).
- [offboarding-9] "Delete my account" stays disabled until DELETE is typed; lower-case "delete" also turns it on.
- [offboarding-10] The sheet "Delete this account?" says "This cannot be undone." and offers "Delete for good" and "Cancel".
- [offboarding-11] After "Delete for good" (pool account only) the app shows "Sign in to Pidiga", and signing in again shows "Welcome to Pidiga".

## Do not
- Never tap "Delete for good" unless the signed-in test e-mail starts with "qa-agent-". This one rule overrides the base brief's "never delete the account".
- Never tap "Delete store" on the Delete this store screen.
- Never tap "Manage subscription" or open App Store settings.
