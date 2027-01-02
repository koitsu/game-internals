# Kawa no Nushi Tsuri (J)

Kawa no Nushi Tsuri (Japan).nes

- MD5: 847288f5376ff7fcccffb0826a18f070
- SHA1: 8ad15b4d26610d164f19754e15f9afb8c1804796
- SHA256: b4c33fa5e2d7d55f6a8835abf7c61ea90675bce193c812556ae9b1439077648a

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C010, RESET $FFD0, IRQ $C000.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $E637, controller 1 only. Each button has its own variable, 1 while it is held: `$71` A, `$72` B, `$73` Select, `$74` Start, `$75` Up, `$76` Down, `$77` Left, `$78` Right. `$7A`, `$078F` and `$07C0` become 1 when A, B and Start are let go; the game uses them to see a new press.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Every use is ordinary: walking (bank 4 $8051 to $814C and its copies), A and B (bank 4 $A735 to $AC3D, bank 5 $AB7E, bank 6 $8059 and $831D), A or B to go on (bank 5 $B12F) and Start (bank 5 $A619, $B5C9 and $B705). Select is never used. Reset looks at no buttons. The CONTINUE of the title was not read for special words.
