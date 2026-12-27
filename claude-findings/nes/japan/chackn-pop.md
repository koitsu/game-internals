# Chack'n Pop (J)

Chack'n Pop (Japan).nes

- MD5: 966073ea926a2e0e9a296b8f4c75d956
- SHA1: 97d6645d2a16fe8c6e117f999fa88615e3be9590
- SHA256: 2d33f07f6ebe35892c447c01d292947f317ceb847bbaba81dfacc9f204a725b8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $86A9, RESET $8000, IRQ $8731.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $CA84. Buttons in `$F0`, `$F2`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
