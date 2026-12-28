"""Reject names that would produce a broken project."""

import re
import sys

NAME = r"[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?"

for label, value in (
    ("project_name", "{{ cookiecutter.project_name }}"),
    ("cli_name", "{{ cookiecutter.cli_name }}"),
):
    if not re.fullmatch(NAME, value):
        sys.exit(f"{label} {value!r}: use letters, digits, '.', '_' or '-'")

package = "{{ cookiecutter.package_name }}"
if not package.isidentifier():
    sys.exit(f"package_name {package!r} is not a valid Python identifier")
