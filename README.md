# bmd-policy

The group policy of the Burton Materials Discovery Lab, Tel Aviv University.

> **Status: 0.3.5-rc.1 (release candidate for PI review; not in force)**

This repository is the authoritative laboratory policy repository of the BMD
Lab (decision D-010). It is public and MIT licensed (D-011).

## Contents

| File | Part | What it covers |
| --- | --- | --- |
| [POLICY.md](POLICY.md) | 1 | Laboratory research policy: methodology, integrity, data, publication, resources, coordination, confidentiality, how this policy is governed, research onboarding |
| [AI_AGENTS.md](AI_AGENTS.md) | 2 | AI-agent operating policy: accountability, identity, permissions, authorization, retries, service agents (BMD Guest) |
| [PRACTICES.md](PRACTICES.md) | 3 | Recommended research and computational practices (not mandatory) |
| [DECISIONS.md](DECISIONS.md) | 4 | PI decisions, confirmed interpretations, resolution history and open questions |
| [CHANGELOG.md](CHANGELOG.md) | | Version history |
| [templates/AGENTS.md](templates/AGENTS.md) | | Template for project and repository `AGENTS.md` (Codex, Claude Code and other agents) |
| [templates/CLAUDE.md](templates/CLAUDE.md) | | Template for `CLAUDE.md` (Claude Code); imports `AGENTS.md` |
| [docs/RELEASING.md](docs/RELEASING.md) | | Release checklist for maintainers |
| [ONBOARDING.md](ONBOARDING.md) | | Starting procedure for new agents: how research works in the lab, the execution environment, verifying this policy, connecting to BMD Guest where available (no rules) |
| [docs/GUEST-CONNECTION.md](docs/GUEST-CONNECTION.md) | | Detailed BMD Guest connection instructions and troubleshooting (no rules) |
| [LICENSE](LICENSE) | | MIT licence |

## Status labels

Every rule carries one label:

- **Established**: already exists in a BMD repository or an agreed ecosystem
  boundary, with the scope stated there; the source is cited. Where a rule
  exists for one component only, it is labelled "Established for <component>"
  and any lab-wide extension is labelled Proposed.
- **Approved principle (P1–P9)** and **Approved decision (D-007 onwards)**:
  decisions approved by the PI, quoted verbatim from `DECISIONS.md`.
- **Adopted, D-017**, **Adopted, D-023** and **Adopted, D-026**: text drafted for this policy and
  made binding by the PI's adoption decisions. Binding like an approved decision, but in
  the policy's own words.
- **Note**: information, not a rule.
- **Confirmed interpretation (I-1 to I-4)**: readings of approved decisions
  confirmed by the PI. Approving a principle or decision does not approve the
  Proposed rules that implement it.
- **Proposed**: drafted for this policy and not in force until the PI approves
  it and it is relabelled, even in a released version. In this version the
  Proposed provisions are those that depend on infrastructure not yet built
  (the BMD Guest coordinator, the profile registry, service audit logs) or on
  open questions, including the technical enforcement of BMD Guest's data
  locality, which stays Proposed until verified on POWER (`DECISIONS.md`).

Within a rule, **must** marks a mandatory requirement, **should** a strong
expectation, and **may** a permission. Part 3 (`PRACTICES.md`) contains
recommendations only.

## Authority and independence

- This repository is the single authoritative statement of BMD Lab group
  policy (D-010).
- It does not depend on any AI model or service. It is plain text in Git and
  is usable from any local checkout with no network, with BMD Guest offline,
  and without any installation on POWER.
- For computational methodology it points to BMD Compute rather than copying
  settings. BMD Compute remains the authority for its own methodology,
  execution and approval rules.

## Repository layout

```
bmd-policy/
├── README.md                 entry point, labels, authority
├── ONBOARDING.md             starting procedure for new agents (no rules)
├── POLICY.md                 Part 1  Laboratory research policy
├── AI_AGENTS.md              Part 2  AI-agent operating policy
├── PRACTICES.md              Part 3  Recommended practices
├── DECISIONS.md              Part 4  PI decisions and open questions
├── CHANGELOG.md
├── LICENSE                   MIT
├── manifest.json             version, status and SHA-256 of every policy file
├── templates/
│   ├── AGENTS.md             project/repository template (Codex reads it directly)
│   └── CLAUDE.md             imports AGENTS.md (Claude Code)
├── docs/
│   ├── GUEST-CONNECTION.md   connecting to BMD Guest (no rules)
│   └── RELEASING.md          release checklist
├── tools/
│   ├── generate_manifest.py  writes manifest.json (maintainers, at release)
│   ├── set_status.py         sets the status line in every policy file
│   └── verify_policy.py      offline check of a local copy against manifest.json
├── tests/
│   ├── test_tools.py         generator, status tool and verifier behaviour
│   ├── test_policy_text.py   cross-references, labels, verbatim decisions
│   └── test_onboarding.py    ONBOARDING.md and docs/GUEST-CONNECTION.md
├── .github/workflows/tests.yml  runs the tests on pull requests
├── .gitattributes            LF line endings
└── .gitignore
```

All tools use only the Python standard library (Python 3.10 or newer).

### Checking a local copy (offline)

```bash
python3 tools/verify_policy.py --root /path/to/bmd-policy \
    --expect-version 0.3.2 --expect-manifest-digest sha256:<digest from AGENTS.md>
```

Exit status 0 means every policy file matches the manifest and, when given, the
expected version and manifest digest. Exit status 1 means a mismatch, or a
missing or unexpected policy file. Exit status 2 means the manifest is missing
or malformed. Digests are computed over the file text with line endings
normalised to LF, so a Windows checkout verifies the same as a Linux one.

### Releases

See [docs/RELEASING.md](docs/RELEASING.md). A release needs only this
repository: it does not require BMD Guest, a profile registry or any files on
POWER. Shared read-only copies on lab systems (Q-26) and the BMD Guest
coordinator can be added afterwards; until then people and agents use their
own checkout.

Policy deliberately excludes: secrets, token or identity registries, member
records, approved agent profiles and deployment configuration. Approved
profiles live in a separate profile registry that agents cannot write
(`AI_AGENTS.md` A4.5; mechanism Q-31).

## Supported assistants

OpenAI Codex and Anthropic's Claude (the Claude apps and Claude Code) are the
lab's supported assistants (D-029). Each researcher may use either, always
through their authorized TAU account. Codex reads `AGENTS.md` directly;
Claude Code reads `CLAUDE.md`, which imports `AGENTS.md`, so both follow the
same instructions. Personal AI subscriptions, including personal ChatGPT and
Claude accounts, are not approved for laboratory research, and other cloud
services may not process unpublished lab research data until separately
approved (P8, `POLICY.md` L7.11 and L7.13). Whatever the
assistant, the governance is identical (`AI_AGENTS.md` A1.3).

## Using this policy from an AI assistant

Copy `templates/AGENTS.md` (and, for Claude Code, `templates/CLAUDE.md`) into a
project or repository, fill in the project record and the reference to the
approved agent profile, and keep a read-only local copy of this repository at
the pinned version. A person, not an agent, does this: both files are
protected (`AI_AGENTS.md` A4.4). See the templates for details.

## Licence

MIT; see [LICENSE](LICENSE).
