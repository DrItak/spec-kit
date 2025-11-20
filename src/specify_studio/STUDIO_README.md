# Specify Studio

**Specify Studio** is a graphical wrapper around the Spec-Driven Development (SDD) workflow. It is designed to bridge the gap for semi-technical users who want to build apps but struggle with CLI-only workflows.

## Architecture

The Studio is built as a lightweight local web application:

*   **Backend**: Python (FastAPI)
*   **Frontend**: Server-Side Rendered HTML (Jinja2) + HTMX (for interactivity) + TailwindCSS (via CDN for POC).
*   **Data Source**: The file system. It directly reads and modifies the Markdown artifacts (`spec.md`, `plan.md`, `tasks.md`) created by the Spec Kit.

## Core Capabilities

1.  **Project Hub**: View and manage all SDD projects in a workspace.
2.  **Spec Editor**: A structured view of the Feature Specification.
3.  **Task Board**: A visual Kanban board derived from `tasks.md`.
4.  **Prompt Assistant**: Context-aware prompts to copy-paste into AI agents.

## Directory Structure

```text
src/specify_studio/
├── main.py                 # FastAPI Entry Point
├── services/
│   ├── project.py          # Project management logic (Create, List)
│   └── markdown_parser.py  # Logic to parse/serialize MD artifacts
├── templates/              # Jinja2 Templates
│   ├── base.html
│   ├── index.html          # Dashboard
│   └── project.html        # Project Details
└── static/                 # CSS/JS assets
```

## Running the Studio

(Instructions to be added after implementation)
```bash
uv run uvicorn src.specify_studio.main:app --reload
```
