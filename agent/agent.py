"""
RepoPilot Agent
"""

from agent.planner import Planner
from agent.executor import execute_repo_summary
from agent.skill_loader import load_skill
from agent.memory import save_log
from tools.repo_scanner import scan_repository


class RepoPilotAgent:
    def __init__(self, repo_path: str):
        self.repo_path = repo_path
        self.planner = Planner()

    def run(self, task: str):
        print(f"[RepoPilot] Task received: {task}")

        skill_name = self.planner.choose_skill(task)
        print(f"[RepoPilot] Selected skill: {skill_name}")

        if skill_name == "repo_summary":
            repo_data = scan_repository(self.repo_path)
            print("[RepoPilot] Repository scanned successfully.")

            skill = load_skill(skill_name)
            print("[RepoPilot] Skill loaded successfully.")

            output = execute_repo_summary(repo_data, skill)
            save_log(task, output)

            print("[RepoPilot] Summary generated and saved.")
            print("\n--- SUMMARY PREVIEW ---\n")
            print(output)

        else:
            print("[RepoPilot] No suitable skill found.")


if __name__ == "__main__":
    path = input("Enter repository path: ")
    task = input("Enter task (e.g. 'generate repo summary'): ")

    agent = RepoPilotAgent(path)
    agent.run(task)
