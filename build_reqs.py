
from pathlib import Path

ROOT = Path("ThreeHundredThirteen")

# Directories to create
DIRECTORIES = [
    "assets/css",
    "assets/js",
    "assets/images",
    "requirements/en",
    "requirements/fa",
    "requirements/ar",
    "requirements/ur",
    "architecture",
    "systems",
    "governance",
    "research/religious-sources",
    "research/real-world-impact",
    "safety",
    "roadmap",
    "community",
]

# Files to create
FILES = [
    "README.md",
    "index.html",
    "_config.yml",
    "CONTRIBUTING.md",
    "LICENSE",
    "assets/css/style.css",
    "assets/js/language.js",
    "requirements/en/index.html",
    "requirements/fa/index.html",
    "requirements/ar/index.html",
    "requirements/ur/index.html",
    "requirements/en/01-project-charter.md",
    "requirements/en/02-civilization-systems.md",
    "requirements/en/03-functional-requirements.md",
    "requirements/en/04-non-functional-requirements.md",
    "requirements/en/05-user-experience.md",
    "requirements/en/06-gameplay-and-simulation.md",
    "requirements/en/07-economy-and-accounting.md",
    "requirements/en/08-governance-and-justice.md",
    "requirements/en/09-education-and-development.md",
    "requirements/en/10-safety-privacy-and-ethics.md",
    "requirements/en/11-islamic-foundations.md",
    "requirements/en/12-real-world-impact.md",
    "requirements/en/13-priorities-and-roadmap.md",
    "architecture/README.md",
    "architecture/system-architecture.md",
    "architecture/data-architecture.md",
    "architecture/security-architecture.md",
    "architecture/multilingual-architecture.md",
    "systems/README.md",
    "governance/README.md",
    "research/religious-sources/README.md",
    "research/real-world-impact/README.md",
    "safety/README.md",
    "roadmap/README.md",
    "community/README.md",
]

def main():
    ROOT.mkdir(exist_ok=True)

    for directory in DIRECTORIES:
        (ROOT / directory).mkdir(parents=True, exist_ok=True)

    created = 0
    existing = 0

    for filename in FILES:
        path = ROOT / filename
        path.parent.mkdir(parents=True, exist_ok=True)

        if path.exists():
            existing += 1
            continue

        path.write_text("", encoding="utf-8")
        created += 1

    print("\n313 project structure created successfully.")
    print(f"Location: {ROOT.resolve()}")
    print(f"New files: {created}")
    print(f"Existing files preserved: {existing}")
    print(f"Directories: {len(DIRECTORIES)}")
    print("\nNext: populate the files with the documentation.")

if __name__ == "__main__":
    main()

