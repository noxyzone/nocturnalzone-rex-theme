# NocturnalZone — Rex Theme

NocturnalZone's palette selection for [Rex](https://rex.ac), a terminal for running multiple AI agents.

Rex chooses its colors by palette name, and the color values come from Rex's built-in palettes. This repository therefore records which palettes NocturnalZone uses, not the color values themselves.

## Installation

### Manual

Apply the light and dark palettes and the appearance mode:

```bash
rex do client.setting.themes.light.palette value=merino-light
rex do client.setting.themes.dark.palette value=neon-arcade
rex do client.appearance.switch_mode mode=dark
```

`rex do` needs **Settings > General > Remote Control** to be turned on in Rex. Without it, Rex refuses with `Rex.app is not accepting actions.`

### From the settings file

`rex-theme.toml` is the same selection in the form used by the NocturnalZone dotfiles, which apply it with `rex do` and check the actual values afterwards.

## Uninstalling

Set both palettes back to the ones you used before, or open **Settings > Appearance** in Rex and pick them there. The appearance mode is independent, so change it back the same way.

## Supported Versions

Rex 1.0.2 on macOS. The setting names are the client settings of that version; a future release may rename them.

## What is selected

| Appearance | Palette        |
| ---------- | -------------- |
| Light      | `merino-light` |
| Dark       | `neon-arcade`  |

The appearance mode is `dark`.

## Test

`python3 tests/colors_match_dotfiles.py` compares this selection with the NocturnalZone dotfiles, which remain the source of truth. The dotfiles checkout is read from `$NOCTURNALZONE_DOTFILES` (default `~/nocturnalzone/dotfiles`). Exit 0 means they match; exit 2 means the checkout was not found.

## License

[MIT](LICENSE)
