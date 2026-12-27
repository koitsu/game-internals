# Batman (U)

Batman - The Video Game (USA).nes

- MD5: 126ee911b9fd35500a44fa77c36719e8
- SHA1: 89f5206bf561352915f3f745227f98f008e66e86
- SHA256: 39adc19806dbe88224a07eda0ae6382a28c13b62deb3e5f3acf914f4bc109a21

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 4, PRG 8x16K, CHR 16x8K. NMI $ED2A, RESET $FFF6 (-> $EF12), IRQ $EE9A. Last bank fixed at $C000.

Status: **from code, not yet run.**

### Result: no secret codes found

Pad routine $C86E/$C89B (bank 7, reads twice until both reads agree): new `$F5`/`$F6`, held `$F7`/`$F8` (pad 1 / pad 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

| Address | Check | Use |
|---|---|---|
| bank 1 $86D7, $8712, $871E, $AB47, $AF42 | Start held | skips the intro |
| $DDBB | Start | in play: next weapon (`$A6`: 00 -> 50 -> C0 -> 60 -> 00) |
| $C7A2 / $C81A | Select | pause screen on / off |
| bank 4 $9BC0-$9C3A | Up, Down, Select; A, B, Start | CONTINUE / END screen: move; confirm |
| bank 2 $9053-$9CEE, bank 6 $96B2/$9729 | A, B, directions | play |

No reader of the pad 2 values was found. No code compares input with a stored sequence, counts
presses, or tests an unusual button combination. Bank 1 $9E81 is an unused copy of the pad routine.

### Reset

$EF12 clears $0000-$00FF, then $C570 clears RAM pages 2-7. There is no warm-boot signature, so
pressing Reset has no hidden effect.
