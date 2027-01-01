# SD Gundam - Gachapon Senshi 3 - Eiyuu Senki (J)

SD Gundam - Gachapon Senshi 3 - Eiyuu Senki (Japan).nes

- MD5: 7de34ee40cb4230f88d551e4fc496523
- SHA1: 6f8104ff33ff68abac77ccade56485021920f6cb
- SHA256: ec0e9c57a927177861c42721afe93d851eb805d289c186803892916ebe664c29

## Secrets

None found. All places where the game looks at the buttons were read in the code. Nothing was tried in the emulator.

The program still contains two test screens of the makers (a table of all tiles, and a viewer for the units). No way to open them was found.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F5B7, RESET $FE62, IRQ $F7C0.

Status: **from code: all places that look at the buttons were read; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 5 $8FE1. `$3E` / `$3F` = held buttons of controller 1 / 2, `$40` / `$41` = new; `$48` (held) and `$49` (new) belong to the player whose turn it is.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Two test screens are left in the program, but nothing starts them: $F84C clears the screen and reads the held buttons `$3E`; A alone leads to a table of all tiles ($F865), B alone to a viewer for the units with three colours that can be changed ($FA50). No jump, call or table entry with $F84C exists. Leaving them with Start restarts the game ($FE62). $F23E compares SDG3 with `$6002`, the mark of the save RAM.

Read again on 31 December 2026: all places with these variables are the map, the menus and the fights. Select and Start of controller 2 are thrown away ($9006). Reset ($FE62) looks at no buttons.
