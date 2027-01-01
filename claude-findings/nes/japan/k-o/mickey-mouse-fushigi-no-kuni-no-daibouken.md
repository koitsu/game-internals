# Mickey Mouse - Fushigi no Kuni no Daibouken (J)

Mickey Mouse - Fushigi no Kuni no Daibouken (Japan).nes

- MD5: 7e3a664caa9786fee2a05a2f2d396177
- SHA1: 4c25c0b3ae4d4bde0b7b72ff7b084592227b60fe
- SHA256: cb048cb34ff75ad0884d7e096162be332282d9aba21aa80ad2619054de88d3bd

## Secrets

### Choose the stage

1. On the title screen hold **Select** and one direction, then press **Start**.
2. Keep all three pressed until the picture changes (about a second and a half).

| Direction | You start in |
|---|---|
| Right | THE OCEAN |
| Left | WOODS LAND |
| Down | NEVER LAND |
| Up | QUEENS PALACE |

With Select alone the game begins in the first stage, as usual. By the code, the game goes back to the title when you have finished the stage that you chose.

Confirmed: all four directions tried in the emulator. The return to the title is from the code only.

### Continue after GAME OVER

On the GAME OVER screen hold **any direction** and press **Start**. You go on in the stage where you lost, with new lives. With Start alone you go back to the title.

From the code only in this version. The American version has the same code, and there it was tried and works.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8003, RESET $8000, IRQ $8060.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 0 $8037. Buttons in `$57`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The word that the script found is only a mark in the RAM: with it the game sees after Reset that it was already running. The word is KIKU, as in the American version, [Mickey Mousecapade](../../usa/k-o/mickey-mousecapade.md).

### The choice of the stage

Bank 1 $DE3A, as in the [American version](../../usa/k-o/mickey-mousecapade.md): Select held in `$57` and a direction give `$B6` = 1 to 4.

Seen in MesenCE (31 December 2026): all four directions, `$B6` = 1, 2, 3, 4 and the names of the stages. Control run with Select alone: `$B6` = 0, LITTLE HOUSE.

### The continue

Bank 1 $D7C7 and $D7D9: the same as in the American version, with a held direction. Not run here.
