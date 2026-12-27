# Cobra Command (J)

Cobra Command (Japan).nes

- MD5: 625e1eb431fe6c3ff0fe67f4801776c5
- SHA1: bca75f6850c58538284ef2423ca65166239b87e6
- SHA256: a15540d97e471519cbed8db3087280559a698a3bbb0ba627e5058f0c5f9e94f8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C749, RESET $C000, IRQ $C7D5.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C466. Buttons in `$10`, `$96`, `$0F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
