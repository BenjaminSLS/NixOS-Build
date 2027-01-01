import subprocess
import sys
import shutil

from pathlib import Path

choices = {
    "username": ("username", "set your preferred username"),
    "hostname": ("hostname", "set your preferred hostname"),
    "timezone": ("Europe/London", "set your timezone"),
    "locale": ("en_US.UTF-8", "set your locale")
}

repo = "https://github.com/BenjaminSLS/NixOS.git"


def confirm_prompt(prompt):
    return input(f"{prompt} [y/N]: ").strip().lower() in {"y", "yes"}


def clone(base: Path) -> None:
    url = input(f"Repository URL [{repo}]: ").strip() or repo
    subprocess.run(["git", "clone", url, str(base)], check=True)


def installation():
    directory = input("Set a name for your systems directory: ").strip()
    directory = directory or "SystemFiles"

    if directory in {".", ".."} or Path(directory).name != directory:
        raise SystemExit("Enter a directory name, not a path")

    base = Path.home() / directory
    if base.exists() or base.is_symlink():
        raise SystemExit(f"{base} already exists. Choose a new directory name.")

    clone(base)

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
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {output}")

    subprocess.run(["nix", "flake", "update"], check=True)

    if confirm_prompt("Hide README.md, LICENSE, and screenshots/ in the clone?"):
        for name in ("README.md", "LICENSE"):
            (base / name).unlink(missing_ok=True)
        shutil.rmtree(base / "screenshots", ignore_errors=True)    

    print("The current hardware-configuration.nix file is a placeholder.")
    if confirm_prompt("Move your hardware configuration from /etc/nixos?"):
        hardware = base / "private" / "system" / "hardware-configuration.nix"
        hardware.parent.mkdir(parents=True, exist_ok=True)

        subprocess.run(["cp", "/etc/nixos/hardware-configuration.nix", str(hardware)], check=True)

        if confirm_prompt("Build and activate your NixOS configuration?"):
            flake = f".#{values['hostname']}"

            if confirm_prompt("Limit cores and jobs?"):
                cores = 1
                jobs = 1

                while True:
                    cores = input("How many cores do you want to use? (1): ").strip()

                    if cores == cores(int):
                        break
                    else:
                        print(f"{cores} is not an available option.")

                while True:
                    jobs = input("How many jobs do you want to run at the same time? (1):").strip()

                    if jobs == int(jobs):
                        break
                    else:
                        print(f"{jobs} is not an available option.")

                print(f"Building {flake}...", flush=True)
                subprocess.run(["nixos-rebuild", "build", "--flake", flake, "--option", int(cores), "--option", int(jobs)], cwd=base, check=True)

                print("Successful build.  Activating the configuration...", flush=True)
                subprocess.run(["sudo", "nixos-rebuild", "switch", "--flake", flake, "--option", int(cores), "--option", int(jobs)], cwd=base, check=True)
            else:
                print(f"Building {flake}...", flush=True)
                subprocess.run(["nixos-rebuild", "build", "--flake", flake], cwd=base, check=True)

                print("Successful build.  Activating the configuration...", flush=True)
                subprocess.run(["sudo", "nixos-rebuild", "switch", "--flake", flake], cwd=base, check=True)
            
            if confirm_prompt("Reboot now?"):
                subprocess.run(["sudo", "systemctl", "reboot"], check=True)

    print("Done!")


def main():
    actions = ["install", "exit"]

    for i, action in enumerate(actions, start=1):
        print(f"{i}. {action.capitalize()}")

    while True:
        action_choice = input("What do you want to do?: ").strip().lower()

        if action_choice.isdecimal():
            index = int(action_choice) - 1

            if 0 <= index < len(actions):
                action_choice = actions[index]

        if action_choice == "install":
            installation()
            break
        elif action_choice == "exit":
            print("Exited system_builder.py")
            break
        else:
            print(f"{action_choice} is not an option. Try again.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted", file=sys.stderr)
        raise SystemExit(130) from None
    except subprocess.CalledProcessError as error:
        command = " ".join(error.cmd)
        raise SystemExit(f"Command failed (exit {error.returncode}): {command}") from None
