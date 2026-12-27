# Karaoke Studio Senyou Cassette - Top Hit 20 Vol. 1 (J)

Karaoke Studio Senyou Cassette - Top Hit 20 Vol. 1 (Japan).nes

- MD5: 6f1221a85642691a43d53f3332d118c1
- SHA1: 2ff6aa21cd76bc0f88d1bf21abeb7ea349e51468
- SHA256: 8f8ebabfc4a59da07b294d70b368076f8671557cbc1596a0166a3f92f82bfde3

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 188, 16x16K PRG, no CHR ROM. NMI $FFFF, RESET $FFFF, IRQ $FFFF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $AD38. Buttons in `$2D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
