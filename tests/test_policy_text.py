"""Consistency tests for the policy text.

These check structure, not meaning: every cross-reference resolves, every rule
carries a status label, text labelled as an approved decision is quoted from
the decision record, and resolved questions are not cited as open.

Run with:  python3 -m unittest discover -s tests
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
FILES = ["README.md", "POLICY.md", "AI_AGENTS.md", "PRACTICES.md", "DECISIONS.md",
         "CHANGELOG.md", "templates/AGENTS.md", "templates/CLAUDE.md", "docs/RELEASING.md"]
TEXT = {name: (REPO / name).read_text(encoding="utf-8") for name in FILES}
RULE_FILES = ("POLICY.md", "AI_AGENTS.md")
LABELS = ("(Established", "(Approved principle P", "(Approved decision D-", "(Adopted", "(Note", "(Proposed")
APPROVED_LABEL = re.compile(r"\(Approved (?:principle (P\d)|decision (D-\d{3}))\)")
INTERPRETATION_LABEL = re.compile(r"Confirmed interpretation (I-\d)\)|^\s*- (I-\d):\s*$")
STATUS_LINE = re.compile(r"Status: (\d+\.\d+\.\d+(?:-[0-9A-Za-z][0-9A-Za-z.-]*)?) \(([^)]*)\)")
STATUS_FILES = ("README.md", "POLICY.md", "AI_AGENTS.md", "PRACTICES.md", "DECISIONS.md",
                "templates/AGENTS.md", "templates/CLAUDE.md")


def flatten(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def decisions() -> dict[str, str]:
    """Map D-00n and Pn to the verbatim decision text recorded in DECISIONS.md."""
    out = {}
    for line in TEXT["DECISIONS.md"].splitlines():
        m = re.match(r"\| (D-\d{3}) \| \*\*(?:(P\d) )?[^*]+\.\*\* (.+?) \| Approved by the PI \|", line)
        if m:
            out[m.group(1)] = m.group(3)
            if m.group(2):
                out[m.group(2)] = m.group(3)
    return out


def rule_blocks(text: str) -> dict[str, str]:
    """Split a rule file into blocks keyed by rule ID (e.g. L2.6)."""
    headers = list(re.finditer(r"^\*\*([LA]\d+\.\d+)\b", text, re.M))
    blocks = {}
    for i, m in enumerate(headers):
        end = headers[i + 1].start() if i + 1 < len(headers) else len(text)
        section = re.search(r"^## ", text[m.end():end], re.M)
        if section:
            end = m.end() + section.start()
        blocks[m.group(1)] = text[m.start():end]
    return blocks


def interpretations() -> dict[str, str]:
    out = {}
    for line in TEXT["DECISIONS.md"].splitlines():
        m = re.match(r"\| (I-\d) \| (.+?) \| [^|]+ \|$", line)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def quote_after(lines: list[str], i: int) -> list[str]:
    quote = []
    for follow in lines[i + 1:i + 12]:
        stripped = follow.strip()
        if stripped.startswith(">"):
            quote.append(stripped.lstrip(">").strip())
        elif quote:
            break
    return quote


def resolved_questions() -> set[str]:
    section = TEXT["DECISIONS.md"].split("## Resolved questions")[1].split("## Open questions")[0]
    return set(re.findall(r"^\| (Q-\d+) ", section, re.M))


def open_questions() -> set[str]:
    section = TEXT["DECISIONS.md"].split("## Open questions")[1]
    return set(re.findall(r"^- \*\*(Q-\d+)\*\*", section, re.M))


ALL_BLOCKS = {}
for _name in RULE_FILES:
    ALL_BLOCKS.update(rule_blocks(TEXT[_name]))


class TestCrossReferences(unittest.TestCase):
    def test_rule_ids_unique(self):
        ids = []
        for name in RULE_FILES:
            ids += re.findall(r"^\*\*([LA]\d+\.\d+)\b", TEXT[name], re.M)
        self.assertEqual(len(ids), len(set(ids)), "duplicate rule IDs")

    def test_rule_numbering_is_sequential(self):
        for name in RULE_FILES:
            ids = re.findall(r"^\*\*([LA])(\d+)\.(\d+)\b", TEXT[name], re.M)
            by_section: dict[tuple[str, int], list[int]] = {}
            for prefix, sec, num in ids:
                by_section.setdefault((prefix, int(sec)), []).append(int(num))
            for key, nums in by_section.items():
                self.assertEqual(nums, list(range(1, len(nums) + 1)), f"{name} {key}")

    def test_rule_references_resolve(self):
        for name, text in TEXT.items():
            for ref in set(re.findall(r"\b([LA]\d+\.\d+)\b", text)):
                self.assertIn(ref, ALL_BLOCKS, f"{name} cites undefined rule {ref}")

    def test_practice_references_resolve(self):
        defined = set(re.findall(r"^(?:- )?(R\d+\.\d+)\b", TEXT["PRACTICES.md"], re.M))
        for name, text in TEXT.items():
            for ref in set(re.findall(r"\b(R\d+\.\d+)\b", text)):
                self.assertIn(ref, defined, f"{name} cites undefined practice {ref}")

    def test_question_references_resolve(self):
        defined = open_questions() | resolved_questions()
        self.assertFalse(open_questions() & resolved_questions(), "question both open and resolved")
        for name, text in TEXT.items():
            for ref in set(re.findall(r"\b(Q-\d+)\b", text)):
                self.assertIn(ref, defined, f"{name} cites undefined question {ref}")

    def test_resolved_questions_not_cited_as_open(self):
        resolved = resolved_questions()
        self.assertTrue({"Q-01", "Q-02", "Q-07", "Q-08", "Q-09", "Q-30", "Q-34", "Q-35"} <= resolved)
        for q in resolved:
            for name in FILES:
                if name not in ("DECISIONS.md", "CHANGELOG.md"):  # history may name them
                    self.assertNotIn(q, TEXT[name], f"{name} cites resolved {q}")

    def test_decision_references_resolve(self):
        defined = set(decisions())
        for name, text in TEXT.items():
            for ref in set(re.findall(r"\b(D-\d{3})\b", text)):
                self.assertIn(ref, defined, f"{name} cites undefined decision {ref}")

    def test_contradiction_and_interpretation_references_resolve(self):
        d = TEXT["DECISIONS.md"]
        c_defined = set(re.findall(r"^\| (C\d) \|", d, re.M))
        i_defined = set(interpretations())
        for name, text in TEXT.items():
            for ref in set(re.findall(r"\b(C\d)\b", text)):
                self.assertIn(ref, c_defined, f"{name} cites {ref}")
            for ref in set(re.findall(r"\b(I-\d)\b", text)):
                self.assertIn(ref, i_defined, f"{name} cites {ref}")


class TestLabels(unittest.TestCase):
    def test_every_rule_has_a_status_label(self):
        for rule, block in ALL_BLOCKS.items():
            self.assertTrue(any(label in block for label in LABELS), f"{rule} has no status label")

    def test_thirty_six_decisions_recorded(self):
        self.assertEqual(sorted(k for k in decisions() if k.startswith("D-")),
                         [f"D-{i:03d}" for i in range(1, 37)])

    def test_four_interpretations_recorded(self):
        self.assertEqual(sorted(interpretations()), ["I-1", "I-2", "I-3", "I-4"])

    def test_interpretation_text_is_quoted_from_the_record(self):
        recorded = {k: flatten(v) for k, v in interpretations().items()}
        found = set()
        for name in RULE_FILES:
            lines = TEXT[name].splitlines()
            for i, line in enumerate(lines):
                m = INTERPRETATION_LABEL.search(line)
                if not m:
                    continue
                key = m.group(1) or m.group(2)
                quote = quote_after(lines, i)
                self.assertTrue(quote, f"{name}:{i + 1} interpretation label without a quote")
                for sentence in re.split(r"(?<=\.)\s+", flatten(" ".join(quote))):
                    self.assertIn(sentence, recorded[key], f"{name}:{i + 1} not in {key}: {sentence!r}")
                found.add(key)
        self.assertEqual(found, {"I-1", "I-2", "I-3", "I-4"})

    def test_approved_text_is_quoted_from_the_decision_record(self):
        recorded = {k: flatten(v) for k, v in decisions().items()}
        for name in RULE_FILES:
            lines = TEXT[name].splitlines()
            for i, line in enumerate(lines):
                m = APPROVED_LABEL.search(line)
                if not m:
                    continue
                key = m.group(1) or m.group(2)
                quote = quote_after(lines, i)
                self.assertTrue(quote, f"{name}:{i + 1} approved label without a verbatim quote")
                sentences = re.split(r"(?<=\.)\s+", flatten(" ".join(quote)))
                for sentence in sentences:
                    self.assertIn(sentence, recorded[key], f"{name}:{i + 1} quote not in {key}: {sentence!r}")

    def test_principles_p1_to_p6_quoted_in_full(self):
        rule_text = flatten(" ".join(
            line.strip().lstrip(">").strip()
            for name in RULE_FILES for line in TEXT[name].splitlines() if line.strip().startswith(">")))
        for p in ("P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9"):
            self.assertIn(flatten(decisions()[p]), rule_text, f"{p} not quoted verbatim")

    def test_status_lines_match_manifest(self):
        manifest = json.loads((REPO / "manifest.json").read_text(encoding="utf-8"))
        for name in STATUS_FILES:
            lines = STATUS_LINE.findall(TEXT[name])
            self.assertEqual(len(lines), 1, f"{name} must have exactly one status line")
            version, text = lines[0]
            self.assertEqual(version, manifest["policy_version"], name)
            if manifest["status"] == "released":
                self.assertNotIn("candidate", text, name)
            else:
                self.assertIn("not in force", text, name)


class TestSafetyProperties(unittest.TestCase):
    def test_agent_limits_and_researcher_requests(self):
        block = flatten(ALL_BLOCKS["L6.6"].replace("> ", ""))
        self.assertIn("not restrictions on researchers", block)
        self.assertIn("remains subject to autonomous-agent limits", block)
        for name in FILES:
            self.assertNotIn("calculations an agent runs at a researcher's explicit", TEXT[name],
                             f"{name} still carries the superseded I-2 reading")

    def test_retry_rule_defers_to_exactly_once(self):
        retry = ALL_BLOCKS["A4.8"]
        self.assertIn("submission_uncertain", retry)
        self.assertIn("L6.8", retry)
        self.assertIn("never mandatory", retry)

    def test_claude_template_imports_agents(self):
        self.assertTrue(TEXT["templates/CLAUDE.md"].rstrip().endswith("@AGENTS.md"))


def adoption_lists() -> dict[str, list[str]]:
    section = TEXT["DECISIONS.md"].split("## Adopted rules (D-017)")[1].split("\n## ")[0]
    out = {}
    for key in ("Adopted in full", "Adopted in part", "Adopted by D-023", "Adopted by D-025",
                "Adopted by D-026", "Still Proposed in full"):
        m = re.search(rf"^{key}: (.+)$", section, re.M)
        out[key] = [x.strip() for x in m.group(1).split(",")]
    return out


class TestAdoption(unittest.TestCase):
    """D-017 applied exactly: labels in the policy match the recorded lists."""

    def test_lists_are_disjoint_and_exist(self):
        lists = adoption_lists()
        seen = []
        for ids in lists.values():
            for rid in ids:
                self.assertIn(rid, ALL_BLOCKS, rid)
                seen.append(rid)
        self.assertEqual(len(seen), len(set(seen)), "a rule is in two adoption lists")
        self.assertEqual(len(lists["Adopted in full"]), 70)

    def test_fully_adopted_rules_have_no_proposed_text(self):
        for rid in adoption_lists()["Adopted in full"]:
            block = ALL_BLOCKS[rid]
            self.assertIn("(Adopted", block, rid)
            self.assertNotIn("(Proposed", block, rid)

    def test_partly_adopted_rules_mark_both_parts(self):
        for rid in adoption_lists()["Adopted in part"]:
            block = ALL_BLOCKS[rid]
            self.assertIn("(Adopted", block, rid)
            self.assertIn("Proposed", block, rid)

    def test_still_proposed_rules_are_not_adopted(self):
        for rid in adoption_lists()["Still Proposed in full"]:
            block = ALL_BLOCKS[rid]
            self.assertIn("(Proposed", block, rid)
            self.assertNotIn("(Adopted", block, rid)

    def test_no_unlisted_rule_claims_adoption(self):
        lists = adoption_lists()
        listed = (set(lists["Adopted in full"]) | set(lists["Adopted in part"]) | set(lists["Adopted by D-023"])
                  | set(lists["Adopted by D-026"]))
        for rid, block in ALL_BLOCKS.items():
            if "(Adopted" in block:
                self.assertIn(rid, listed, f"{rid} labelled Adopted but not in D-017 lists")

    def test_infrastructure_dependent_provisions_remain_proposed(self):
        # BMD Guest coordinator, profile registry, service audit logs, Guest output labelling
        for rid in ("L7.6", "A6.2", "A7.6"):
            self.assertIn("(Proposed", ALL_BLOCKS[rid], rid)
            self.assertNotIn("(Adopted", ALL_BLOCKS[rid], rid)
        a45 = ALL_BLOCKS["A4.5"]
        item1 = a45.split("1. *Record of truth.*")[1].split("2. *Reference")[0]
        self.assertNotIn("Adopted", item1, "profile registry must stay Proposed")
        self.assertIn("(Proposed, except where marked Adopted)", a45)
        item5 = a45.split("5. *Enforcement outside the agent.*")[1].split("6. ")[0]
        self.assertNotIn("Adopted", item5)
        a73 = ALL_BLOCKS["A7.3"]
        relay = a73.split("*(Adopted, D-017)*")[0]
        self.assertIn("(Proposed)", relay)
        self.assertIn("relay approved-category items", flatten(relay))
        self.assertIn("Items 1, 2 and 4 Proposed", ALL_BLOCKS["A7.4"])
        # no rule makes a shared POWER installation or new service accounts binding
        for name in RULE_FILES:
            self.assertNotIn("must be installed on POWER", TEXT[name])

    def test_d026_rules_are_adopted_and_carry_no_proposed_text(self):
        self.assertEqual(adoption_lists()["Adopted by D-026"], ["L3.10", "L7.17", "L9.1", "L9.2", "L9.3", "L9.4"])
        for rid in adoption_lists()["Adopted by D-026"]:
            self.assertIn("(Adopted, D-026)", ALL_BLOCKS[rid], rid)
            self.assertNotIn("(Proposed", ALL_BLOCKS[rid], rid)

    def test_self_escalation_binding_before_registry(self):
        self.assertIn("(Adopted", ALL_BLOCKS["A4.4"])
        self.assertNotIn("(Proposed", ALL_BLOCKS["A4.4"])
        a45 = ALL_BLOCKS["A4.5"]
        self.assertIn("*(Adopted, D-017)* The agent never falls back to the copy", a45)


class TestP7(unittest.TestCase):
    """P7 (scientific data integrity) is represented consistently."""

    def quoted(self, block: str) -> str:
        return flatten(" ".join(l.strip().lstrip(">").strip() for l in block.splitlines()
                                if l.strip().startswith(">")))

    def test_p7_quoted_in_lab_and_agent_policy(self):
        p7 = flatten(decisions()["P7"])
        self.assertEqual(self.quoted(ALL_BLOCKS["L3.7"]), p7)
        self.assertEqual(self.quoted(ALL_BLOCKS["A1.4"]), p7)
        self.assertIn("(Approved principle P7)", ALL_BLOCKS["L3.7"])
        self.assertIn("(Approved principle P7)", ALL_BLOCKS["A1.4"])

    def test_tool_results_distinguished_from_invented_output(self):
        block = flatten(ALL_BLOCKS["L3.8"])
        self.assertIn("tool-generated result", block)
        self.assertIn("invented value", block)
        self.assertIn("never scientific data", block)

    def test_p7_applied_to_agents_guest_and_templates(self):
        self.assertIn("never fills a missing value", flatten(ALL_BLOCKS["A5.7"]))
        guest = flatten(ALL_BLOCKS["A7.3"].split("*(Adopted, D-017)*")[1])
        self.assertIn("invent or fabricate scientific data", guest)
        self.assertIn("Never invent or fabricate scientific data (P7)", flatten(TEXT["templates/AGENTS.md"]))
        self.assertIn("P1–P9", TEXT["README.md"])
        self.assertIn("synthetic", TEXT["PRACTICES.md"])

    def test_p7_and_p9_implementation_adopted_by_d023(self):
        for rid in ("L3.8", "L3.9", "A5.7"):
            self.assertIn("(Adopted, D-023; implements P7)", ALL_BLOCKS[rid])
        for rid in ("L4.8", "A6.5"):
            self.assertIn("(Adopted, D-023; implements P9)", ALL_BLOCKS[rid])
        self.assertEqual(adoption_lists()["Adopted by D-023"], ["L3.8", "L3.9", "A5.7", "L4.8", "A6.5"])


class TestP8P9(unittest.TestCase):
    """P8 (approved AI and locality) and P9 (execution provenance)."""

    def quoted(self, block: str) -> str:
        return flatten(" ".join(l.strip().lstrip(">").strip() for l in block.splitlines()
                                if l.strip().startswith(">")))

    def test_p8_and_p9_quoted_in_full(self):
        self.assertEqual(self.quoted(ALL_BLOCKS["L7.13"]), flatten(decisions()["P8"]))
        self.assertEqual(self.quoted(ALL_BLOCKS["L4.7"]), flatten(decisions()["P9"]))
        self.assertEqual(self.quoted(ALL_BLOCKS["A6.4"]), flatten(decisions()["P9"]))
        self.assertIn("(Approved principle P8)", ALL_BLOCKS["A7.9"])
        self.assertIn("(Approved principle P8)", ALL_BLOCKS["A1.3"])

    def test_d020_does_not_approve_personal_or_unapproved_assistants(self):
        d020 = flatten(decisions()["D-020"])
        self.assertIn("TAU-authorized account", d020)
        self.assertIn("makes no claim about the contractual IP", d020)
        for name in FILES:
            if name not in ("DECISIONS.md", "CHANGELOG.md"):
                self.assertNotIn("under the university's IP and data-protection arrangements",
                                 flatten(TEXT[name]), name)
        self.assertIn("separate approval", d020)
        d029 = flatten(decisions()["D-029"])
        for phrase in ("used through each researcher's authorized TAU account",
                       "on the same terms as Codex",
                       "Personal AI subscriptions, including personal Claude accounts, remain not approved",
                       "Other cloud assistants still require separate approval",
                       "Restricted material must never be sent to external cloud AI services"):
            self.assertIn(phrase, d029)
        self.assertIn("Personal AI subscriptions are not approved", d020)
        for name in FILES:
            self.assertNotIn("currently OpenAI Codex and Claude Code) may be used", flatten(TEXT[name]).replace(
                "(\"Approved cloud AI assistants (currently OpenAI Codex and Claude Code) may be", ""), name)

    def test_unbuilt_enforcement_stays_proposed(self):
        for rid in ("L7.15", "A7.10"):
            self.assertIn("(Proposed", ALL_BLOCKS[rid], rid)
            self.assertNotIn("(Adopted", ALL_BLOCKS[rid], rid)
        self.assertIn("infrastructure not yet built", ALL_BLOCKS["L7.15"])

    def test_current_guest_not_presumed_compliant(self):
        self.assertIn("is not described as compliant", flatten(ALL_BLOCKS["L7.16"]))
        self.assertIn("Implementation gaps for P8 and P9", TEXT["DECISIONS.md"])
        for name in FILES:
            self.assertNotIn("satisfies P8", TEXT[name].replace("not treated as satisfying P8", ""))

    def test_locality_not_left_to_the_prompt(self):
        self.assertIn("not by its prompt", flatten(ALL_BLOCKS["L7.15"]))

    def test_p9_covers_named_operations_and_effective_parameters(self):
        block = flatten(ALL_BLOCKS["L4.8"])
        for op in ("pymatgen slab generation", "VASP through BMD Compute", "VASP outside BMD Compute",
                   "USPEX structure searches", "ML predictions", "Data-processing workflows"):
            self.assertIn(op, block)
        self.assertIn("effective", block)
        self.assertIn("A software name alone is not provenance", block)

    def test_templates_and_readme_carry_p8_p9(self):
        tpl = flatten(TEXT["templates/AGENTS.md"])
        self.assertIn("authorized TAU account", tpl)
        self.assertIn("(P9, L4.8, A6.5)", tpl)
        claude_tpl = flatten(TEXT["templates/CLAUDE.md"])
        self.assertIn("authorized TAU account (D-029)", claude_tpl)
        self.assertIn("never through a personal Claude subscription", claude_tpl)
        self.assertIn("authorized TAU account", flatten(TEXT["README.md"]))


class TestFinalization(unittest.TestCase):
    """D-023: binding Guest data rules, enforcement still Proposed, no compliance claim."""

    def test_binding_guest_rules_quoted(self):
        for rid in ("L7.16", "A7.9"):
            block = flatten(ALL_BLOCKS[rid].replace("> ", ""))
            self.assertIn("(Approved decision D-023)", ALL_BLOCKS[rid])
            self.assertIn("prohibition on unauthorized research-data export is binding", block)
            self.assertIn("telemetry services", block)
            self.assertIn("approved metadata only", block)
            self.assertIn("Raw research data and Gemma inference remain on POWER", block)

    def test_enforcement_mechanisms_remain_proposed(self):
        self.assertIn("(Proposed; implements P8; infrastructure not yet built)", ALL_BLOCKS["L7.15"])
        self.assertIn("remain Proposed until verified on POWER", flatten(ALL_BLOCKS["L7.15"]))

    def test_no_compliance_claim_for_current_guest(self):
        for name in FILES:
            text = flatten(TEXT[name])
            for claim in ("deployment is compliant", "deployment satisfies P8", "Guest is compliant"):
                self.assertNotIn(claim, text, name)

    def test_claude_code_not_approved_for_unpublished_data(self):
        self.assertIn("non-approved cloud services remain prohibited from processing unpublished lab research data",
                      flatten(ALL_BLOCKS["L7.11"].replace("> ", "")))

    def test_three_way_distinction_preserved(self):
        self.assertIn("tool-generated scientific results, predictions and fabricated LLM output",
                      flatten(decisions()["D-023"]))
        l38 = flatten(ALL_BLOCKS["L3.8"])
        self.assertIn("tool-generated result", l38)
        self.assertIn("prediction", l38)
        self.assertIn("invented value", l38)


class TestMetadataAndResponses(unittest.TestCase):
    """D-024 (C11) and D-025 (approved metadata)."""

    def test_l714_is_the_approved_definition(self):
        block = ALL_BLOCKS["L7.14"]
        self.assertIn("(Approved decision D-025)", block)
        self.assertNotIn("(Proposed", block)
        text = flatten(block.replace("> ", ""))
        for allowed in ("job identities and states", "task coordination metadata",
                        "approved non-sensitive status summaries", "integrity references"):
            self.assertIn(allowed, text)
        for banned in ("Raw research data", "structures", "numerical results", "private prompts", "underlying files"):
            self.assertIn(banned, text)
        self.assertIn("Metadata remains permission-controlled", text)
        self.assertNotIn("file names", text)

    def test_c11_resolution_quoted_and_bounded(self):
        for rid in ("L7.16", "A7.9"):
            text = flatten(ALL_BLOCKS[rid].replace("> ", ""))
            self.assertIn("including researchers connecting from outside POWER", text)
            self.assertIn("does not permit autonomous data export", text)
        self.assertIn("Resolved by D-024", TEXT["DECISIONS.md"])

    def test_p1_to_p9_unchanged_wording_present(self):
        for p in ("P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9"):
            self.assertIn(p, decisions())



class TestTransportRelay(unittest.TestCase):
    """D-027: transport relay to BMD Guest (Q-20); the coordinator stays metadata-only."""

    def test_l716_quotes_the_whole_decision(self):
        lines = TEXT["POLICY.md"].splitlines()
        parts = [" ".join(quote_after(lines, i)) for i, line in enumerate(lines)
                 if line.strip() == "*(Approved decision D-027)*"]
        self.assertEqual(flatten(" ".join(parts)), flatten(decisions()["D-027"]))
        self.assertIn("(Approved decision D-027)", ALL_BLOCKS["L7.16"])

    def test_relay_properties_and_limits_are_in_the_decision(self):
        text = flatten(decisions()["D-027"])
        for phrase in ("cannot retain, interpret or redistribute", "stores, queues, caches and logs no content",
                       "delivers nothing to any other principal", "encrypted on every network leg",
                       "no POWER shell, scientific credential or model endpoint",
                       "A component that does not satisfy these conditions is not an authorised transport-only "
                       "relay under D-027 and must not operate under this authorisation",
                       "each agent with its own credential issued by the PI",
                       "does not authorise relaying items between agents", "Relay conversations remain Private",
                       "no unpublished research data, structures, numerical results, underlying files or private project prompts",
                       "apply to whichever model BMD Guest uses"):
            self.assertIn(phrase, text)

    def test_coordinator_and_data_rules_unchanged(self):
        self.assertIn("must not be transferred to the off-cluster coordinator",
                      flatten(ALL_BLOCKS["L7.14"].replace("> ", "")))
        for rid in ("L7.16", "A7.9"):
            self.assertIn("The BMD VM coordinator may exchange approved metadata only",
                          flatten(ALL_BLOCKS[rid].replace("> ", "")))
        self.assertIn("(Proposed; implements P8; infrastructure not yet built)", ALL_BLOCKS["L7.15"])
        self.assertIn("except a transport relay that meets D-027 (2)", flatten(ALL_BLOCKS["L7.15"]))
        self.assertIn("given no research data through any new channel", flatten(ALL_BLOCKS["L7.16"]))

    def test_no_automatic_reclassification_as_coordinator(self):
        for name in ("DECISIONS.md", "POLICY.md", "AI_AGENTS.md", "CHANGELOG.md"):
            self.assertNotIn("whatever its name", flatten(TEXT[name]), name)

    def test_q20_resolved(self):
        self.assertIn("Q-20", resolved_questions())
        self.assertNotIn("Q-20", open_questions())



class TestRelayEnrolment(unittest.TestCase):
    """D-028: prompt-only enrolment; immediate revocation; one credential-file exception."""

    def test_decision_provisions(self):
        text = flatten(decisions()["D-028"])
        for phrase in ("GitHub's device authorisation", "active member of the PI-controlled GitHub organisation bmd-lab",
                       "counts as issued by the PI (D-027 (1), A4.2 item 6)",
                       "one person and one agent, carries no other permission and expires within 90 days",
                       "The PI can revoke all relay credentials of a person immediately",
                       "Removing a person from the organisation stops new enrolment",
                       "does not by itself revoke credentials already issued",
                       "outside any repository and readable only by the user",
                       "must never print, log, share or commit it",
                       "the only exception to A4.4 for credential files",
                       "only through a relay whose certificate is publicly trusted"):
            self.assertIn(phrase, text)

    def test_a44_carries_only_the_credential_file_exception(self):
        block = ALL_BLOCKS["A4.4"]
        self.assertIn("(Approved decision D-028)", block)
        self.assertIn("credential or token files", block)                  # the protection itself is unchanged
        self.assertIn("This is the only exception to A4.4 for credential files", flatten(block.replace("> ", "")))

    def test_d027_and_data_rules_unchanged(self):
        self.assertIn("does not authorise relaying items between agents", flatten(decisions()["D-027"]))
        self.assertIn("given no research data through any new channel", flatten(ALL_BLOCKS["L7.16"]))


class TestResultCriteria(unittest.TestCase):
    """D-035 and D-036: only VASP decides; BMD Compute adds no structure grouping."""

    def test_d036_finalists_are_uspex_candidates_without_bmd_grouping(self):
        text = flatten(decisions()["D-036"])
        for phrase in ("every candidate USPEX returns within 5 meV/atom of the lowest search energy per atom "
                       "gets its own final static",
                       "the only deduplication is USPEX's own fingerprint handling "
                       "(toleranceFing, USPEX 25.0 manual, section 4.9)",
                       "whose effects are reported as part of the USPEX result",
                       "BMD Compute adds no structure grouping",
                       "In (2)(b), a distinct structure is a candidate as USPEX returns it."):
            self.assertIn(phrase, text)

    def test_d036_structurematcher_grouping_is_removed_not_signed(self):
        text = flatten(decisions()["D-036"])
        signed, removed = text.split("(4) Not signed, and so removed:")
        self.assertNotIn("StructureMatcher", signed)
        self.assertIn("grouping finalists with pymatgen's StructureMatcher, which the PI removed on 28 Dec 2026",
                      removed)
        self.assertIn('"yes remove the bmd grouping. its also implicit when you report that uspex found a structure '
                      'that its internal mechanisms were being used, warts and all"', removed)
        self.assertIn("ranking only the lowest member of each keptBest lineage", removed)

    def test_l311_quotes_d035_and_d036(self):
        block = ALL_BLOCKS["L3.11"]
        for label in ("(Approved decision D-035)", "(Approved decision D-036)"):
            self.assertIn(label, block)
        self.assertIn("BMD Compute adds no structure grouping", flatten(block.replace("> ", "")))

    def test_d036_phase_diagram_uses_materials_project_identity(self):
        text = flatten(decisions()["D-036"])
        signed = text.split("(4) Not signed, and so removed:")[0]
        for phrase in ("when BMD Compute picks Materials Project phases for a phase diagram, "
                       "phase identity is Materials Project's own",
                       "Materials Project material IDs are taken exactly as Materials Project returns them",
                       "BMD Compute does no structure matching of its own",
                       "the target compound is identified by its Materials Project ID or, failing that, "
                       "by Materials Project's own structure search",
                       '"but its using materials project information and tools so why wouldnt it be the '
                       'materials project structure matcher doing the checking?"',
                       '"yes go ahead with the MP matching"'):
            self.assertIn(phrase, signed)
        self.assertIn("phase identity is Materials Project's own", flatten(ALL_BLOCKS["L3.11"].replace("> ", "")))


if __name__ == "__main__":
    unittest.main()
