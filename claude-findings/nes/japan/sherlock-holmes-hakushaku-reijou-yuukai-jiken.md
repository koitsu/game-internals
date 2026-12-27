# Sherlock Holmes - Hakushaku Reijou Yuukai Jiken (J)

Sherlock Holmes - Hakushaku Reijou Yuukai Jiken (Japan).nes

- MD5: bf99110081ac4a7ad014ea8e9154ad49
- SHA1: 7fa394d8e9da41752b1cab4a99c5e43d720e89c5
- SHA256: 8db7339cff896516df08e19f2c0546a4865726f2e0c8d699ae124cce371fa957

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C981, RESET $D3C0, IRQ $D3C0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C954. Buttons in `$08`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
