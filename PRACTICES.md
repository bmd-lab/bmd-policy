# Part 3: Recommended Research and Computational Practices

BMD Lab policy. **Status: 0.3.3-rc.1 (release candidate for PI review; not in force)**

Everything in this part is a **recommendation**, not a mandatory rule. A
project may adopt a different practice that meets the requirements of Parts 1
and 2. Several recommendations come from the two 6 November 2026 drafts of the
*BMD Lab Computational Protocol*; where a draft prescribed a fixed number or a
blanket rule, it appears here as a recommendation or in `DECISIONS.md` as an
open question, not as policy.

---

## R1. Obtaining standard-methodology inputs

- R1.1 Generate inputs from BMD Compute for the actual structure: the browser
  Desired Outputs, the machine API (`POST /api/v1/plans` with a `plan`-scope
  token), or, where available, a BMD methodology record
  (`bmd_methodology.json`).
- R1.2 Store the full plan response or record with the calculation and do not
  edit it. Record the BMD Compute release and commit, plan digest and policy
  versions it reports.
- R1.3 A `plan`-scope token generates inputs but cannot prepare or submit;
  request broader Compute scopes only when the work needs them.
- R1.4 A methodology record describes the approved method; it does not show
  that a calculation followed it. Check compliance by comparing what ran with
  the record and listing every difference.

## R2. Running calculations

- R2.1 Run each attempt in a new directory (`…/attempt_02`); do not rerun in a
  directory that already holds outputs.
- R2.2 Never edit a completed run's inputs or records; write corrections as
  new files.
- R2.3 Run-control settings that normally do not change results (subject to
  Q-12): `NCORE`, `KPAR`, `NPAR`, `NSIM`, `LWAVE`, `LCHARG`, `NWRITE`,
  output-only `LORBIT`/`NEDOS`, job resources, job and directory names.
- R2.4 Use BMD Compute's automatic resource recommendation where it exists;
  otherwise choose realistic resources and walltimes. This applies to everyone.
  The D-007 numerical limits apply to all agent submissions, including work a
  researcher asks an agent to do, unless an exception is explicitly approved
  (L6.5, L6.6); they do not apply to calculations researchers submit
  themselves.
- R2.5 Node and QOS guidance in the November drafts (QOS `owner100d`; exclude
  `compute-0-332` and `compute-0-333` for jobs that assume 2 × 96 cores) should
  be confirmed against current POWER configuration before use (Q-24).
- R2.6 After a non-scientific failure, restart from the last state in a new
  directory with the same method, leaving the failed attempt intact. For work
  submitted through BMD Compute, repeat the same request or read the attempt
  after a lost response, and never start a new attempt while the original is
  `submission_uncertain` (L6.8). Agents follow A4.8.
- R2.7 A walltime expiration usually means the walltime estimate was too low.
  Check the outputs and request a realistic walltime for the next attempt;
  continue from a checkpoint only where the workflow supports it (A4.9).

## R3. Recording provenance (`run_record.json`)

A recommended format for meeting L4.4. Keep in each calculation directory:

- the methodology record or plan response;
- inputs as run (`INCAR`, `KPOINTS`, `POSCAR`, `POTCAR.spec` or POTCAR `TITEL`
  lines; never POTCAR contents);
- outputs (`OUTCAR`, `vasprun.xml`, `OSZICAR`, `CONTCAR`; compressed is fine);
- `run_record.json` with: date; user; agent tool and model, if any; job ID;
  account, partition, QOS and resources; VASP version and modules; BMD Compute
  release and commit; plan digest and record checksum; SHA-256 of each input;
  parent calculation (restarts, chained stages); method category
  (`standard`, `adopted:<method-record>` or `exploratory`); `provisional`
  (true for exploratory results until confirmed under L2.7); for retries, the
  failed parent attempt and the confirmed failure cause (A4.8); agent profile ID
  and version, if an agent ran it; policy version; and `deviations` (empty
  list if none).

A deviation entry: `{"setting", "reference_value", "used_value", "reason",
"approved_by", "date"}`. (The November drafts used `bmd_value` and
`record_value`; the field name is Q-23.)

Large outputs stay on the cluster; record their paths and checksums. Use Git
for scripts, records and small text files.

- R3.1 Synthetic and predicted data (L3.9, A5.7). Give synthetic or mock test
  data a name that says so (for example `synthetic_`, `mock_` or a
  `fixtures/synthetic/` directory) and a `"synthetic": true` field in any
  record; store predictions with the model, version and inputs that produced
  them and a `"kind": "prediction"` field. Never place either in a directory
  of calculation results without that marking.
- R3.2 When an AI assistant summarises results, ask it to cite the file or
  tool run for each number; treat any value it cannot trace as unverified.
- R3.3 Operation provenance (P9, L4.8). For work outside BMD Compute, keep a
  `provenance.json` next to the outputs with: `operation` (for example
  `pymatgen.SlabGenerator`, `vasp`, `uspex`, `ml_prediction`, `processing`);
  `software` (name and version); `effective_parameters` (read back from the
  tool or its outputs, defaults included); `inputs` and `outputs` (paths and
  SHA-256); `environment` (package versions or module list); `agent` (tool,
  model, owner) where an agent ran it; `parent` records; and a link to BMD
  Compute's records when used. For pymatgen, save the generator arguments and
  the selected slab indices; for USPEX, keep the complete `INPUT.txt` and the
  seed; for ML, the model checkpoint hash.

## R4. Methods record and exploration log

- R4.1 For each project-adopted method (L2.5), keep a short record, for
  example `methods/<name>.md`, with: description and settings; justification;
  validation or benchmark plan and results (exploratory runs may be cited);
  supervisor agreement and date; which results use it. The approval fields are
  protected from agents (A4.4).
- R4.2 Keep an exploration log for exploratory calculations (L2.6), for example
  `exploration/log.md` or one entry per run in `run_record.json`: date, who or
  which agent, purpose, what differs from the standard or adopted method,
  settings, parent calculation, location of outputs, outcome. Mark every entry
  provisional.
- R4.3 Name exploratory directories so they are recognisable (for example
  `explore/<topic>/attempt_01`).
- R4.4 When a release comparison is needed (L2.11), record the comparability
  assessment next to the comparison it supports.
- R4.5 Project record (L2.14). One short file, for example `PROJECT.md`, with:
  project name; objectives; researcher; supervisor (always the PI, `POLICY.md`
  L1.4; collaborators or mentors may be listed separately); methods (BMD standard,
  adopted methods, families of exploratory methods in scope); data access
  (sources, sensitivity class, who may see what); computational boundaries
  (resources, accounts, any approved overrides); optional link to an existing
  research plan; the PI's approval and date. Keep it under a page.

## R5. Failures and convergence

- R5.1 Check convergence explicitly from OUTCAR / `vasprun.xml`: final
  electronic loop, ionic convergence against NSW and EDIFFG, and the adaptive
  check where the method includes it.
- R5.2 Keep failed runs and note the cause in the project log.
- R5.3 Distinguish non-scientific failures (walltime, node, I/O, preemption)
  from scientific ones before retrying.

## R6. Working with AI agents

- R6.1 Keep the project's approved agent profile (A4.3) current through the
  profile registry (A4.5), and keep the reference in `AGENTS.md` in step;
  review the profile when the project's scope, methods or scale change.
- R6.2 Review agent-produced code, inputs and analyses before relying on them;
  the person who reviews is recorded (A5.5).
- R6.3 Keep agent workspaces separate from authoritative results.
- R6.4 Prefer typed tools and service APIs over giving agents general shell
  access to shared resources.
- R6.5 Agents should not run destructive repository commands (`rm -rf` on
  results, `git clean`, `git reset --hard`, force-push) in shared project
  repositories; the November drafts made this a blanket prohibition, which is
  not adopted (see A4.2 item 3 and Q-10).
- R6.6 Use Codex or Claude through your TAU-authorized account for laboratory
  work (D-029); either is fine. Do not use personal AI subscriptions
  (including personal ChatGPT or Claude accounts), or cloud services that have
  not been approved, with unpublished lab research data (P8, L7.11). Do not assume
  particular contractual IP or data-protection terms; ask the PI if a project
  depends on them (Q-41).
- R6.7 To use BMD Guest with research content, connect to it as an
  authenticated researcher (from POWER or remotely); do not relay Guest's
  research answers through the BMD VM coordinator or external services
  (L7.14, L7.16).

## R7. Publication

- R7.1 Keep a master draft with Abstract, Introduction, Methods, Results,
  Discussion and Conclusion.
- R7.2 Prefer non-profit publishers where possible (bmd-help
  "Publishing results").
- R7.3 State methodology as in L5.1, and record which policy and BMD Compute
  versions the published results rest on.
- R7.4 When publishing exploratory results (L2.13): say clearly that they are
  exploratory, give the full method, state limitations, any validation gap and
  how the results were checked, and record the responsible-researcher and
  project-supervisor review they received (D-014). Check journal,
  institutional and collaborator requirements before submission.

## R8. Sharing findings

- R8.1 Post project status and short non-sensitive findings to the group
  coordination channel when they may help others (L7.4–L7.6), labelling
  provisional findings as such (L2.7).
- R8.2 Keep private agent conversations and working notes separate from
  material intended for sharing (L7.8).
- R8.3 Consider curating findings of lasting value into bmd-store (public) or
  bmd-help (teaching), following those repositories' rules.
