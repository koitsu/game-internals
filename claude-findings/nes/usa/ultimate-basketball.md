# Ultimate Basketball (U)

Ultimate Basketball (USA).nes

- MD5: adb40c91dbc6971ad51da6a5824b6a6e
- SHA1: e482f78415cdb0326b909c39e47b085187ab6714
- SHA256: 3ca1b3c0905a2d329e256d4e203e035be960036545beade4361d438dfe5c99a5

## Secrets

### The clock runs twice as fast

Hold exactly **A + Down** on controller 2 and press **Reset**; let go when the title appears. By the code the game clock then runs at double speed in every match, until the next Reset.

Partly confirmed: the emulator showed that the game accepts the buttons and changes the setting. The faster clock itself comes from reading the code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E2DD, RESET $E12D, IRQ $FFF9.

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at bank 7 $E898. Buttons in `$07`, `$0150`, `$0151`, `$0152`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 7 $E1BA `lda $07; cmp #$84` puts 1 in `$9F`, otherwise 2. `$9F` is used at $F3CF for the clock. This is the same code as in the Japanese version (Taito Basketball).

### Test notes

With A + Down held through Reset `$9F` was 1, without buttons 2.
