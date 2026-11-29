"""Load and validate AskHR Markdown skill instructions."""

from dataclasses import dataclass
from pathlib import Path


class SkillLoadError(ValueError):
    """Raised when a skill document is invalid or unavailable."""


@dataclass(frozen=True)
class Skill:
    skill_id: str
    name: str
    purpose: str
    instructions: str
    source_path: Path


class SkillLoader:
    """Loads SKILL.md files without executing their contents."""

    def __init__(self, skills_dir: Path | str | None = None):
        if skills_dir is None:
            skills_dir = Path(__file__).resolve().parents[2] / "skills"

        self.skills_dir = Path(skills_dir).resolve()

    def load(self, skill_id: str) -> Skill:
        if not skill_id or Path(skill_id).name != skill_id:
            raise SkillLoadError("Invalid skill identifier.")

        skill_path = self.skills_dir / skill_id / "SKILL.md"

        if not skill_path.is_file():
            raise SkillLoadError(f"Skill not found: {skill_id}")

        try:
            content = skill_path.read_text(encoding="utf-8-sig").strip()
        except OSError as exc:
            raise SkillLoadError(
                f"Unable to read skill: {skill_id}"
            ) from exc

        if not content:
            raise SkillLoadError(f"Skill document is empty: {skill_id}")

        lines = content.splitlines()

        if not lines[0].startswith("# "):
            raise SkillLoadError(
                f"Skill must begin with a Markdown title: {skill_id}"
            )

        name = lines[0][2:].strip()

        if not name:
            raise SkillLoadError(f"Skill title is empty: {skill_id}")

        purpose = ""

        for line in lines[1:]:
            stripped = line.strip()
            if stripped.casefold().startswith("purpose:"):
                purpose = stripped.split(":", 1)[1].strip()
                break

        if not purpose:
            raise SkillLoadError(
                f"Skill must define a Purpose: {skill_id}"
            )

        return Skill(
            skill_id=skill_id,
            name=name,
            purpose=purpose,
            instructions=content,
            source_path=skill_path,
        )
