# Yoshi's Cookie (U)

Yoshi's Cookie (USA).nes

- MD5: 47a1eca2a0b5942149fafb4ad883f61e
- SHA1: b19b67e59dd6bab7977e24e0052de7b48ae214a4
- SHA256: ea416fff4a2d207236aa31a7abd2d41f06fe0a53486f485b109ed127be11a45a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 8x8K CHR. NMI $C5C8, RESET $F6DD, IRQ $D2E7.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F5D0. Buttons in `$CC`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
