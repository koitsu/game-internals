# Star Luster (J)

Star Luster (Japan).nes

- MD5: 0cd981a0a7f666e616268e0a5ecab3d3
- SHA1: bab50a33472f3c7b3f18341a790787e0d559209e
- SHA256: 481ce7b0a3d3c4ed4cf99e34b5868c57933686897c7a5799515479ab9add3951

## Secrets

### Hidden colour test

1. Wait until the title has stopped moving.
2. Press **Select, B, A, Right, Left, Up, Select, B, Down, Right**. A wrong button starts it again.
3. Four signs (E, B, a star, two dots) and the line DATE 1234 appear on the title.
4. **Left** and **Right** choose one of eight colours of the picture, **Up** and **Down** change it.
5. **Start** goes back.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $E068, RESET $804C, IRQ $804C.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 0 $8150. new `$1A`/`$1B`, held `$18`/`$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: a hidden message

On the title screen press **Select, B, A, Right, Left, Up, Select, B, Down, Right** (bank 0 $8284, table $82DA). The game draws a short line of tiles on the screen (list at $82C3) and `$3C` = 3.
It is most likely the name of a maker or a small message. I did not decode the tiles.

### Read again: a colour test

The title is state `$3C` = 2 ($820A calls the check every frame; state 1 is the title moving in). New presses `$1A`, progress `$28`. After ten, $82C3 draws two lines: at $22ED the tiles AC AD AE AF with blanks between (they look like E, B, a star and two marks, the signs of the map), at $236C the tiles B4 B5 B6 01 02 03 04 (DATE 1234). They are samples to look at, not a message of the makers.

Then `$3C` = 3 ($82E4): Left/Right change `$28` (0 to 7), Up/Down change `$29` (0 to $3F, leaving out the forbidden blacks). $8383 writes it to one of eight places of the colour table at `$03F0` ($8348: 1, 2, 3, 5, 9, $0B, $0D, $0E). Start sets `$3C` = 0.

An earlier try on the title had no visible effect; probably the title was still moving in.

To test: title with `$3C` = 2, ten buttons: `$3C` = 3; Up: `$29` and `$03F1` change.

Seen in MesenCE (26 December 2026): the title was left alone from power-on; the ten buttons 400 frames after power-on (`$3C` = 2, `$31` = 0): `$3C` = 3 and the cockpit with DATE 1234. Right and Up changed `$28`, `$29` and the colour of the cockpit. At 480 and at 600 frames nothing happened: $8285 is called only while `$31` = 0, the first 256 frames after the title has come to rest without a button.
