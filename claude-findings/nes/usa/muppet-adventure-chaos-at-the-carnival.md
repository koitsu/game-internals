# Muppet Adventure - Chaos at the Carnival (U)

Muppet Adventure - Chaos at the Carnival (USA).nes

- MD5: 82e3c83dabc9d3ae7f22f102afed6bf6
- SHA1: ac701fba31b4b7af56afb42c663978ef9b1f66aa
- SHA256: 919b1b243eef9a0e5aa3c375e7954255e2873a7b4b72dcb16a1158adfc391c61

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $D02A, RESET $FFE0, IRQ $D02A.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $EBBA. Buttons in `$0B`, `$04`, `$05`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
