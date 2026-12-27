# Yoshi no Cookie (J)

Yoshi no Cookie (Japan).nes

- MD5: 95dd612b12e364f360358d1719ba4ca4
- SHA1: f392cb891b98019b0621034d9c2f40474bc2f0ff
- SHA256: b0fe3825b4496cd7bfd7a5ddadd9f93456698ad646010076e71579b6108b55cd

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 8x8K CHR. NMI $C5BB, RESET $F6C2, IRQ $D2CF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F5B5. Buttons in `$CC`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
