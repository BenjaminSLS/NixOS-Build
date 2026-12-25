import subprocess

from pathlib import Path

repos = {
    "public": "git@github.com:BenjaminSLS/NixOS-Public.git",
    "private": "git@github.com:BenjaminSLS/NixOS-Private.git"
}

for name, url in repos.items():
    if not Path(name).exists():
        subprocess.run(["git", "clone", url, name], check=True)


choices = {
    "username": ("username", "set your prefered username: "),
    "hostname": ("hostname", "set your prefered hostname: "),
    "timezone": ("Region/City", "set your timezone: "),
    "locale": ("en_US.UTF-8", "set your locale: ")
}

lines = ["{"]

for key, (default, comment) in choices.items():
    value = input(f"{comment} [{default}]: ").strip() or default

    value = value.replace("\\", "\\\\").replace('"', '\\"').replace("${", "\\${")
    entry = f'{key} = "{value}";'
    lines.append(f"  {entry:<26} # {comment}")

lines.append("}")

Path("private/personal.nix").write_text("\n".join(lines) + "\n")
print("Wrote personal.nix")
