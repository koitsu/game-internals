# Kouryuu Densetsu Villgust Gaiden (J)

Kouryuu Densetsu Villgust Gaiden (Japan).nes

- MD5: 111179878dfe348610d5515fba2d5371
- SHA1: 3dadaea8e1097cff5e5fc1c0865764abbf0a43db
- SHA256: 70ad9a71367ac575adac60781c15d6950812cb64fb776522091a5a7533e60c26

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $F6A2, RESET $FF50, IRQ $F71B.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $EC94. Buttons in `$25`, `$24`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The three lists at bank 2 $A21A are the right orders of three things in a puzzle. "OHTA" is the mark of the save RAM.
