# WWF WrestleMania - Challenge (J)

WWF WrestleMania - Challenge (Japan).nes

- MD5: bc5a276429d3d67eceb33892f3700e53
- SHA1: 50edd95b48b5cb2ab25343fcdcb4fe90b4d36cc2
- SHA256: eff845222700ec873d7936579b320d7f348f111b0d97a996b1c69961b40c08d3

## Secrets

### Special move

Turn the D-pad **Up, Right, Down, Left** twice, quickly, and press **A** or **B**.

You need enough power for it. This may be in the manual.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C000, RESET $FFB5, IRQ $C018.

Status: **from code.** Nothing was run.

Buttons: `$03DE`/`$03DF` held, `$03E4`/`$03E5` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$D2F0-$D337, list $D338, each step within 20 frames; sets `$03F6` = 2. Needs `$03D7` of 2 or more. The American version uses Select instead.
