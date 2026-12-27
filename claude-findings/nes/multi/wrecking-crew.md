# Wrecking Crew (World)

Wrecking Crew (World).nes

- MD5: 34696fd23e71282b92ceb5dadf1ea36a
- SHA1: 444ad5a33aecc1a2f59df3d91517b948a39235ec
- SHA256: 2ff140b5c71cd75495f3d446695758dc9dc0575fac8c73e8783d0a1948bdadfe

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $9BB7, RESET $9ACD, IRQ $9ACD.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $9E33, bank 0 $BA18. Buttons in `$1A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
