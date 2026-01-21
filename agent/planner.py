"""
Planner decides which skill should be used.
"""

class Planner:
    def choose_skill(self, task: str) -> str:
        if "summary" in task.lower():
            return "repo_summary"
        return "unknown"
