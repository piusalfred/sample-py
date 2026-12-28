"""Lock dependencies, install them and format the new project."""

import subprocess

# Longer names can change line wrapping and import order, so format after rendering.
for command in (
    ["uv", "sync"],
    ["uv", "run", "ruff", "check", "--fix", "--quiet"],
    ["uv", "run", "ruff", "format", "--quiet"],
):
    subprocess.run(command, check=True)
