#This file is used to generate the project structure

from pathlib import Path

# List of Folders
folders = [
    "app",
    "app/templates",
    "app/static/css",
    "app/static/js",
    "worker",
    "infra",
    "scripts",
    "docs",
]


#List of Files to be created

files = [
    # Root files
    "app.py",
    "requirements.txt",
    "Dockerfile",
    ".env",
    ".env.example",


    # Source files
    "app/__init__.py", #constructor for src folder
    "app/main.py",
    "app/config.py",
    "app/db.py",
    "app/aws.py",
    "app/vector.py",
    "app/rag.py",
    "app/memory.py",
    "app/guardrails.py",
    "app/graph.py",
    "app/observability.py",
   

    # Frontend
    "app/templates/index.html",
    "app/static/style.css",
    "app/static/app.js",

    #Document ingestion
    "worker/__init__.py",
    "worker/ingest.py",

    #Database
    "infra/schema.sql",
    "scripts/init_db.py",


    # Documentation
    "docs/SETUP.md",
    "docs/RIUS_OBSERVABILITY.md",
]


def create_project_structure():
    # Create folders
    for folder in folders:
        Path(folder).mkdir(parents=True, exist_ok=True)

    # Create files
    for file in files:
        Path(file).touch(exist_ok=True)

    print(f"Project structure created successfully.")


if __name__ == "__main__":
    create_project_structure()