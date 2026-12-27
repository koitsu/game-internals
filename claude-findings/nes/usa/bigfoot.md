# Bigfoot (U)

Bigfoot (USA).nes

- MD5: 172d5e3f1946c4b8b6bc03dc17c51bad
- SHA1: 7b6844caa1507e64863e6959fbe0df9444a0e350
- SHA256: cafb492287f97acfc390deebbabffbe8d5c3924ec698a32bbe6aafb9c57f1f35

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F256, RESET $EC8F, IRQ $F259.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 5 $B9F6, bank 7 $F7D1. Buttons in `$069A`, `$0426`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
