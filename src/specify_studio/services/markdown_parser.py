import markdown
from pathlib import Path
import re

class MarkdownParser:
    def parse_file(self, file_path: Path):
        if not file_path.exists():
            return None

        content = file_path.read_text(encoding="utf-8")
        html = markdown.markdown(content, extensions=['fenced_code', 'tables'])

        return {
            "raw": content,
            "html": html
        }

    def parse_tasks(self, file_path: Path):
        if not file_path.exists():
            return []

        content = file_path.read_text(encoding="utf-8")

        # Parse tasks into sections for Kanban
        sections = []
        current_section = {"title": "Backlog", "tasks": []}

        lines = content.split('\n')
        for line in lines:
            line = line.strip()
            # Headers define sections/columns (conceptually, though usually tasks.md is linear)
            # For Kanban, we might just group them by Status if they had status tags,
            # but tasks.md is usually a checklist.
            # Let's treat "User Story" headers as "Epics" and tasks under them.

            if line.startswith('### '):
                if current_section["tasks"]:
                    sections.append(current_section)
                current_section = {"title": line.replace('###', '').strip(), "tasks": []}
            elif line.startswith('- [ ]') or line.startswith('- [x]'):
                done = line.startswith('- [x]')
                text = line[5:].strip()
                # Check for [P] parallel marker
                parallel = '[P]' in text
                text = text.replace('[P]', '').strip()

                current_section["tasks"].append({
                    "text": text,
                    "done": done,
                    "parallel": parallel
                })

        if current_section["tasks"]:
            sections.append(current_section)

        return sections
