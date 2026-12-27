# Taito Basketball (J)

Taito Basketball (Japan).nes

- MD5: cc81c3e1ca5bf98e050a4e322beb900d
- SHA1: c993fec488625ee0f3960282a28b022178e0b665
- SHA256: cfa49fa2be38098e2e7a4376f120741dc69d285a11a9ee0f9f6c6ef2ae12e46d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E2DD, RESET $E12D, IRQ $FFF9.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E89C. Buttons in `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
