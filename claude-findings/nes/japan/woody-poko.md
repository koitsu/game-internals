# Woody Poko (J)

Woody Poko (Japan).nes

- MD5: 2b843f3fa315cdfb004c52b356a0e3f4
- SHA1: 6563503d1eecb06a77691cfda78514c21a62893b
- SHA256: 6d0531e1091fcec1e36b5d7085743f0345e419182fee19f7014e94e51f9933f7

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C05F, RESET $C000, IRQ $C0EF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C128. Buttons in `$14`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
