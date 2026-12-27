# Nagagutsu o Haita Neko - Sekai Isshuu 80 Nichi Daibouken (J)

Nagagutsu o Haita Neko - Sekai Isshuu 80 Nichi Daibouken (Japan).nes

- MD5: 528dada6c1c81a7cc798497008d5fd73
- SHA1: dacdd94051ae885e66565df245783f82c82191a7
- SHA256: 59cfbd0721744f807e7d3fed22ef61c84dedd4e492da86876362e32de9f60712

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $9255, RESET $800C, IRQ $92EE.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $959E. Buttons in `$02`, `$04`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
