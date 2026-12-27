# Capcom Barcelona '92 (J)

Capcom Barcelona '92 (Japan).nes

- MD5: a17eef159c7a743deaeac453eb09ba4c
- SHA1: 8a17081f0a9b31f70f4046b00e9f2444ce68c72a
- SHA256: f87747ac697d34f6742783849c3acd650f919916c1af00a0690889128e84824a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C0F8, RESET $FFD8, IRQ $C1F9.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C3A6. Buttons in `$89`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $C0CA: "make softwar"
