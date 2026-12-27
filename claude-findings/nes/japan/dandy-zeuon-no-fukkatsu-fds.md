# Dandy - Zeuon no Fukkatsu (J) (disk)

Dandy - Zeuon no Fukkatsu (Japan).fds

- MD5: 48213467acb2473c7039710b803f321a
- SHA1: d770161f130ee3c2a5d66a7b60af7344f75381a2
- SHA256: 305bfed34d8b672401fbfaddd6d667e76586e4677580542c51a83293501e4bf1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 7 $A3BE. Buttons in `$9A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
