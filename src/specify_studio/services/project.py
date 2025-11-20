import subprocess
from pathlib import Path
import shutil
import json

class ProjectManager:
    def __init__(self, root_path: Path = None):
        self.root_path = root_path or Path.cwd()

    def list_projects(self):
        projects = []
        # If we are IN a project (has .specify), list itself
        if (self.root_path / ".specify").exists():
             projects.append(self._get_project_info(self.root_path))
        else:
            # Scan subdirectories
            for item in self.root_path.iterdir():
                if item.is_dir() and (item / ".specify").exists():
                    projects.append(self._get_project_info(item))
        return projects

    def _get_project_info(self, path: Path):
        return {
            "name": path.name,
            "path": str(path),
            "specs": self._count_specs(path)
        }

    def _count_specs(self, project_path: Path):
        specs_dir = project_path / "specs"
        if specs_dir.exists():
            return len([d for d in specs_dir.iterdir() if d.is_dir()])
        return 0

    def create_project(self, name: str, agent: str = "claude"):
        # Call the CLI to init
        # We assume 'specify' is in the path or we use the python module
        cmd = ["specify", "init", name, "--ai", agent, "--no-git", "--ignore-agent-tools"] # No-git for speed in POC
        try:
            # We run it in the root path
            subprocess.run(cmd, cwd=self.root_path, check=True, capture_output=True, text=True)
            return True, f"Project {name} created"
        except subprocess.CalledProcessError as e:
            error_details = f"Command failed with return code {e.returncode}\nStdout: {e.stdout}\nStderr: {e.stderr}"
            return False, error_details
