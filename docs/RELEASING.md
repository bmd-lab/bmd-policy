# Releasing bmd-policy

Maintainer checklist. A release needs only this repository, Python 3.10 or
newer, Git and (for publishing) the GitHub CLI `gh`. It does not need BMD
Guest, a profile registry, POWER access or any installation on lab systems.

Run every command from the repository root, one at a time, in a POSIX shell
(Linux, macOS, WSL or Git Bash). Stop at the first command that fails.

## 1. Before the release (no commands)

- Every decision the release relies on is recorded in `DECISIONS.md`, with its
  date where known.
- Rules approved for this release are relabelled from *Proposed* to the
  decision that approves them; all other Proposed rules keep their label.
- Public content check (D-011): no credentials, personal records, approved
  agent profiles, unpublished research data or deployment configuration.

## 2. Set the release version and date

Set the date the release comes into force. The default is today; replace it
with another ISO date if the PI chose one.

```bash
export POLICY_VERSION=0.1.0
```

```bash
export RELEASE_DATE="$(date +%F)"
```

```bash
echo "Releasing ${POLICY_VERSION}, in force from ${RELEASE_DATE}"
```

## 3. Build

```bash
python3 tools/set_status.py --version "${POLICY_VERSION}" --released --date "${RELEASE_DATE}"
```

```bash
sed -i.bak "s/^## v${POLICY_VERSION} — unreleased.*$/## v${POLICY_VERSION} — ${RELEASE_DATE}/" CHANGELOG.md
```

```bash
rm CHANGELOG.md.bak
```

```bash
grep -n "^## v${POLICY_VERSION} — ${RELEASE_DATE}$" CHANGELOG.md
```

```bash
python3 tools/generate_manifest.py --version "${POLICY_VERSION}" --status released
```

## 4. Check

```bash
python3 -m unittest discover -s tests -v
```

```bash
python3 tools/verify_policy.py --expect-version "${POLICY_VERSION}" --require-released
```

Record the manifest digest printed by the last command. Projects pin it in
their `AGENTS.md`, and it goes in the release notes (`ONBOARDING.md` cannot
contain it):

```bash
export MANIFEST_DIGEST=sha256:<digest printed above>
```

## 5. Commit

```bash
git init -b main
```

```bash
git add -A
```

```bash
git status --short
```

```bash
git commit -m "BMD Lab policy v${POLICY_VERSION}"
```

## 6. Publish (only after explicit PI approval)

The PI publishes the release (D-032) through the PI's own GitHub account, from
any device, straight after merging (section 7). On the repository's Releases
page choose **Draft a new release**, create the tag `v${POLICY_VERSION}` on
`main`, use the title and notes below, and publish. Or, from a terminal signed
in to the PI's account:

```bash
gh release create "v${POLICY_VERSION}" --target main --title "BMD Lab policy v${POLICY_VERSION}" --notes "See CHANGELOG.md. Manifest digest: ${MANIFEST_DIGEST}. Verify a local copy with: python3 tools/verify_policy.py --expect-version ${POLICY_VERSION} --expect-manifest-digest ${MANIFEST_DIGEST} --require-released"
```

An AI agent may prepare these steps but never publishes, tags or merges a
release, even with the PI's credentials (A4.4).

Signing is optional. To add a signature, create and push a signed tag before
publishing; the release then uses that tag:

```bash
git tag -s "v${POLICY_VERSION}" -m "BMD Lab policy v${POLICY_VERSION}" -m "Manifest digest: ${MANIFEST_DIGEST}"
```

```bash
git push origin "v${POLICY_VERSION}"
```

For the first release only, the repository was created with:

```bash
gh repo create bmd-lab/bmd-policy --public --description "Group policy of the Burton Materials Discovery Lab" --source . --remote origin --push
```

## 7. Merging

The PI approves and merges changes into `main`. Before merging a release, check
that the `tests` workflow passed on the pull request and that section 4
succeeded. Publish the release for the merged commit (section 6) straight
away: until the tag exists, `ONBOARDING.md` on `main` names a release that agents
cannot fetch.

## After the release (optional, separate steps)

- Shared read-only copies on lab systems (Q-26).
- `AGENTS.md` / `CLAUDE.md` from `templates/` added to other BMD repositories,
  each through its own pull request.
- Project records and agent profiles, once the profile registry exists (Q-31).
- Automatic sharing, once the authenticated BMD Guest coordinator exists
  (D-008).

## Next candidate

```bash
python3 tools/set_status.py --version 0.1.1-rc.1 --candidate
```

```bash
python3 tools/generate_manifest.py --version 0.1.1-rc.1 --status candidate
```

Use the next version number that matches the change (L8.2).
