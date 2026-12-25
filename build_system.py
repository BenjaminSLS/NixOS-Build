import subprocess

from pathlib import Path

repos = {
    "public": "git@github.com:BenjaminSLS/NixOS-Public.git",
    "private": "git@github.com:BenjaminSLS/NixOS-Private.git"
}

choices = {
    "username": ("username", "set your preferred username"),
    "hostname": ("hostname", "set your preferred hostname"),
    "timezone": ("Region/City", "set your timezone"),
    "locale": ("en_US.UTF-8", "set your locale")
}

directory = input("Set a name for your systems directory: ").strip() or "System_Files"

base = Path.home() / directory
base.mkdir(parents=True, exist_ok=True)

for name, url in repos.items():
    target = base / name
    if not target.exists():
        subprocess.run(["git", "clone", url, str(target)], check=True)

lines = ["{"]

for key, (default, comment) in choices.items():
    value = input(f"{comment} [{default}]: ").strip() or default

    value = value.replace("\\", "\\\\").replace('"', '\\"').replace("${", "\\${")
    entry = f'{key} = "{value}";'
    lines.append(f"  {entry:<26} # {comment}")

lines.append("}")

output = base / "private" / "personal.nix"
output.write_text("\n".join(lines) + "\n")

print(f"Wrote {output}")
