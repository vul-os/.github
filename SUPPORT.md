# Support

Organisation-wide default for [github.com/vul-os](https://github.com/vul-os). A
repository's own `SUPPORT.md` overrides this one.

Vulos is self-hosted software maintained by a very small team. There is no
support contract, no ticket queue and no SLA on questions. What there is: an
issue tracker that gets read, and documentation that is gated against drifting
away from the code.

## Where to go

| You have | Go to |
|---|---|
| A bug — it does something wrong, or crashes | **Issues** in the repository it affects |
| A feature idea | **Issues**, using the feature-request template |
| A security vulnerability | [SECURITY.md](SECURITY.md). **Not** a public issue. |
| A question about how to use or deploy something | The repo's `README.md` and `docs/`, then an issue if the docs are wrong or missing |
| A change you want to contribute | [CONTRIBUTING.md](CONTRIBUTING.md) |

## Before you open an issue

Two minutes here saves a round trip:

1. **Check you are in the right repository.** Products do not depend on each
   other, so a bug is almost always in exactly one of them.
2. **Search existing issues,** including closed ones.
3. **Include the version** — a release tag or a commit SHA. "Latest" is not a
   version; the default branch moves.
4. **Include what you ran and what happened.** The exact command, the actual
   output, and what you expected instead. Paste real output rather than
   describing it.
5. **Say how you are running it** — OS, and whether from source, a release
   binary, or a container.

## A question that is really a documentation bug

If you could not work something out from the docs, that is worth an issue on its
own. Say what you were trying to do and where you looked. Documentation gaps are
tracked like defects here, not like requests.

## What we will not help with

- Configuring your own server, network, DNS, TLS or reverse proxy. Vulos software
  runs on hardware you own, and how you run it is yours.
- Restoring data lost to a deployment without backups.
- Anything requiring access to your machine or your data. We do not want it and
  will not ask for it.

## Response expectations

Issues are read, usually within a week. Some will be closed as out of scope, and
that is a real answer rather than a brush-off — a small project stays maintainable
by declining things. Silence is not policy; if an issue goes unanswered for a long
time, a polite bump is fine.
