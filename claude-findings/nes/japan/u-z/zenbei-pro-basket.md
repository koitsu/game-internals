# Zenbei Pro Basket (J)

Zenbei Pro Basket (Japan).nes

- MD5: fd3fd72a9dd55bf7e1b3738f1e17394c
- SHA1: 80414d9ddcd02404568fab998b7e69d2183e295a
- SHA256: 8572b722467e1f414550d24761bcf2a566e4a472dc2e439d62a61ba4e7733d1b

## Secrets

### Short game

Hold exactly **A + Down** on **controller 2** while you switch the console on or press **Reset**. The clock of the game now runs about twice as fast.

Partly confirmed: the game accepted the buttons in the emulator. The speed comes from reading the code. The American version, [All-Pro Basketball](../../usa/a-e/all-pro-basketball.md), has the same secret.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C26C, RESET $FFD0, IRQ $C2AD.

Status: **read in the code; tried in MesenCE.** No match was played.

Pad routine: the controllers are read at bank 7 $C66A. Buttons: `$06` / `$07` controllers 1 and 2 held, `$08` / `$09` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$C172 `lda $07; cmp #$84` stores 8 instead of $0F in `$E8`, the start value of the divider `$6B` of the clock ($F15E, $F162). Address and code are the same as in the American version.

Seen: `$E8` = 8 with the buttons, $0F without.

### Other checks

Bank 0 $825D: A + B held on a controller during a match goes to state `$27` = 8 and remembers which player asked (`$93`). This looks like a normal function (time-out or change of players), but it was not tried.
