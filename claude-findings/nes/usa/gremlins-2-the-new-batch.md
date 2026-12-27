# Gremlins 2 - The New Batch (U)

Gremlins 2 - The New Batch (USA).nes

- MD5: 45e667b7b6276144c26bdb2956cc5641
- SHA1: fd6f6210de6e8917bd09613f6da7ed06b91292fb
- SHA256: 504fddf8e5429c16632662c3a042c71532c692e8651a482208e2868f075dcac9

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $E2DD, RESET $E3C6, IRQ $E36A.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C198. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
