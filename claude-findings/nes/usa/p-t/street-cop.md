# Street Cop (U)

Street Cop (USA).nes

- MD5: 88e4d9b33d5b44e08a2b3e707edd32ee
- SHA1: 303e9117532fa10bcf35fe63f59ef6a0d5568ebf
- SHA256: 93885152854a7b2904bdb6d179f665f6e731f0ee83f70479b92011a7635ef41c

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F942, RESET $FFD3, IRQ $FFF0.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $F2A2 for controller 1 (new buttons in `$031D`) and bank 7 $F2F9 for the Power Pad (new steps in `$0322` to `$0324`, feet on the mat in `$031F` to `$0321`).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The game is played on the Power Pad. Controller 1 has Start for the pause (bank 7 $C1D2) and the menu, and some of its buttons do the same special actions as steps on the mat (bank 7 $D356 to $D39E). No sequence and no unusual combination is tested.
