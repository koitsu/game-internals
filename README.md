This repository is intended to be used for documenting internals about miscellaneous
classic video games, with a strong focus on cheating (e.g. for creating Game Genie
codes or the like).  The information here can be used for general-purpose romhacking
as well.

Most of the documents in this repository were achieved through manual reverse
engineering efforts on my part.  Some of the tools used were as follows:

- Genesis / MegaDrive
  - [ares](https://github.com/ares-emulator/ares)
  - [BizHawk](https://github.com/TASVideos/BizHawk)
  - [BlastEm](https://www.retrodev.com/blastem/)
- NES / Famicom
  - [da65](https://cc65.github.io/doc/da65.html)
  - [MesenCE](https://github.com/nesdev-org/MesenCE)
  - [FCEUX](http://www.fceux.com/)
- SMS / Mark III
  - [BizHawk](https://github.com/TASVideos/BizHawk)
- SNES / SFC
  - [bsnes-plus](https://github.com/devinacker/bsnes-plus)
  - [MesenCE](https://github.com/nesdev-org/MesenCE)

Documents in `claude-findings/` were achieved using Opus 5.6 (Medium effort).
Claude was told to focus on finding cheats or secrets involving joypad input or
press of the Reset button, and was explicitly told not to access the Internet or
any websites for information (especially TCRF).

Some "secrets" discovered by AI are well-understood features of the game (e.g.
the ability to leave a stage early in Bionic Command), while others are
definitely legitimate (e.g. the Reset + joypad trick in Gegege no Kitarou).
Some human confirmation was required for some of these discoveries.

Claude used a combination of MesenCE and its own home-grown tools (in both C
and Python) to do analysis.
