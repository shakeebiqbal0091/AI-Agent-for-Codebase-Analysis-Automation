import os

def scan_repository(repo_path: str) -> dict:
    """
    Scans a repository and returns its structure and key files.
    """
    repo_data = {
        "folders": [],
        "files": []
    }

    for root, dirs, files in os.walk(repo_path):
        # Skip hidden folders like .git
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        files = [f for f in files if not f.startswith(".")]

        for d in dirs:
            repo_data["folders"].append(os.path.join(root, d))

        for f in files:
            repo_data["files"].append(os.path.join(root, f))

    return repo_data
