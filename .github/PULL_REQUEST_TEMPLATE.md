<!--
Organisation-wide default. A repository with its own .github/PULL_REQUEST_TEMPLATE.md
overrides this. Delete any section that does not apply — an honest short PR beats
a padded one.
-->

## What this changes

<!-- One or two sentences. If it fixes an issue: "Fixes #123". -->

## Why

<!-- The reason, not the mechanism. What was wrong or missing before? -->

## How it was verified

<!--
Paste ACTUAL command output — the test run, the gate, the manual check.
"Tested locally" is not verification; the output is.
-->

```
$ 
```

## Checklist

- [ ] One logical change. Refactors are not mixed in with behaviour changes.
- [ ] The repo's own tests and gates pass locally, and the output is pasted above.
- [ ] A test fails without this change (or the PR says why that is not possible).
- [ ] Docs, README and any counts or status claims updated **in this PR** if this
      change makes them stale — in either direction. Do not leave a claim
      overstated, and do not leave one pessimistic once it is true.
- [ ] No new default network call, and no new dependency on a hosted service.
- [ ] No cross-product import added.
- [ ] No applied migration renamed, renumbered or edited.
- [ ] No secrets, tokens, personal paths or real personal data in the diff —
      including in fixtures and test data.
- [ ] No AI attribution trailers in the commit messages.

## Anything reviewers should know

<!--
Known gaps, follow-up work, decisions you were unsure about, things you
deliberately did not do. This section is more useful than it looks.
-->
