# Hokuto no Ken 4 - Shichisei Haken Den - Hokuto Shinken no Kanata e (J)

Hokuto no Ken 4 - Shichisei Haken Den - Hokuto Shinken no Kanata e (Japan).nes

- MD5: d72fc0676ae28fbdde98fbbbaf1e1ab2
- SHA1: 8272ea411a97eb9c30a42a6d33fef50cd7940374
- SHA256: 6237aafed56a8f137a79deaf2c0e0caf9094bd82c61165c6fda0a4ab6b161a7d

## Secrets

None found. The part of the program that uses the controller was read by hand: every place tests one ordinary button, and controller 2 is never used.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C232, RESET $FFF3, IRQ $C384.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 12 $B782.

### Buttons, read by hand

Correction: the scan did not find the pad routine. It is at bank 12 $B728 to $B7A4 and reads each controller until two readings are equal. `$6FE2` = controller 1 held, `$6FE3` = controller 2 held, `$6FE4`/`$6FE5` = new presses.

About 98 uses of `$6FE4` and 22 of `$6FE2` were looked at; all are ordinary tests of single buttons. The two variables of controller 2 are never read.

### Result: not checked

The scan did not find where this game keeps the buttons, so nothing can be said about secret codes. The code has to be read by hand.
