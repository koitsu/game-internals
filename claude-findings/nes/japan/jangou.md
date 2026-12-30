# Jangou (J)

Jangou (Japan).nes

- MD5: 8c5156eee1b3d7a0e6a96397e21af9f6
- SHA1: e1de1fa7a7bbac0315f604beac74a6e296b89078
- SHA256: 30bfddf03f727124e2405620f34ae967a6185351a6e0b898fc73f2183627bfec

## Secrets

### Options while switching on

Hold **Start** and one of these buttons on controller 1 while you switch the console on or press **Reset**:

| Button | What you get |
|---|---|
| **A** | the computer seems to play for you |
| **B** | messages and waiting times are skipped |
| **Up** | **erases the saved game** |

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C003, RESET $FFD0, IRQ $FFD0.

Status: **from code.** Nothing was run.

Buttons: `$3A`/`$3B`, copy `$3C`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 15 $F9E1: with bit 3 of `$3C` (Start) set, Up calls $C878 (new save data), A sets `$6022`, B sets `$6020`. Where the two are used was only followed in part.
