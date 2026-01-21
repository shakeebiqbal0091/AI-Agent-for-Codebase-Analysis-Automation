from pathlib import Path

# Resolve project root (repo-pilot)
PROJECT_ROOT = Path(__file__).resolve().parent.parent

def load_skill(skill_name: str) -> dict:
    """
    Loads a skill markdown file and extracts key sections.
    """
    skill_path = PROJECT_ROOT / "skills" / f"{skill_name}.skill.md"

    if not skill_path.exists():
        raise FileNotFoundError(f"Skill not found at: {skill_path}")

    content = skill_path.read_text(encoding="utf-8")

    sections = {
        "purpose": "",
        "instructions": [],
        "constraints": [],
        "output_format": []
    }

    current_section = None

    for line in content.splitlines():
        line = line.strip()

        if line.lower().startswith("## purpose"):
            current_section = "purpose"
        elif line.lower().startswith("## instructions"):
            current_section = "instructions"
        elif line.lower().startswith("## constraints"):
            current_section = "constraints"
        elif line.lower().startswith("## output format"):
            current_section = "output_format"
        elif line.startswith("##"):
            current_section = None
        elif current_section and line:
            if current_section == "purpose":
                sections[current_section] += line + " "
            else:
                sections[current_section].append(line)

    return sections
