# Dragon Buster (J)

Dragon Buster (Japan).nes

- MD5: abaf39f90c13bda0d7eb1e5e2c79230c
- SHA1: 07ac999e903c98ade44b7b2dcb7ba6fe62bc090c
- SHA256: 4e4ebd94cdd6d635c383ff8eebe78b57c3ee74a72000941144a705f239d2f8fc

## Secrets

### Start in the second half

1. On the title screen press **Right, Down, Up, Left, Right, A, B**, then **Start**. You have one try only; after a wrong button press Reset.
2. The game begins at round 13.

The same code works in the ending after round 12: you go on to the second half instead of the title screen.

Confirmed: round 13 was seen in the emulator. The one in the ending comes from reading the code.

## Technical details

Mapper 95, 8x16K PRG, 4x8K CHR. NMI $FB57, RESET $C000, IRQ $FC7D.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$1B`/`$1C` held, `$19` both, `$1A` previous. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Bank 4 $A669, table $A68C, step `$6E`. On the title it sets bit 7 of `$03EB`, and $FB1A starts at `$34` = $0C. In the ending $C398 goes on to $C07A.

Seen in MesenCE: `$34` = $0C and another map.
