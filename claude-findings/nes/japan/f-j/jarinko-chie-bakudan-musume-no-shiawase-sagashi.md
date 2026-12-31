# Jarinko Chie - Bakudan Musume no Shiawase Sagashi (J)

Jarinko Chie - Bakudan Musume no Shiawase Sagashi (Japan).nes

- MD5: ebac536968b5b47214c455bf88f3d044
- SHA1: 0fbdab8ec6ea29f9305acf44f1401162ee25afbf
- SHA256: 7f3d05d9145044cbdf8e957ba0b49298e6a5acf29c81b52521d6e3efc6aed4a9

## Secrets

### A code with unknown effect

1. On the title screen press **Up, Up, Down, Down, Left, Right, Left, Right, B, A**.

The code is accepted, but you notice nothing. It seems to be meant for faster text, but the game goes back to the normal speed when the story begins.

Confirmed in the emulator: the code is accepted, and the first texts are just as fast with it as without it.

## Technical details

Mapper 23, 8x16K PRG, 32x8K CHR. NMI $C058, RESET $C001, IRQ $C0AD.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C319. new `$F5`, held `$F1`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: Konami code

On the title screen press **Up, Up, Down, Down, Left, Right, Left, Right, B, A** (bank 3 $BF5C, table $BF8C). `$69` becomes **2 instead of 4**.
In play `$39` may rise only up to `$69` ($D384), so it is a limit of some kind (perhaps energy or difficulty). What the player notices I cannot say from code only.

Seen in MesenCE (26 December 2026): the code sets `$69` = 2 instead of 4. `$39` counts frames up to `$69` before the next step of a text ($D384), so 2 would mean faster text. But when the story begins `$69` is 4 again ($BC84 in bank 1), and the first texts ran at the same speed with and without the code.
