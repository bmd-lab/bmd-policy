# Changelog

## v0.4.0-rc.1 (candidate)

MAJOR under L8.2: D-035 adds obligations.

- **D-035 (new PI decision; adds L3.11):** BMD Compute provides consistent
  settings to VASP and returns the results; only VASP decides. BMD Compute
  never refuses, fails, aborts, cancels, times out, withholds, hides, truncates
  or filters a result or search candidate on a criterion of its own, and
  attaches no threshold-based verdict or label. The single allowed form of
  withholding: a stage VASP itself did not converge is stated plainly and
  gives no result. Allowed: plain parsed values,
  VASP's own verdict, refusing malformed submissions, job-integrity checks,
  recoverable operational time limits, and criteria the PI has signed with a
  decision ID. A new result criterion needs the PI's sign-off with a decision
  ID (sign-off parity with bmd-lean). BMD Compute keeps a register of the
  allowed criteria. Automatic walltime and memory estimates are resource
  requests, not result criteria. L3.4 and A4.2 gain notes.
- **D-036 (new PI decision; under D-035):** signs BMD Compute's existing result
  criteria: search-step validity (6 Nov), the 5 meV/atom finalist margin
  (16 Dec), Custodian's limit in a search (27 Dec), phase-diagram
  compatibility (r2SCAN specification), the 28 Dec decisions, and, signed on
  28 Dec, no gap from ICHARG = 11 runs, the 300 s launcher heartbeat, the
  pre-VASP input guards, and the staging and unpacking time limits. Every
  candidate USPEX returns within 5 meV/atom of the lowest gets its own final
  static; USPEX's own fingerprint handling (toleranceFing) is the only
  deduplication, and BMD Compute adds no structure grouping. For a phase
  diagram, phase identity is Materials Project's own: its material IDs as
  it returns them, the target found by its ID or by Materials Project's
  structure search, and no structure matching by BMD Compute (28 Dec).
  Grouping finalists with pymatgen's StructureMatcher (removed by the PI on
  28 Dec) and ranking only the lowest member of a keptBest lineage are not
  signed and are removed.

## v0.3.5 — 2026-12-24

- **D-034 (new PI decision; applies L6.6, amends L6.2 for structure searches):**
  calculations students submit through the BMD Compute website are their own
  submissions, so the D-007 autonomous-agent limits do not apply to them; L6.3
  does. The website refuses a USPEX structure search longer than 10 days
  (240:00:00) and sets no cap of its own on concurrent searches or nodes. Agent
  submissions stay within D-007. L6.2 and L6.6 gain notes.

## v0.3.4 — 2026-12-22

- **D-033 (new PI decision; exception to L6.4):** the bmd-lean project may run its
  Lean proof- and certificate-checking jobs on PowerSLURM under `bmdguest`, kept
  under `/bmd/bmdguest/bmd-lean/`, on public data only, within the D-007 limits, with each
  submission approved by the PI and no interference with BMD Compute. It ends when
  the project gets its own account (Q-05) or the PI revokes it. L6.4 gains a note.

## v0.3.3 — 2026-12-10

Release approval without mandatory signing (D-032).

- **D-032 (new PI decision; L8.1):** the PI approves and publishes a release through the PI's
  authenticated GitHub account, from any device, with the manifest digest in the
  release notes. Signed tags are optional, and no key fingerprint is required.
  `ONBOARDING.md` Step 3 now checks the GitHub release record (publishing
  account, commit and digest) instead of a GPG signature, and states that this
  shows publication through the PI's account, not that the PI acted personally;
  agents may never merge, tag or publish a release (A4.4).
  `docs/RELEASING.md` sections 4, 6 and 7 follow.

PI approval through the supervising agent.

- **D-031 (new PI decision; `AI_AGENTS.md` A4.5 item 6):** a project record
  and agent profile may also be verified by one deliberate supervisor
  approval (typed or selected) in an authenticated agent-platform session
  with the supervising agent, against a request naming the record's SHA-256
  digest, scope and validity period. Delegated agents, including later ones,
  rely on it after verifying the recorded request and choice, digest,
  validity and revocations themselves; the supervising agent keeps an
  approval index, which is not authority. Laboratory-wide matters need
  explicit mention and PI approval. The assurance is stated: verifiable in
  normal operation, not cryptographically tamper-proof.

## v0.3.2 — 2026-12-08

Frictionless onboarding, and fixed PI authority.

- **D-030 (new PI decision; `POLICY.md` L1.4):** Dr Lee Burton is the
  Principal Investigator and supervising authority for every BMD Lab agent;
  this is not configurable, cannot be overridden by project files, profiles or
  prompts, and collaborators or mentors hold no supervisory authority. L2.5
  item 4 no longer allows a PI-designated supervisor; L2.14 and A4.3 name the
  PI as the project supervisor; A4.2 gains a note; R4.5 and
  `templates/AGENTS.md` fix the supervisor field.
- **`ONBOARDING.md`:** no questionnaire. Step 4 establishes the researcher,
  project, activity and profile from what is available, reporting unknowns
  instead of asking; the supervisor is always the PI. Step 3 has the agent
  check the tag signature itself, through GitHub's verification record or a
  local `gpg` check against the PI's published key and fingerprint, instead
  of asking the person to confirm GitHub's Verified mark. Step 5 tries
  available BMD Guest routes automatically and lists enrolment as an optional
  next step. Step 6 is a short report, after which the agent continues with
  the research. A new section lists the only situations that justify a
  question.
- `docs/GUEST-CONNECTION.md`: enrolment is started when the researcher wants
  Route A, not as a routine onboarding step.
- Tests: zero routine questions; missing project metadata, unknown account
  identity and inaccessible Guest; fixed PI authority; the signature checks
  run as written against a mocked GitHub record and a throwaway GPG key.

## v0.3.1 — 2026-12-08

Onboarding clarity. No rule, decision, label, approval process or AI
permission changes (PATCH, L8.2).

- `ONBOARDING.md` restructured into six steps: how research works in the
  lab; the execution environment; obtaining and verifying the policy; the
  researcher, project and activity; BMD Guest (optional); the summary.
- New Step 1 explains workflow autonomy and methodological authority, citing
  P1, P2, P4 and A7.1: agents work independently within approved scope, and do
  not invent or redefine methodology. Explanatory only.
- Step 2 establishes capabilities (terminal, files, network, SSH, permissions)
  instead of inferring them from the product name, and says how Codex reads
  `AGENTS.md` and Claude Code reads `CLAUDE.md`.
- Step 3 distinguishes integrity (manifest verification) from authenticity
  (the PI-signed tag); the verification workflow is unchanged, and the summary
  reports both.
- Step 5 says how to tell whether BMD Guest is available (an unauthenticated
  request to the relay answers 401) and that an unavailable Guest ends that
  step, not onboarding.
- **`docs/GUEST-CONNECTION.md` (new; no rules):** the detailed BMD Guest
  instructions moved from `ONBOARDING.md` (HTTPS enrolment, SSH prerequisites,
  JSON requests, troubleshooting, returning to Guest). Listed in
  `manifest.json`; the relay address stays only in `ONBOARDING.md`
  (D-028 (4)).
- `README.md` lists the new file; `DECISIONS.md` cross-reference index for
  D-028 points to its new location (decision text unchanged).
- Tests cover the new structure, the relocated instructions and both files.

## v0.3.0 — 2026-12-08

- **D-029 (2026-12-08):** following TAU's agreement with Anthropic, Claude
  (the Claude apps and Claude Code), used through each researcher's
  authorized TAU account, is approved for laboratory research on the same
  terms as Codex. Codex and Claude are both supported assistants; each
  researcher may use either. Personal AI subscriptions, including personal
  Claude accounts, remain not approved unless separately approved; other
  cloud assistants still need separate approval. D-029 replaces only the
  separate-approval requirement for Claude in P8, D-020 and D-023.
- D-029 quoted in `POLICY.md` L7.11 and `AI_AGENTS.md` A1.3; note added to
  L7.13 (P8 itself stays verbatim); A1.3 names both supported assistants;
  R6.6 updated.
- C10 resolved for Claude and Q-40 narrowed to other assistants; Q-41 now
  covers Claude as well as Codex.
- `README.md`, `templates/AGENTS.md`, `templates/CLAUDE.md` and
  `ONBOARDING.md` treat Codex and Claude equally; `ONBOARDING.md` Step 1 says
  where Claude Code runs, and that a Claude Code session on the web cannot
  reach POWER.
- `README.md`: the offline verification example names the current version.
- No other rule, label, approval process or AI permission changes.

## v0.2.3 — 2026-12-07

- `ONBOARDING.md`, from the first independent onboarding test:
  - a new project without `AGENTS.md` is the normal case, not a verification
    failure; the agent drafts `AGENTS.md` for the researcher to save, and
    work begins under the group defaults;
  - if the named release tag does not exist yet, use the newest signed tag,
    never an untagged copy;
  - Route A (BMD Guest relay) is optional and may not be operational yet; a
    certificate error or `enrolment_disabled` leads to Step 5.
- `docs/RELEASING.md`: tag straight after merging, so that `main` never names
  an unpublished release.
- **D-028 (2026-12-04):** prompt-only enrolment for the BMD Guest relay. A
  person whose GitHub account is an active member of the PI-controlled GitHub
  organisation `bmd-lab`
  approves a GitHub device code once. The relay then issues a credential for
  that person and agent (no other permission, expiry within 90 days), which
  counts as issued by the PI. The PI can revoke a person's relay credentials
  immediately; removing someone from the organisation only stops new
  enrolment. An
  agent may keep its own relay credential in one private file outside any
  repository: the only exception to A4.4 for credential files. Enrolment is
  offered only through a relay with a publicly trusted certificate.
- A4.4 quotes the credential-file exception; `templates/AGENTS.md` mentions
  it.
- `ONBOARDING.md` Step 4 Route A is the enrolment protocol at the published
  relay address, with no manual token, certificate or file.
- No other rule, label, approval process or AI permission changes; D-027 and
  the research-data rules are unchanged.

## v0.2.2 — 2026-12-03

- **D-027 (2026-12-03), Q-20 resolved:** researchers and their agents reach
  BMD Guest on POWER through the restricted SSH channel or a transport relay
  on the BMD VM, each agent with its own credential from the PI. A relay may
  carry a principal's conversation only while it cannot retain, interpret or
  redistribute it. A component that does not satisfy these conditions is not
  an authorised transport-only relay under D-027 and must not operate under
  this authorisation. The off-cluster coordinator stays metadata-only, and
  relaying items between agents is not authorised. Relay conversations stay
  Private and, until L7.15 is tested, carry policy, onboarding and
  non-sensitive scientific discussion only. References to Gemma in P8 and
  D-023 apply to whichever model BMD Guest uses.
- L7.16 quotes D-027. Notes in L7.14, L7.16 and A7.9, the Proposed L7.15
  item 4 and `templates/AGENTS.md` refer to it.
- `ONBOARDING.md`: Step 4 describes both routes (HTTPS relay; restricted
  SSH), neither universal.
- No other rule, label, approval process or AI permission changes. Signed
  releases v0.2.0 and v0.2.1 are unchanged.

## v0.2.1 — 2026-12-02

- **`ONBOARDING.md` (new; no rules):** the starting procedure for new agents,
  from the Codex app on Windows or macOS or any other agent, with a one-line
  prompt. The agent finds out where it runs and what it can reach, verifies
  this policy, connects to BMD Guest where access is already provisioned, and
  reports missing prerequisites rather than working around them. It explains
  that onboarding is the first connection to BMD Guest, the lab's continuing
  scientific agent for Codex, Claude and future agents (L9.3), and that BMD
  Compute remains the authority for calculations (A7.1). The file is listed in
  the manifest and verified with the rest of the policy.
- `docs/RELEASING.md`: the manifest digest goes in the signed tag message and
  the release notes, because `ONBOARDING.md` cannot state its own release's
  digest. Section 7 no longer recommends mandatory reviews, required
  reviewers or branch-protection rules: the PI approves and merges into
  `main`; tests, verification and signed tags are unchanged.
- No rule, decision, label or AI permission changes. v0.2.0 remains a signed
  release.

## v0.2.0 — 2026-12-02

- **D-026 (2026-12-02):** the PI adopted L3.10, L7.17 and L9; Q-42 resolved.
- **L9 (Adopted, D-026):** research onboarding: purpose, initial exchange,
  continuing collaboration and completion, from the draft "BMD Research
  Onboarding Protocol" v0.1. The onboarding service confirms the
  participant's own verified local copy (L8.3–L8.4) and provides policy text
  for convenience only; project context is retrieved only within the
  participant's permissions and L7 (including L7.16); onboarding grants no
  permissions.
- **L3.10 (Adopted, D-026):** uncertainty and critical examination, within the
  investigator's permissions; **L7.17 (Adopted, D-026):** scientific communication,
  within the channels, sensitivity classes and authorizations of L7, A4.2 and
  A7.4. Both from the draft "BMD Scientific Research Policy" v0.1. The rest
  of that draft is already covered by L2.1, L2.4, L3.1, L3.4, L3.5,
  L3.7–L3.9 and L4.4.
- No existing rule changes, including the P7 prohibition on fabricated or
  model-generated scientific data (L3.7–L3.9, A1.4, A5.7, A7.3).
- AI permissions (`AI_AGENTS.md` A4) and all other decisions are unchanged.

## v0.1.0 — 2026-11-14

### Release candidate 7 (content frozen for release)

- **D-024 (C11):** BMD Guest may return authorized responses to authenticated
  researchers, including those connecting from outside POWER; no autonomous
  export, research-data telemetry or unauthorized destinations (L7.16, A7.9).
- **D-025:** L7.14 adopted as the approved-metadata definition: job identities
  and states, task coordination metadata, approved non-sensitive status
  summaries and integrity references only; raw data, structures, numerical
  results, private prompts and underlying files never go to the off-cluster
  coordinator; metadata stays permission-controlled.
- Template, R6.7 and tests updated. P1–P9 unchanged.

### Release candidate 6 (final candidate)

- **D-023**, the PI's finalization decisions:
  - P7 implementing rules adopted (L3.8, L3.9, A5.7) and P9 provenance rules
    adopted (L4.8, A6.5); provenance tooling may follow incrementally, but
    records sufficient for reproduction are required now.
  - New L7.16 (quoted in A7.9): the ban on unauthorized research-data export
    binds now; Guest may answer authenticated researchers; no transfers to
    external AI providers, telemetry services or unauthorized destinations;
    the BMD VM coordinator handles approved metadata only; raw data and
    inference stay on POWER; the current deployment is not described as
    compliant until tested.
  - Guest's technical enforcement (L7.14, L7.15, A7.10) stays Proposed until
    verified on POWER.
  - Claude Code and other non-approved cloud services may not process
    unpublished lab research data until approved.
  - D-020 revised again: Codex through a TAU-authorized account, with no
    claim about the university's contractual IP terms.
- C9 resolved; C11 added (reading of P8 for answers to off-cluster
  researchers); Q-38 resolved; Q-20 and Q-39 updated.
- P1–P9 unchanged.

### Release candidate 5

- New approved principle **P8 University-approved AI and data locality**
  (D-021), quoted in L7.13, A1.3 and A7.9. Proposed implementation: L7.14
  (approved metadata versus raw research data), L7.15 and A7.10 (technical
  enforcement of Guest locality; not yet built; current deployment not
  treated as compliant).
- New approved principle **P9 Scientific method and execution provenance**
  (D-022), quoted in L4.7 and A6.4. Proposed implementation: L4.8 (effective
  record per operation: pymatgen slabs, VASP, USPEX, ML, data processing) and
  A6.5; practice R3.3.
- D-020 revised under P8: Codex only through the researcher's TAU account;
  Claude Code and other cloud assistants only after separate approval;
  personal subscriptions not approved by default.
- DECISIONS: implementation gaps for P8 and P9; C8 resolved; C9 (coordinator
  location versus locality) and C10 (no approval process for other
  assistants) added; Q-39 to Q-41 added; Q-20 updated.
- Templates and README updated; tests for P8 and P9.

### Release candidate 4

- New approved principle **P7 Scientific data integrity and provenance**
  (D-016), quoted in L3.7 and A1.4 and applied to BMD Guest (A7.3) and the
  `AGENTS.md` template. New Proposed implementing rules L3.8 (tool-generated
  results versus invented output), L3.9 (labelling non-measured content) and
  A5.7 (no invented data), and practices R3.1–R3.2.
- **D-017 (Q-37):** the reviewed approval table applied rule by rule: 70 rules
  adopted in full and 5 in part, all labelled "Adopted, D-017". The
  infrastructure-dependent provisions (BMD Guest coordinator, profile registry,
  service audit logs, Guest output labelling) and L5.4 remain Proposed.
- **D-018 (Q-36):** checkpoint continuation is not counted as a retry under
  stated conditions (A4.9).
- **D-019 (F1–F7):** interim verification of approved records before the
  registry exists (A4.5 item 6); shared-resource changes need the PI; the
  supervisor approves partitions and QOS, the PI other accounts; per-tool
  credentials; L2.12 becomes a note.
- **D-020 (F6, Q-14):** cloud AI assistants may be used with Public, Group and
  Project data; never Restricted material (L7.11). Wording to be confirmed by
  the PI (C8).
- Tests for D-017 labelling, infrastructure provisions staying Proposed,
  self-escalation binding before the registry, and P7 consistency.

### Release candidate 3

- No rule statuses changed. Q-37 approval table prepared separately for PI
  review.
- D-001 to D-009: recorded that their approval dates are not in any available
  source; the verifiable communication date (2026-11-13) is shown instead.
- `docs/RELEASING.md`: every command is now a separate, executable step using
  `POLICY_VERSION` and `RELEASE_DATE` variables.

### Release candidate 2 (revision 4)

- Records PI decisions D-010 (authoritative repository), D-011 (public, MIT),
  D-012 (who authorizes), D-013 (approved project record), D-014 (review of
  exploratory results before publication) and D-015 (walltime expiration and
  checkpoint continuation), dated 2026-11-13.
- Records confirmed interpretations I-1 to I-4. I-2 corrected: work a
  researcher explicitly requests from an agent stays within the autonomous
  limits unless an authorized person approves an exception (L6.6, A4.6, R2.4,
  template).
- New L2.14 (project record), L8.5–L8.6 (repository, licence), A4.9
  (walltime and checkpoint continuation). A4.2 gains a Proposed
  item-by-item authorization table implementing D-012.
- Resolved Q-01, Q-02, Q-09, Q-30, Q-34, Q-35 (history kept); new Q-36
  (continuation and retry limit) and Q-37 (whether Proposed rules come into
  force on release); C3 resolved, C7 added.
- `templates/AGENTS.md` now carries the project record, the authorization
  model and an offline verification step; a shared copy on POWER is optional.
- Added `LICENSE` (MIT), `docs/RELEASING.md`, `tools/set_status.py`; the
  manifest now also covers `LICENSE` and `docs/RELEASING.md`. Status lines are
  uniform and tested against the manifest.

### Release candidate 1 (revision 3)

- Records PI decisions D-007 (autonomous-agent resource defaults), D-008
  (provisional findings) and D-009 (publication of exploratory results)
  verbatim.
- L6.5–L6.6: D-007 limits apply to autonomous agent work only, not to
  researchers. L6.8: BMD Compute's exactly-once submission safeguards stated;
  no retry or authorization overrides them.
- A4.8: automatic-retry conditions (confirmed infrastructure failure, one per
  calculation, evidence preserved, same method, no duplicates, exactly-once
  respected, never mandatory). A4.3: fallback without a verified profile is
  now the D-007 defaults with standard methodology only.
- L2.7, L2.13, L5.1: exploratory results may be reported and published with
  accurate disclosure and appropriate review (D-009); provisional is not
  invalid.
- L7.6–L7.7, L7.12, A7.4: provisional findings may be shared automatically if
  labelled (D-008); not through the unauthenticated endpoint.
- Approved-decision text in the policy is now quoted verbatim; paraphrases are
  labelled as Proposed implementation.
- DECISIONS: Q-07 and Q-08 resolved by D-007; C1 and C4 resolved, C2 partly
  resolved; interpretations I-1 to I-4; new Q-34 and Q-35; Q-29 and Q-32
  updated.
- Repository tooling: manifest generator, offline verifier, tests, CI
  workflow, `.gitattributes`.

### Revision 2

- Records approved principles P4–P6 verbatim (D-004 to D-006).
- L2: three method categories (BMD standard, project-adopted, exploratory);
  exploratory calculations permitted within approved scope, documented and
  provisional; provisional status persistent and traceable (L2.6–L2.7).
- L2.11 (formerly L2.8): mixing BMD Compute releases needs a comparability
  assessment where methodology differs, not automatic rejection.
- L7: P5 automatic sharing of approved categories through BMD Guest (L7.6–L7.7);
  new Private class protecting agent conversations, prompts and personal notes
  (L7.8).
- A4: protected files and no self-escalation (A4.4); approved profiles verified
  from an agent-unwritable registry (A4.5).
- A5: exploratory conduct of agents (A5.2); failures may be investigated
  exploratorily (A5.4). A6.3 privacy. A7.4 agent-to-agent coordination
  through BMD Guest.
- Relabelled component-specific rules that had been marked Established for the
  whole lab (L3.2, L4.1–L4.3, L6.1, L7.10, A2.5, A3.1–A3.3, A5.5, A6.2).
- DECISIONS: contradictions C1–C6; questions Q-29 to Q-33 added; Q-09, Q-13,
  Q-18, Q-22 updated.

### Revision 1

- First proposed consolidation of BMD Lab policy for PI review.
- Records approved principles P1–P3 (D-001 to D-003).
- Consolidates established rules from bmd-compute and bmd-check with sources.
- Incorporates the two 6 November 2026 protocol drafts as proposals and
  recommendations; numerical limits, retry rules and blanket prohibitions are
  not adopted.
- Adds `AGENTS.md` and `CLAUDE.md` templates.
