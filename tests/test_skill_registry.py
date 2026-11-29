from pathlib import Path

import pytest

from app.skills.loader import SkillLoadError, SkillLoader
from app.skills.registry import SkillRegistry


def test_benefits_skill_loads():
    loader = SkillLoader()
    skill = loader.load("benefits")

    assert skill.skill_id == "benefits"
    assert skill.name == "Benefits Skill"
    assert "Never infer coverage" in skill.instructions


def test_registry_loads_all_skills():
    registry = SkillRegistry()
    skills = registry.load_all()

    assert len(skills) == 13
    assert "benefits" in skills
    assert "leave" in skills
    assert "payroll" in skills


def test_registry_resolves_benefits():
    registry = SkillRegistry()
    registry.load_all()

    skill = registry.get("benefits")

    assert skill.skill_id == "benefits"
    assert skill.purpose


def test_registry_rejects_unknown_skill():
    registry = SkillRegistry()
    registry.load_all()

    with pytest.raises(SkillLoadError):
        registry.get("unknown-skill")


def test_loader_rejects_missing_skill():
    loader = SkillLoader(Path("nonexistent-skills-directory"))

    with pytest.raises(SkillLoadError):
        loader.load("benefits")


def test_loader_rejects_path_traversal():
    loader = SkillLoader()

    with pytest.raises(SkillLoadError):
        loader.load("../benefits")
