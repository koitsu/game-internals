# The Bard's Tale (J)

Bard's Tale, The (Japan).nes

- MD5: 9a2fcd332f9403135eb0386ffc9cf11b
- SHA1: b850f90c64d5af520ac54ef2b2a850b8cf63ae8b
- SHA256: 8b1cf7e84664cc63eabd71cc422582ffd9406fe24af0dcde7afae1abd1ff1e5d

## Secrets

### Sound test

1. Switch the console on and wait for the title with PRESS START BUTTON.
2. Hold **B + Select + Up** on controller 1 and press **Start**. Hold nothing else.
3. Instead of PRESS START BUTTON you see サウンド テスト 01.
4. **Down** goes to the next number and **Up** to the one before, from 01 to 24. **A** plays it.

There is no way back to the game: press Reset.

Confirmed: tried in the emulator. With B + Select + Start, without Up, the title stayed. That A plays the number comes from the code; we did not listen.

The American version does not have this sound test.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C3C3, RESET $C000, IRQ $C000.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 15 $E972. `$03BC` = held buttons, `$03BD` = those of the time before.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The odd places are ordinary: Start skips the text of the opening (bank 14 $84A2), the rest are menus.

### Sound test

Bank 14 $82C9 compares the held buttons on the title with $1E (B, Select, Start and Up, exactly) and goes to $BC36. `$0254` is the number, 0 to $17; the screen shows one more. $BC6E: A plays it ($EB92), $BC7E: Down, $BC8F: Up. The loop $BC66 has no end.

Seen in MesenCE (31 December 2026): $1E held on the title: $BC36 ran and the text changed. Down, Down, Up: `$0254` = 1, 2, 1. Control run with B + Select + Start: $BC36 did not run.

Correction: this file had the order of the button bits the wrong way round. The pad routine puts the first button (A) into bit 0. That is why the check for $1E had not been noticed.

Read again on 31 December 2026: the other places are walking, the menus and the fights, each for one button. Controller 2 is not read. Reset ($C000) looks at no buttons.
