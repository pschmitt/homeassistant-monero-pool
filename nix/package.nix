{
  lib,
  buildHomeAssistantComponent,
  home-assistant,
}:
let
  manifest = lib.importJSON ../custom_components/monero_pool/manifest.json;
  inherit (home-assistant) python3Packages;
in
buildHomeAssistantComponent {
  owner = "pschmitt";
  domain = "monero_pool";
  inherit (manifest) version;

  src = lib.fileset.toSource {
    root = ../.;
    fileset = ../custom_components;
  };

  dependencies = [
    python3Packages.asyncssh
  ];

  meta = {
    description = "Home Assistant custom component: Monero Pool";
    homepage = "https://github.com/pschmitt/homeassistant-monero-pool";
    changelog = "https://github.com/pschmitt/homeassistant-monero-pool/releases";
    license = lib.licenses.gpl3Only;
    platforms = lib.platforms.linux;
  };
}
