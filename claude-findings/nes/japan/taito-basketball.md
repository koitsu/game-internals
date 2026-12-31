# Taito Basketball (J)

Taito Basketball (Japan).nes

- MD5: cc81c3e1ca5bf98e050a4e322beb900d
- SHA1: c993fec488625ee0f3960282a28b022178e0b665
- SHA256: cfa49fa2be38098e2e7a4376f120741dc69d285a11a9ee0f9f6c6ef2ae12e46d

## Secrets

### The clock runs twice as fast

Hold exactly **A + Down** on controller 2 and press **Reset**; let go when the title appears. By the code the game clock then runs at double speed in every match, until the next Reset.

Partly confirmed: the emulator showed that the game accepts the buttons and changes the setting. The faster clock itself comes from reading the code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E2DD, RESET $E12D, IRQ $FFF9.

Status: **read in the code; the button check was tried in MesenCE.**

Pad routine: the controllers are read at bank 7 $E89C. Buttons in `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 7 $E1BA `lda $07; cmp #$84` puts 1 in `$9F`, otherwise 2. `$9F` is the number of times that eight frames pass before the clock goes down by one ($F3CE to $F3D5, bank 6 $8BEE).

A + B together during play (bank 6 $82C9) opens an ordinary screen of the match for the team that has the ball.

### Test notes

With A + Down held through Reset `$9F` was 1; with A + Down + Start, and without buttons, it was 2.
