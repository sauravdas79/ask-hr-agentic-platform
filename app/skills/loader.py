"""Load and validate AskHR Markdown skill instructions."""

import re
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
    """Loads Markdown skill instructions without executing them."""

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
            content = skill_path.read_text(
                encoding="utf-8-sig"
            ).strip()
        except OSError as exc:
            raise SkillLoadError(
                f"Unable to read skill: {skill_id}"
            ) from exc

        if not content:
            raise SkillLoadError(
                f"Skill document is empty: {skill_id}"
            )

        metadata = {}
        body = content

        # Support optional YAML frontmatter.
        if content.startswith("---"):
            parts = content.split("---", 2)

            if len(parts) != 3:
                raise SkillLoadError(
                    f"Invalid YAML frontmatter: {skill_id}"
                )

            metadata_text = parts[1]
            body = parts[2].strip()

            for key in ("name", "description"):
                match = re.search(
                    rf"(?m)^{key}\s*:\s*(.+?)\s*$",
                    metadata_text,
                )
                if match:
                    metadata[key] = match.group(1).strip().strip(
                        "\"'"
                    )

        lines = body.splitlines()

        if not lines or not lines[0].startswith("# "):
            raise SkillLoadError(
                f"Skill must begin with a Markdown title: {skill_id}"
            )

        title = lines[0][2:].strip()

        if not title:
            raise SkillLoadError(
                f"Skill title is empty: {skill_id}"
            )

        name = metadata.get("name") or title

        # Convention 1: Purpose: text
        purpose = ""

        for line in lines[1:]:
            stripped = line.strip()

            if stripped.casefold().startswith("purpose:"):
                purpose = stripped.split(":", 1)[1].strip()
                break

        # Convention 2: ## Purpose followed by a description.
        if not purpose:
            for index, line in enumerate(lines[1:], start=1):
                if line.strip().casefold() == "## purpose":
                    for following_line in lines[index + 1:]:
                        candidate = following_line.strip()

                        if candidate:
                            if not candidate.startswith("#"):
                                purpose = candidate
                            break
                    break

        # Convention 3: YAML description.
        if not purpose:
            purpose = metadata.get("description", "")

        if not purpose:
            raise SkillLoadError(
                f"Skill must define a Purpose or description: {skill_id}"
            )

        return Skill(
            skill_id=skill_id,
            name=name,
            purpose=purpose,
            instructions=content,
            source_path=skill_path,
        )
