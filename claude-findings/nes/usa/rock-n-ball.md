# Rock 'n' Ball (U)

Rock 'n' Ball (USA).nes

- MD5: a0a1331da5fa85aadf7788ba66e45e23
- SHA1: 0c93d412a275f493d08016a73711be6de44a310b
- SHA256: 4112c4633568c2811e13690f42edd7b65b9539eef48ff60e8be6c5c06801d7a9

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 8x8K CHR. NMI $C1D1, RESET $F6BF, IRQ $C3B8.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C746. Buttons in `$03`, `$01`, `$044F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
