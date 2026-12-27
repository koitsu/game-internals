# SD Keiji - Blader (J)

SD Keiji - Blader (Japan).nes

- MD5: 36aeedfe175357ddb1149d3b5a74ece1
- SHA1: 3edcceca6be6681238e79b315c7ec94b66918fba
- SHA256: 9aeeb899da64c4211bcc0de25b9ae8a5fbcc21fe9a89946c394128e63f6dd3cb

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 82, 8x16K PRG, 16x8K CHR. NMI $FCC1, RESET $FDDF, IRQ $FDDE.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $B876. Buttons in `$B5`, `$98`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
