# Pidiga setup of mobile-agent-testers

Public repo so GitHub's runners are free. Nothing private lives here.

| What | Where | Visibility |
|---|---|---|
| Test builds (APK, Simulator .app) | `builds` branch of `pidiga-hq/mobile-test-builds` (latest only) | private |
| Read-only deploy key for that repo | secret `PREBUILT_DEPLOY_KEY` | secret |
| Test seller sign-in | secret `PRIVATE_BRIEF`, written to `briefs/private.md` at run time (gitignored) | secret |
| Claude access | secret `CLAUDE_CODE_OAUTH_TOKEN` (or `ANTHROPIC_API_KEY`) | secret |
| Artifact passphrase | secret `ARTIFACT_PASSPHRASE` | secret |
| Results private key | `~/.mobile-agent-testers/pidiga-hq_mobile-agent-testers.pem` on the maintainer's Mac | never leaves the Mac |

Build logs, reports, screenshots and videos are encrypted before upload; the app's source is
never checked out here. What stays public: run list, step names, run inputs, durations, APK hash.
So never put an app id, URL, phone, e-mail or key in a run input.

## Run
```bash
gh workflow run agent-testers.yml -R pidiga-hq/mobile-agent-testers   # 2 Android + 2 iOS, latest build
gh workflow run agent-testers.yml -R pidiga-hq/mobile-agent-testers -f android_personas=anna -f ios_personas=none
bash scripts/collect.sh <run id>   # decrypts into runs/<id>/ (gitignored)
```
Other branch: repo variable `PREBUILT_REF` (default `builds`).

## New build
`QA_LOGIN_EMAIL=<test seller e-mail> bash pidiga/publish_build.sh <tag>` from pidiga-mobile main (builds both, scans, force-pushes the private repo's `builds` branch).

## Test suites, nightly runs and Slack (cloud only, no Mac needed)

- **Suites** live in `suites/<id>.md`: a header (`start: new|store|onboarded`, `platforms`,
  `nightly`, `turns`, optional `model`), then Goal, Steps, Checks (`- [id-1] ...`) and Do not.
  Each agent writes `results/<persona>/checks.json` with pass / fail / blocked / skipped per check.
- **Accounts**: every suite job gets its own pool account (slot 01-24). At the start of a run
  `pidiga/reset_pool.sh` calls the `qa-reset` edge function (pidiga-backend) to put each slot in
  its suite's start state. Runs never overlap (`concurrency: qa-pool`).
- **Builds**: `app_ref` set = pidiga-mobile is built on the runners at that ref
  (`pidiga/cloud_build.sh`, read-only deploy key, secret scan); empty = the Mac-built prebuilt.
- **Nightly**: `.github/workflows/nightly.yml` starts `agent-testers.yml` at 03:00 IST with
  `suites=nightly app_ref=main`. Repo variables `NIGHTLY_SUITES`, `NIGHTLY_ANDROID_PERSONAS`,
  `NIGHTLY_IOS_PERSONAS` override the defaults.
- **Report**: the `report` job decrypts the results with the `RESULTS_PRIVATE_KEY` secret, posts
  pass/fail per suite, failed checks and top findings to Slack (#qa-reports, `SLACK_WEBHOOK_URL`),
  and uploads `REPORT.md` encrypted. The public log shows counts only.
- **On demand** (test a feature branch):
  `gh workflow run agent-testers.yml -R pidiga-hq/mobile-agent-testers -f suites=catalog,store -f app_ref=my-branch`
  Add `-f bug_report="steps..."` for a one-off scenario.

Secrets: CLAUDE_CODE_OAUTH_TOKEN, RESULTS_PRIVATE_KEY, MOBILE_DEPLOY_KEY, MOBILE_ENV,
QA_LOGIN_EMAILS, QA_RESET_URL, QA_RESET_TOKEN, POOL_BRIEF (slot e-mails + password),
SLACK_WEBHOOK_URL, PREBUILT_DEPLOY_KEY, PRIVATE_BRIEF (classic single-account runs).
