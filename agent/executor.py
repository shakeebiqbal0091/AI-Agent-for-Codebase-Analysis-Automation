"""
Executor applies a selected skill to repository data.
"""

def execute_repo_summary(repo_data: dict, skill: dict) -> str:
    files = repo_data.get("files", [])
    folders = repo_data.get("folders", [])

    summary = []

    summary.append("## Project Overview")
    summary.append(skill["purpose"].strip())

    summary.append("\n## Tech Stack")
    if any(f.endswith(".py") for f in files):
        summary.append("- Python")

    summary.append("\n## Folder Structure Summary")
    summary.append(f"- Total folders: {len(folders)}")
    summary.append(f"- Total files: {len(files)}")

    summary.append("\n## Key Observations")
    summary.append("- Generated using skill-driven execution")
    summary.append("- Read-only repository analysis")

    return "\n".join(summary)
