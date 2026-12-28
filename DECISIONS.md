# Part 4: PI Decisions

BMD Lab policy. **Status: 0.4.0-rc.1 (release candidate for PI review; not in force)**

This file records decisions the PI has made, interpretations the PI has
confirmed, the history of resolved questions, and questions still open. A rule
labelled *Proposed* elsewhere comes into force only when its decision is
recorded here as approved. Approving a principle or decision does not approve
the Proposed rules that implement it.

---

## Approved decisions

| ID | Decision (verbatim) | Status | Recorded |
| --- | --- | --- | --- |
| D-001 | **P1 Scientific methodology.** BMD Compute is the group's standard computational methodology. Alternative methods are allowed with documented scientific justification and appropriate supervision. | Approved by the PI | Approval date not recorded; communicated to the drafting session on 2026-11-13 |
| D-002 | **P2 Agent autonomy.** AI agents may independently perform routine work within predefined permissions and resource limits. Operations outside those boundaries require authorization. | Approved by the PI | Approval date not recorded; communicated to the drafting session on 2026-11-13 |
| D-003 | **P3 Group coordination.** Project status and non-sensitive findings should be visible across the research group. Underlying research data remains permission-controlled. | Approved by the PI | Approval date not recorded; communicated to the drafting session on 2026-11-13 |
| D-004 | **P4 Scientific exploration.** Allow exploratory methodological calculations within approved project scope and resources, provided they are documented and labelled provisional. | Approved by the PI | Approval date not recorded; communicated to the drafting session on 2026-11-13 |
| D-005 | **P5 Autonomous group communication.** Allow agents to automatically share approved categories of project status and non-sensitive findings through BMD Guest. | Approved by the PI | Approval date not recorded; communicated to the drafting session on 2026-11-13 |
| D-006 | **P6 Protected agent permissions.** Agent operating profiles must be approved and protected against agents increasing their own permissions. | Approved by the PI | Approval date not recorded; communicated to the drafting session on 2026-11-13 |
| D-007 | **Autonomous resource defaults.** For autonomous AI-agent work, the group defaults are: maximum 4 queued or running jobs per project; maximum 2 nodes per job; maximum 7 days walltime per job; maximum job array size of 20; maximum one automatic retry following a confirmed non-scientific infrastructure failure. These are autonomous-agent limits, not restrictions on researchers themselves. Agents must request realistic resources rather than routinely requesting the maximum. Project-specific overrides require appropriate authorization. Retries must preserve evidence, use the same scientific methodology, avoid duplicate active calculations and respect existing workflow-specific exactly-once safeguards. A retry is never mandatory. | Approved by the PI | Approval date not recorded; communicated to the drafting session on 2026-11-13 |
| D-008 | **Provisional findings.** Agents may automatically share clearly labelled exploratory or provisional findings through approved group coordination channels. Such messages must not disclose Restricted or unauthorized Project data. The provisional label must remain attached to the finding. This does not authorize sharing through the currently unauthenticated BMD Guest endpoint. Automatic sharing becomes operational only after the authenticated coordinator is approved and available. | Approved by the PI | Approval date not recorded; communicated to the drafting session on 2026-11-13 |
| D-009 | **Publication of exploratory results.** Exploratory results may be reported or published when their limitations, methodology and evidential status are accurately disclosed and they undergo appropriate scientific review. Formal promotion to a validated methodology is not inherently required for publication. Do not equate exploratory methodology with scientifically invalid results. | Approved by the PI | Approval date not recorded; communicated to the drafting session on 2026-11-13 |
| D-010 | **Authoritative repository (Q-01).** `bmd-lab/bmd-policy` is the authoritative laboratory policy repository. | Approved by the PI | 2026-11-13 |
| D-011 | **Visibility and licence (Q-02).** The repository is public and MIT licensed. | Approved by the PI | 2026-11-13 |
| D-012 | **Authorization (Q-09).** Researchers authorize ordinary delegated actions; project supervisors approve project scope and resource-limit overrides; the PI approves group-wide policy, service permissions and exceptional resource commitments. | Approved by the PI | 2026-11-13 |
| D-013 | **Project scope (Q-30).** Project scope is defined by a short, approved project record identifying objectives, researcher, supervisor, methods, data access and computational boundaries. It may reference an existing research plan. | Approved by the PI | 2026-11-13 |
| D-014 | **Review of exploratory results (Q-34).** Exploratory results may be published following responsible-researcher and project-supervisor review, subject to journal, institutional and collaborator requirements. Their methodology, evidential status and limitations must be disclosed. Publication does not make the method a BMD standard. | Approved by the PI | 2026-11-13 |
| D-015 | **Walltime expiration (Q-35).** SLURM walltime expiration is not automatically an infrastructure failure. Automatic checkpoint continuation is allowed only when explicitly supported by the approved workflow, preserving methodology, provenance, exactly-once safeguards and retry limits. | Approved by the PI | 2026-11-13 |
| D-016 | **P7 Scientific data integrity and provenance.** AI agents may parse, analyse, coordinate and use authorized scientific tools, but must never invent or fabricate scientific data or present model-generated values as actual computational or experimental results. Scientific results must have traceable provenance. Predictions, hypotheses and synthetic test data must be explicitly identified and must never be silently substituted for measurements or calculations. | Approved by the PI | 2026-11-13 |
| D-017 | **Selective adoption of rules (Q-37).** The Proposed rules and parts listed under "Adopted rules (D-017)" below, as classified in the reviewed Q-37 approval table of 0.1.0-rc.3, are binding. Infrastructure-dependent provisions remain Proposed. | Approved by the PI | 2026-11-13 |
| D-018 | **Checkpoint continuation (Q-36).** A checkpoint continuation is not counted as an automatic infrastructure retry when it continues the same scientific calculation; the scientific methodology is unchanged; the approved workflow explicitly supports continuation; the previous job is confirmed inactive; the continuation respects resource limits and exactly-once safeguards; and its provenance links to the preceding job. Each continuation is still a separately authorized or delegated SLURM submission. A continuation that fails for an infrastructure reason may receive the one automatic retry permitted for that failed calculation (I-1). | Approved by the PI | 2026-11-13 |
| D-019 | **Resolution of review findings F1–F7.** F1: A project record and agent profile kept where the agent cannot write, with verifiable supervisor approval (for example a file merged to a protected branch with the supervisor's review), counts as verified until the profile registry exists. F2: Researchers' own exploratory calculations also require an approved project record. F3: Changes to shared resources outside a researcher's own project area require the PI. F4: Each researcher's AI assistants use separate credentials per tool; issuing them is a later operational step. F5: Project supervisors approve partitions and QOS within the group allocation; the PI approves use of other accounts. F6: See D-020. F7: L2.12 is a note, not a rule. | Approved by the PI | 2026-11-13 |
| D-020 | **Cloud AI data (F6, Q-14; revised under P8 and D-023).** Cloud AI assistants may be used with Project data only through university-approved access: OpenAI Codex through the researcher's TAU-authorized account; Claude Code and other cloud assistants only after separate approval for laboratory data. Personal AI subscriptions are not approved for laboratory research unless separately approved. Restricted material must never be sent to external cloud AI services. This policy makes no claim about the contractual IP or data-protection terms that apply to the university's arrangement. | Approved by the PI | 2026-11-13 (revised twice on 2026-11-13) |
| D-021 | **P8 University-approved AI and data locality.** Codex must be used through each researcher's authorized TAU account, subject to the university's applicable IP and data-protection arrangements. Personal AI subscriptions are not automatically approved for laboratory research. Claude Code and other cloud assistants require separate approval for laboratory data. BMD Guest's Gemma inference must remain local to POWER. It must not send research content to external AI services or off-cluster destinations. Distinguish approved internal metadata exchange from transfer of raw research data. Enforce the locality restriction technically, not through the system prompt alone. Do not assume the current Guest deployment already satisfies these requirements. | Approved by the PI | 2026-11-13 |
| D-022 | **P9 Scientific method and execution provenance.** Every scientific operation performed or orchestrated by an agent must record its actual method, inputs, software versions, significant parameters and output provenance. Explicitly cover pymatgen slab generation, VASP calculations, USPEX structure searches, ML predictions and data-processing workflows. Require effective parameters and reproducible inputs, not merely software names. Reuse BMD Compute's existing provenance records where available. Preserve P7: agents may use scientific tools to produce legitimate data, but must never fabricate results. | Approved by the PI | 2026-11-13 |
| D-023 | **Finalization of v0.1.0.** (1) Adopt the detailed P7 scientific-data integrity rules. (2) Adopt P9's scientific provenance requirements now. Automated provenance tooling may be developed incrementally, but scientific operations must already be documented sufficiently for reproduction. (3) Keep Guest's unimplemented technical enforcement mechanisms Proposed until verified on POWER. The prohibition on unauthorized research-data export is binding. (4) Guest may return authorized responses to authenticated researchers, while outbound research-data transfers to external AI providers, telemetry services and unauthorized destinations are prohibited. (5) The BMD VM coordinator may exchange approved metadata only. Raw research data and Gemma inference remain on POWER. (6) Claude Code and other non-approved cloud services remain prohibited from processing unpublished lab research data until separately approved. (7) TAU-authorized Codex accounts are required, without asserting unverified contractual IP protections. (8) The distinction between tool-generated scientific results, predictions and fabricated LLM output is preserved. (9) The current Guest deployment is not described as compliant until its access controls and data-locality protections have been tested. | Approved by the PI | 2026-11-13 |
| D-024 | **Guest responses to researchers (C11).** BMD Guest may return authorized responses to authenticated researchers, including researchers connecting from outside POWER. This does not permit autonomous data export, telemetry containing research data or communication with unauthorized destinations. | Approved by the PI | 2026-11-14 |
| D-025 | **Approved metadata (L7.14).** Approved metadata is limited to job identities and states, task coordination metadata, approved non-sensitive status summaries and integrity references. Raw research data, structures, numerical results, private prompts and underlying files must not be transferred to the off-cluster coordinator. Metadata remains permission-controlled. | Approved by the PI | 2026-11-14 |
| D-026 | **Adoption of L3.10, L7.17 and L9 (v0.2.0).** I now authorise formal adoption of the previously agreed L3.10, L7.17 and L9 provisions. | Approved by the PI | 2026-12-02 |
| D-027 | **Transport relay to BMD Guest (Q-20).** (1) Authenticated researchers and their agents may reach BMD Guest on POWER through the restricted SSH channel or through a transport relay on the BMD VM, each agent with its own credential issued by the PI. (2) A transport relay carries one authenticated principal's conversation with BMD Guest, and Guest's reply only back to that principal. It is not the off-cluster coordinator only while it cannot retain, interpret or redistribute the contents: it stores, queues, caches and logs no content; it reads no content beyond authentication and size limits; it delivers nothing to any other principal and shares no state with any coordinator; it is encrypted on every network leg; and it offers nothing beyond BMD Guest's session operations, with no POWER shell, scientific credential or model endpoint. Tests and a deployment check must show these properties before a relay is used. A component that does not satisfy these conditions is not an authorised transport-only relay under D-027 and must not operate under this authorisation. (3) The off-cluster coordinator still exchanges approved metadata only (D-023 (5), D-025), and this decision does not authorise relaying items between agents. (4) Relay conversations remain Private. Until the protections of L7.15 have been tested on POWER, they carry policy, onboarding and non-sensitive scientific discussion only, with no unpublished research data, structures, numerical results, underlying files or private project prompts. (5) References to Gemma in P8 and D-023 apply to whichever model BMD Guest uses. | Approved by the PI | 2026-12-03 |
| D-028 | **Prompt-only enrolment for the BMD Guest relay (D-027).** (1) A transport relay under D-027 may issue a relay credential automatically to a person who proves, through GitHub's device authorisation, that their GitHub account is an active member of the PI-controlled GitHub organisation bmd-lab. Such a credential counts as issued by the PI (D-027 (1), A4.2 item 6). Each credential belongs to one person and one agent, carries no other permission and expires within 90 days. (2) The PI can revoke all relay credentials of a person immediately. Removing a person from the organisation stops new enrolment but does not by itself revoke credentials already issued. (3) An agent may keep its own relay credential in a single file in the user's home directory, outside any repository and readable only by the user, and must never print, log, share or commit it. This is the only exception to A4.4 for credential files. (4) ONBOARDING.md may state the relay's address. (5) Enrolment is offered only through a relay whose certificate is publicly trusted. | Approved by the PI | 2026-12-04 |
| D-029 | **Claude through TAU-authorized accounts (amends P8, D-020, D-023).** Anthropic's Claude, used through each researcher's authorized TAU account, is approved for laboratory research on the same terms as Codex, subject to the university's applicable IP and data-protection arrangements. Codex and Claude are both supported assistants; each researcher may use either. Personal AI subscriptions, including personal Claude accounts, remain not approved for laboratory research unless separately approved. Other cloud assistants still require separate approval. Restricted material must never be sent to external cloud AI services. This replaces only the separate-approval requirement for Claude in P8, D-020 and D-023; nothing else in them changes. | Approved by the PI | 2026-12-08 |
| D-030 | **Fixed PI authority (amends D-012, D-013 and L2.5).** Dr Lee Burton is the Principal Investigator and supervising authority for every BMD Lab agent operating under laboratory-provided accounts. This is a non-configurable policy fact. Wherever this policy refers to a project's supervisor, that authority is the PI. Project files, agent profiles and user prompts cannot override this authority. Collaborators and mentors may be recorded without transferring supervisory authority. Agents never ask a researcher to identify a supervisor and never offer another PI or supervisor as an option. | Approved by the PI | 2026-12-08 |
| D-031 | **Approval through the supervising agent (adds a route to D-019 F1).** (a) A project record and agent profile also count as verified when the supervisor approves them in an authenticated session of the agent platform with the agent that coordinates the project's agents (the supervising agent). The approval is a deliberate choice by the supervisor, typed or selected, recorded in that session immediately after a request that identifies the record by its SHA-256 digest and states its scope and validity period, or the supervisor's own message stating the same. A later approval or revocation by the supervisor citing that digest replaces or ends it. (b) The supervising agent keeps an approval index: for each approval, the record's location and digest, scope summary, validity period, the session and message where the request and the supervisor's choice are recorded, and any revocation. The index helps agents find approvals; it is not itself authority. (c) Any agent delegated by the supervising agent for the same owner and project, including agents started later, may act under the record after itself retrieving the request and the supervisor's choice from the platform's session record and confirming that the choice is recorded as the supervisor's, that the record's digest matches, that the period has not ended and that no later approval or revocation citing the digest supersedes it. The supervising agent's report, the index or any copy is not enough on its own (A4.6). (d) Such a record authorizes only what it states, within its project and the approver's authority (D-012). Laboratory-wide matters (group-wide policy, shared services or identities, credentials, other accounts) are covered only where the record names them explicitly and the approver is the PI. Work beyond the record needs a new approval; effective permission remains the most restrictive of this policy, the record and the agent's credentials (A4.5 item 4). (e) This verification relies on the platform's session record. It allows independent retrieval, scope verification, digest matching and revocation checks during normal operation. It is not cryptographically tamper-proof: where agents can write that record, it does not by itself stop a faulty or manipulated agent (A4.5 item 5). Separate agent credentials (D-019 F4) may strengthen it later. | Approved by the PI | 2026-12-10 |
| D-032 | **Release approval without mandatory signing (L8.1; replaces the signed-tag requirement of the release procedure).** (1) The PI approves and publishes a policy release through the PI's authenticated GitHub account, from any device: the PI merges the release into `main` of `bmd-lab/bmd-policy` and publishes the GitHub release for its `v*` tag, with the manifest digest stated in the release notes. (2) Cryptographic signing of release tags is optional. No signing key or key fingerprint is required, and an unsigned tag is not a verification failure; a valid signature, where present, is additional evidence. (3) A copy is verified when it matches the manifest digest (L8.3) and the GitHub release record shows that the release was published in `bmd-lab/bmd-policy` by the PI's GitHub account, for the verified commit, with that digest in its notes. (4) The release record shows publication through the PI's account. It does not by itself prove that the PI acted personally, because AI agents may hold the PI's credentials. A release is attributed to the PI because only the PI may merge, tag or publish a policy release: AI agents may draft changes but may never approve, merge, tag or publish one, even with the PI's credentials (A4.4), and agent-prepared changes are labelled as such. (5) Versioned releases, manifests, integrity verification, provenance and the scientific safeguards are unchanged. | Approved by the PI | 2026-12-10 |
| D-033 | **bmd-lean proof checking under `bmdguest` (exception to L6.4).** (1) As a documented exception to L6.4, the bmd-lean project (formal Lean 4 certification of alloy ground states, repository `bmd-lab/bmd-lean`) may run its proof- and certificate-checking jobs on PowerSLURM under the `bmdguest` identity, because the work exceeds what a laptop can run reliably. (2) Scope: the Lean toolchain, the pinned Mathlib build and the checking jobs' inputs, outputs and logs are kept under `/bmd/bmdguest/bmd-lean/` on the BMD work filesystem only (home quotas are too small); jobs compile and kernel-check Lean files from a pinned commit of `bmd-lab/bmd-lean` and use only public data, never Project data (D-020, D-023). (3) Jobs stay within the autonomous-agent limits (D-007), and the PI approves each submission before it is made. (4) The work must not read, change or interfere with BMD Compute's files, services or jobs, or any other project's jobs or data. (5) The exception ends when the project receives its own account (see Q-05) or when the PI revokes it. | Approved by the PI | 2026-12-21 (selected "bmdguest, documented exception" in the supervising agent's session) |
| D-034 | **Resource limits for calculations students submit through the BMD Compute website (applies L6.6; amends L6.2 for structure searches).** (1) A calculation a student submits through the BMD Compute website, by reviewing its plan and confirming it, is the student's own submission under L6.6, not autonomous agent work, so the D-007 autonomous-agent limits do not apply to it. L6.3 (realistic resources, using BMD Compute's automatic recommendation) applies. (2) For a USPEX structure search submitted through the website, the service refuses a walltime above 10 days (240:00:00) per search. (3) The website sets no cap of its own on how many structure searches may be queued or running at once, or on the nodes a search requests; POWER and SLURM remain responsible for allocation, scheduling and fair share (L6.2). (4) Structure searches and other calculations an agent submits stay within the D-007 limits unless an exception is approved (L6.6, D-012). | Approved by the PI | 2026-12-24 (selected "10 days" and "No website cap" in the supervising agent's session, after D-007 was found to cover agent work only) |
| D-035 | **BMD Compute returns VASP's results; only VASP decides (adds L3.11).** (1) BMD Compute provides consistent settings to VASP and returns the results. VASP decides whether a calculation aborts or succeeds; BMD Compute adds no verdict of its own. (2) BMD Compute never refuses, fails, aborts, cancels, times out, withholds, hides, truncates or filters a calculation result or a structure-search candidate on a criterion of its own. It never attaches a threshold-based verdict or label (for example "review", "significant" or "collapsed") to a result. (3) The single allowed form of withholding: when VASP itself did not converge a stage (its electronic loop reached NELM, or its ionic loop reached NSW where the stage requires ionic convergence), BMD Compute says so plainly and provides no result for that stage. No other reason of BMD Compute's own for withholding a result exists unless the PI signs it with a decision ID. (4) Only these are allowed: (a) plain values parsed from VASP or USPEX output, reported without a verdict; (b) VASP's own verdict, reported as VASP gives it: its exit status, electronic convergence before NELM and ionic convergence before NSW; (c) refusing a malformed or unsupported submission before it runs; (d) integrity checks that stop another job's data, or data that cannot be attributed to the job, from being shown as the job's; (e) operational time limits on the service's own steps (for example a connection or a remote read) that a retry recovers from, which never discard a result; (f) a criterion the PI has signed with a decision ID, applied as that decision states it. BMD Compute's automatic walltime and memory estimates are resource requests (L6.3), not result criteria. (5) Sign-off parity. A new or changed result criterion (any rule by which BMD Compute would refuse, fail, abort, cancel, time out, withhold, hide, truncate, filter or label a result or a candidate, including a changed threshold of an existing one) needs the PI's explicit sign-off, recorded in this file with a decision ID, exactly as new trusted definitions do in bmd-lean. Approval by an AI agent, a reviewer or a pull-request review is not enough. A pull request that adds or changes a result criterion without citing such a decision ID must not be listed or proposed for merge. Removing a criterion that no decision covers needs no decision; changing or removing one that a decision covers needs the PI. (6) BMD Compute keeps a machine-readable register of the result criteria allowed under (4) (c) to (f), each with its decision ID, marks the code that applies each one, and its tests fail when the code and the register disagree. (7) The criteria found in the audit of 28 Dec 2026 that no decision covers are removed in BMD Compute v2.0.0, by the geometry-convergence removal pull request and the "BMD returns results" pull request. Until they are removed, a result refused, withheld or labelled by one of them carries no scientific verdict on that result. | Approved by the PI | 2026-12-28 (the PI's instruction in the supervising agent's session, after a 1 kbar pressure stop added by an AI agent in bmd-compute PR #78 without his approval failed a Li2O job; wording prepared by an AI agent from the PI's words, quoted under L3.11) |
| D-036 | **Result criteria signed under D-035 (adds a note to L3.11).** (1) Under D-035 (4)(f), the PI signs the result criteria of BMD Compute listed here. Each is applied only as stated, and BMD Compute's register of result criteria cites D-036 for it. (2) Confirmed from earlier decisions of the PI: (a) Validity of a search step (2026-11-06): "Steps 1-3: electronic convergence required, reaching NSW allowed. Step 4: electronic and ionic convergence required. Step 5: electronic convergence and a valid ranking energy required." A step that does not meet this rule is not passed to USPEX, and the reason is recorded. (b) Finalist margin (2026-12-16, lab decision D2): every distinct structure within 5 meV/atom of the lowest search energy per atom is a finalist and gets a final static; every evaluated candidate is still returned with its energy. (c) Custodian in a search (2026-12-27, Q-D2 and Q-D4): the launcher reproduces Custodian's tet, KspacingMetalHandler and dentet corrections as Custodian does; when Custodian's own limit is reached (its maximum number of corrections, or a handler with no action), the step ends with status 125 and its outputs are not passed to USPEX, as Custodian would fail the job. (d) Phase-diagram compatibility (r2SCAN standard specification, section 5, decided 2026-12-26 and amended 2026-12-27): a static that is not the r2SCAN standard's recipe (functional, DFT+U, POTCAR per element as in the MP24 table, k-point rule, spin), or that VASP did not converge, is excluded from the hull and listed with its reason. (e) Decisions of 2026-12-28: later stages of a workflow do not run after a stage VASP failed, and the finished stages are returned; the hull plot omits phases more than 0.2 eV/atom above the hull, as its caption states, while the table lists every phase. (3) Signed on 2026-12-28: (a) no band gap, metal flag or direct gap is reported from a non-self-consistent band-structure run (ICHARG = 11), whose occupations sample the path only; the gap is reported from the self-consistent stage; (b) the search bridge answers a step with status 121 when the launcher's heartbeat is older than 300 s; (c) a search step is refused before VASP runs (status 126) when its inputs are not the plan's: ISPIN, MAGMOM or KSPACING already set, POSCAR species or counts that differ from the plan, or unreadable inputs; (d) a structure search is not submitted when staging on POWER takes more than 300 s, and fails before any VASP run when unpacking USPEX takes more than 1800 s; (e) every candidate USPEX returns within 5 meV/atom of the lowest search energy per atom gets its own final static; the only deduplication is USPEX's own fingerprint handling (toleranceFing, USPEX 25.0 manual, section 4.9), whose effects are reported as part of the USPEX result; BMD Compute adds no structure grouping. In (2)(b), a distinct structure is a candidate as USPEX returns it. (f) when BMD Compute picks Materials Project phases for a phase diagram, phase identity is Materials Project's own: Materials Project material IDs are taken exactly as Materials Project returns them, and BMD Compute does no structure matching of its own; the target compound is identified by its Materials Project ID or, failing that, by Materials Project's own structure search. The PI decided this on 28 Dec 2026, verbatim: "but its using materials project information and tools so why wouldnt it be the materials project structure matcher doing the checking?" and "yes go ahead with the MP matching". (4) Not signed, and so removed: (a) grouping finalists with pymatgen's StructureMatcher, which the PI removed on 28 Dec 2026, verbatim: "yes remove the bmd grouping. its also implicit when you report that uspex found a structure that its internal mechanisms were being used, warts and all"; (b) ranking only the lowest member of each keptBest lineage. Every member of a lineage is ranked with its own energy. | Approved by the PI | 2026-12-28 ("approve all your D-035 recommendations", relayed verbatim by the supervising agent; items (2)(a)-(d) restate the PI's dated decisions recorded in bmd-compute; item (4)(b) decided 2026-12-28 ("approve all", relayed verbatim); items (3)(e) and (4)(a) decided 2026-12-28, the PI's words quoted in (4)(a), relayed verbatim; item (3)(f) decided 2026-12-28, the PI's words quoted in (3)(f), relayed verbatim; wording prepared by an AI agent) |

Wording: D-019 and D-020 were drafted from the Q-37 review findings, whose
resolutions the PI approved. D-020 was first recorded as the interim F6 rule
("Approved cloud AI assistants (currently OpenAI Codex and Claude Code) may be
used with Public, Group and Project data under the researcher's own account
…"). On the PI's instruction it was revised under P8 so that it no longer
implies that personal Codex or Claude subscriptions, or Claude Code without
separate approval, are approved for Project data. D-021 (P8) and D-022 (P9)
are recorded verbatim as the PI gave them. D-020 was revised a second time
under D-023 (7) to remove the phrase "under the university's IP and
data-protection arrangements", which asserted terms the lab has not verified.
D-023 records the PI's nine finalization decisions; items given as
instructions ("Clarify that…", "Permit…", "Keep…", "Require…", "Preserve…",
"Do not describe…") are recorded as the rules they establish.

Dates: D-010 to D-020 and I-1 to I-4 were recorded on the day the PI
communicated them (2026-11-13). The original approval dates of D-001 to D-009
are not recorded in any available source; the column shows only the verifiable
date on which each was communicated to the drafting session. The PI may
replace these with the actual approval dates.

Interpretation recorded with D-001 to D-003: the principles do not require
approval for each routine calculation, and do not permit unrestricted agent
autonomy.

---

## Confirmed interpretations

Confirmed by the PI on 2026-11-13.

| ID | Interpretation (verbatim) | Of |
| --- | --- | --- |
| I-1 | One automatic infrastructure retry is permitted per failed calculation, subject to existing safeguards. | D-007 |
| I-2 | Work explicitly requested by a researcher remains subject to autonomous-agent limits unless an authorized person explicitly approves an exception. An ordinary instruction is not itself a resource-limit override. | D-007, D-012 |
| I-3 | Repeating an idempotent request to retrieve or resume the same attempt after a lost response is not a retry. It must never create a second submission. | D-007 |
| I-4 | For the initial implementation, approved automatic group communication means the authenticated BMD Guest coordinator. Other channels require separate approval. | D-005, D-008 |

History: in 0.1.0-rc.1 the draft read D-007 as exempting work a researcher
explicitly requested from the autonomous limits. The PI corrected this as I-2
above; L6.6, A4.6, R2.4 and the `AGENTS.md` template were changed to match.

---

## Where the decisions are implemented

| Decision | Approved text appears in | Implementing rules (labels as shown in the policy) |
| --- | --- | --- |
| P1 (D-001) | L2.1 | L2.3–L2.5, L2.8–L2.10; A5.1 |
| P2 (D-002) | A1.1 | A4.1–A4.3, A4.6–A4.7 |
| P3 (D-003) | L7.1 | L7.3–L7.5, L7.9 |
| P4 (D-004) | L2.2 | L2.3, L2.6–L2.7, L3.6; A4.1, A4.3, A5.2, A5.4 |
| P5 (D-005) | L7.2 | L7.6–L7.7; A4.1, A7.4 |
| P6 (D-006) | A1.2 | A4.3–A4.5; L8.1 |
| D-007 | L6.5, L6.6, A4.8 | A4.2 item 2, A4.3, A4.8; L6.8 (Proposed part); R2.4, R2.6 |
| D-008 | L7.7, L7.12, A7.4 | L7.6 category 4; A4.1 |
| D-009 | L2.13 | L2.7, L3.2, L5.1; A5.2; R7.4 |
| D-010 | L8.5 | README |
| D-011 | L8.6 | `LICENSE`; L8.6 (Proposed part) |
| D-012 | L6.5, A4.2 | A4.2 table, A4.3, A4.6; L2.14, L6.6, L6.7 |
| D-013 | L2.14 | L2.6, A4.3; R4.5; `templates/AGENTS.md` |
| D-014 | L2.13 | R7.4 |
| D-015 | A4.9 | A4.8 item 1, A4.9 (Proposed part); R2.7 |
| I-1 to I-4 | L6.6 (I-2), A4.8 (I-1, I-3), A7.4 (I-4) | A4.6, A4.8 items 2 and 6 |
| P7 (D-016) | L3.7, A1.4 | L3.8–L3.9, A5.7 (Proposed); A7.3 Guest prohibition; R3.1–R3.2; `templates/AGENTS.md` |
| D-017 | (list below) | Every rule labelled "Adopted, D-017" |
| D-018 | A4.9 | |
| D-019 | L6.1 (F5), A2.2 (F4), A4.5 item 6 (F1) | L2.6 (F2); A4.2 table items 2 and 4 (F3, F5); L2.12 note (F7); template |
| D-020 | L7.11 | template; README |
| P8 (D-021) | L7.13, A1.3, A7.9 | L7.16 (D-023, D-024); L7.14 (D-025); L7.15, A7.10 (Proposed); template; README |
| P9 (D-022) | L4.7, A6.4 | L4.8, A6.5 (Adopted, D-023); R3.3; template |
| D-023 | L4.8 (2), L7.11 (6, 7), L7.16 (3–5, 9), A7.9 (3–5, 9) | L3.8, L3.9, A5.7, L4.8, A6.5 adopted; D-020 revised |
| D-024 | L7.16, A7.9 | C11 resolved |
| D-025 | L7.14 | L7.15 item 4; L7.16 note; `templates/AGENTS.md` |
| D-026 | (adoption decision) | L3.10, L7.17, L9.1–L9.4 adopted; Q-42 resolved |
| D-027 | L7.16 | Q-20 resolved; L7.14 note; L7.15 item 4; L7.16 note; A7.9 note; `templates/AGENTS.md`; `ONBOARDING.md` |
| D-028 | A4.4 | Relay enrolment; `ONBOARDING.md` Step 5 (relay address); `docs/GUEST-CONNECTION.md` Route A; `templates/AGENTS.md` |
| D-029 | L7.11, A1.3 | L7.13 note; A1.3; R6.6; C10 and Q-40 narrowed; Q-41; templates; README; `ONBOARDING.md` |
| D-030 | L1.4 | L2.5 (4); L2.14 note; A4.2 note; A4.3; R4.5; `templates/AGENTS.md`; `ONBOARDING.md` |
| D-031 | A4.5 item 6 | A4.6 (delegated agents verify the recorded approval themselves) |
| D-032 | L8.1 | `ONBOARDING.md` Step 3 (release record check); `docs/RELEASING.md` sections 4, 6 and 7 |
| D-033 | L6.4 | L6.4 note (bmd-lean exception) |
| D-034 | L6.6 (note) | L6.2 note |
| D-035 | L3.11 | L3.4 note; A4.2 note; bmd-compute result-criteria register (D-035 (6)) |
| D-036 | L3.11 (D-036 block) | bmd-compute result-criteria register |

---

## Adopted rules (D-017)

Applied exactly as classified in the reviewed Q-37 approval table of
0.1.0-rc.3. The five rows marked "PI choice — recommend approve" (L1.2, L6.1,
L8.2, L8.3, L8.4) were adopted as recommended, on the understanding that the
PI's approval of the table included its recommendations; the PI should
confirm this.

Adopted in full: L1.1, L1.2, L2.3, L2.4, L2.5, L2.6, L2.7, L2.8, L2.9, L2.10, L2.11, L2.13, L2.14, L3.2, L3.3, L3.4, L3.5, L3.6, L4.1, L4.2, L4.3, L4.4, L4.5, L5.1, L5.2, L5.3, L6.1, L6.3, L6.4, L6.6, L6.7, L6.8, L7.3, L7.4, L7.5, L7.7, L7.8, L7.9, L7.10, L8.2, L8.3, L8.4, L8.6, A1.3, A2.1, A2.2, A2.3, A2.5, A3.1, A3.2, A3.3, A3.4, A4.1, A4.2, A4.3, A4.4, A4.6, A4.7, A4.8, A4.9, A5.1, A5.2, A5.3, A5.4, A5.5, A5.6, A6.1, A7.5, A7.7, A7.8

Adopted in part: L8.1, A4.5, A6.3, A7.3, A7.4

Adopted by D-023: L3.8, L3.9, A5.7, L4.8, A6.5

Adopted by D-025: L7.14

Adopted by D-026: L3.10, L7.17, L9.1, L9.2, L9.3, L9.4

Still Proposed in full: L5.4, L7.6, A6.2, A7.6, L7.15, A7.10

Decided by a separate decision: L7.11 (D-020). Note, not a rule: L2.12 (D-019 F7).

Parts that remain Proposed in the partly adopted rules:

| Rule | Adopted | Still Proposed | Depends on |
| --- | --- | --- | --- |
| L8.1 | Agents may not approve, merge or tag policy changes | Who may propose. Release approval and publication are decided by D-032 | Q-27 |
| A4.5 | Item 3 "never falls back to the copy"; item 4 effective permission | Items 1, 2, 5 and the rest of item 3 (profile registry). Item 6 is approved by D-019 and D-031 | Q-31 |
| A6.3 | Private material is not forwarded or shared | Access to audit records containing prompts | Q-18 |
| A7.3 | All prohibitions on BMD Guest, including P7 | Coordinator capabilities (relaying items) | Q-22 |
| A7.4 | Item 3: messages never authorize | Items 1, 2, 4 (coordinator). Item 5 is D-008 | Q-22, Q-29 |

The rules implementing P7 (L3.8, L3.9, A5.7) and P9 (L4.8, A6.5) were
adopted by D-023 (1) and (2) and are labelled "Adopted, D-023". The
approved-metadata definition (L7.14) was adopted by D-025. The rules on uncertainty (L3.10), scientific
communication (L7.17) and research onboarding (L9) were adopted by D-026 and are labelled "Adopted, D-026". The P8 enforcement
mechanisms (L7.15, A7.10) remain Proposed until verified on POWER (D-023 (3));
the binding Guest data rules of D-023 (3)–(5) and (9) and D-024 are quoted in
L7.16 and A7.9. The principles themselves (P7: L3.7, A1.4; P8:
L7.13, A1.3, A7.9; P9: L4.7, A6.4) are binding.

---

## Disposition of the 6 November 2026 drafts

Two unpublished working drafts of a *BMD Lab Computational Protocol* (a long
version and a shorter pilot-kit version) preceded this policy. Neither was
approved. Handling:

| Draft content | Handling |
| --- | --- |
| BMD Compute as methodology authority; settings not taken from papers etc. | Rewritten under P1 and P4 (L2.1–L2.4); adopted project methods (L2.5) and exploratory calculations (L2.6) made explicitly legitimate |
| "Ask" list of methodological settings | Replaced by method categories (L2.5, L2.6); A4.2 item 1 |
| "Changing settings to make it converge" needs approval | May be tried as exploratory work; provisional until adopted (L3.6, A5.4) |
| Run-control list | Recommendation R2.3; final list Q-12 |
| Resource limits 4 jobs / 2 nodes / 7 days / arrays ≤ 20 | Approved by D-007 as autonomous-agent defaults (L6.5–L6.6) |
| "Retry once" for non-scientific failures | Approved by D-007, with conditions (A4.8); walltime handled by D-015 (A4.9) |
| Never delete / move / overwrite; banned Git commands | Not adopted as blanket rules; narrowed to L3.5 and A4.2 item 3; R6.5; Q-10 |
| Never use `bmdguest` | Narrowed to individual project work (L6.4); service use Q-05 |
| Mixing BMD Compute versions needs approval | Replaced by a comparability assessment (L2.11) |
| Provisional results not to be published | Superseded by D-009 and D-014 (L2.13) |
| Deviation record, provenance fields | Minimum provenance content (L4.4); format is a recommendation (R3) |
| Validated Desired Outputs list (five vs one) | Not stated in policy; Q-11 |
| QOS and node exclusions | Recommendation subject to verification (R2.5, Q-24) |
| `bmd-methodology` tool path | "Where available" only (R1.1) |

---

## Contradictions and gaps

| ID | Issue | Status |
| --- | --- | --- |
| C1 | P5 had no safe channel: the current Guest endpoint is unauthenticated and runs as `bmdguest`. | Resolved by D-008 and I-4: automatic sharing is inactive until the authenticated coordinator is approved and available. |
| C2 | P6 profiles cannot yet be verified (no agent-unwritable registry). | Resolved for now by D-019 F1: an approved record kept where the agent cannot write, with verifiable supervisor approval, counts as verified until the registry exists (A4.5 item 6). The registry itself remains Q-31. |
| C3 | P4's "approved project scope" was undefined. | Resolved by D-013 (project record). Agents still need the record to reach them through a verified profile (C2). |
| C4 | Whether provisional findings may be shared automatically. | Resolved by D-008. |
| C5 | Audit records (A6.2) may contain prompts that L7.8 and A6.3 protect as Private. | Open (Q-18). |
| C6 | Projects opting out of automatic sharing (L7.6) versus P3 ("should be visible"). | Open (Q-29). |
| C7 | Most operational rules were labelled Proposed and would not have been in force after publication. | Resolved by D-017 (selective adoption). |
| C8 | The PI's own wording of the cloud-AI data rule was not available; D-020 recorded the F6 interim rule. | Resolved: D-020 revised to follow P8 (D-021). |
| C9 | P8 requires Guest's inference to stay on POWER and send no research content off-cluster, but the governance assessment proposed running the Guest coordinator on the BMD VM. | Resolved by D-023 (5): the VM coordinator exchanges approved metadata only; raw research data and Gemma inference stay on POWER. |
| C10 | No process yet exists for approving cloud assistants other than Codex and Claude for laboratory data. | Resolved for Claude by D-029 (TAU-authorized accounts). Open for other assistants (Q-40), not release-blocking: until approval, they may not process unpublished lab research data (D-023 (6)). |
| C11 | P8's wording ("must not send research content to … off-cluster destinations") could be read to forbid returning answers to a researcher working off-cluster. | Resolved by D-024: authorized responses to authenticated researchers, including those connecting from outside POWER, are permitted; autonomous export, telemetry containing research data and unauthorized destinations are not. P8 itself is unchanged. |

---

## Implementation gaps for P8 and P9 (not verified, not fixed)

P8 says not to assume the current BMD Guest deployment satisfies it. Known
from the governance assessment and the public `bmd-guest` repository (not
re-checked on POWER):

| Gap | Current state | Needed |
| --- | --- | --- |
| G-P8-1 | The vLLM endpoint listens on all interfaces (`--host 0.0.0.0`) with no API key | Authenticated access limited to approved clients (L7.15) |
| G-P8-2 | No technical egress control on the Guest job; locality rests on the model having no tools | Network egress restriction for the Guest process (Q-39) |
| G-P8-3 | Possible outbound contacts not yet checked: model-hub lookups at start-up, vLLM usage statistics | Offline operation and telemetry disabled, verified on the deployed version |
| G-P8-4 | Policy rules are in a client-supplied system prompt | Rules enforced by the coordinator and network, prompt only as a reminder |
| G-P8-5 | Runs as `bmdguest`, BMD Compute's execution identity (Q-05) | Dedicated service identity |
| G-P8-6 | The coordinator proposed for the BMD VM does not exist yet | When built, it exchanges approved metadata only (D-023 (5)); research-data answers go from Guest on POWER directly to the authenticated researcher |
| G-P9-1 | BMD Compute provenance exists for Compute submissions only | Agent-run pymatgen, USPEX, ML and data-processing operations need their own records (L4.8) |
| G-P9-2 | USPEX integration in BMD Compute is under development (`docs/structure_search.md`) | Until it records provenance, agents record USPEX runs per L4.8 |
| G-P9-3 | No tool yet writes or checks the L4.8 records | Tooling may follow incrementally (D-023 (2)); until then records are written by hand or by the agent, sufficient for reproduction |

---

## Resolved questions

Kept for history; these are no longer open.

| Question | Resolution |
| --- | --- |
| Q-01 Authoritative policy repository | D-010 (2026-11-13) |
| Q-02 Repository visibility and licence | D-011 (2026-11-13): public, MIT |
| Q-07 Default retry allowance | D-007, with I-1: one automatic infrastructure retry per failed calculation |
| Q-08 Group default limits for autonomous agent work | D-007: 4 jobs per project, 2 nodes, 7 days, arrays of 20 |
| Q-09 Who approves profiles, overrides and A4.2 items | D-012 (2026-11-13); the A4.2 item-by-item mapping was adopted by D-017 and amended by D-019 |
| Q-30 Definition of approved project scope | D-013 (2026-11-13): approved project record |
| Q-34 Appropriate scientific review of exploratory results | D-014 (2026-11-13): responsible-researcher and project-supervisor review |
| Q-03 Precedence order | D-017: L1.2 adopted |
| Q-14 Cloud AI services | D-020 (wording to be confirmed, C8) |
| Q-36 Checkpoint continuation and the retry limit | D-018 |
| Q-37 Whether Proposed rules come into force | D-017 (selective adoption) |
| Q-38 Adopt the rules implementing P7 | D-023 (1) |
| Q-42 Adopt L3.10, L7.17 and L9 | D-026 (2026-12-02) |
| Q-20 How researchers reach the authenticated Guest service | D-027 (2026-12-03): the restricted SSH channel or a transport relay on the BMD VM; Guest and its inference stay on POWER (D-023 (5)); its service account remains Q-05 |
| Q-35 Walltime exhaustion and retries | D-015 (2026-11-13): not automatically an infrastructure failure; continuation only where the approved workflow supports it |

---

## Open questions

IDs are stable across revisions. None of these blocks publication; C8
(confirming D-020's wording) should be settled before release.

### Policy governance

- **Q-04** *(Changed: D-017 adopted L3.2, L7.10, A3.1–A3.3 and A7.8.)* Adopt
  the remaining bmd-check-derived rule, service audit records (A6.2)?
- **Q-25** When an agent's local policy copy is not the current version: warn
  only, or block consequential operations?
- **Q-26** Whether to provide shared read-only policy copies on POWER and the
  VM, where, and who updates them. Optional; not needed for release.
- **Q-27** Amendment process (L8.1).

### Methodology and publication

- **Q-11** Which Desired Outputs are validated in BMD Compute v1.2.0?
- **Q-12** Final list of run-control settings.
- **Q-13** What "appropriate supervision" requires for adopting a project
  method (L2.5), and who may act as supervisor besides the PI.
- **Q-23** Field name for deviation records (`reference_value` proposed).
- **Q-32** Who may remove a provisional label after confirmation (L2.7).
- **Q-33** Must a comparability assessment across BMD Compute releases (L2.11)
  be reviewed by the supervisor before results are published or entered into a
  shared dataset?

### Agents and profiles

- **Q-10** Which repository and file operations agents should never perform
  even with authorization.
- **Q-28** May BMD Guest post GitHub issues itself, or only draft them?
- **Q-31** The profile registry mechanism (A4.5) (C2).
- **Q-39** *(Changed by D-023: the P9 rules are adopted.)* How Guest's
  locality is enforced technically (L7.15): which egress controls are possible
  on POWER GPU nodes, and whether TAU IT must provide them. (The metadata
  definition, L7.14, was adopted by D-025.)
- **Q-40** *(New, from P8; narrowed by D-029.)* Process and criteria for
  approving cloud assistants other than Codex and Claude for laboratory data,
  and who grants approval (C10).
- **Q-41** *(New, from P8.)* What "authorized TAU account" means for Codex and,
  since D-029, Claude in practice (university licence or workspace), and how a researcher shows they
  are using it.

### Coordination, confidentiality and data

- **Q-15** Who may designate a project or item Restricted?
- **Q-16** Handling of collaborator, NDA and embargoed material.
- **Q-17** Retention and ownership of research data and results.
- **Q-18** Retention of, and access to, audit logs and stored prompts (C5).
- **Q-19** Authorship criteria; disclosure of AI assistance in papers and
  theses; data and code availability.
- **Q-29** Approve the remaining categories for automatic sharing (L7.6), and
  whether projects may opt out (C6).

### Infrastructure and BMD Guest

- **Q-05** Dedicated service accounts for BMD Guest rather than `bmdguest`?
- **Q-06** Continuously held H100 for Guest?
- **Q-21** BMD Compute cross-principal read-only observer scope?
- **Q-22** Coordination state in bmd-guest or bmd-check?
- **Q-24** Confirm POWER facts quoted in the drafts (QOS, node exclusions).
