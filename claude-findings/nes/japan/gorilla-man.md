# The Gorilla Man (J)

Gorilla Man, The (Japan).nes

- MD5: 2377df3f6909fa9fd858ab03791e8db9
- SHA1: b57f39e01414a95bb1bdc90c51e1c705d46173f9
- SHA256: 6df877425759c7c805e2e23a01f7bc0f79540dfc1b7afb3733480e39e2e6e516

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $C106, RESET $FFB0, IRQ $C103.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 31 $CAD1, bank 31 $CB51. Buttons in `$66`, `$67`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
