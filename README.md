# xirefined

A set of addons for FINAL FANTASY XI that make the game look and run better on today's screens, while keeping its own
look. Each one works on its own; together they share one way of drawing, so they fit with each other.

<!-- screenshots: the maintainer adds them here (taken by hand; none generated) -->

## The addons

| Addon | What it does | Ashita v4 | Windower 4 |
|---|---|---|---|
| [xihdui](https://github.com/xirefined/xihdui) | Sharp, high-resolution text and interface: names, damage numbers, menus, windows, the compass and title screens at your screen's resolution, without changing any game file | yes | yes |
| [ximap](https://github.com/xirefined/ximap) | A minimap that looks like it belongs in the game: the game's own maps, in a window like the game's | yes | yes |
| [xirange](https://github.com/xirefined/xirange) | How far away your target is, coloured for ranged attacks, magic and abilities, in the game's Target window | yes | yes |
| [xiperf](https://github.com/xirefined/xiperf) | Performance fixes: shorter loading freezes, fewer hitches, steadier frame rates in busy towns | yes | yes |
| [xiwide](https://github.com/xirefined/xiwide) | Fixes the stretched 3D picture on wide screens, so characters and buildings are their right width | yes | yes |
| [imguiscale](https://github.com/xirefined/imguiscale) | Ashita's windows and every addon's settings window readable on high-resolution screens | yes | no (Ashita's windows only) |
| [xikeys](https://github.com/xirefined/xikeys) | The game's **+** and **5** shortcuts on a keyboard without a numeric keypad | yes | yes |

## Install

Each addon is installed on its own, from its own page's Releases (the steps are in its README).

Like every addon that changes the game, these are outside Square Enix's terms of service: use them at your own risk.
Private servers have their own rules for addons, so check yours first.

To use them together:

<!-- xirefined:load (the same in every xirefined README; xihdui's tools/suite.py checks it) -->
- Works on its own, and with the rest of the suite: xihdui, ximap, xirange, xiperf, xiwide, imguiscale, xikeys. To load
  them all on Ashita, put these lines in your Ashita script in this order, xihdui first, right after `/load addons`
  (so the title screen never flickers):

  ```
  /addon load xihdui
  /addon load imguiscale
  /addon load xiperf
  /addon load xiwide
  /addon load xirange
  /addon load ximap
  /addon load xikeys
  ```

  On Windower, add `lua load xihdui`, `lua load xiperf`, `lua load xiwide`, `lua load xirange`, `lua load ximap` and
  `lua load xikeys` to `Windower\scripts\init.txt`, in that order. imguiscale is Ashita only.
<!-- /xirefined:load -->

## Versions that work together

The addons talk to each other through a small written contract (xihdui's
[docs/PROTOCOL.md](https://github.com/xirefined/xihdui/blob/main/docs/PROTOCOL.md)). These versions or later work
together; older ones still load beside newer ones and fall back to working alone.

| Addon | Version |
|---|---|
| xihdui | 0.17.x |
| ximap | 0.30.9 |
| xirange | 0.3.5 |
| xiperf | 2.42 |
| xiwide | 0.3 |
| imguiscale | 1.4 |
| xikeys | 1.1 |

## What they have in common

- **Nothing on disk changed:** no game file is modified; everything happens while the game runs, and unloading an
  addon puts the game back as it was.
- **One command each,** its long name or a short one (`/xihdui` or `/xh`, `/ximap` or `/xm`, `/xirange` or `/xr`,
  `/xiperf` or `/xp`, `/xiwide` or `/xw`, `/xikeys` or `/xk`, `/imguiscale`); on Ashita most open a settings window.
- **Update checks:** on Ashita, once a day each addon looks for a newer release on GitHub and tells you. It reads
  only the version number, never downloads or installs anything, and can be switched off. Windower's builds have
  no update check.
- **Bug reports:** each addon's `report` command puts what an issue needs on the clipboard (no paths or names).
- **Graphics setups:** the addons that draw (xihdui, ximap, xiperf) are tested on Windows' own Direct3D 8, DXVK,
  d3d8to9 and dgVoodoo2.


## Licence

Each addon is MIT licensed; see its own repository.
