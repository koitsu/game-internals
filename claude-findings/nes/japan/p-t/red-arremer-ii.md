# Red Arremer II (J)

Red Arremer II (Japan).nes

- MD5: eab6527ea24f830d9caaab57843000f3
- SHA1: db8235fa5167ee4b0c459f18f047593514ce57ce
- SHA256: 7acd93fc97b08f91871c8693465f5fc5199ba4d65748553a717776f5fa2f2ad0

## Secrets

### Master password

You start at the beginning of the game with 9 lives in reserve and all five powers.

1. On the title screen press **Start**. Choose the lower line, あくまのすうじ, with **Down** and press **A**.
2. Enter **14142135-1732050**. **Up** and **Down** change a digit, **Left** and **Right** move.
3. Press **A**.

The same number works in the American version, [Gargoyle's Quest II](../../usa/f-j/gargoyles-quest-ii-the-demon-darkness.md).

Confirmed: tried in the emulator. The numbers for lives and powers were read from memory; the game was followed only to the opening story.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FE00, IRQ $C144.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C1FF. new `$14`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The American version is [Gargoyle's Quest II](../../usa/f-j/gargoyles-quest-ii-the-demon-darkness.md).

### Secret: master password

Choose password and enter the 15 digits

**1414 2135 1732 050**

(`141421351732050`, the square roots of 2 and 3; bank 3 $9110, table $91DD). The same number works in the American version.

You start at the beginning with **9 lives in reserve** (`$39` = 9) and **all five powers** (`$64` = $1F).

Seen in MesenCE (26 December 2026): 141421351732050 is accepted: `$39` = $09 and `$64` = $1F, and the opening story begins. The made-up number 123456789012345 is not accepted and leaves `$39` = 2 and `$64` = 1. In the first menu Start does not choose a line; A does.
