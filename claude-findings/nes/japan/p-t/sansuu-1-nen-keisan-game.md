# Sansuu 1 Nen - Keisan Game (J)

Sansuu 1 Nen - Keisan Game (Japan).nes

- MD5: 5df859cc8c1b86d7d5868f61eefd54d0
- SHA1: 381ce9a693c946a400f9539a5a3f715d29734411
- SHA256: 64981dc51f7d52df79ce26e468ed1525ebf4ce77791dfc434604c929ad88cc6a

## Secrets

### Back to the main menu

1. During a game hold **Select** and press **Start**.
2. The game ends at once and the first menu (たしざん 1, ひきざん 1, ...) comes back.

Start alone only makes a pause. The game does not show this shortcut; the manual may explain it, we do not have it.

Confirmed: tried in the emulator for the first game. Start without Select only paused.

## Technical details

Mapper 185, 2x16K PRG, 1x8K CHR. NMI $AC45, RESET $8000, IRQ $805E.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 0 $AEFE. Buttons in `$64`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The lists at bank 0 $948A are places on the screen where something turns, the counting moves a figure.

### Select + Start

The pad routine also puts each new press as a letter into a queue at `$0400` (bank 0 $AF91, letters at $AFD9: A B S X U D L R for controller 1, small letters for controller 2; S is Start, X is Select). $AF72 takes the next letter. During a game $8575 and $8BC9 wait for S. If `$06` has Select ($20) at that moment, $85B0 copies ten bytes of the scores (`$7B`...) to the place of this game (`$5E`) and jumps to the first menu ($8076).

All other readers of the queue (title $815A, menus $82DE and $83DA, answer $B0F2) test single letters: no code.

Seen in MesenCE (31 December 2026): game 1, course 1, one player. Select held + Start: $85B0 ran and the menu came back. Start alone: pause.
