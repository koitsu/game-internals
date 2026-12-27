# RoboCop 3 (U)

RoboCop 3 (USA).nes

- MD5: bc0f5f6cf8e0e162647c228fe06e5fe2
- SHA1: a3f056c79d9d141d074ee7c22c58098b4aaa65bc
- SHA256: c87d3719878e577faa7302f892815154aad3f8526dc3f75f3ef52fc443287aa8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C466, RESET $FF00, IRQ $C464.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 5 $94CC, bank 7 $D25B. Buttons in `$00`, `$03B0`, `$03AE`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
