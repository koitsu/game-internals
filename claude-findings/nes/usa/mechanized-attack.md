# Mechanized Attack (U)

Mechanized Attack (USA).nes

- MD5: fa3b936f46d6081d04a47e2e414fe6a9
- SHA1: c6700830d5e6b3db6c26b3d8fb5f5fd2884b0b3d
- SHA256: a360ab422d43fdabe804e89dabfb8401a8904a2a4db66eb1d269b1e5ebcb3f1d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 4x16K PRG, 16x8K CHR. NMI $CE2A, RESET $C000, IRQ $CF0C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $CFEF, bank 3 $D08B. Buttons in `$42`, `$09`, `$0A`, `$0F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 3 $C10D: "EmiApple"
