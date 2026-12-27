# Harlem Globetrotters (U)

Harlem Globetrotters (USA).nes

- MD5: 290b95b93b196303c4af542a3768007d
- SHA1: abe84d80cacfbb127a2a9deeaae96ae26c87f345
- SHA256: 5fb0fa8b06472c882ad7dbd6f0635b9dbd2ca57ceb93613359aa44d9fdb6f8b0

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C7AF, RESET $BFC5, IRQ $C729.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 5 $96B4, bank 7 $F0CA. Buttons in `$32`, `$05B3`, `$33`, `$34`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
