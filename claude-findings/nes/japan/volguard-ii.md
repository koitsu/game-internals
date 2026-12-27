# Volguard II (J)

Volguard II (Japan).nes

- MD5: edbe3c8180d722809c809f193630d5df
- SHA1: ba68c987c83596a435d8152c82cfbb1480e2672f
- SHA256: f4b350ea859c6aedf52dbebda253ab75bc2e511a085bd38bb32c4c1760830b9b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $867F, RESET $8000, IRQ $8939.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $AC49. Buttons in `$27`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
