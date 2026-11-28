# Pidiga setup of mobile-agent-testers

Public repo so GitHub's runners are free. Nothing private lives here.

| What | Where | Visibility |
|---|---|---|
| Test builds (APK, Simulator .app) | release assets in `pidiga-hq/mobile-test-builds` | private |
| Read-only token for those builds | secret `PREBUILT_TOKEN` | secret |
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
Pin a build: repo variable `PREBUILT_TAG` (empty = latest release).

## New build
`QA_LOGIN_EMAIL=<test seller e-mail> bash pidiga/publish_build.sh <tag>` from pidiga-mobile main (builds both, uploads to the private repo).
