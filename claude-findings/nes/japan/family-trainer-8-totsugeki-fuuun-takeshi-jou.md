# Family Trainer 8 - Totsugeki! Fuuun Takeshi-jou (J)

Family Trainer 8 - Totsugeki! Fuuun Takeshi-jou (Japan).nes

- MD5: 111e2510bd3e606715e721e68c03fb55
- SHA1: f48c0c7da60069d9a603d3848e7ec868476a1cac
- SHA256: d85337b3e67363d675094edfb6de86b2728d03ae465a37e74c567bb87c7da65f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $FBF7, RESET $FAE0, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8E17. Buttons in `$46`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
