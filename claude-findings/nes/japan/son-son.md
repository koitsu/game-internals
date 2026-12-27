# Son Son (J)

Son Son (Japan).nes

- MD5: f624795fda6d9229eec000a4737f7e65
- SHA1: 208e86563881f2969bf981b29cca5a9a81793add
- SHA256: ceb0afd2af8274b46d7c4266927923391035336d59d2bf0b447c0854b87b1c92

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $808A, RESET $8000, IRQ $8212.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $81E8. Buttons in `$4E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
