# Brief: Pidiga seller app (signed in as a test seller)

Read AGENT_BRIEF.md first: its tools, rules and final report all apply.
Then read `briefs/private.md`: it holds the test seller's sign-in details. If that file
is missing, test only the sign-in and onboarding screens and never submit a phone
number, e-mail or code.

## Sign-in
- Choose e-mail sign-in ("Continue with Email" or "Other ways", then e-mail). Never use the
  WhatsApp/phone code, Google or Apple.
- Type the test e-mail from `briefs/private.md` and tap "Send login code". For this test account
  no e-mail is sent: that is expected and allowed.
- In the 6 code boxes, type the test password from `briefs/private.md` (6 digits). It signs you in.
- Never write the password into report.md or findings.json. Refer to it as "the test password".

## Hard limits (this is a live system)
- Never send anything to a real person: no WhatsApp messages, broadcasts or campaigns,
  no replies to customers, no invites, no payment links, no e-mails.
  Open those screens and look, but stop before the final Send / Schedule / Launch button.
- Never connect a WhatsApp number, Facebook/Instagram page or ad account, payment
  gateway or domain. Never start an ads run, top-up, purchase or subscription.
- Never delete the store, products or the account. Never change the account e-mail,
  password or phone number.
- Creating and editing products, store text and settings inside this test store is fine.
  Put "QA" at the start of anything you create.

## Goal (instead of the account part of your persona's goal)
As your persona, a small seller trying Pidiga: find your store, add one product with a
price and a photo from the gallery if one exists, check how the store looks, then look
around the inbox, orders, leads and settings screens. Report anything confusing, cut,
untranslated, slow, or broken on this device.
