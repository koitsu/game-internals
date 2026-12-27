# Kyouryuu Sentai Zyuranger (J)

Kyouryuu Sentai Zyuranger (Japan).nes

- MD5: be3d3640322205f0c91169fd9f1bc906
- SHA1: 654228fbc298260d680350634c93a4a05cb45834
- SHA256: fb23dc5b9e4d22c5cca8b68eb5aeff5ba78dc1ad46847772bdbf00810c1185eb

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $CF4F, RESET $FE00, IRQ $E8AB.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C665. Buttons in `$1A`, `$036B`, `$20`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
