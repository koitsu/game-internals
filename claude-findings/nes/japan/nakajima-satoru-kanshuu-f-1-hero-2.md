# Nakajima Satoru Kanshuu - F-1 Hero 2 (J)

Nakajima Satoru Kanshuu - F-1 Hero 2 (Japan).nes

- MD5: 73584500cc80988b62fdec3c10f0c0f3
- SHA1: ef544121214ea27ba33bc5430242f6ac8c056f1d
- SHA256: 293c433a6bffe2ce8ac0e935339c86a423b96fc2a8a007e976dd8253e4938a8b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FB12, RESET $F9C6, IRQ $01FD.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E907. Buttons in `$0302`, `$0300`, `$18`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
