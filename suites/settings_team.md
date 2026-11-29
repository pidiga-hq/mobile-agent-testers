---
id: settings_team
title: Settings and Team
start: onboarded
platforms: android,ios
nightly: false
turns: 40
---
## Goal
Walk the You page and Settings like an owner: business details, payment ways, language, notifications and plan, then open the Team invite form without sending an invite.

## Steps
1. Sign in with e-mail. On Home tap the avatar at the top right. Read the You page.
2. Open "Settings". Read the sections ("Business", "Your tools", "Plan", "More") and scroll to the end.
3. Open "Business details". Tap "Change" on "Business name", add " QA" at the end, tap "Save", then change it back and Save again.
4. Back in Settings open "Payments" (or "Payment gateway"). Open "Ways customers pay". Try to switch "Cash on delivery" off while "UPI and bank transfer" has nothing set, and read the message. Leave Cash on delivery on.
5. Look at "Online payments" / "Payment gateway" and go back without opening a key form.
6. Open "Language". Look at "App language" and "WhatsApp messages to you", then go back without changing them (the language suite covers switching).
7. Open "Notifications". Read the switches. Do not change them.
8. Open "Plan & usage". Read it. Do not tap any upgrade, subscribe or pay button.
9. Back on the You page open "Team". Read the list, then tap "Invite by WhatsApp or email".
10. In "Invite someone" type "QA Helper" in "Their name". Switch "Send invite by" between "WhatsApp" and "Email" and read the preview "… will get". Then close the form.

## Checks
- [settings_team-1] The You page shows "Plan", "Team", "Settings", "Delete account", "Sign out" and "Version …".
- [settings_team-2] Settings shows "Business details", "WhatsApp numbers", "Notifications", "Language" and "Help", with no label cut off.
- [settings_team-3] "Business details" shows "Your name", "Business name", "Business type", "Pickup address" and "GSTIN".
- [settings_team-4] Saving the business name shows "Saved" and the new name stays after leaving and reopening the screen.
- [settings_team-5] "Ways customers pay" shows "Cash on delivery" switched on and "UPI and bank transfer".
- [settings_team-6] Switching off the last way to pay is refused with "Keep at least one way to pay switched on." (or the switch stays on).
- [settings_team-7] "Language" shows "App language" with English, മലയാളം and हिन्दी choices.
- [settings_team-8] "Notifications" shows "App notifications" and "Morning email digest (9 AM)" or "Phone notifications".
- [settings_team-9] "Plan & usage" opens with the title "Your plan" and shows the plan name or trial.
- [settings_team-10] "Team" shows the owner with "Owner" and "(you)", and the rules "Who can do what".
- [settings_team-11] The invite form shows "Their name", "WhatsApp number" or "Email address", and the button reads "Send WhatsApp invite" or "Send email invite" to match the choice.

## Do not
- Never tap "Send WhatsApp invite", "Send email invite", "Resend" or "Remove" on the Team page.
- Never paste keys, add a bank account, or connect a gateway. Never open "Help" (it opens WhatsApp) or "WhatsApp numbers" → connect.
- Do not tap "Send a test notification" or "Turn on notifications". Leave the business name as it was.
