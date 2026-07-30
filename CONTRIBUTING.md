# Contributing to Vulos

This is the organisation-wide default. **A repository's own `CONTRIBUTING.md`
overrides it entirely** — if the repo you are looking at has one, read that
instead; it will know about its own toolchain, and this file cannot.

Vulos is an operating system and a suite of applications you run on hardware you
own. Everything here is free software under your choice of
[MIT](https://opensource.org/license/mit) or
[Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).

## Before you write code

**Open an issue first for anything non-trivial.** A bug fix or a typo needs no
ceremony. A new feature, a dependency, a schema change or a refactor that moves
files does — it is much cheaper to find out that something is already planned, or
deliberately not wanted, before you write it.

**Pick the right repository.** Products never import each other; each one stands
alone. If your change spans two products, that is a strong sign it belongs in the
shared substrate ([kotva](https://github.com/vul-os/kotva)) or nowhere. Say so in
the issue rather than wiring the two together.

## Ground rules that hold across every repo

These are the ones that come up again and again. They are not style preferences.

1. **No hosted third-party service as a default, and no network calls on a
   default path.** Everything must work on a machine with no internet and no
   accounts. If a feature genuinely needs a remote service, it is opt-in,
   documented, and the service is one the user can self-host.

2. **No telemetry, no analytics, no phoning home.** Not behind a flag, not
   "anonymised".

3. **Status claims must be true when you write them.** Do not mark something
   supported, complete, stable or tested unless your own change makes it so —
   and do not leave a claim pessimistic once it *is* true. Both directions have
   caused real harm here. The same applies to READMEs and docs: a number in prose
   is a claim, and if you change the thing it counts, change the number.

4. **Applied migrations are immutable.** Never renumber, rename or edit a
   migration that has shipped, and never add an `ALTER`/`DROP` purely to tidy
   schema. Write a new migration.

5. **Guards fail closed.** A check that skips when its preconditions are missing
   will skip in exactly the run where it mattered — and many test runners hide a
   passing package's output, so the skip is invisible. Fail with actionable text
   instead.

6. **Secrets never enter the repository**, including in fixtures, examples and
   test data. Use placeholders that are obviously placeholders.

## Development

Each repo's `README.md` documents its own setup. There is no org-wide build.

## Pull requests

- Branch from the repo's default branch. `feat/…`, `fix/…`, `docs/…`, `chore/…`.
- **One logical change per PR.** Split refactors out from behaviour changes; a
  diff that does both is a diff nobody can review.
- **Include a test that fails without your change**, wherever the repo has a test
  suite. If it genuinely cannot be tested, say why in the PR.
- Update the docs in the same PR. Docs that lag are docs that lie.
- Run the repo's own gates locally before pushing.
- Squash-merge, so the default branch stays linear.

### Commit messages

Conventional Commits (`fix:`, `feat:`, `docs:`) are welcome, not required. What
is required is a subject line that says what changed, and a body that says *why*
when the why is not obvious.

**Do not add AI attribution trailers** (`Co-Authored-By` bots,
"Generated with …"). They add nothing to the history.

## Reporting bugs and asking questions

- A defect → open an issue in the repo it affects.
- A security vulnerability → **do not** open an issue. See
  [SECURITY.md](SECURITY.md).
- A question, or "am I holding it wrong?" → see [SUPPORT.md](SUPPORT.md).

## Code of Conduct

The [Contributor Covenant 2.1](CODE_OF_CONDUCT.md) applies in every Vulos
repository and in the issues and pull requests attached to them.

## Licensing your contribution

By opening a pull request you agree that your contribution is licensed under the
same terms as the repository — for most Vulos repos, MIT **or** Apache-2.0 at the
user's option. There is no CLA.
