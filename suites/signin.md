---
id: signin
title: Sign-in methods
start: onboarded
platforms: android,ios
nightly: true
turns: 40
---
## Goal
Check every way into the app: the e-mail code path in depth (typing, pasting, a wrong code, resend) and that the WhatsApp, Google and Apple options are present and can be left safely.

## Steps
1. On "Sign in to Pidiga", note what shows above the fold: "WhatsApp number" with "+91", "Get code on WhatsApp", "or continue with", then the other buttons. Scroll if needed.
2. WhatsApp: leave the number box empty and look at "Get code on WhatsApp". Do not type a number.
3. Google: tap "Continue with Google". When a browser sheet or the iOS "wants to use google.com to Sign In" alert appears, tap Cancel / Back. Do not pick an account.
4. Apple (iOS only): tap the "Sign in with Apple" button. When Apple's sheet appears, close it. Do not continue.
5. Tap "Continue with Email". Tap "Send login code" with the box empty, then type "qa-wrong" and look at the result, then type the test e-mail and tap "Send login code".
6. Wrong code: type "000000" in the code boxes and tap "Verify & sign in".
7. Tap "Resend code" once. Then tap the e-mail address link at the top to go back, and send the code again.
8. Type the test password into the code boxes in one go (one type command, all 6 digits). Before tapping Verify, look at all 6 boxes.
9. Note: on iOS the type tool pastes, so step 8 already tests a paste; on Android it types keys. If one-go entry fails, clear the boxes and tap "Paste code" and report what it says (e.g. "No code copied yet…").
10. Tap "Verify & sign in" and confirm Home opens.

## Checks
- [signin-1] "Get code on WhatsApp" stays disabled (faded) while the WhatsApp number box is empty.
- [signin-2] "Continue with Google" opens a Google sign-in sheet or browser, and backing out returns to "Sign in to Pidiga" with no error, or a plain error in words.
- [signin-3] iOS only: a "Sign in with Apple" button shows and closing Apple's sheet returns to the sign-in screen without a crash.
- [signin-4] "Continue with Email" opens "Sign in with email" with an "Email address" box and the hint "We'll email you a 6-digit code".
- [signin-5] "Send login code" is disabled while the e-mail box is empty.
- [signin-6] After sending, the screen reads "Enter the 6-digit code sent to your email" with 6 boxes and a "Paste code" button.
- [signin-7] "Verify & sign in" stays disabled until all 6 boxes are filled.
- [signin-8] A wrong code shows a clear message in words, e.g. "That code didn't work. Check it, or get a new one." (no raw error text).
- [signin-9] "Resend code" gives visible feedback ("Sending…", or "Please wait a minute, then ask for a new code.") and keeps you on the code screen.
- [signin-10] Typing the 6 digits in one go fills boxes 1 to 6 in order, with no digit dropped or shifted.
- [signin-11] After "Verify & sign in" with the test password, Home ("Today") opens.

## Do not
- Never type a phone number, never tap "Get code on WhatsApp" or "Open WhatsApp".
- Never complete Google or Apple sign-in, never pick or add an account.
- Do not tap "Resend code" more than twice (rate limits).
