"""Tests for ONBOARDING.md, the public entry point, and docs/GUEST-CONNECTION.md.

Both are verified files of each release (listed in the manifest) but contain
no rules. These tests keep them consistent with the policy they point to: they
carry no rule labels, every rule they cite exists, quotations are verbatim,
the version matches the manifest, ONBOARDING.md never states a manifest digest
(the digest covers the file itself), and neither publishes deployment
configuration beyond the relay address D-028 (4) allows in ONBOARDING.md.

Run with:  python3 -m unittest discover -s tests
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
ONBOARDING = (REPO / "ONBOARDING.md").read_text(encoding="utf-8")
GUIDE = (REPO / "docs" / "GUEST-CONNECTION.md").read_text(encoding="utf-8")
BOTH = {"ONBOARDING.md": ONBOARDING, "docs/GUEST-CONNECTION.md": GUIDE}
POLICY = (REPO / "POLICY.md").read_text(encoding="utf-8")
AGENTS_POLICY = (REPO / "AI_AGENTS.md").read_text(encoding="utf-8")
DECISIONS = (REPO / "DECISIONS.md").read_text(encoding="utf-8")
RELAY = "https://host-bmd.tau.ac.il:8443/guest/v1/"
PROMPT = ("You are joining the BMD Lab. Read and follow "
          "https://github.com/bmd-lab/bmd-policy/blob/main/ONBOARDING.md")


def flatten(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


class TestNotPolicy(unittest.TestCase):
    def test_listed_in_the_manifest(self):
        manifest = json.loads((REPO / "manifest.json").read_text(encoding="utf-8"))
        for name in BOTH:
            self.assertIn(name, manifest["files"])

    def test_says_it_contains_no_rules(self):
        for name, text in BOTH.items():
            self.assertIn("contains no rules.**", flatten(text), name)
        self.assertIn("the verified copy wins", flatten(ONBOARDING))
        self.assertIn("read this file again from your verified copy", flatten(ONBOARDING))
        self.assertIn("read it from your verified policy copy", flatten(GUIDE))

    def test_carries_no_rule_labels(self):
        for name, text in BOTH.items():
            for label in ("(Established", "(Approved principle", "(Approved decision", "(Adopted",
                          "(Proposed", "(Confirmed interpretation", "Status: "):
                self.assertNotIn(label, text, (name, label))
            self.assertIsNone(re.search(r"^\*\*[LA]\d+\.\d+", text, re.M), name)

    def test_cited_rules_principles_and_decisions_exist(self):
        rules = set(re.findall(r"^\*\*([LA]\d+\.\d+)\b", POLICY + AGENTS_POLICY, re.M))
        sections = set(re.findall(r"^## ([LA]\d+)\.", POLICY + AGENTS_POLICY, re.M))
        for name, text in BOTH.items():
            cited = re.findall(r"\b([LA]\d+(?:\.\d+)?)\b", text)
            self.assertTrue(cited, name)
            for ref in cited:
                self.assertTrue(ref in rules or ref in sections, (name, ref))
            for ref in re.findall(r"\b(D-\d{3})\b", text):
                self.assertIn("| %s |" % ref, DECISIONS, (name, ref))
            for ref in re.findall(r"\b(P\d)\b", text):
                self.assertIn("| %s (D-" % ref, DECISIONS, (name, ref))

    def test_quotation_is_verbatim_from_l3_7(self):
        quoted = [line.strip()[1:].strip() for line in ONBOARDING.splitlines()
                  if line.strip().startswith(">") and PROMPT not in line]
        self.assertTrue(quoted)
        l37 = POLICY.split("**L3.7 ")[1].split("**L3.8 ")[0]
        self.assertIn(flatten(" ".join(quoted)), flatten(l37.replace(">", " ")))


class TestCurrentRelease(unittest.TestCase):
    def test_version_matches_the_manifest(self):
        manifest = json.loads((REPO / "manifest.json").read_text(encoding="utf-8"))
        version = manifest["policy_version"].split("-")[0]   # a candidate names its release
        step3 = ONBOARDING.split("## Step 3.")[1].split("## Step 4.")[0]
        self.assertIn("version `%s`, signed Git tag `v%s`" % (version, version), step3)
        self.assertIn("--branch v%s " % version, step3)
        self.assertIn("--expect-version %s --expect-manifest-digest <DIGEST> --require-released"
                      % version, step3)
        self.assertEqual(set(re.findall(r"refs/tags/v([0-9.]+)", ONBOARDING)), {version})
        self.assertEqual(set(re.findall(r"\bv?(\d+\.\d+\.\d+)\b", ONBOARDING)), {version})
        self.assertIsNone(re.search(r"\bv?\d+\.\d+\.\d+\b", GUIDE))     # the guide names no version

    def test_states_no_manifest_digest(self):
        for name, text in BOTH.items():
            self.assertIsNone(re.search(r"sha256:[0-9a-f]{8}", text), name)
        self.assertIn("cannot state its own release's manifest digest", flatten(ONBOARDING))

    def test_release_checklist_puts_the_digest_in_the_signed_tag(self):
        releasing = (REPO / "docs" / "RELEASING.md").read_text(encoding="utf-8")
        tag = [l for l in releasing.splitlines() if l.startswith("git tag -s")]
        self.assertEqual(len(tag), 1)
        self.assertIn("${MANIFEST_DIGEST}", tag[0])


class TestReleasingChecklist(unittest.TestCase):
    TEXT = (REPO / "docs" / "RELEASING.md").read_text(encoding="utf-8")

    def test_no_mandatory_review_or_merge_restrictions(self):
        text = flatten(self.TEXT).lower()
        for phrase in ("require approval", "required reviewer", "codeowners", "do not allow bypass",
                       "protect the main branch", "reviewed pull request", "branch protection"):
            self.assertNotIn(phrase, text, phrase)

    def test_pi_merges_and_technical_checks_remain(self):
        text = flatten(self.TEXT)
        self.assertIn("The PI approves and merges changes into `main`.", text)
        for kept in ("python3 -m unittest discover -s tests -v", "tools/verify_policy.py",
                     "git tag -s", "--require-released", "only after explicit PI approval"):
            self.assertIn(kept, text, kept)


class TestSequence(unittest.TestCase):
    STEPS = ("## Step 1. Understand how research works in the lab",
             "## Step 2. Find out where you are running",
             "## Step 3. Obtain and verify the released policy",
             "## Step 4. Identify the researcher, the project and the activity",
             "## Step 5. Connect to BMD Guest, if it is available",
             "## Step 6. Summarise")

    def test_six_steps_in_order(self):
        positions = [ONBOARDING.index(step) for step in self.STEPS]
        self.assertEqual(positions, sorted(positions))
        self.assertEqual(len(re.findall(r"^## Step \d", ONBOARDING, re.M)), len(self.STEPS))

    def test_step_references_point_to_existing_steps(self):
        for name, text in BOTH.items():
            for number in re.findall(r"Step (\d)\b", text):
                if number != "0":                        # Guest's own "Step 0" output
                    self.assertTrue(1 <= int(number) <= len(self.STEPS), (name, number))

    def test_connection_details_live_in_the_guide(self):
        for detail in ("enrol/poll", "enrolment_secret", "BatchMode", "ClearAllForwardings",
                       "guest_unavailable", "Permission denied (publickey)", "ConvertTo-Json"):
            self.assertNotIn(detail, ONBOARDING, detail)
            self.assertIn(detail, GUIDE, detail)


class TestScientificApproach(unittest.TestCase):
    SECTION = flatten(ONBOARDING.split("## Step 1.")[1].split("## Step 2.")[0])

    def test_workflow_autonomy_and_methodological_authority(self):
        for phrase in ("**Workflow autonomy belongs to the agent, within its approved scope.**",
                       "**Methodological authority does not.**",
                       "coordinates workflows, plans and monitors calculations, analyses results, "
                       "diagnoses problems and moves the research forward",
                       "Agents do not invent or redefine scientific methodology.",
                       "It does not ask before each routine step",
                       "need no prior approval",
                       "it never widens its own permissions",
                       "documented justification and the supervisor's agreement"):
            self.assertIn(phrase, self.SECTION, phrase)

    def test_cites_the_principles(self):
        for ref in ("P1", "P2", "P4", "A7.1", "L2.1", "L2.2", "A1.1"):
            self.assertIn(ref, self.SECTION, ref)

    def test_inline_quotation_is_verbatim(self):
        self.assertIn('"neither per-calculation approval nor unrestricted autonomy"', self.SECTION)
        self.assertIn("neither per-calculation approval nor unrestricted autonomy", flatten(AGENTS_POLICY))

    def test_agents_not_passive_and_pi_approval_not_required_for_routine_work(self):
        lowered = self.SECTION.lower()
        for phrase in ("passive", "pi approval", "approval from the pi", "every calculation requires",
                       "may change the methodology", "may redefine"):
            self.assertNotIn(phrase, lowered, phrase)


class TestVerification(unittest.TestCase):
    STEP3 = flatten(ONBOARDING.split("## Step 3.")[1].split("## Step 4.")[0])

    def test_integrity_and_authenticity_distinguished(self):
        for phrase in ("**Integrity (manifest verification).**", "**Authenticity (signature verification).**",
                       "complete and unaltered", "PI-signed tag", "marks the tag **Verified**",
                       "Integrity without authenticity only shows that the copy matches *some* digest."):
            self.assertIn(phrase, self.STEP3, phrase)

    def test_existing_workflow_kept(self):
        for phrase in ("git clone --branch", "--depth 1", "tools/verify_policy.py", "--require-released",
                       "Source code (zip)", "do not substitute BMD Guest or any other service for it",
                       "cat-file -p"):
            self.assertIn(phrase, self.STEP3, phrase)

    def test_summary_reports_both(self):
        step6 = flatten(ONBOARDING.split("## Step 6.")[1])
        self.assertIn("the verification exit status, and whether the person confirmed the signed tag", step6)


class TestModelNeutral(unittest.TestCase):
    STEP2 = flatten(ONBOARDING.split("## Step 2.")[1].split("## Step 3.")[0])

    def test_capabilities_established_not_assumed(self):
        for phrase in ("not on your product name", "Establish each capability by checking",
                       "Product names are only hints", "Confirm what your own environment actually allows",
                       "Neither Codex nor Claude needs administrator rights or any privileged access"):
            self.assertIn(phrase, self.STEP2, phrase)
        for capability in ("terminal", "Local files", "Network access to GitHub", "SSH client", "Permission"):
            self.assertIn(capability, self.STEP2, capability)

    def test_codex_and_claude_treated_alike(self):
        for name, text in BOTH.items():
            self.assertEqual(text.count("Codex") > 0, text.count("Claude") > 0, name)
        self.assertIn("Neither works from a Codex Cloud thread or a Claude Code session on the web.", flatten(ONBOARDING))

    def test_agents_md_and_claude_md(self):
        for phrase in ("Codex reads `AGENTS.md`", "Claude Code reads `CLAUDE.md`", "imports `AGENTS.md`",
                       "project rules live only in `AGENTS.md`"):
            self.assertIn(phrase, self.STEP2, phrase)
        self.assertIn("for Claude Code also `CLAUDE.md` from `templates/CLAUDE.md`", flatten(ONBOARDING))


class TestPurpose(unittest.TestCase):
    def test_guest_is_the_continuing_scientific_agent(self):
        text = flatten(ONBOARDING)
        for phrase in ("central scientific AI agent", "Codex, Claude and future agents",
                       "Onboarding is only your first connection", "critical review",
                       "BMD Compute remains the authority for calculations"):
            self.assertIn(phrase, text, phrase)
        guide = flatten(GUIDE)
        for phrase in ("## After onboarding: returning to BMD Guest", "Calculations go through BMD Compute",
                       "BMD Compute remains the authority for calculations"):
            self.assertIn(phrase, guide, phrase)

    def test_access_not_presented_as_universal(self):
        text = flatten(ONBOARDING)
        self.assertIn("Access is not universal.", text)
        self.assertIn("each works only where its prerequisites are already in place", text)
        for route in ("**Route A, the HTTPS relay**", "**Route B, the restricted SSH channel to POWER.**"):
            self.assertIn(route, ONBOARDING)
        for route in ("## Route A: HTTPS relay", "## Route B: restricted SSH channel", "## Both routes"):
            self.assertIn(route, GUIDE)

    def test_onboarding_points_to_the_guide(self):
        self.assertIn("follow **`docs/GUEST-CONNECTION.md`** in your verified copy", flatten(ONBOARDING))

    def test_route_a_is_prompt_only_enrolment(self):
        route = flatten(GUIDE.split("## Route A: HTTPS relay")[1].split("## Route B")[0])
        for step in ("POST <relay>enrol` with", "POST <relay>enrol/poll`", "GET <relay>identity`",
                     "POST <relay>onboard`", "POST <relay>document`", "POST <relay>ask`"):
            self.assertIn(step, route)
        for phrase in ("Where Route A is operational, you need no token, certificate or file from anyone",
                       "the person approves once on GitHub", "Keep `enrolment_secret` to yourself",
                       "never inside a project or repository", "never print or log the token",
                       "Never disable certificate checks", "GitHub organisation `bmd-lab`", "D-028",
                       "relay address given in `ONBOARDING.md` Step 5"):
            self.assertIn(phrase, route, phrase)
        for name, text in BOTH.items():
            for manual in ("TOKEN_HEADER", "<RELAY>", "header file", "--insecure`"):
                self.assertNotIn(manual, text, (name, manual))
            self.assertNotRegex(text, r"\s(-k|--insecure)\s")
            self.assertNotIn("bmd-lab/bmd-guest", text)              # no separate team is needed

    def test_relay_address_only_in_onboarding_and_not_claimed_vpn_only(self):
        addresses = set(re.findall(r"https://host-bmd\.tau\.ac\.il[^\s`]*", ONBOARDING))
        self.assertEqual(addresses, {RELAY})
        self.assertIn("Relay: `" + RELAY + "`", flatten(ONBOARDING))
        self.assertNotIn("tau.ac.il", GUIDE)                            # D-028 (4) names ONBOARDING.md
        for name, text in BOTH.items():
            for claim in ("reachable from the TAU network or VPN", "only from the TAU network", "VPN-only",
                          "only on the VPN"):
                self.assertNotIn(claim, flatten(text), (name, claim))

    def test_availability_check_needs_no_credential(self):
        step5 = flatten(ONBOARDING.split("## Step 5.")[1].split("## Step 6.")[0])
        self.assertIn("request `<relay>identity` over HTTPS with no credential and with certificate checks on", step5)
        self.assertIn("A 401 reply means the relay is reachable and trusted", step5)

    def test_unbuilt_parts_not_presented_as_available(self):
        text = flatten(GUIDE)
        self.assertIn("Some of the design is not yet built", text)
        for ref in ("A7.4", "D-008", "L7.15"):
            self.assertIn(ref, text)


class TestFreshProject(unittest.TestCase):
    """A new project has no AGENTS.md; a missing release tag and an unavailable Guest do not block onboarding."""

    def test_missing_agents_md_is_normal_and_the_pin_is_drafted_for_a_person(self):
        text = flatten(ONBOARDING)
        for phrase in ("A new project normally has no `AGENTS.md`: that is expected and is not a verification failure.",
                       "draft an `AGENTS.md` for the researcher from `templates/AGENTS.md`",
                       "agents may draft it but not create it (A4.4)",
                       "This is the normal starting point for a new project: begin work under these defaults"):
            self.assertIn(phrase, text)

    def test_missing_release_tag_falls_back_to_the_newest_signed_tag(self):
        text = flatten(ONBOARDING)
        self.assertIn("use the newest signed `v*` tag instead", text)
        self.assertIn("Never use an untagged copy such as `main`.", text)

    def test_guest_is_optional_until_operational(self):
        step5 = flatten(ONBOARDING.split("## Step 5.")[1].split("## Step 6.")[0])
        for phrase in ("**BMD Guest is optional.**", "Route A is optional and may not be operational yet.",
                       "An unreachable service, a certificate error or missing credentials end this step, "
                       "not onboarding: report what happened and go to Step 6.",
                       "If Guest is not available, onboarding continues without it."):
            self.assertIn(phrase, step5, phrase)
        guide = flatten(GUIDE)
        self.assertIn("**BMD Guest is optional.**", guide)
        self.assertIn("return to `ONBOARDING.md` Step 6: onboarding is complete without BMD Guest", guide)


class TestUniversalStart(unittest.TestCase):
    def test_one_line_prompt_needs_no_ssh_alias_or_wsl(self):
        self.assertIn("> " + PROMPT, ONBOARDING)
        for name, text in BOTH.items():
            self.assertNotIn("ssh bmd-guest ", text.replace("`ssh bmd-guest`", ""), name)
        self.assertIn("Do not assume WSL, an SSH alias, existing keys or access", flatten(ONBOARDING))

    def test_windows_and_posix_commands_given(self):
        for name, text in BOTH.items():
            self.assertIn("```powershell", text, name)
            self.assertIn("```sh", text, name)
        self.assertIn("py -3", ONBOARDING)

    def test_ssh_commands_cannot_prompt_or_weaken_host_checks(self):
        lines = [l for l in GUIDE.splitlines() if re.search(r"\bssh(\.exe)?\b.*\b(onboard|BatchMode)", l)]
        self.assertTrue(lines)
        for line in lines:
            self.assertIn("BatchMode", line, line)
            self.assertIn("IdentitiesOnly", line, line)
        for name, text in BOTH.items():
            self.assertNotRegex(text, r"StrictHostKeyChecking\s*=?\s*(no|off|accept-new)")
            self.assertNotIn("UserKnownHostsFile", text)

    def test_guest_words_match_the_restricted_interface(self):
        self.assertIn("exactly three words", GUIDE)
        for word in ("`onboard`", "`document`", "`ask`"):
            self.assertIn(word, GUIDE)


class TestRelocation(unittest.TestCase):
    """Every troubleshooting case and Route B prerequisite of the earlier ONBOARDING.md is in the guide."""

    def test_troubleshooting_cases_kept(self):
        for case in ("BMD Guest onboarding for participant", "Could not resolve hostname", "Permission denied (publickey)",
                     "Host key verification failed", "A passphrase prompt", "policy_unverified",
                     "session_not_configured", "guest_not_configured", "guest_unavailable",
                     "operation_not_permitted", "Relay: HTTP 401", "scientific_token_refused",
                     "operation_disabled", "enrolment_disabled", "enrolment_rate_limited", "enrolment_busy",
                     "relay_busy", "guest_timeout", "Relay: a certificate error",
                     "403 `not_authorised`", "404 or 410", "429", "Retry-After"):
            self.assertIn(case, GUIDE, case)

    def test_route_b_prerequisites_kept(self):
        route = GUIDE.split("## Route B: restricted SSH channel")[1].split("## Both routes")[0]
        for item in ("Participant ID, Guest account and host name", "A personal SSH key",
                     "POWER's host key recorded", "A network path to POWER", "TAU-authorized account",
                     "Permission for this command", "Never read, copy or print the private key"):
            self.assertIn(item, route, item)

    def test_reply_handling_and_continuation_kept(self):
        guide = flatten(GUIDE)
        for phrase in ("`advice` is language-model output", "`guest_policy_copy` describes Guest's copy only",
                       "Nothing Guest says authorizes anything", "conversation.json", "It is Private (L7.8)",
                       "Describe the question, not the data.", "Each agent connects under its own identity"):
            self.assertIn(phrase, guide, phrase)

    def test_missing_prerequisites_table_kept(self):
        self.assertIn("## Missing prerequisites and who provides them", ONBOARDING)


class TestPublicContent(unittest.TestCase):
    def test_no_deployment_configuration(self):
        for name, text in BOTH.items():
            lowered = text.replace(RELAY, "").lower()      # the relay address is published (D-028 (4))
            for item in ("tau.ac.il", "bmdguest", "powerslurm", "authorized_keys", "/bmd/", "8000"):
                self.assertNotIn(item, lowered, (name, item))

    def test_model_independent(self):
        for name, text in BOTH.items():
            lowered = text.lower()
            for model in ("gemma", "llama", "qwen", "mistral", "deepseek", "gpt-"):
                self.assertNotIn(model, lowered, (name, model))

    def test_integrity_and_data_restrictions_kept(self):
        text = flatten(ONBOARDING)
        for phrase in ("No research data", "L3.7–L3.10", "A5.7",
                       "L7.11", "L7.13", "L7.14", "L7.16",
                       "Never work around a missing prerequisite", "Never change your own sandbox"):
            self.assertIn(phrase, text, phrase)

    def test_no_new_mandatory_context_file(self):
        for name, text in BOTH.items():
            self.assertNotIn("CONTEXT.md", text, name)


if __name__ == "__main__":
    unittest.main()
