# Minecraft Icons for VSCord

Minecraft-themed icons for VSCord, adapted from the icon set used by cord.nvim.

## Credits

This project repackages and adapts icons for use with VSCord.

* Original Minecraft icons: https://github.com/FuncFusion/mc-dp-icons
* cord.nvim icon repository: https://github.com/vyfor/icons
* VSCord: https://marketplace.visualstudio.com/items?itemName=LeonardSSH.vscord

## Installation

1. Install the VSCord extension.
2. Open your VS Code `settings.json`.
3. Add the following configuration:

```json
{
  "vscord.status.image.large.editing.key": "https://raw.githubusercontent.com/skrewbar/vscord-mc-icons/main/accent/{lang}.png",
  "vscord.status.image.large.debugging.key": "https://raw.githubusercontent.com/skrewbar/vscord-mc-icons/main/accent/bug.png",
  "vscord.status.image.large.idle.key": "https://raw.githubusercontent.com/skrewbar/vscord-mc-icons/main/accent/idle.png",
  "vscord.status.image.large.notInFile.key": "https://raw.githubusercontent.com/skrewbar/vscord-mc-icons/main/accent/dashboard.png",
  "vscord.status.image.large.viewing.key": "https://raw.githubusercontent.com/skrewbar/vscord-mc-icons/main/accent/{lang}.png",

  "vscord.status.image.small.debugging.key": "https://raw.githubusercontent.com/skrewbar/vscord-mc-icons/main/accent/bug.png",
  "vscord.status.image.small.idle.key": "https://raw.githubusercontent.com/skrewbar/vscord-mc-icons/main/accent/idle.png",
  "vscord.status.image.small.notInFile.key": "https://raw.githubusercontent.com/skrewbar/vscord-mc-icons/main/accent/idle.png"
}
```

You can change `accent` to `dark` or `light` in the above URLs in order to change theme.

## Notes

* Most VSCord language and file icons are mapped to Minecraft-themed alternatives.
* Additional aliases are included for VSCord identifiers that do not exist in the original icon set.
* Icons are generated from the cord.nvim icon repository and adapted for VSCord compatibility.
