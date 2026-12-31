# Jigoku Gokuraku Maru (J)

Jigoku Gokuraku Maru (Japan).nes

- MD5: 2d57cf802c17106e6f3ab664393c3abd
- SHA1: 06011588743fc29e120cdbe5e49cbecb6ae72d45
- SHA256: ca55ef449fd9cbc0ae969c4ee4428161a5aff6ef96c022033e48cdb86d83b5aa

## Secrets

### Level select, and help from controller 2

1. Wait until the opening story is over and the title screen is shown. There press on **controller 2**: **A 8 times**, **B 4 times**, **Right 16 times**.
2. Before a level, **Up** and **Down** on controller 1 change the number of the level.
3. During a level, use controller 2: **Up** and **Down** change your energy, and **A** finishes the level.

It is the same code as in the American version ([kabuki-quantum-fighter.md](../../usa/k-o/kabuki-quantum-fighter.md)).

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F8B1, RESET $F747, IRQ $01FD.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $F361. `$0380` new, `$037E` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Kabuki Quantum Fighter.

### Secret: controller 2 cheats

**On the title press on controller 2: A 8 times, B 4 times, Right 16 times** (bank 6 $BB36).

It does two things:

- **Level select:** before a level, Up and Down on controller 1 change the number of the level (bank 6 $BBD8-$BC07, `$068B`).
- **Helper in the game:** on controller 2, Up and Down change your energy, and A finishes the level ($C66A-$C6C6).

It is the same code as in the American version ([kabuki-quantum-fighter.md](../../usa/k-o/kabuki-quantum-fighter.md)).

Seen in MesenCE (26 December 2026): after the code, Up changed AREA 1 START to AREA 2 START, and A on controller 2 ended the level at once. Changing the energy was not tried in this version. The title screen appears only after the long opening story, about 25 seconds after switching on.
