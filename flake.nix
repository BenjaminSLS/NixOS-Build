{
  description = "An interactive installer for my NixOS system base.";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.05";

  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" ];

      forAll = f: nixpkgs.lib.genAttrs systems
        (system: f (nixpkgs.legacyPackages.${system}));

      systemBuilder = pkgs: pkgs.writers.writePython3Bin "system-builder" {
        libraries = (p: [ ]);                # stdlib only, but see note below
        flakeIgnore = [ "E501" "E262" "E265" "W291" "W293" ];
        makeWrapperArgs = [
          "--prefix" "PATH" ":"
          (pkgs.lib.makeBinPath [
            pkgs.git
            pkgs.coreutils
            pkgs.sudo
            pkgs.systemd
          ])
        ];
      } (builtins.readFile ./system_builder.py);
    in
    {
      packages = forAll (pkgs: {
        default = systemBuilder pkgs;
      });

      apps = forAll (pkgs: {
        default = {
          type = "app";
          program = "${systemBuilder pkgs}/bin/system-builder";
        };
      });
    };
}
