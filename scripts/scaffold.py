#!/usr/bin/env python3
"""project-scaffold — Scaffold new projects with README, LICENSE, .gitignore, structure."""
import sys, os, argparse, json
TEMPLATES = {"python": "*.pyc\n__pycache__/\n.env\n.venv/", "node": "node_modules/\n.env\ndist/\nbuild/", "go": "*.exe\n*.test\n*.out\n/vendor/"}
def main():
    p = argparse.ArgumentParser(description="Project scaffold")
    p.add_argument("--name", "-n", required=True); p.add_argument("--type", choices=["python","node","go"], default="python")
    p.add_argument("--json", action="store_true"); args = p.parse_args()
    d = os.path.join(os.getcwd(), args.name)
    if os.path.exists(d): print(f"Error: {d} exists"); sys.exit(1)
    os.makedirs(f"{d}/tests"); os.makedirs(f"{d}/.github/workflows")
    with open(f"{d}/README.md", "w") as f: f.write(f"# {args.name}\n\n## Quick Start\n\n```bash\n# TODO\n```\n")
    with open(f"{d}/LICENSE", "w") as f: f.write("MIT License\n\nCopyright (c) 2026 Jose Zuma\n")
    with open(f"{d}/.gitignore", "w") as f: f.write(TEMPLATES.get(args.type, ""))
    with open(f"{d}/tests/__init__.py", "w") as f: f.write("")
    result = {"project": args.name, "type": args.type, "path": d, "created_files": ["README.md","LICENSE",".gitignore","tests/"]}
    if args.json: print(json.dumps(result, indent=2))
    else: print(f"Created project '{args.name}' at {d}")
if __name__ == "__main__": main()
