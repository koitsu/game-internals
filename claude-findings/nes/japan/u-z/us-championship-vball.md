# U.S. Championship V'Ball (J)

U.S. Championship V'Ball (Japan).nes

- MD5: ee3d88954e9e0eee363951f8cb23390e
- SHA1: 911650c0bd4e7d5ab1b291c21c0d3bc02885c896
- SHA256: 31fb9152d1aeab9657096ba5dc9ea3de3f2a9c04504385f49e7d819ff726a082

## Secrets

### Hidden choice in the mode menu

1. In the menu GAME MODE put the arrow on the last line.
2. Hold exactly **A + B** on controller 2 and press **Up**, **Down** or **Select** on controller 1.
3. By the code this picks a sixth mode that is not in the list, probably a match of the computer against itself. Start it with **Start**.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FF3F, RESET $FF3C, IRQ $FF42.

Status: **from code.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E8FD, bank 7 $F118. Buttons in `$1B`, `$0390`, `$1C`, `$3A`, `$49`, `$04`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Mode menu

Bank 7 $CAF1; the cursor `$65` must be 4. In the American version ([Super Spike V'Ball](../../usa/p-t/super-spike-vball.md)) our tries did not work.
