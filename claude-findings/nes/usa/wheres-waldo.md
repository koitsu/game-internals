# Where's Waldo (U)

Where's Waldo (USA).nes

- MD5: 3ebb353825598cab1b31a53e5da62afa
- SHA1: fafa5569cab753dcec6f59b4cde3425af69cce48
- SHA256: 975d8fa4ef5ee0ac6002ad90d44b62fde0915f3e926fdac576bf02682edfbf0f

## Secrets

### Extra special thanks

The first screen after switching on shows the copyright and the makers. While it is there:

1. Hold exactly **A + B + Select + Up + Left**.
2. Let go, then hold exactly **A + B + Start + Down + Right**.

A second page appears: EXTRA SPECIAL THANKS TO THE FOLLOWING, with ten names and "AND OF COURSE CRICKET". It works on controller 1 or 2. You have only as long as the first page stays, a few seconds.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E237, RESET $E000, IRQ $E468.

Status: **read in the code; tried in MesenCE.**

`$06` held on controller 1, `$07` on controller 2. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Bank 1 $A06F waits for `$06` or `$07` = $57, $A086 for $AB; `$02` is the time left. The two texts are at $A10B and $A21E.

At Reset `$06FC` to `$06FF` are compared with the letters RAND; this only decides whether the memory is cleared.

### Test notes

$57 was held for 30 frames at frame 100 and $AB after it; the second page appeared.
