"""build.py — Static site generator for the portfolio template."""

import shutil
from pathlib import Path

import markdown
import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).parent
TEMPLATES_DIR = ROOT / "templates"
STATIC_DIR = ROOT / "static"
DOCS_DIR = ROOT / "docs"
CONFIG_FILE = ROOT / "portfolio_config.yaml"


def load_yaml(path: Path) -> dict:
    """Load and parse a YAML file."""
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def copy_static(src: Path, dest: Path) -> None:
    """Copy all static assets into the output directory."""
    if not src.exists():
        return
    for item in src.rglob("*"):
        if item.is_file():
            rel = item.relative_to(src)
            tgt = dest / rel
            tgt.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, tgt)


def build() -> None:
    """Build the static site into docs/."""
    config = load_yaml(CONFIG_FILE)
    site_title = config.get("site_title", "Portfolio")
    profile_rel = config.get("profile_file", "content/profile.yaml")
    project_rels = config.get("projects", [])

    profile = load_yaml(ROOT / profile_rel)
    if profile.get("about"):
        profile["about"] = markdown.markdown(profile["about"])

    projects = []
    for rel in project_rels:
        project_path = ROOT / rel
        if project_path.exists():
            projects.append(load_yaml(project_path))
        else:
            print(f"[warn] Project file not found: {rel}")

    if DOCS_DIR.exists():
        shutil.rmtree(DOCS_DIR)
    DOCS_DIR.mkdir(parents=True, exist_ok=True)

    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES_DIR)),
        autoescape=select_autoescape(["html"]),
    )

    rendered = env.get_template("index.html").render(
        site_title=site_title,
        profile=profile,
        projects=projects,
    )

    (DOCS_DIR / "index.html").write_text(rendered, encoding="utf-8")
    copy_static(STATIC_DIR, DOCS_DIR)
    print(f"Built site -> {DOCS_DIR / 'index.html'}")


if __name__ == "__main__":
    build()
