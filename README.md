# NixOS-Build Python Program
## Description
Start your NixOS journey off with a blast!

A Python program that allows you to clone my NixOS system, enter a little bit of personal information, and then have system configuration and home manager files all contained within a flake.nix file just waiting for you to take a stab at and see what happens when you do.
## Clone the repository

### Clone
```bash
git clone https://github.com/BenjaminSLS/NixOS-Build.git

cd NixOS-Build

nix run .
```

Enter your directory name and prefered settings.

You are done!

### Important
The first time you rebuild your system after a large change will in file contents or structure typically takes a long time thanks to the nature of the system.

If you do not currently have a stable internet connection or cannot wait a long time simply skip the rebuild step and rebuild from the terminal once you can.

System rebuild commands

1. *Build without switching*
*(Often used as a safetey net for large system changes)*
```bash
cd ~/"Directory Name"

sudo nixos-rebuild build --flake .#"hostname"
```
2. *Build and switch*
*(Often used after #1)*
```bash
cd ~/"Directory Name"

sudo nixos-rebuild switch --flake .#"hostname"
```

## License
This project is licensed under the GPL — see the [LICENSE](LICENSE) file for details.

Copyright (c) 2026- Benjamin (Ben) LaShell
