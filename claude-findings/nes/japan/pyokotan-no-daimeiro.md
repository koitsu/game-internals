# Pyokotan no Daimeiro (J)

Pyokotan no Daimeiro (Japan).nes

- MD5: c7113378040636fdb1519a3d061622a3
- SHA1: 67fba2e82d78d512466d98bcc9fe11f8e229cb11
- SHA256: 0ca72351e1025d5dc18d2ae08f64b55c1c2d2fd74a790c557f593a453e1333bf

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

Unused test code of the developers is still in the game, but nothing starts it.

## Technical details

Mapper 69, 8x16K PRG, 16x8K CHR. NMI $D88D, RESET $FFD0, IRQ $D92A.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FB7E. Buttons in `$F2`, `$00`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Leftover: a stage select (`$AA` = 2) and a palette editor (`$AA` = $1F); nothing sets `$AA` to 2.
