# Rockman 3 - Dr. Wily no Saigo! (J)

Rockman 3 - Dr. Wily no Saigo! (Japan).nes

- MD5: b24d6fb41b89a7575093ba27882ec018
- SHA1: df033bec111bbd9466bc972cfabb79770bd27576
- SHA256: b316d6ce3a62019d64186ba6630c3751f84b5b33d3be7a69b85999bcb1dbded6

## Secrets

### High jumps and safe pits with controller 2

These were test buttons of the developers. Hold them on **controller 2** during play:

| Hold on controller 2 | What happens |
|---|---|
| **Right** | Rockman jumps much higher, and falling into a pit does not kill him |
| **Up** | everything moves its pictures in slow motion |
| **Up + A** | the pictures stop completely |

**To get out of a pit:** hold **Right** on controller 2 and also hold **A** on controller 1.

Partly confirmed: the higher jump was tried in the emulator. The rest was not tried in this version. The code is the same as in the American version, [Megaman III](../../usa/k-o/megaman-iii.md), where all of it works.

The passwords of this version were not checked.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C000, RESET $FE00, IRQ $C143.

Status: **read in the code; tried in MesenCE.** Only the jump was run.

Pad routine: the controllers are read at bank 15 $C550. Buttons: `$14` controller 1 new, `$16` / `$17` controllers 1 and 2 held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Test buttons

`$17` = held buttons of controller 2.

| Hold | Effect | Code |
|---|---|---|
| Right | jump speed $08.00 instead of $04.E5 | $CEA9 |
| Right | a fall into a pit does not kill | $F0B3 |
| Up | animation at one eighth of the speed | $F145 |
| Up + A | animation stops | $F151 |

Seen just after the start of a jump: speed $07.00 with Right held, $03.E5 without. The addresses are a few bytes lower than in the American version; the tests are the same.
