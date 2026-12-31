# Super Spike V'Ball + Nintendo World Cup (U)

Super Spike V'Ball + Nintendo World Cup (USA).nes

- MD5: 1b8c3e1b3e357bd2821ae1058d97f538
- SHA1: ef1f365b3325037c6f040fb7bcbaa81f95eba105
- SHA256: fb40baf3ea41b0ed2b65268f367d0a1ceb475a26397a94f9caabf1525e95b109

## Secrets

### Choose the length of a match

1. On the first screen (the title with the modes of Nintendo World Cup) hold **Select** on controller 1.
2. Press **A** 1 to 9 times: that is the number of minutes.
3. Let go of Select and press **Start**.

Not tried yet: this comes from reading the game's code. It works in the single cartridge.

### Hidden choice in the mode menu

1. In the menu GAME MODE put the arrow on **1 PLAYER VS 1 PLAYER**.
2. Hold exactly **A + B** on controller 2 and press **Up**, **Down** or **Select** on controller 1.
3. By the code this picks a sixth mode that is not in the list, probably a match of the computer against itself. Start it with **Start**.

Not confirmed: in the single cartridge nothing happened in our tries.

### Track ball entry in the options

By the code a seventh line TRACK BALL appears in the options when **A + B** are held on controller 2.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 47, 16x16K PRG, 32x8K CHR. NMI $FF5B, RESET $FF82, IRQ $E3AF.

Status: **from code.** Nothing was run.

Pad routine: the controllers are read at bank 7 $A822, bank 7 $B0D1. Buttons in `$1B`, `$DA`, `$0390`, `$3A`, `$DB`, `$0E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Where the codes are

V'Ball: bank 7 $8940; options $90BC, $90F8. World Cup: the same code as in [Nintendo World Cup](../k-o/nintendo-world-cup.md).
