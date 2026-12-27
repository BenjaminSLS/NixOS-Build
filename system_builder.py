import subprocess

from pathlib import Path

choices = {
    "username": ("username", "set your preferred username"),
    "hostname": ("hostname", "set your preferred hostname"),
    "timezone": ("Region/City", "set your timezone"),
    "locale": ("en_US.UTF-8", "set your locale")
}

repo = "git@github.com:BenjaminSLS/NixOS.git"


def confirm_prompt(prompt):
    return input(f"{prompt} [y/N]: ").strip().lower() == "y"


def installation():
    directory = input("Set a name for your systems directory: ").strip()
    directory = directory or "SystemFiles"

    if directory in {".", ".."} or Path(directory).name != directory:
        raise SystemExit("Enter a directory name, not a path")

    base = Path.home() / directory
    if base.exists() or base.is_symlink():
        raise SystemExit(f"{base} already exists. Choose a new directory name.")

    subprocess.run(["git", "clone", repo, str(base)], check=True)

    values = {}
    lines = ["{"]
    for key, (default, comment) in choices.items():
        value = input(f"{comment} [{default}]: ").strip() or default
        values[key] = value
        value = value.replace("\\", "\\\\").replace('"', '\\"').replace("${", "\\${")
        entry = f'{key} = "{value}";'
        lines.append(f"  {entry:<26} # {comment}")
    lines.append("}")

    output = base / "private" / "personal.nix"
    output.parent.mkdir(exist_ok=True)
    output.write_text("\n".join(lines) + "\n")
    print(f"Wrote {output}")

    if confirm_prompt("Move your hardware configuration?"):
        hardware = base / "private" / "system" / "hardware-configuration.nix"
        hardware.parent.mkdir(parents=True, exist_ok=True)

        subprocess.run(["cp", "/etc/nixos/hardware-configuration.nix", str(hardware)], check=True)

        if confirm_prompt("Build and activate your NixOS configuration?"):
            flake = f".#{values['hostname']}"

            print(f"Building {flake}...", flush=True)
            subprocess.run(["sudo", "nixos-rebuild", "build", "--flake", flake], cwd=base, check=True)

            print("Successful build.  Activating teh configuration files...", flush=True)
            subprocess.run(["sudo", "nixos-rebuild", "switch", "--flake", flake], cwd=base, check=True)

            if confirm_prompt("Remove result and hide README.md, LICENSE, and screenshots/"):
                result = base / "result"
                if result.is_symlink():
                    result.unlink()

                subprocess.run(
                    ["git", "sparse-checkout", "set", "--no-cone", "/*", "!/README.md", "!/LICENSE", "!/screenshots/"],
                    cwd=base,
                    check=True,
                )

            if confirm_prompt("Reboot now?"):
                subprocess.run(["sudo", "systemctl", "reboot"], check=True)

    print("Done!")


def updater():
    print("NixOS Updater", "Not currently available.")


def main():
    actions = ["install", "update", "exit"]

    for i, action in enumerate(actions, start=1):
        print(f"{i}. {action.capitalize()}")

    while True:
        action_choice = input("What do you want to do?: ").strip().lower()

        if action_choice.isdecimal():
            index = int(action_choice) - 1

            if 0 <= index < len(actions):
                action_choice = actions[index]

        if action_choice == "install":
            print("NixOS installer")
            installation()
            break
        elif action_choice == "update":
            print("NixOS updater", f"Not currently available.")
            updater()
            #break
        elif action_choice == "exit":
            print("Exited system_builder.py")
            break
        else:
            print(f"{action_choice} is not an option. Try again.")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        command = " ".join(error.cmd)
        raise SystemExit(f"Command failed (exit {error.returncode}): {command}") from None
