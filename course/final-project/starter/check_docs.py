"""Documentation check: the README must have a Usage section. Exit 1 if not."""
import sys

with open("README.md", encoding="utf-8") as f:
    text = f.read()
if "## Usage" not in text:
    print("README.md has no '## Usage' section")
    sys.exit(1)
print("docs ok")
