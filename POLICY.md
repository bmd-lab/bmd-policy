# Part 1: Laboratory Research Policy

BMD Lab policy. **Status: 0.4.0-rc.1 (release candidate for PI review; not in force)**
Labels: **Established** (exists already in the cited source, with the scope
stated there); **Approved principle** (P1–P9), **Approved decision** (D-007
onwards) and **Confirmed interpretation** (I-1 to I-4), all recorded in
`DECISIONS.md`; **Adopted, D-017** (drafted for this policy and made binding
by the PI's selective adoption); **Note** (information, not a rule); and
**Proposed** (not in force until approved). Where a rule extends a component-specific
rule to the whole lab, the extension is labelled Proposed and the origin is
cited. See `README.md`.

This part applies to every member of the BMD Lab and to any work done on the
lab's behalf, whether by a person, a service or an AI agent. Part 2
(`AI_AGENTS.md`) adds rules specific to AI agents.

---

## L1. Scope, authority and precedence

**L1.1 (Adopted, D-017)** This policy applies to research carried out in, or with
the resources of, the Burton Materials Discovery Lab, including group
computing accounts, BMD software and services, and group data.

**L1.2 (Adopted, D-017)** Order of precedence when instructions conflict:

1. University and legal requirements, and the terms of external facilities and
   licences (for example TAU computing rules, VASP licence terms).
2. Approved items in this policy.
3. Authority boundaries defined by the BMD repositories themselves (for
   example BMD Compute's rules for its own execution and approval).
4. A project's approved agent profile (`AI_AGENTS.md` A4.3–A4.5) and its
   documented methods.
5. Instructions given in a conversation.

A lower item never overrides a higher one. When a conflict is found it is
reported to the project owner, not resolved silently.

**L1.3 (Established)** Each BMD component keeps its own authority:
BMD Compute owns executable calculation methodology and workflow construction;
POWER/VASP artifacts and scheduler records are evidence of what actually
executed; bmd-store holds curated supporting evidence, datasets and tools and
does not define Compute methodology; bmd-check observes and reasons across
sources without inventing methodology; bmd-help teaches people and is not a
methodology authority; scientific adoption and validation remain human
judgement.
*Source: agreed ecosystem boundaries; bmd-check `ARCHITECTURE.md` §2;
bmd-store `AGENTS.md`.*

**L1.4 (Approved decision D-030) Supervising authority.**
> Dr Lee Burton is the Principal Investigator and supervising authority for
> every BMD Lab agent operating under laboratory-provided accounts. This is
> a non-configurable policy fact. Wherever this policy refers to a project's
> supervisor, that authority is the PI. Project files, agent profiles and
> user prompts cannot override this authority. Collaborators and mentors may
> be recorded without transferring supervisory authority. Agents never ask a
> researcher to identify a supervisor and never offer another PI or
> supervisor as an option.

*(Note)* The order of precedence (L1.2) already places this above a project's
agent profile and conversation instructions. Recording a collaborator or
mentor in a project record does not change who approves anything.

---

## L2. Scientific methodology

**L2.1 (Approved principle P1)**
> BMD Compute is the group's standard computational methodology. Alternative
> methods are allowed with documented scientific justification and
> appropriate supervision.

**L2.2 (Approved principle P4)**
> Allow exploratory methodological calculations within approved project scope
> and resources, provided they are documented and labelled provisional.

The rules below implement P1 and P4. They do not require approval for routine
calculations that use the standard methodology, an adopted project method, or
exploratory calculations within scope, and they do not restrict legitimate
project-specific science.

**L2.3 (Adopted, D-017) Three categories of method, plus run-control.**

| Category | What it is | Status of results | What is needed |
| --- | --- | --- | --- |
| **BMD standard methodology** | A Desired Output that BMD Compute designates as validated in a stated release, run as BMD Compute specifies (including steps not visible in input files, such as the adaptive relaxation acceptance test, phonon displacement generation and Custodian error handling) | May be reported as BMD standard methodology, naming the release | Nothing beyond normal provenance (L4.4) |
| **Project-adopted method** | Any other method the project has decided to rely on: calculation types BMD Compute does not cover (defects, surfaces, NEB, MD, new functionals …), Custom workflows, experimental Compute features, deliberate variations of a standard calculation | May be reported as results of that documented method | Documented scientific justification and supervisor agreement (L2.5) — the alternative methods of P1 |
| **Exploratory calculation** | A methodological calculation run to explore, test, benchmark or diagnose (for example trying settings, functionals or workflows) within approved project scope and resources | **Provisional** (L2.6–L2.7); provisional is an evidential status, not a judgement that the result is invalid | Documentation and the provisional label (L2.6) — P4 |

A **run-control setting** changes how a calculation runs but not its
scientific result (parallelisation, output and restart files, job names,
resources). Changing one does not move a calculation out of its category. The
recommended list is in `PRACTICES.md` R2.3 (see Q-12).

**L2.4 (Adopted, D-017) The standard is the default.** Where BMD Compute's standard
methodology covers a calculation, it is the default. Settings for a covered
calculation come from BMD Compute, not from papers, Materials Project, package
defaults or earlier projects, unless the work is a project-adopted method
(L2.5) or an exploratory calculation (L2.6).

**L2.5 (Adopted, D-017) Project-adopted methods.** Before a project relies on a
non-standard method for results it reports, shares as non-provisional, or uses
in decisions, the project documents in its methods record:

1. what the method is (settings, software, versions, or a reference to code);
2. the scientific justification, including why the standard methodology is
   not used or not sufficient;
3. how the method is validated or benchmarked, or why validation is not
   applicable (exploratory results may serve as this evidence);
4. who supervises it. "Appropriate supervision" means the project's supervisor,
   the PI (L1.4), has agreed the method; the level of
   agreement required for different kinds of method is Q-13.

Once adopted, using the method repeatedly in that project is routine.

**L2.6 (Adopted, D-017) Exploratory calculations.** An exploratory calculation is
permitted without prior approval when all of the following hold:

1. it is within the project's approved scope and resources. Scope is set by
   the approved project record (L2.14). For an agent, resources are its
   approved profile and the D-007 limits (A4.3, L6.5); for a researcher's own
   calculations, the project's resources as agreed with the supervisor (L6.6);
2. it is recorded before or when it runs, in the project's exploration log or
   run record: purpose, what differs from the standard or adopted method, the
   settings used, and the parent calculation where relevant;
3. its records and outputs carry the label **provisional**.

**L2.7 (Adopted, D-017) Provisional status is traceable and persistent.**

- Provisional results keep the label, or an equivalent accurate statement of
  their exploratory status, wherever they go: tables, plots, datasets,
  coordination messages (L7) and reports.
- Provisional means the method has not been adopted or validated for the
  purpose; it does not mean the result is scientifically invalid.
- Provisional results are not entered into datasets of validated results and
  are never presented as BMD standard methodology or as validated.
- Provisional results may be reported or published under L2.13.
- A result stops being provisional when (a) the method is adopted under L2.5
  and the result is confirmed under it, or (b) the result is reproduced with
  the standard methodology. The label is removed by a person, never by an
  agent on its own (`AI_AGENTS.md` A5.2; who may do so is Q-32).
- Exploratory runs are retained or recorded like other calculations (L3.4).

**L2.8 (Adopted, D-017) Labelling.** Results are described accurately by category:
BMD standard (with the release), project-adopted method (with a reference to
its record), or provisional. A project-adopted or provisional result is never
presented as BMD standard methodology, in internal reports, datasets or
publications.

**L2.9 (Adopted, D-017) Experimental BMD Compute features.** Features BMD Compute
marks as experimental, preview or not yet available are used either as
exploratory calculations (L2.6) or as project-adopted methods (L2.5); they are
never BMD standard methodology.

**L2.10 Changing the standard methodology.**
*(Established)* Changes to BMD Compute's methodology or execution policy are
made in bmd-compute, with focused regression tests and BMD review before
deployment. *Source: bmd-compute `CONTRIBUTING.md`; PR template.*
*(Adopted, D-017)* A project-adopted method that proves generally useful is proposed
for inclusion in BMD Compute through that process; it does not become standard
methodology by repeated use.

**L2.11 (Adopted, D-017) Mixing BMD Compute releases.** A calculation keeps the BMD
Compute release it was produced with. Results from different releases may be
compared or combined:

- where the methodology relevant to the compared quantity is the same in both
  releases (for example identical plan-digest-covered settings for the stages
  concerned), with the releases stated;
- where it differs, only after a **comparability assessment** is recorded:
  which settings or treatments differ, their expected effect on the compared
  quantity, and the evidence (for example a recomputed subset, a benchmark, or
  a reasoned argument that the effect is negligible at the stated precision).

Results that pass the assessment may be combined, with the assessment cited.
Results that do not are kept separate or recomputed. Mixing releases is not
rejected automatically, and a recorded assessment does not by itself make the
older method a project-adopted method.

**L2.12 (Note, not a rule; D-019 F7)** Which Desired Outputs are validated
in BMD Compute v1.2.0 is recorded by BMD Compute, not by this policy. The two
November drafts disagree (five Desired Outputs versus `relaxed_structure`
only); see Q-11.

**L2.13 (Approved decision D-009) Reporting and publishing exploratory
results.**
> Exploratory results may be reported or published when their limitations,
> methodology and evidential status are accurately disclosed and they undergo
> appropriate scientific review. Formal promotion to a validated methodology
> is not inherently required for publication.

**(Approved decision D-014) Review before publication.**
> Exploratory results may be published following responsible-researcher and
> project-supervisor review, subject to journal, institutional and
> collaborator requirements. Their methodology, evidential status and
> limitations must be disclosed. Publication does not make the method a BMD
> standard.

*(Adopted implementation; D-017)* Accurate disclosure means the report or paper
states that the results are exploratory, describes the method fully enough to
reproduce it, and states its known limitations and any validation gap.

**L2.14 (Approved decision D-013) Approved project record.**
> Project scope is defined by a short, approved project record identifying
> objectives, researcher, supervisor, methods, data access and computational
> boundaries. It may reference an existing research plan.

*(Adopted implementation; D-017)* The project supervisor, who is the PI (L1.4),
approves the record (D-012, L6.5). The record is the "approved project scope" of P4 and is part of the
project's approved agent profile (`AI_AGENTS.md` A4.3). A suggested format is
in `PRACTICES.md` R4.5.

---

## L3. Research integrity and reproducibility

**L3.1 (Established)** The files that actually executed (INCAR, KPOINTS,
POSCAR, POTCAR, OUTCAR, `vasprun.xml`, Custodian logs, SLURM accounting) are
the authoritative record of a calculation; recorded provenance supplements
them and does not replace them.
*Source: agreed ecosystem boundaries ("POWER/VASP artifacts and scheduler
records are evidence of what actually executed"); bmd-compute
`docs/provenance.md` (for Compute submissions).*

**L3.2 (Adopted, D-017; extends a bmd-check rule)** Claims keep their evidential
status: calculation completed ≠ calculation validated; workflow implemented ≠
workflow validated; ML prediction ≠ first-principles result ≠ experiment;
database absence ≠ proven novelty; negative formation energy ≠ convex-hull
stability; provisional ≠ adopted, and exploratory ≠ invalid. When evidence is
incomplete, state the validation gap.
*Origin: bmd-check `SECURITY.md` §14, where it binds bmd-check only (Q-04).*

**L3.3 (Adopted, D-017)** A calculation counts as converged only when convergence is
shown from its outputs (final electronic loop converged; for relaxations, the
ionic relaxation converged as the method specifies). A zero exit status is not
evidence of convergence.
*Derived from both November drafts.*

**L3.4 (Adopted, D-017)** Failed calculations, negative results and exploratory runs
are scientific information. Those relevant to a reported result, dataset or
decision are retained or recorded, with their cause or purpose where known.
*Consistent with bmd-check `ARCHITECTURE.md` §8 ("failures are first-class").*
*(Note)* For BMD Compute, L3.11 (D-035) applies this rule: a calculation or
search that ends in any state returns what VASP and USPEX produced, marked with
that state; a stage VASP did not converge is stated plainly, with no result.

**L3.5 (Adopted, D-017)** A result that has been reported, shared, used in a decision
or entered into a dataset must not be altered, overwritten or deleted without
its owner's authorization; corrections are made as new, traceable versions.
Routine cleanup of scratch and intermediate files is not restricted by this
rule. Retention periods are Q-17.

**L3.6 (Adopted, D-017)** Settings changed to rescue a failing calculation (for
example to "make it converge") are methodological changes. They may be tried
as exploratory calculations (L2.6); the rescued result is provisional until
the change is adopted (L2.5). They are never applied silently to a standard
or adopted calculation.


**L3.7 (Approved principle P7) Scientific data integrity and provenance.**
> AI agents may parse, analyse, coordinate and use authorized scientific
> tools, but must never invent or fabricate scientific data or present
> model-generated values as actual computational or experimental results.
> Scientific results must have traceable provenance. Predictions, hypotheses
> and synthetic test data must be explicitly identified and must never be
> silently substituted for measurements or calculations.

**L3.8 (Adopted, D-023; implements P7) Tool results versus invented output.**

- A **tool-generated result** is produced by running an authorized scientific
  tool on recorded inputs: for example VASP through BMD Compute, a pymatgen or
  phonopy analysis, a parser reading OUTCAR or `vasprun.xml`, or a documented
  machine-learning model run as a tool with recorded version and inputs. With
  its provenance (L4.4) it is a legitimate result of its kind; an ML model's
  output is a prediction, not a first-principles or experimental result
  (L3.2).
- An **invented value** is any number, structure, spectrum, table or claim
  produced by a language model (including BMD Guest and interactive
  assistants) without a traceable tool run, file or cited source. It is never
  scientific data, whatever its plausibility.
- A language model may *explain, summarise, transcribe or compute from* values
  that come from a traceable source, provided the source is cited and any
  arithmetic is reproducible.

**L3.9 (Adopted, D-023; implements P7) Identifying non-measured content.**
Predictions, estimates, hypotheses, expected values and synthetic or mock
test data are labelled as such wherever they appear (files, tables, plots,
messages, reports), are kept separate from measured or calculated results,
and are never entered into datasets of results. Where a value is missing, the
gap is reported, not filled with an estimate presented as a result. Synthetic
test data are identifiable from their file names or metadata (`PRACTICES.md`
R3.1).

**L3.10 (Adopted, D-026) Uncertainty and critical examination.** Uncertainty is an
ordinary part of scientific research. When information is insufficient,
researchers and agents should, within their permissions, investigate,
consult authoritative sources or explicitly acknowledge the limitation.
Neither confidence nor agreement between researchers or AI systems
establishes scientific correctness. Scientific conclusions must remain open
to critical examination and correction.
*Origin: draft "BMD Scientific Research Policy" v0.1 (2026-12-01).*

**L3.11 (Approved decision D-035) BMD Compute returns VASP's results; only VASP decides.**
> (1) BMD Compute provides consistent settings to VASP and returns the
> results. VASP decides whether a calculation aborts or succeeds; BMD Compute
> adds no verdict of its own.
> (2) BMD Compute never refuses, fails, aborts, cancels, times out, withholds,
> hides, truncates or filters a calculation result or a structure-search
> candidate on a criterion of its own. It never attaches a threshold-based
> verdict or label (for example "review", "significant" or "collapsed") to a
> result.
> (3) The single allowed form of withholding: when VASP itself did not
> converge a stage (its electronic loop reached NELM, or its ionic loop
> reached NSW where the stage requires ionic convergence), BMD Compute says so
> plainly and provides no result for that stage. No other reason of BMD
> Compute's own for withholding a result exists unless the PI signs it with a
> decision ID.
> (4) Only these are allowed: (a) plain values parsed from VASP or USPEX
> output, reported without a verdict; (b) VASP's own verdict, reported as VASP
> gives it: its exit status, electronic convergence before NELM and ionic
> convergence before NSW; (c) refusing a malformed or unsupported submission
> before it runs; (d) integrity checks that stop another job's data, or data
> that cannot be attributed to the job, from being shown as the job's; (e)
> operational time limits on the service's own steps (for example a connection
> or a remote read) that a retry recovers from, which never discard a result;
> (f) a criterion the PI has signed with a decision ID, applied as that
> decision states it. BMD Compute's automatic walltime and memory estimates
> are resource requests (L6.3), not result criteria.
> (5) Sign-off parity. A new or changed result criterion (any rule by which
> BMD Compute would refuse, fail, abort, cancel, time out, withhold, hide,
> truncate, filter or label a result or a candidate, including a changed
> threshold of an existing one) needs the PI's explicit sign-off, recorded in
> this file with a decision ID, exactly as new trusted definitions do in
> bmd-lean. Approval by an AI agent, a reviewer or a pull-request review is
> not enough. A pull request that adds or changes a result criterion without
> citing such a decision ID must not be listed or proposed for merge. Removing
> a criterion that no decision covers needs no decision; changing or removing
> one that a decision covers needs the PI.
> (6) BMD Compute keeps a machine-readable register of the result criteria
> allowed under (4) (c) to (f), each with its decision ID, marks the code that
> applies each one, and its tests fail when the code and the register
> disagree.
> (7) The criteria found in the audit of 28 Dec 2026 that no decision covers
> are removed in BMD Compute v2.0.0, by the geometry-convergence removal pull
> request and the "BMD returns results" pull request. Until they are removed,
> a result refused, withheld or labelled by one of them carries no scientific
> verdict on that result.
*Origin: the PI, 2026-12-28, verbatim: "it was designed to provide consistent
settings to vasp and return the results"; "vasp is the software that decides
to abort or not ... we are not adding more"; "i dont mind compute parsing info
out of raw vasp output for the user but its too far to be refusing to return
results for criteria i never asked for"; "this must be stamped out somehow, a
policy document or something"; "i completely approve bmd-compute saying sorry
vasp couldnt converge it, therefore no result is provided but thats it".*

*(Approved decision D-036) Result criteria signed under D-035.*
> (1) Under D-035 (4)(f), the PI signs the result criteria of BMD Compute
> listed here. Each is applied only as stated, and BMD Compute's register of
> result criteria cites D-036 for it.
> (2) Confirmed from earlier decisions of the PI: (a) Validity of a search
> step (2026-11-06): "Steps 1-3: electronic convergence required, reaching NSW
> allowed. Step 4: electronic and ionic convergence required. Step 5:
> electronic convergence and a valid ranking energy required." A step that
> does not meet this rule is not passed to USPEX, and the reason is recorded.
> (b) Finalist margin (2026-12-16, lab decision D2): every distinct structure
> within 5 meV/atom of the lowest search energy per atom is a finalist and
> gets a final static; every evaluated candidate is still returned with its
> energy. (c) Custodian in a search (2026-12-27, Q-D2 and Q-D4): the launcher
> reproduces Custodian's tet, KspacingMetalHandler and dentet corrections as
> Custodian does; when Custodian's own limit is reached (its maximum number of
> corrections, or a handler with no action), the step ends with status 125 and
> its outputs are not passed to USPEX, as Custodian would fail the job. (d)
> Phase-diagram compatibility (r2SCAN standard specification, section 5,
> decided 2026-12-26 and amended 2026-12-27): a static that is not the r2SCAN
> standard's recipe (functional, DFT+U, POTCAR per element as in the MP24
> table, k-point rule, spin), or that VASP did not converge, is excluded from
> the hull and listed with its reason. (e) Decisions of 2026-12-28: later
> stages of a workflow do not run after a stage VASP failed, and the finished
> stages are returned; the hull plot omits phases more than 0.2 eV/atom above
> the hull, as its caption states, while the table lists every phase.
> (3) Signed on 2026-12-28: (a) no band gap, metal flag or direct gap is
> reported from a non-self-consistent band-structure run (ICHARG = 11), whose
> occupations sample the path only; the gap is reported from the
> self-consistent stage; (b) the search bridge answers a step with status 121
> when the launcher's heartbeat is older than 300 s; (c) a search step is
> refused before VASP runs (status 126) when its inputs are not the plan's:
> ISPIN, MAGMOM or KSPACING already set, POSCAR species or counts that differ
> from the plan, or unreadable inputs; (d) a structure search is not submitted
> when staging on POWER takes more than 300 s, and fails before any VASP run
> when unpacking USPEX takes more than 1800 s; (e) every candidate USPEX
> returns within 5 meV/atom of the lowest search energy per atom gets its own
> final static; the only deduplication is USPEX's own fingerprint handling
> (toleranceFing, USPEX 25.0 manual, section 4.9), whose effects are reported
> as part of the USPEX result; BMD Compute adds no structure grouping. In
> (2)(b), a distinct structure is a candidate as USPEX returns it. (f) when
> BMD Compute picks Materials Project phases for a phase diagram, phase
> identity is Materials Project's own: Materials Project material IDs are
> taken exactly as Materials Project returns them, and BMD Compute does no
> structure matching of its own; the target compound is identified by its
> Materials Project ID or, failing that, by Materials Project's own structure
> search. The PI decided this on 28 Dec 2026, verbatim: "but its using
> materials project information and tools so why wouldnt it be the materials
> project structure matcher doing the checking?" and "yes go ahead with the MP
> matching".
> (4) Not signed, and so removed: (a) grouping finalists with pymatgen's
> StructureMatcher, which the PI removed on 28 Dec 2026, verbatim: "yes remove
> the bmd grouping. its also implicit when you report that uspex found a
> structure that its internal mechanisms were being used, warts and all"; (b)
> ranking only the lowest member of each keptBest lineage. Every member of a
> lineage is ranked with its own energy.

---

## L4. Data management and provenance

**L4.1 Secrets and protected content in repositories.**
*(Established for bmd-compute and bmd-store)* Never commit: credentials, API
keys, tokens or passwords; private SSH keys; `POTCAR` files or licensed VASP
potential contents; deployment-local secrets or configuration; private or
unpublished research or collaborator data unless its release is explicitly
approved; proprietary datasets without redistribution permission; personal,
student or participant records.
*Source: bmd-compute `CONTRIBUTING.md`; bmd-store `CONTRIBUTING.md` and
`AGENTS.md`.*
*(Adopted, D-017)* The same list applies to every repository used for lab work.

**L4.2 Exposed credentials.**
*(Established for bmd-compute and bmd-store)* A committed credential is
reported immediately so it can be revoked; deleting it in a later commit is
not sufficient. *Source: bmd-compute and bmd-store `CONTRIBUTING.md`.*
*(Adopted, D-017)* This applies to any exposed lab credential, in any repository,
log, message or agent transcript.

**L4.3 Public repositories.**
*(Established for bmd-store)* Content must be appropriate for public access,
with sources attributed and redistribution permission confirmed for external
data. *Source: bmd-store `AGENTS.md`, `CONTRIBUTING.md`.*
*(Adopted, D-017)* This applies to every public BMD repository.

**L4.4 (Adopted, D-017) Minimum provenance for reported results.** Any result that
is reported, shared or entered into a dataset must be traceable to:

1. the inputs as run and the outputs (or their location and checksums);
2. the method category (L2.3) and its identity: BMD Compute release and plan
   digest (or methodology record); the project-adopted method record; or the
   exploration-log entry, with the provisional label;
3. software and environment versions where available;
4. who produced it, and which AI agent (tool and model) if any;
5. the version of this policy in force (once the policy is in force).

The recommended format (`run_record.json`) is in `PRACTICES.md` R3; the format
itself is not mandatory.

**L4.5 (Adopted, D-017)** Research data are stored in the locations and with the
permissions agreed for the project. Copies made for analysis must not widen
access beyond the source's sensitivity class (L7.3).

**L4.6 (Established)** BMD-authored software is released under the MIT licence
with the attribution "Copyright (c) 2026 Lee A. Burton"; third-party licences
and attribution are preserved.
*Source: maintainer-approved convention; repository LICENSE files.*

**L4.7 (Approved principle P9) Scientific method and execution provenance.**
> Every scientific operation performed or orchestrated by an agent must
> record its actual method, inputs, software versions, significant
> parameters and output provenance. Explicitly cover pymatgen slab
> generation, VASP calculations, USPEX structure searches, ML predictions
> and data-processing workflows. Require effective parameters and
> reproducible inputs, not merely software names. Reuse BMD Compute's
> existing provenance records where available. Preserve P7: agents may use
> scientific tools to produce legitimate data, but must never fabricate
> results.

**L4.8 (Adopted, D-023; implements P9) What must be recorded.** For every scientific
operation an agent performs or orchestrates, the record holds the method, the
exact inputs (or their location and SHA-256), the software and version, the
**effective** parameters (the values actually used after defaults were
resolved, not only those passed) and the outputs with their checksums. A
software name alone is not provenance. Where BMD Compute already records
provenance (`submission.json`, run records, plan digest), the record points to
it instead of repeating it.

| Operation | Minimum effective record |
| --- | --- |
| pymatgen slab generation | pymatgen version; input bulk structure (file and hash); generator and every argument as used (for example Miller index, minimum slab and vacuum thickness, centring, in-unit-planes, primitive, max normal search, LLL reduction, symmetrization); which slabs or terminations were selected and why; output structures and hashes |
| VASP through BMD Compute | BMD Compute release and commit, plan digest, attempt ID and job ID; the Compute provenance records |
| VASP outside BMD Compute | INCAR, KPOINTS, POSCAR and POTCAR symbols as run; VASP version, build and executable; modules; resources and MPI layout; job ID; parent calculation; deviations |
| USPEX structure searches | USPEX version and sandbox or image identity; the complete `INPUT.txt`; random seed; composition and constraints; relaxation method and its settings (BMD Compute records where used); generations completed; output candidates and hashes |
| ML predictions | model name, version and weights or checkpoint hash; training data reference; input structures and preprocessing; output with uncertainty where available; labelled as prediction (L3.9) |
| Data-processing workflows | script or notebook path and Git commit; environment (package versions); input files and hashes; parameters; outputs and hashes |

The recommended file format is in `PRACTICES.md` R3 and R3.3.

*(Approved decision D-023)*
> Automated provenance tooling may be developed incrementally, but
> scientific operations must already be documented sufficiently for
> reproduction.

---

## L5. Publication, authorship and collaboration

There is no established BMD policy in this area yet. bmd-help's "Publishing
results" page is guidance (see `PRACTICES.md` R7).

**L5.1 (Adopted, D-017)** Methods sections state which results use the BMD standard
methodology (with the BMD Compute release) and describe project-adopted
methods in enough detail to reproduce them. Exploratory or provisional
results may be published under L2.13, with their status disclosed.

**L5.2 (Adopted, D-017)** Researchers remain responsible for everything they
publish or submit, including content produced with AI assistance. AI systems
are not listed as authors. Use of AI assistance is disclosed as required by
the journal, funder or university; the lab's own expectations for papers and
theses are Q-19.

**L5.3 (Adopted, D-017)** Data, code or results received from collaborators are used
only within the terms agreed with them, and are classed Restricted (L7.3)
unless those terms say otherwise.

**L5.4 (Proposed)** Authorship criteria, and data and code availability
expectations for publications, are set by the PI (Q-19).

---

## L6. Computational resources

**L6.1 Group account.**
*(Established)* BMD Compute submits with a fixed, server-owned account and
partition that machine clients cannot choose. The group account
`power-leeburton-users_v2` is the one documented for group calculations.
*Source: bmd-compute `docs/machine_api.md`, `ROADMAP.md` ("fixed
non-editable account policy"); bmd-help "Working on the TAU Supercomputer"
(guidance).*
*(Adopted, D-017)* Group calculations on POWER use the group account. The
project supervisor may assign other partitions and QOS within the group
allocation; using another account needs the PI.
*(Approved decision D-019)*
> F5: Project supervisors approve partitions and QOS within the group
> allocation; the PI approves use of other accounts.

**L6.2 (Established)** BMD Compute's machine API does not add its own CPU,
memory, job-count or rate ceilings; POWER and SLURM remain responsible for
allocation, scheduling and fair share.
*(Approved decision D-034)*
> (2) For a USPEX structure search submitted through the website, the service
> refuses a walltime above 10 days (240:00:00) per search.
> (3) The website sets no cap of its own on how many structure searches may be
> queued or running at once, or on the nodes a search requests; POWER and SLURM
> remain responsible for allocation, scheduling and fair share (L6.2).
*Source: bmd-compute `docs/machine_api.md`.*

**L6.3 (Adopted, D-017)** Shared resources are used considerately: request realistic
resources and walltimes, use BMD Compute's automatic resource recommendation
where it exists, and do not request partition or QOS maxima by default.
Exploratory calculations count against the project's resources (L2.6).

**L6.4 (Adopted, D-017)** Shared service identities (currently `bmdguest`, which BMD
Compute uses for its PowerSLURM operations) are used only by the services they
are provisioned for, and not for individual project work. Whether BMD Guest
and its coordinator should keep running under `bmdguest` is Q-05.
*Exception (D-033):* the bmd-lean project's proof-checking jobs may run under
`bmdguest` within the scope and conditions stated in D-033.

**L6.5 (Approved decision D-007) Autonomous-agent resource defaults.**
> For autonomous AI-agent work, the group defaults are: maximum 4 queued or
> running jobs per project; maximum 2 nodes per job; maximum 7 days walltime
> per job; maximum job array size of 20; maximum one automatic retry following
> a confirmed non-scientific infrastructure failure.
> Agents must request realistic resources rather than routinely requesting the
> maximum. Project-specific overrides require appropriate authorization.

Retry conditions are in `AI_AGENTS.md` A4.8.

*(Approved decision D-012) Who authorizes.*
> Researchers authorize ordinary delegated actions; project supervisors
> approve project scope and resource-limit overrides; the PI approves
> group-wide policy, service permissions and exceptional resource commitments.

**L6.6 (Approved decision D-007) Agent limits and researchers' own work.**
> These are autonomous-agent limits, not restrictions on researchers
> themselves.

*(Confirmed interpretation I-2)*
> Work explicitly requested by a researcher remains subject to
> autonomous-agent limits unless an authorized person explicitly approves an
> exception. An ordinary instruction is not itself a resource-limit override.

*(Adopted implementation; D-017)* Calculations a researcher prepares and submits
personally are governed by L6.3, POWER and SLURM rules and the researcher's
judgement, not by L6.5. Every calculation an agent submits, including one a
researcher asked for, stays within the agent's limits unless an exception has
been explicitly approved: by the project supervisor for a project
resource-limit override, or by the PI for an exceptional resource commitment
(D-012).

*(Approved decision D-034)*
> (1) A calculation a student submits through the BMD Compute website, by
> reviewing its plan and confirming it, is the student's own submission under
> L6.6, not autonomous agent work, so the D-007 autonomous-agent limits do not
> apply to it. L6.3 (realistic resources, using BMD Compute's automatic
> recommendation) applies.
> (4) Structure searches and other calculations an agent submits stay within
> the D-007 limits unless an exception is approved (L6.6, D-012).

**L6.7 (Adopted, D-017)** Long-running reservations of shared resources (for example
a GPU held continuously for a service) are exceptional resource commitments
and require PI approval (D-012); whether to hold one for BMD Guest is Q-06.

**L6.8 (Established for BMD Compute) Exactly-once submission.** BMD Compute's
machine API binds each attempt ID to one principal and one request, performs
at most one `sbatch` per attempt, never resubmits an attempt whose outcome is
uncertain (`submission_uncertain`), and expects clients to repeat the same
request or read the attempt after a lost response rather than create a new
attempt. bmd-run must not create a new attempt after an uncertain submission.
*Source: bmd-compute `docs/machine_api.md` (Attempt binding and idempotency);
bmd-run `SECURITY.md`.*
*(Adopted, D-017)* No lab rule, retry allowance or authorization overrides these
safeguards or any other workflow-specific exactly-once protection.

---

## L7. Coordination, information sharing and confidentiality

**L7.1 (Approved principle P3)**
> Project status and non-sensitive findings should be visible across the
> research group. Underlying research data remains permission-controlled.

**L7.2 (Approved principle P5)**
> Allow agents to automatically share approved categories of project status
> and non-sensitive findings through BMD Guest.

**L7.3 (Adopted, D-017) Sensitivity classes.**

| Class | Who may see it | Examples |
| --- | --- | --- |
| Public | Anyone | Published papers, public repositories, bmd-help |
| Group | All current BMD Lab members and their agents | Project status, non-sensitive findings (default for these) |
| Project | The project's members, supervisor and their agents | Underlying research data, unpublished results, structures, run directories (default for these) |
| Restricted | Named people only, under stated terms | Collaborator, NDA, embargoed or personal data |
| Private | One person only | That person's agent conversations, prompts and personal working notes (L7.8) |

Who may designate a project or item Restricted is Q-15.

**L7.4 (Adopted, D-017) Meaning of the P3 terms.**

- *Project status*: project name, owner, current tasks and their state,
  blockers, active and recent job counts, and requests for help.
- *Non-sensitive finding*: a conclusion, lesson or observation that can be
  shared without revealing Restricted or Private material or underlying
  Project data (for example "HSE06+SOC is closed to new calculations in
  v1.2.0", "ZBRENT errors on system class X resolved by …").

**L7.5 (Adopted, D-017) Defaults.** Project status and non-sensitive findings are
Group by default. Underlying research data is Project by default. A project
classed Restricted shares status only to the extent its terms allow.

**L7.6 (Proposed) Approved categories for automatic sharing (P5).** Agents may
share automatically, through BMD Guest, only items in the categories approved
in `DECISIONS.md`. Proposed initial categories (Q-29):

1. task created, started, blocked, completed or abandoned (title and one-line
   summary);
2. job counts and states for the project (no paths, inputs or structures);
3. requests for help or for review;
4. non-sensitive findings (L7.4), each labelled with its method category and,
   where applicable, **provisional** (L2.7). Inclusion of clearly labelled
   exploratory or provisional findings is approved by D-008 (L7.12);
5. pointers to curated public or Group material (bmd-store, bmd-help,
   published work).

The list as a whole awaits approval (Q-29), except category 4's inclusion of
provisional findings, which D-008 approves. Never in an automatically shared
item: underlying Project data (structures,
inputs, outputs, run paths, unpublished numerical results beyond a qualitative
finding), Restricted or Private material, credentials, or personal
information. A project may opt out of automatic sharing, or narrow the
categories, in its agent profile. Anything outside the approved categories is
shared only by a person, or by an agent with authorization (`AI_AGENTS.md`
A4.2).

**L7.7 (Adopted, D-017) Conditions on automatic sharing.** Automatic sharing under
L7.6 requires an authenticated agent identity bound to its owner
(`AI_AGENTS.md` A2.2) and attribution of every item to that identity. It needs
no per-message approval. If BMD Guest is unavailable, sharing waits or is
skipped; no research work depends on it (L8.4).
*(Approved decision D-008)*
> This does not authorize sharing through the currently unauthenticated BMD
> Guest endpoint. Automatic sharing becomes operational only after the
> authenticated coordinator is approved and available.

**L7.8 (Adopted, D-017) Private material is protected.** A person's conversations
with AI agents, their prompts, and their personal working notes are Private.
They are never disclosed automatically to the group, to BMD Guest, or to other
agents. Only the person may share them, deliberately and item by item. A
status update or finding derived from private work may be shared under L7.6;
the conversation it came from is not. Service logs that may contain prompts
are not group-visible (retention and access: Q-18).

**L7.9 (Adopted, D-017)** Sharing does not change permissions: an item visible to
the group does not grant access to the data it summarises. No service or agent
may widen access to data beyond its class.

**L7.10 (Adopted, D-017; extends a bmd-check rule)** Person, POWER account,
filesystem identity, GitHub identity, publication authorship and project
ownership are distinct and are not assumed to correspond from similar names.
*Origin: bmd-check `ARCHITECTURE.md` §7, which binds bmd-check (Q-04).*

**L7.11 (Approved decision D-020) Cloud AI services.**
> Cloud AI assistants may be used with Project data only through
> university-approved access: OpenAI Codex through the researcher's
> TAU-authorized account; Claude Code and other cloud assistants only after
> separate approval for laboratory data. Personal AI subscriptions are not
> approved for laboratory research unless separately approved. Restricted
> material must never be sent to external cloud AI services. This policy
> makes no claim about the contractual IP or data-protection terms that
> apply to the university's arrangement.

*(Approved decision D-023)*
> Claude Code and other non-approved cloud services remain prohibited from
> processing unpublished lab research data until separately approved.
> TAU-authorized Codex accounts are required, without asserting unverified
> contractual IP protections.

*(Approved decision D-029)*
> Anthropic's Claude, used through each researcher's authorized TAU account,
> is approved for laboratory research on the same terms as Codex, subject to
> the university's applicable IP and data-protection arrangements. Codex and
> Claude are both supported assistants; each researcher may use either.
> Personal AI subscriptions, including personal Claude accounts, remain not
> approved for laboratory research unless separately approved. Other cloud
> assistants still require separate approval. Restricted material must never
> be sent to external cloud AI services. This replaces only the
> separate-approval requirement for Claude in P8, D-020 and D-023; nothing
> else in them changes.

*(Note)* D-020 was revised under P8 and D-023, and amended by D-029. Codex
and Claude (the Claude apps and Claude Code), each through the researcher's
TAU-authorized account, may be used with Project data. Personal AI
subscriptions, including personal ChatGPT and Claude accounts, are not
approved for Project data; other cloud assistants need separate approval; and
the policy makes no claim about the university's contractual terms (Q-41).

**L7.12 (Approved decision D-008) Provisional findings.**
> Agents may automatically share clearly labelled exploratory or provisional
> findings through approved group coordination channels. Such messages must
> not disclose Restricted or unauthorized Project data. The provisional label
> must remain attached to the finding.

**L7.13 (Approved principle P8) University-approved AI and data locality.**
> Codex must be used through each researcher's authorized TAU account,
> subject to the university's applicable IP and data-protection
> arrangements. Personal AI subscriptions are not automatically approved for
> laboratory research. Claude Code and other cloud assistants require
> separate approval for laboratory data. BMD Guest's Gemma inference must
> remain local to POWER. It must not send research content to external AI
> services or off-cluster destinations. Distinguish approved internal
> metadata exchange from transfer of raw research data. Enforce the locality
> restriction technically, not through the system prompt alone. Do not
> assume the current Guest deployment already satisfies these requirements.

*(Note)* D-029 amends P8: Claude used through each researcher's authorized
TAU account no longer needs separate approval and is approved on the same
terms as Codex (L7.11). The rest of P8 is unchanged.

**L7.14 (Approved decision D-025) Approved metadata versus raw research data.**
> Approved metadata is limited to job identities and states, task
> coordination metadata, approved non-sensitive status summaries and
> integrity references. Raw research data, structures, numerical results,
> private prompts and underlying files must not be transferred to the
> off-cluster coordinator. Metadata remains permission-controlled.

*(Note)* Examples, for orientation only: job identities and states means job
and attempt IDs and scheduler states; task coordination metadata means task
IDs, owners, states and timestamps; approved non-sensitive status summaries
are the items allowed under L7.6 and L7.12; integrity references are
checksums and version identifiers. Anything Project, Restricted or Private
beyond these, and any model response containing such content, is raw research
data. Transfers of raw research data other than to the off-cluster
coordinator follow the project's data-access rules (L4.5) and D-020. A
transport relay that meets D-027 (2) is not the off-cluster coordinator; the
conversations it carries remain Private and are limited by D-027 (4).

**L7.15 (Proposed; implements P8; infrastructure not yet built) Technical
enforcement of Guest locality.** BMD Guest's locality is enforced by systems
the model cannot change, not by its prompt:

1. the inference endpoint accepts only authenticated, approved clients;
2. the Guest processes run without outbound network access except to
   approved internal endpoints, enforced at network or host level;
3. model files are loaded locally, with model-hub access and usage telemetry
   disabled;
4. any tool or coordinator component that can move data is restricted to
   approved internal metadata when it talks to off-cluster systems (L7.14),
   except a transport relay that meets D-027 (2);
5. the configuration is tested: a deployment check shows that outbound
   connections to external hosts fail.

These mechanisms remain Proposed until verified on POWER (D-023 (3)). The
binding rules that apply meanwhile are in L7.16.


**L7.16 (Approved decision D-023) Guest data rules in force now.**
> The prohibition on unauthorized research-data export is binding. Guest may
> return authorized responses to authenticated researchers, while outbound
> research-data transfers to external AI providers, telemetry services and
> unauthorized destinations are prohibited. The BMD VM coordinator may
> exchange approved metadata only. Raw research data and Gemma inference
> remain on POWER. The current Guest deployment is not described as
> compliant until its access controls and data-locality protections have
> been tested.

*(Approved decision D-024)*
> BMD Guest may return authorized responses to authenticated researchers,
> including researchers connecting from outside POWER. This does not permit
> autonomous data export, telemetry containing research data or
> communication with unauthorized destinations.

*(Approved decision D-027)*
> (1) Authenticated researchers and their agents may reach BMD Guest on
> POWER through the restricted SSH channel or through a transport relay on
> the BMD VM, each agent with its own credential issued by the PI.

*(Approved decision D-027)*
> (2) A transport relay carries one authenticated principal's conversation
> with BMD Guest, and Guest's reply only back to that principal. It is not
> the off-cluster coordinator only while it cannot retain, interpret or
> redistribute the contents: it stores, queues, caches and logs no content;
> it reads no content beyond authentication and size limits; it delivers
> nothing to any other principal and shares no state with any coordinator;
> it is encrypted on every network leg; and it offers nothing beyond BMD
> Guest's session operations, with no POWER shell, scientific credential or
> model endpoint.

*(Approved decision D-027)*
> Tests and a deployment check must show these properties before a relay is
> used. A component that does not satisfy these conditions is not an
> authorised transport-only relay under D-027 and must not operate under
> this authorisation.

*(Approved decision D-027)*
> (3) The off-cluster coordinator still exchanges approved metadata only
> (D-023 (5), D-025), and this decision does not authorise relaying items
> between agents. (4) Relay conversations remain Private. Until the
> protections of L7.15 have been tested on POWER, they carry policy,
> onboarding and non-sensitive scientific discussion only, with no
> unpublished research data, structures, numerical results, underlying files
> or private project prompts. (5) References to Gemma in P8 and D-023 apply
> to whichever model BMD Guest uses.

*(Note: how these rules apply in practice)*

- BMD Guest's answers that contain research content go from Guest on POWER
  to the authenticated researcher who asked, under that researcher's
  permissions, wherever that researcher connects from, directly or through a
  transport relay that meets D-027 (2), and nowhere else;
- the BMD VM coordinator, when built, receives and sends only approved
  metadata (L7.14); a transport relay that meets D-027 (2) is not the
  coordinator and stores, interprets and redistributes nothing;
- no Guest component sends research content to an external AI provider, a
  telemetry or usage-statistics service, or any destination not approved for
  it;
- until the mechanisms in L7.15 have been tested on POWER, the current Guest
  deployment is not described as compliant and is given no research data
  through any new channel.

**L7.17 (Adopted, D-026) Scientific communication.** Researchers and AI agents are
encouraged to exchange information, challenge assumptions and seek
clarification, within the channels, sensitivity classes and authorizations
of L7 and `AI_AGENTS.md` A4.2 and A7.4. Communication should make
uncertainty visible, reduce duplicated effort and support independent
verification.
*Origin: draft "BMD Scientific Research Policy" v0.1 (2026-12-01).*

---

## L8. Governance of this policy

**L8.1 (Adopted in part, D-017) Changing this policy.**
*(Proposed)* Any lab member may propose a change by pull request to
`bmd-lab/bmd-policy`. A change takes effect only when the PI approves it, it
is recorded in `DECISIONS.md`, and a new version is tagged (Q-27).
*(Adopted, D-017)* An AI agent may draft a change for a person to propose but
may not approve, merge or tag one (`AI_AGENTS.md` A4.4).

**L8.2 (Adopted, D-017)** Versions follow semantic versioning: MAJOR for changes
that remove permissions or add obligations, MINOR for new rules or approved
proposals, PATCH for clarifications without change of meaning.

**L8.3 (Adopted, D-017)** Each tagged version publishes a manifest of SHA-256 digests
of its policy files, so that a local copy can be verified offline.

**L8.4 (Adopted, D-017)** The policy must remain usable without any BMD service,
including BMD Guest, being online, and without any installation on POWER.

**L8.5 (Approved decision D-010) Authoritative repository.**
> `bmd-lab/bmd-policy` is the authoritative laboratory policy repository.

**L8.6 (Approved decision D-011) Visibility and licence.**
> The repository is public and MIT licensed.

*(Adopted implementation; D-017)* Because the repository is public, it must contain
only material suitable for public access (L4.3): no credentials, personal
records, approved agent profiles, unpublished research data or deployment
configuration.

---

## L9. Research onboarding

*Origin: draft "BMD Research Onboarding Protocol" v0.1 (2026-12-01).*

**L9.1 (Adopted, D-026) Purpose.** Onboarding establishes sufficient shared
understanding for a person or AI agent to participate responsibly and
effectively in BMD research.

**L9.2 (Adopted, D-026) Initial exchange.** The onboarding service should:

1. identify the current version of this policy and confirm that the
   participant has a local copy verified as L8.3–L8.4 require; any copy the
   service provides is for convenience only;
2. identify the participant, research project and intended activity;
3. explain the relevant computing environment, including POWER, SLURM,
   BMD Compute and BMD Guest;
4. identify authoritative sources for computational procedures, research
   results and project history;
5. retrieve project-specific context where available, within the
   participant's permissions and the data rules of L7 (including L7.16);
6. resolve important uncertainties through further dialogue;
7. summarise established facts, outstanding questions and appropriate next
   actions.

**L9.3 (Adopted, D-026) Continuing collaboration.** Onboarding is the beginning of
an ongoing communication channel, not an isolated training exercise.
Participants should be able to return whenever they require additional
information, scientific discussion, clarification or critical review. The
service must distinguish documented facts from interpretations and cannot
grant capabilities beyond those actually available to the participant.

**L9.4 (Adopted, D-026) Completion.** Onboarding is complete when the participant
has sufficient context for the intended activity, understands the scientific
integrity requirements and knows how to obtain additional authoritative
information. Complete knowledge is neither required nor expected.

*(Note)* BMD Guest may act as the onboarding service; its availability is not
guaranteed (`AI_AGENTS.md` A7.7). Delivering this policy through it does not
replace the participant's own verified local copy, which remains
authoritative (L8.4, A7.7). Onboarding grants no permissions: those come only
from the approved profile (`AI_AGENTS.md` A4).
