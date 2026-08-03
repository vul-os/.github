"""Gates on the vul-os organisation `.github` repository.

There is nothing to build here and nothing to run. What can go wrong is subtler
and worse: a file in the wrong place does nothing at all, silently. GitHub only
honours default community-health files at specific paths, only for public repos,
and only for a repo literally named `.github` — so the failure mode is a
repository that looks well-organised and inherits nothing.

These gates check the things that are silently load-bearing:

  * the remote really is the `.github` repository (the local directory is called
    `dotgithub`, which is deliberate and explained in README.md),
  * every file GitHub can inherit is at a path GitHub actually reads,
  * `profile/README.md` uses absolute URLs, because relative ones break on the
    org profile page,
  * nothing claims to be inherited that GitHub never inherits,
  * every internal link resolves.

Every gate asserts how much it covered.
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent

# Paths GitHub reads a default community-health file from, relative to the repo
# root. Anything elsewhere is inert.
INHERITABLE_ROOTS = ("", ".github/", "docs/")

# The files GitHub will fall back to from an org `.github` repo.
INHERITABLE = {
    "CODE_OF_CONDUCT.md",
    "CONTRIBUTING.md",
    "GOVERNANCE.md",
    "SECURITY.md",
    "SUPPORT.md",
    "FUNDING.yml",
    "PULL_REQUEST_TEMPLATE.md",
}

# Files GitHub NEVER inherits from the org repo. Shipping one here is not
# harmful, but documenting it as an org-wide default would be a lie.
NEVER_INHERITED = ("LICENSE", "CODEOWNERS", "dependabot.yml")


def tracked() -> list[str]:
    out = subprocess.run(
        ["git", "-C", str(REPO), "ls-files", "-z"],
        capture_output=True, check=True,
    ).stdout
    files = [p.decode() for p in out.split(b"\0") if p]
    assert len(files) >= 10, (
        f"git ls-files returned only {len(files)} paths — refusing to report a "
        "pass over a partial checkout. Run inside a full git clone."
    )
    return files


@pytest.fixture(scope="session")
def files() -> list[str]:
    return tracked()


# ── Identity ────────────────────────────────────────────────────────────────


def test_the_remote_is_actually_the_dot_github_repository():
    """The directory is `dotgithub`; the repository must be `.github`.

    This is the whole feature. A repo named anything else provides no defaults
    and no org profile, and nothing warns you — the profile page simply stays
    blank. README.md explains why the local directory name differs; this gate
    makes sure the part that matters has not been "tidied up" to match it.
    """
    url = subprocess.run(
        ["git", "-C", str(REPO), "remote", "get-url", "origin"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    assert re.search(r"[:/]\.github(\.git)?$", url), (
        f"origin is {url!r}. GitHub keys default community-health files and the "
        "organisation profile on a repository named literally `.github`. Any "
        "other name silently provides neither."
    )
    assert "/vul-os/" in url or ":vul-os/" in url, (
        f"origin is {url!r} — this checkout is meant to be vul-os/.github. The "
        "sibling `dotgithub-exo` is exo-lution/.github and is a different repo."
    )


def test_the_org_profile_readme_is_where_github_looks(files):
    """Only `profile/README.md` renders as the org profile. Nowhere else works."""
    assert "profile/README.md" in files, (
        "profile/README.md is missing — github.com/vul-os would show no profile "
        "at all. It is not interchangeable with the root README.md, which GitHub "
        "does not display on the org page."
    )


# ── Inheritable files must be at an inheritable path ────────────────────────


def test_every_community_health_file_is_at_a_path_github_reads(files):
    """A default in the wrong directory is inert, and nothing tells you."""
    misplaced, found = [], []
    for f in files:
        name = Path(f).name
        if name not in INHERITABLE:
            continue
        parent = f[: -len(name)]
        if parent in INHERITABLE_ROOTS:
            found.append(f)
        else:
            misplaced.append(f)
    assert not misplaced, (
        "these files can be inherited by member repos, but not from where they "
        "are:\n  " + "\n  ".join(misplaced)
        + f"\nGitHub only reads them from {INHERITABLE_ROOTS!r}."
    )
    assert len(found) >= 4, (
        f"only {len(found)} inheritable community-health files found ({found}). "
        "This repo exists to provide them; if they are being removed, README.md's "
        "table must change in the same commit."
    )


def test_issue_templates_are_in_the_one_directory_github_reads(files):
    """Issue templates are inherited only from `.github/ISSUE_TEMPLATE/`."""
    templates = [f for f in files if "ISSUE_TEMPLATE" in f]
    assert templates, "no issue templates found; README.md says this repo provides them"
    bad = [f for f in templates if not f.startswith(".github/ISSUE_TEMPLATE/")]
    assert not bad, (
        "issue templates outside .github/ISSUE_TEMPLATE/ are not inherited:\n  "
        + "\n  ".join(bad)
    )
    forms = [f for f in templates if f.endswith((".yml", ".yaml")) and not f.endswith("config.yml")]
    assert len(forms) >= 3, (
        f"only {len(forms)} issue forms ({forms}); README.md's table promises a "
        "bug report, a feature request and a docs template"
    )
    assert ".github/ISSUE_TEMPLATE/config.yml" in files, (
        "config.yml is what puts the security and support links in the chooser; "
        "without it a reporter's first instinct is a public issue"
    )


def test_nothing_claims_to_be_an_inherited_default_that_github_never_inherits(files):
    """LICENSE / CODEOWNERS / dependabot.yml are not org-wide defaults."""
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    for name in NEVER_INHERITED:
        present = any(Path(f).name == name for f in files)
        if present:
            assert name in readme, (
                f"{name} is tracked here but README.md does not mention it. It is "
                "NOT inherited by member repos, so its presence needs explaining "
                "or it will be mistaken for an org-wide default."
            )
    # The README must keep saying so, since this is the trap.
    assert "Never inherited" in readme, (
        "README.md no longer documents which files GitHub refuses to inherit. "
        "That list is the single most useful thing in this repository."
    )


# ── The org profile page ────────────────────────────────────────────────────


def test_the_profile_readme_uses_only_absolute_urls():
    """Relative paths break on the org profile page.

    github.com/vul-os renders profile/README.md outside any repository context,
    so `src="logo.png"` or `href="../vulos"` resolves to nothing. Every asset and
    link has to be an absolute URL.
    """
    text = (REPO / "profile" / "README.md").read_text(encoding="utf-8")

    html_refs = re.findall(r'(?:src|href)="([^"]+)"', text)
    md_refs = [t for _, t in re.findall(r"(!?)\[[^\]]*\]\(([^)\s]+)\)", text)]
    refs = [r for r in html_refs + md_refs if not r.startswith("#")]
    assert len(refs) >= 40, (
        f"only {len(refs)} links/images found in profile/README.md — the profile "
        "lists ~29 products, so this gate is not seeing the file properly"
    )
    relative = [r for r in refs if not re.match(r"^(https?:|mailto:|data:)", r)]
    assert not relative, (
        "relative references in profile/README.md — these render broken on "
        "github.com/vul-os, which has no repository context:\n  "
        + "\n  ".join(relative)
    )


def test_every_repo_the_profile_links_to_is_named_consistently():
    """Catch typos in the 28 product links, which nothing else would notice."""
    # 29 -> 28 on 2026-08-03: flowstock was retired, its history folded into
    # slipscan, and the vul-os/flowstock repo deleted. This floor exists to
    # catch links silently vanishing, so it is lowered only alongside a repo
    # that genuinely went away — never to make a red test green.
    text = (REPO / "profile" / "README.md").read_text(encoding="utf-8")
    slugs = re.findall(r"https://github\.com/vul-os/([A-Za-z0-9._-]+)", text)
    assert len(slugs) >= 28, f"only {len(slugs)} vul-os repo links found in the profile"

    bad = [s for s in slugs if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", s)]
    assert not bad, (
        "repo links that are not lowercase-hyphenated slugs (likely typos):\n  "
        + "\n  ".join(sorted(set(bad)))
    )


def test_the_profile_does_not_advertise_a_repo_it_also_calls_absent():
    """The profile and this README must not disagree about what exists."""
    profile = (REPO / "profile" / "README.md").read_text(encoding="utf-8")
    # vulos-static is the closed-source site and is deliberately NOT listed as a
    # product. If it ever appears, that is a licensing-visibility mistake.
    assert "vul-os/vulos-static" not in profile, (
        "profile/README.md links vulos-static. That repository is the "
        "closed-source marketing site, not an open product, and listing it "
        "alongside MIT/Apache-2.0 products misrepresents its licence."
    )


# ── Internal links ─────────────────────────────────────────────────────────


MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def test_relative_links_between_these_documents_resolve(files):
    """CONTRIBUTING → SECURITY → SUPPORT cross-reference each other."""
    mds = [REPO / f for f in files if f.endswith(".md") and not f.startswith("profile/")]
    assert len(mds) >= 5, f"only {len(mds)} markdown files outside profile/"

    checked, broken = 0, []
    for md in mds:
        for target in MD_LINK.findall(md.read_text(encoding="utf-8")):
            if re.match(r"^(https?:|mailto:|#|data:)", target):
                continue
            path, _, _ = target.partition("#")
            if not path:
                continue
            checked += 1
            if not (md.parent / path).exists():
                broken.append(f"{md.relative_to(REPO)} -> {target}")
    assert checked >= 4, (
        f"only {checked} relative links checked — these documents are supposed to "
        "cross-reference each other, so the pattern is probably broken"
    )
    assert not broken, "broken relative links:\n  " + "\n  ".join(broken)


def test_the_contact_links_in_the_issue_chooser_point_at_files_that_exist():
    """config.yml sends reporters to blob URLs in this repo. They must resolve."""
    cfg = (REPO / ".github" / "ISSUE_TEMPLATE" / "config.yml").read_text(encoding="utf-8")
    urls = re.findall(r"https://github\.com/vul-os/\.github/blob/[^/]+/(\S+)", cfg)
    assert len(urls) >= 3, (
        f"only {len(urls)} self-referencing contact links parsed from config.yml — "
        "the chooser is supposed to link SECURITY, SUPPORT and CONTRIBUTING"
    )
    missing = [u for u in urls if not (REPO / u).exists()]
    assert not missing, (
        "the issue chooser links to files that do not exist in this repo:\n  "
        + "\n  ".join(missing)
    )


def test_the_default_branch_in_self_links_matches_the_actual_branch():
    """`blob/main/...` links 404 if the default branch is not `main`."""
    head = subprocess.run(
        ["git", "-C", str(REPO), "symbolic-ref", "--short", "HEAD"],
        capture_output=True, text=True,
    ).stdout.strip()
    if not head:
        pytest.skip("detached HEAD; cannot determine the branch name")

    branches = set()
    for f in tracked():
        p = REPO / f
        if p.suffix not in {".md", ".yml", ".yaml"}:
            continue
        branches.update(re.findall(r"github\.com/vul-os/\.github/blob/([^/]+)/", p.read_text(encoding="utf-8")))
    assert branches, "no self-referencing blob links found to check"
    wrong = branches - {head}
    assert not wrong, (
        f"self-links reference branch(es) {sorted(wrong)} but this repo is on "
        f"{head!r}. Those URLs 404."
    )


# ── Secrets and personal data ───────────────────────────────────────────────


def test_no_personal_absolute_paths_or_obvious_secrets(files):
    """Same gate the product repos carry, for the same reason."""
    personal = re.compile(r"[A-Za-z]:[/\\]Users[/\\]\w|(?<![\w.])/(?:home|Users)/[A-Za-z][\w.-]*/")
    secretish = re.compile(r"(?:gh[pousr]_[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
    hits, scanned = [], 0
    for f in files:
        p = REPO / f
        if p.suffix not in {".md", ".yml", ".yaml", ".txt"}:
            continue
        scanned += 1
        text = p.read_text(encoding="utf-8")
        for rx, what in ((personal, "personal path"), (secretish, "credential")):
            for m in rx.finditer(text):
                hits.append(f"{f}: {what} {m.group(0)[:40]}")
    assert scanned >= 8, f"only scanned {scanned} text files; the corpus is not covered"
    assert not hits, "\n  ".join(hits)
