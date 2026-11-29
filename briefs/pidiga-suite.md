# Brief: Pidiga seller app, one test suite

Read AGENT_BRIEF.md first: its tools, rules and final report all apply.
Then read `briefs/private.md`: it says which test e-mail belongs to your slot and holds the
test password. Your slot and your suite are at the end of this file.

## Sign-in (unless your suite says otherwise)
- Choose e-mail sign-in ("Continue with Email" or "Other ways", then e-mail). For your test
  e-mail no e-mail is sent: that is expected and allowed.
- In the 6 code boxes, type the test password (6 digits). It signs you in.
- Never write the e-mail or the password into any file. Say "the test e-mail" / "the test password".

## Hard limits (this is a live system)
- Never send anything to a real person: no WhatsApp messages, broadcasts or campaigns,
  no replies to customers, no invites, no payment links, no e-mails.
  Open those screens and look, but stop before the final Send / Schedule / Launch button.
- Never connect a WhatsApp number, Facebook/Instagram page or ad account, payment
  gateway or domain. Never start an ads run, top-up, purchase or subscription.
- Never change the account e-mail, password or phone number.
- Delete only what you created in this run, and the account only when your suite says so.
- Put "QA" at the start of anything you create.

## Your job
Do the suite's steps as your persona would, then judge every check of the suite.
The persona's own goal does not apply: the suite's goal replaces it. Keep reporting
anything confusing, cut, untranslated, slow or broken on this device, as findings.

## Check results (required, in addition to the report)
Write `results/<persona>/checks.json` with the Write tool: one entry per check of the suite,
in the suite's order, exactly these keys:

```json
[{"id": "signin-1", "result": "pass", "note": "Verify enabled after typing 6 digits"}]
```

- result: "pass" (you saw it work), "fail" (you saw it not work: also add a finding),
  "blocked" (an earlier problem stopped you reaching it: say which), or "skipped"
  (the suite told you to skip it on this device).
- note: one short sentence of evidence, what you saw. No e-mails, passwords or ids.
Write checks.json before report.md, and update it if a later step changes a result.
