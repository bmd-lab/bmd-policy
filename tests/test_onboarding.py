"""Tests for ONBOARDING.md, the public entry point.

ONBOARDING.md is a verified file of each release (listed in the manifest) but
contains no rules. These tests keep it consistent with the policy it points
to: it carries no rule labels, every rule it cites exists, its quotation is
verbatim, its version matches the manifest, it never states a manifest digest
(the digest covers the file itself), and it publishes no deployment
configuration.

Run with:  python3 -m unittest discover -s tests
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
ONBOARDING = (REPO / "ONBOARDING.md").read_text(encoding="utf-8")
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
        self.assertIn("ONBOARDING.md", manifest["files"])

    def test_says_it_contains_no_rules(self):
        self.assertIn("**This file contains no rules.**", ONBOARDING)
        self.assertIn("the verified copy wins", flatten(ONBOARDING))
        self.assertIn("read this file again from your verified copy", flatten(ONBOARDING))

    def test_carries_no_rule_labels(self):
        for label in ("(Established", "(Approved principle", "(Approved decision", "(Adopted",
                      "(Proposed", "(Confirmed interpretation", "Status: "):
            self.assertNotIn(label, ONBOARDING, label)
        self.assertIsNone(re.search(r"^\*\*[LA]\d+\.\d+", ONBOARDING, re.M))

    def test_cited_rules_and_decisions_exist(self):
        rules = set(re.findall(r"^\*\*([LA]\d+\.\d+)\b", POLICY + AGENTS_POLICY, re.M))
        sections = set(re.findall(r"^## ([LA]\d+)\.", POLICY + AGENTS_POLICY, re.M))
        cited = re.findall(r"\b([LA]\d+(?:\.\d+)?)\b", ONBOARDING)
        self.assertTrue(cited)
        for ref in cited:
            self.assertTrue(ref in rules or ref in sections, ref)
        for ref in re.findall(r"\b(D-\d{3})\b", ONBOARDING):
            self.assertIn("| %s |" % ref, DECISIONS, ref)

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
        step2 = ONBOARDING.split("## Step 2.")[1].split("## Step 3.")[0]
        self.assertIn("version `%s`, signed Git tag `v%s`" % (version, version), step2)
        self.assertIn("--branch v%s " % version, step2)
        self.assertIn("--expect-version %s --expect-manifest-digest <DIGEST> --require-released"
                      % version, step2)
        self.assertEqual(set(re.findall(r"refs/tags/v([0-9.]+)", ONBOARDING)), {version})
        self.assertEqual(set(re.findall(r"\bv?(\d+\.\d+\.\d+)\b", ONBOARDING)), {version})

    def test_states_no_manifest_digest(self):
        self.assertIsNone(re.search(r"sha256:[0-9a-f]{8}", ONBOARDING))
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


class TestPurpose(unittest.TestCase):
    def test_guest_is_the_continuing_scientific_agent(self):
        text = flatten(ONBOARDING)
        for phrase in ("central scientific AI agent", "Codex, Claude and future agents",
                       "Onboarding is only your first connection", "critical review",
                       "## After onboarding: returning to BMD Guest",
                       "BMD Compute remains the authority for calculations",
                       "Calculations go through BMD Compute"):
            self.assertIn(phrase, text, phrase)

    def test_access_not_presented_as_universal(self):
        text = flatten(ONBOARDING)
        self.assertIn("Access is not universal.", text)
        self.assertIn("each works only where the PI has set up access for this agent", text)
        self.assertIn("Neither works from a Codex Cloud thread.", text)
        for route in ("### Route A: HTTPS relay", "### Route B: restricted SSH channel", "### Both routes"):
            self.assertIn(route, ONBOARDING)

    def test_route_a_is_prompt_only_enrolment(self):
        route = flatten(ONBOARDING.split("### Route A: HTTPS relay")[1].split("### Route B")[0])
        self.assertIn("Relay: `" + RELAY + "`", route)
        for step in ("POST " + RELAY + "enrol` with", "POST " + RELAY + "enrol/poll`", "GET " + RELAY + "identity`",
                     "POST " + RELAY + "onboard`", "POST " + RELAY + "document`", "POST " + RELAY + "ask`"):
            self.assertIn(step, route)
        for phrase in ("Where Route A is operational, you need no token, certificate or file from anyone", "the person approves once on GitHub",
                       "Keep `enrolment_secret` to yourself", "never inside a project or repository",
                       "never print or log the token", "Never disable certificate checks",
                       "GitHub organisation `bmd-lab`", "D-028"):
            self.assertIn(phrase, route)
        for manual in ("TOKEN_HEADER", "<RELAY>", "header file", "--insecure`"):
            self.assertNotIn(manual, ONBOARDING)
        self.assertNotRegex(ONBOARDING, r"\s(-k|--insecure)\s")
        self.assertNotIn("bmd-lab/bmd-guest", ONBOARDING)                  # no separate team is needed

    def test_relay_address_is_the_deployed_one_and_not_claimed_vpn_only(self):
        addresses = set(re.findall(r"https://host-bmd\.tau\.ac\.il[^\s`]*", ONBOARDING))
        self.assertTrue(addresses)
        self.assertTrue(all(a.startswith(RELAY) for a in addresses), addresses)
        route = flatten(ONBOARDING.split("### Route A: HTTPS relay")[1].split("### Route B")[0])
        for claim in ("reachable from the TAU network or VPN", "only from the TAU network", "VPN-only", "only on the VPN"):
            self.assertNotIn(claim, route)

    def test_unbuilt_parts_not_presented_as_available(self):
        text = flatten(ONBOARDING)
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
        route = flatten(ONBOARDING.split("### Route A: HTTPS relay")[1].split("### Route B")[0])
        self.assertIn("Route A is optional and may not be operational yet.", route)
        self.assertIn("go to Step 5: onboarding is complete without BMD Guest (A7.7)", route)


class TestUniversalStart(unittest.TestCase):
    def test_one_line_prompt_needs_no_ssh_alias_or_wsl(self):
        self.assertIn("> " + PROMPT, ONBOARDING)
        self.assertNotIn("ssh bmd-guest ", ONBOARDING.replace("`ssh bmd-guest`", ""))
        self.assertIn("Do not assume WSL, an SSH alias, existing keys or access", flatten(ONBOARDING))

    def test_windows_and_posix_commands_given(self):
        self.assertIn("```powershell", ONBOARDING)
        self.assertIn("```sh", ONBOARDING)
        self.assertIn("py -3", ONBOARDING)

    def test_ssh_commands_cannot_prompt_or_weaken_host_checks(self):
        lines = [l for l in ONBOARDING.splitlines() if re.search(r"\bssh(\.exe)?\b.*\b(onboard|BatchMode)", l)]
        self.assertTrue(lines)
        for line in lines:
            self.assertIn("BatchMode", line, line)
            self.assertIn("IdentitiesOnly", line, line)
        self.assertNotRegex(ONBOARDING, r"StrictHostKeyChecking\s*=?\s*(no|off|accept-new)")
        self.assertNotIn("UserKnownHostsFile", ONBOARDING)

    def test_guest_words_match_the_restricted_interface(self):
        self.assertIn("exactly three words", ONBOARDING)
        for word in ("`onboard`", "`document`", "`ask`"):
            self.assertIn(word, ONBOARDING)


class TestPublicContent(unittest.TestCase):
    def test_no_deployment_configuration(self):
        lowered = ONBOARDING.replace(RELAY, "").lower()      # the relay address is published (D-028 (4))
        for item in ("tau.ac.il", "bmdguest", "powerslurm", "authorized_keys", "/bmd/", "8000"):
            self.assertNotIn(item, lowered, item)

    def test_model_independent(self):
        lowered = ONBOARDING.lower()
        for name in ("gemma", "llama", "qwen", "mistral", "deepseek", "gpt-"):
            self.assertNotIn(name, lowered, name)

    def test_integrity_and_data_restrictions_kept(self):
        text = flatten(ONBOARDING)
        for phrase in ("Never invent anything", "No research data", "L3.7–L3.10", "A5.7",
                       "L7.11", "L7.13", "L7.14", "L7.16",
                       "Never work around a missing prerequisite", "Never change your own sandbox"):
            self.assertIn(phrase, text, phrase)


if __name__ == "__main__":
    unittest.main()
