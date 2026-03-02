#!/usr/bin/env python3
import argparse
from pathlib import Path

from templates import (
    FOLDER_STRUCTURE,
    config_boilerplate,
    database_boilerplate,
    main_boilerplate,
    session_deps_boilerplate,
    tests_conftest_boilerplate,
)

TEMPLATES = {
    "app/main.py": main_boilerplate,
    "app/core/database.py": database_boilerplate,
    "app/api/dependencies.py": session_deps_boilerplate,
    "app/core/config.py": config_boilerplate,
    "tests/conftest.py": tests_conftest_boilerplate,
}


def scaffold(
    folder_struct: list,
    base_path: Path,
    project_root: Path,
    force: bool = False,
):
    for item in folder_struct:
        if isinstance(item, dict):
            for folder, contents in item.items():
                folder_path = base_path / folder
                folder_path.mkdir(exist_ok=True)
                scaffold(
                    folder_struct=contents,
                    base_path=folder_path,
                    project_root=project_root,
                )  # go deeper into the folder structure { "app": ["a.py", "b.py", {"core": ["c.py"]}] }
        else:
            file_path = base_path / item
            if file_path.exists() and not force:
                continue  # skip existing files unless you force overwritting --froce
            relative = str(file_path.relative_to(project_root))
            content = TEMPLATES.get(str(relative), "")
            file_path.write_text(content)


if __name__ == "__main__":
    args = argparse.ArgumentParser(description="Scaffold a FastAPI project")
    args.add_argument(
        "--force",
        action="store_true",
        help="Force overwrite existing files",
    )
    args.add_argument(
        "--root",
        type=str,
        default=".",
        help="Root directory for scaffolding (default: current directory)",
    )
    args = args.parse_args()
    # respect the root directory provided and scaffold the project there
    project_root = Path(args.root).resolve()
    project_root.mkdir(parents=True, exist_ok=True)
    scaffold(
        FOLDER_STRUCTURE,
        base_path=project_root,
        project_root=project_root,
        force=args.force,
    )
