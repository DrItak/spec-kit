from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path
from src.specify_studio.services.project import ProjectManager
from src.specify_studio.services.markdown_parser import MarkdownParser

app = FastAPI(title="Specify Studio")

BASE_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"

# Ensure directories exist
STATIC_DIR.mkdir(parents=True, exist_ok=True)
TEMPLATES_DIR.mkdir(parents=True, exist_ok=True)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
templates = Jinja2Templates(directory=TEMPLATES_DIR)

project_manager = ProjectManager()
md_parser = MarkdownParser()

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    projects = project_manager.list_projects()
    return templates.TemplateResponse("index.html", {"request": request, "projects": projects})

@app.post("/projects/new", response_class=HTMLResponse)
async def create_project(request: Request, name: str = Form(...), agent: str = Form("claude")):
    success, msg = project_manager.create_project(name, agent)
    if not success:
        # In a real app, show error toast
        print(f"Error creating project: {msg}")
    return RedirectResponse(url="/", status_code=303)

@app.get("/projects/{name}", response_class=HTMLResponse)
async def project_detail(request: Request, name: str):
    projects = project_manager.list_projects()
    project = next((p for p in projects if p["name"] == name), None)

    if not project:
        return HTMLResponse("Project not found", status_code=404)

    project_path = Path(project["path"])
    specs_dir = project_path / "specs"

    # Get active spec (last one or first one)
    specs = []
    if specs_dir.exists():
        specs = sorted([d.name for d in specs_dir.iterdir() if d.is_dir()])

    active_spec = specs[-1] if specs else None
    spec_content = None
    tasks_content = None
    current_step = 0

    if active_spec:
        current_step = 1
        spec_file = specs_dir / active_spec / "spec.md"
        spec_content = md_parser.parse_file(spec_file)

        plan_file = specs_dir / active_spec / "plan.md"
        if plan_file.exists():
            current_step = 2

        tasks_file = specs_dir / active_spec / "tasks.md"
        if tasks_file.exists():
            current_step = 3
        tasks_content = md_parser.parse_tasks(tasks_file)

    return templates.TemplateResponse("project.html", {
        "request": request,
        "project": project,
        "specs": specs,
        "active_spec": active_spec,
        "spec_content": spec_content,
        "tasks": tasks_content,
        "current_step": current_step
    })

def start():
    import uvicorn
    uvicorn.run("src.specify_studio.main:app", host="127.0.0.1", port=8000, reload=True)
