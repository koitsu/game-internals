# Chester Field - Ankoku Shin e no Chousen (J)

Chester Field - Ankoku Shin e no Chousen (Japan).nes

- MD5: 36ab0a194307722ed6105819a320ddab
- SHA1: 53e0ed5a09f2c5e6c9418ea00c1d847b87e55776
- SHA256: 13a89458ba093c60dd7f6c6dbcdec188db1b8453e13d3cfffcdbc71ffad204b8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C052, RESET $C000, IRQ $C052.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F326. Buttons in `$2D`, `$00`, `$01`, `$60`, `$2E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
