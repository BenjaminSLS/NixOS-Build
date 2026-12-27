# NixOS-Build

An interactive Python wizard that bootstraps my NixOS system flake on a freshly installed system.  It clones the configuration, asks four questions, writes the provided answers to `private/personal.nix`, copies the machine's generated hardware configuration, and optionally builds, activates, and reboots your new system.

## Requirements

- NixOS (the wizard calls `nixos-rebuild`)
- flakes enabled (`nix.settings.experimental-features = [ "nix-command" "flakes" ]`)
- network access to the system flake being cloned (the default points at
  `https://github.com/BenjaminSLS/NixOS.git`, which is private — enter your
  own repository URL at the prompt to bootstrap a different flake)
- Python is **not** required - the flake supplies the interpreter

## Screenshots

![Screenshot 01](./screenshots/screenshot_01.png)
![Screenshot 02](./screenshots/screenshot_02.png)

## Layout

```text
NixOS-Build           # The NixOS build directory
├── LICENSE           # All License information
├── README.md         # README.md file (This)
├── flake.lock        # flake.lock file used for storing current flake state
├── flake.nix         # flake.nix program used to package `system_builder.py`
├── screenshots/      # The directory in which the screenshots are stored 
└── system_builder.py # Python program
```

## Run it

```bash
git clone https://github.com/BenjaminSLS/NixOS-Build.git

cd NixOS-Build

nix run .
```

## Important

- Your new NixOS system may take a long time to rebuild
- If you do not have a stable internet connection or the time to wait for your system to update then decline the system rebuild prompt
- Wait and then rebuild manually once you have a stable connection and/or the time to wait
- Do not close the terminal as your system is rebuilding as it will terminate the process

## Rebuild manually

```bash
cd ~/SystemFiles                             # Or your chosen directory name
nixos-rebuild build --flake .#HOSTNAME       # Replace HOSTNAME with your chosen hostname
sudo nixos-rebuild switch --flake .#HOSTNAME # Replace HOSTNAME with your chosen hostname
```

## License

This project is licensed under the GNU General Public License v2.0 only (GPL-2.0-only) — see [LICENSE](LICENSE).

Copyright (c) 2026- Benjamin (Ben) LaShell
