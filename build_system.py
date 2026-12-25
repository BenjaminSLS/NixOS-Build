import subprocess

from pathlib import Path

choices = {
    "username": ("username", "set your preferred username"),
    "hostname": ("hostname", "set your preferred hostname"),
    "timezone": ("Region/City", "set your timezone"),
    "locale": ("en_US.UTF-8", "set your locale")
}

repo = "git@github.com:BenjaminSLS/NixOS.git"

directory = input("Set a name for your systems directory: ").strip()
directory = directory or "System_Files"

if directory in {".", ".."} or Path(directory).name != directory:
    raise SystemExit("Enter a directory name, not a path")

base = Path.home() / directory

if base.exists() or base.is_symlink():
    raise SystemExit(f"{base} already exists. Choose a new directory name.")

subprocess.run(["git", "clone", repo, str(base)], check=True)

lines = ["{"]

for key, (default, comment) in choices.items():
    value = input(f"{comment} [{default}]: ").strip() or default

    value = value.replace("\\", "\\\\").replace('"', '\\"').replace("${", "\\${")
    entry = f'{key} = "{value}";'
    lines.append(f"  {entry:<26} # {comment}")

lines.append("}")

output = base / "private" / "personal.nix"
output.parent.mkdir(exist_ok=True)
output.write_text("\n".join(lines) + "\n")

print(f"Wrote {output}")
