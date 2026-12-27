# Hoshi o Miru Hito (J)

Hoshi o Miru Hito (Japan).nes

- MD5: ba8cf13e8d4ccd88609e42d4a76816ad
- SHA1: 6b13d406642c9e86b4197a3ac0a3f555778dd848
- SHA256: f67c78eb14481b20a77a18ca10b13a0b1ccf85fca8d15f8e71fcc3250efe312a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C023, RESET $C020, IRQ $C020.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CB5C. Buttons in `$17`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
