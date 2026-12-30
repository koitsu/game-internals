# Ghoul School (U)

Ghoul School (USA).nes

- MD5: b1d10260401fc4bb69a7650e13fca21d
- SHA1: c11fa872b37552546d58c8cce2202750ecf76336
- SHA256: f0dc00ab6561997026cc21566bea27eed464f5d8372dd5c8f7d50a74bc9b8c17

## Secrets

### List of the makers

1. Wait until the title words GHOUL SCHOOL are on the picture.
2. Press **B, Up, B, B, Left, Select**.
3. The list of the makers appears.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C2B9, RESET $FFF1, IRQ $C324.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C221. `$045A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: a hidden screen

On the screen that the game shows as "room" $C9 (one of the title or story screens) press **B, Up, B, B, Left, Select** (bank 7 $E4DC, table $E4B9). The game goes to "room" **$CF** ($E512).
From code only I cannot say what is there.

Seen in MesenCE (26 December 2026): enter the code when the title words GHOUL SCHOOL are on the picture. The hidden screen is the **list of the makers**: produced by Garry Kitchen; story, program and music Scott Marshall; graphics Jesse Kapili; and more names.
