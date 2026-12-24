import re
import unittest
from pathlib import Path

SKILL_PATH = (
    Path(__file__).resolve().parents[1] / "skills" / "work-routing" / "SKILL.md"
)
SKILL = SKILL_PATH.read_text()


class WorkRoutingSkillTests(unittest.TestCase):
    def test_agent_skills_metadata_matches_directory(self):
        frontmatter = re.match(r"---\n(.*?)\n---\n", SKILL, re.DOTALL)
        if frontmatter is None:
            self.fail("missing Agent Skills frontmatter")
        metadata = frontmatter.group(1)
        self.assertRegex(metadata, r"(?m)^name: work-routing$")
        self.assertRegex(metadata, r"(?m)^description: .+")

    def test_route_matrix_covers_the_agreed_workflows(self):
        for route in (
            "Clear, bounded change",
            "Pure exploration or an unrelated question",
            "Several consequential decisions remain open",
            "Domain terms, relationships, or boundaries are unclear or contested",
            "A substantial behavior contract needs to travel across sessions",
            "Work needs independent implementation slices",
            "A very large effort still has no clear destination",
        ):
            with self.subTest(route=route):
                self.assertIn(route, SKILL)

    def test_explicit_direction_confirmation_and_safety_are_preserved(self):
        for requirement in (
            "Follow explicit user direction",
            "An explicit read-only request still forbids task writes",
            "confirms the shared understanding",
            "Normal tool permissions",
            "Ask before substituting",
            "never create automatic commits",
            "A suggested route does not authorize file writes",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, SKILL)

    def test_existing_project_task_conventions_are_preserved(self):
        self.assertIn("Respect a declared tracker, including external systems", SKILL)
        self.assertIn("preserve an active non-GitHub queue until migration is authorized", SKILL)
        self.assertIn("one detailed execution checklist", SKILL)
        self.assertIn("`work-contract` skill only when it adds value", SKILL)

    def test_routes_capabilities_without_forcing_a_pipeline(self):
        text = " ".join(SKILL.split())
        for requirement in (
            "Select useful capabilities automatically",
            "invoke any capability directly",
            "not a required preamble or a mandatory pipeline",
            "`todo-manager` owns task-source discovery, record creation, tracker operations, and lifecycle",
            "`work-contract` owns behavior synthesis and decomposition",
            "The user asks to create a project, issue, feature, or work record",
            "Return material conflicts and changed commitments to the user",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, text)

    def test_project_fit_capture_includes_answer_only_but_not_exploration(self):
        self.assertIn("even an answer-only one", SKILL)
        self.assertIn("without waiting for the word TODO", SKILL)
        self.assertIn("Pure exploration or an unrelated question", SKILL)
        self.assertIn("An explicit read-only request still forbids task writes", SKILL)

    def test_coordination_is_an_optional_route_not_launch_authority(self):
        text = " ".join(SKILL.split())
        self.assertIn("delegate work or arrange tabs and panes", text)
        self.assertIn("../dev-coordination/SKILL.md", text)
        self.assertIn("A suggestion is not launch permission", text)
        self.assertIn("does not authorize spawning workers or opening layout", text)

    def test_router_does_not_depend_on_host_specific_invocation(self):
        self.assertNotIn("Skill tool", SKILL)
        self.assertNotIn("/plan", SKILL)
        self.assertIn("mechanisms verified for the current agent", SKILL)


if __name__ == "__main__":
    unittest.main()
