# Super Spike V'Ball (U)

Super Spike V'Ball (USA).nes

- MD5: 95d3dd26a237290aff2a20c9e668fec9
- SHA1: a5e07e0e98d84f867eb17f1b3b0e7588f02ba089
- SHA256: 0d7c3c71c6ab8dc99bca7f5a104eab94bd735cf43cf6045c624238ec2aa617da

## Secrets

### Hidden choice in the mode menu

1. In the menu GAME MODE put the arrow on **1 PLAYER VS 1 PLAYER**.
2. Hold exactly **A + B** on controller 2 and press **Up**, **Down** or **Select** on controller 1.
3. By the code this picks a sixth mode that is not in the list, probably a match of the computer against itself. Start it with **Start**.

Not confirmed: in our tries the arrow only moved on as usual.

### Track ball entry in the options

By the code a seventh line TRACK BALL appears in the options when **A + B** are held on controller 2.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FF7E, RESET $FF7B, IRQ $FF81.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$17`/`$18` held, `$1B`/`$1C` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Mode menu

Bank 7 $CAA4 `lda $18; cmp #$C0`, `$65` = 2 (4 with the four-player adapter, bit 7 of `$3A`) becomes 5. Options: $D217, $D253.

Seen in MesenCE (2026-12-26): with `$65` = 2 and A + B held on controller 2, Down made it 3. `$18` stayed 0, so the check did not see controller 2. Not worked out why.
