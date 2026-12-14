{
  description = "Home Assistant custom component: Monero Pool";

  inputs.nixpkgs.url = "github:nixos/nixpkgs/nixos-unstable";

  outputs =
    { self, nixpkgs }:
    let
      forAllSystems = nixpkgs.lib.genAttrs [
        "x86_64-linux"
        "aarch64-linux"
      ];
    in
    {
      # pkgs.home-assistant-custom-components.monero_pool
      overlays.default = final: prev: {
        home-assistant-custom-components = prev.home-assistant-custom-components // {
          monero_pool = final.callPackage ./nix/package.nix { };
        };
      };

      packages = forAllSystems (
        system:
        let
          pkgs = nixpkgs.legacyPackages.${system};
        in
        {
          monero_pool = pkgs.callPackage ./nix/package.nix { };
          default = self.packages.${system}.monero_pool;
        }
      );

      formatter = forAllSystems (system: nixpkgs.legacyPackages.${system}.nixfmt);
    };
}
