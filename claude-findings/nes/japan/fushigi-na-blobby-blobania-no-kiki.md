# Fushigi na Blobby - Blobania no Kiki (J)

Fushigi na Blobby - Blobania no Kiki (Japan).nes

- MD5: eb252d29e350c70a50d0c0615fe3b14f
- SHA1: 970134b2062ce5ced0b3e2b09b5d79f5a7d00f74
- SHA256: 3683866c9584e9c7e4f9e7c7840ec9865a626dd3c7e354a742eafc85bacbcd57

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C85F, RESET $FFBF, IRQ $C8C2.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $882B. Buttons in `$14`, `$15`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
