# Double Dragon II - The Revenge (J)

Double Dragon II - The Revenge (Japan).nes

- MD5: 3c9753661e38fd88c72bdb625b7818d1
- SHA1: ee6ff5ce0a261bcc6d270e45454c4bd3392c94ff
- SHA256: d3013965310369b12181a2b824fd32b9cdab4fba2aefe31ad870be6681075219

## Secrets

### Continue after Game Over

You need no code in this version.

1. Lose all your lives in mission 2 or later.
2. After GAME OVER a menu with **CONTINUE** and **START** appears by itself. Choose CONTINUE with **Start**.
3. Choose the number of players again. You go on in the mission where you lost.

In mission 1 this menu does not appear.

Tried, but the codes of the [American version](../../usa/a-e/double-dragon-ii-the-revenge.md) do not work: this version does not read them. (The mission, the last life and the right to continue were set by hand.)

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FF40, RESET $FF65, IRQ $EC34.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $FDDC. new `$E0`/`$E1`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Leftover: codes to continue after Game Over

The check ($F110) and the codes (tables $F178, $F186, $F196) of the [American version](../../usa/a-e/double-dragon-ii-the-revenge.md) are still in the ROM, but they are switched off (see below):

| Mission | Code |
|---|---|
| 1 to 3 | **Up, Right, Down, Left, A, B** |
| 4 to 7 | **Up, Down, Left, Right, B, A, A** |
| 8 and up | on **controller 2**: **A, A, B, B, Down, Up, Right, Left** |

Seen in MesenCE (26 December 2026): the codes are switched off here. $F110 begins with `lda #$00` / `beq $F14B`, so the check is always skipped; the American version has `lda #$80` there. $F102 has the same change, so the right to continue (bit 6 of `$35`) is not taken away when the time runs out. That bit is set at bank 6 $8EC9 for every mission but the first (table $959E). Run: last life lost in mission 1 with `$0432` = 0 by hand. Without more changes the first menu came back, also after Up, Right, Down, Left, A, B (`$FC` = 0, `$FD` = 0). With `$0422` = 1 and `$35` = $40 set by hand at GAME OVER the menu CONTINUE / START came, with and without the code, and the game went on in mission 2.
