# Baseball (U)

Baseball (USA, Europe).nes

- MD5: 3ff8a8578c037867077eb9fb29072142
- SHA1: c800bbf3e32e7d2e3378decbae3a8ea1930d875e
- SHA256: c895a9ed8474344e1582b713b2aa0d85250c0388d274728bfc810857be84e9fa

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 0, PRG 1x16K, CHR 1x8K. NMI $C046, RESET $C40B, IRQ $C43E.

Status: **from code, not yet run.**

### Result: no secret codes found

Pad routine $C0A7 (called in NMI): held `$11`/`$12`, new `$15`/`$16` (pad 1 / pad 2).
`$13`/`$14` (held) and `$17`/`$18` (new) are the same values reordered for the batting and fielding side (`$0F`/`$10`).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All button checks are ordinary single-button ones:

| Address | Check | Use |
|---|---|---|
| $C786 | Select | title: 1 or 2 players (`$40`) |
| $C0D8 | Start, pad 1 | title: start ($C49C); in game: pause |
| $C48C | Select / Start | after a game: title / new game |
| $C81A-$C849 | Left, Right, A | team selection |
| $D20A, $D27B, $D2D4, $D2F7, $D387, $D4A9-$D4EB, $DB23, $E077, $E101 | A, B, directions | play |

No code compares input with a stored sequence, counts presses, or tests a button combination.

### Reset

$C40B clears all RAM $0000-$07FF. No warm-boot signature, so repeated Reset does nothing.
