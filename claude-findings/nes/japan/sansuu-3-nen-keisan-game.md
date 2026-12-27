# Sansuu 3 Nen - Keisan Game (J)

Sansuu 3 Nen - Keisan Game (Japan).nes

- MD5: c445c214796045ad0953fc6de530d48f
- SHA1: 41f39803504e53349a0e52e46f343365f840a276
- SHA256: a730b723bf33bb797a66fb2acabd657d399422150ce98f8b4c4f52d91f1ae6e6

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 185, 2x16K PRG, 1x8K CHR. NMI $8755, RESET $8000, IRQ $805E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8A0E. Buttons in `$6D`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
