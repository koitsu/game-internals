# WWF WrestleMania - Challenge (U)

WWF WrestleMania - Challenge (USA).nes

- MD5: 8dbf0557b2b48eb62b029c15b2a1bf68
- SHA1: abc235f8563dea0610831a88a593f5e949eb8726
- SHA256: 8f51123d7a32d409bce0a9dfa50a19ba98580878b05010d9d8cdb03d359894c7

## Secrets

### Special move

Hold **Select** and press **A** or **B**.

You need enough power for it. This may be in the manual.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C000, RESET $FFCD, IRQ $C018.

Status: **from code.** Nothing was run.

Buttons: `$03DE`/`$03DF` held, `$03E4`/`$03E5` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$D2F0 and $D6A8 `and #$20`. Needs `$03D7` of 2 or more. The Japanese version wants the D-pad turned around twice instead.
