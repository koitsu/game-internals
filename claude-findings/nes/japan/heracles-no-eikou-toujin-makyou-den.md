# Heracles no Eikou - Toujin Makyou Den (J)

Heracles no Eikou - Toujin Makyou Den (Japan).nes

- MD5: 0c66d59c5c4e00ca5a99fbe30627ecee
- SHA1: 238424f16f8654ba560eff6eaf3e0a9ec49a3265
- SHA256: c53763cecc83b10f224525fc5122ac62e40c29f4a3e473597b9e50b0c1710a52

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C878, RESET $C840, IRQ $C8B9.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 6 $B8C2. Buttons in `$CB`, `$8E`, `$16`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
