"""Discover and resolve AskHR skills."""

from app.skills.loader import Skill, SkillLoader, SkillLoadError


class SkillRegistry:
    """In-memory registry of validated skills."""

    def __init__(self, loader: SkillLoader | None = None):
        self.loader = loader or SkillLoader()
        self._skills: dict[str, Skill] = {}

    def discover(self) -> list[str]:
        """Return skill directory names containing SKILL.md."""
        if not self.loader.skills_dir.is_dir():
            return []

        return sorted(
            path.parent.name
            for path in self.loader.skills_dir.glob("*/SKILL.md")
            if path.is_file()
        )

    def load_all(self) -> dict[str, Skill]:
        """Load and validate every discovered skill."""
        loaded: dict[str, Skill] = {}

        for skill_id in self.discover():
            skill = self.loader.load(skill_id)

            if skill.skill_id in loaded:
                raise SkillLoadError(
                    f"Duplicate skill identifier: {skill.skill_id}"
                )

            loaded[skill.skill_id] = skill

        self._skills = loaded
        return dict(self._skills)

    def get(self, skill_id: str) -> Skill:
        """Resolve a previously loaded skill."""
        if skill_id not in self._skills:
            raise SkillLoadError(
                f"Skill is not registered: {skill_id}. "
                "Call load_all() first."
            )

        return self._skills[skill_id]

    def list_skills(self) -> list[str]:
        return sorted(self._skills.keys())
