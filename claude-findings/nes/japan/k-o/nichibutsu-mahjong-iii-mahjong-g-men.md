# Nichibutsu Mahjong III - Mahjong G Men (J)

Nichibutsu Mahjong III - Mahjong G Men (Japan).nes

- MD5: 16ea702b4a9c9508d5fe68a15809e5ab
- SHA1: 40823964f0c9e3bbc5c5fa6095f2c31aab0be76f
- SHA256: 3a6d73ab90a9795b401896b831c447d8d93c910df42b438b841b3e6980dc777f

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F793, RESET $FFD8, IRQ $E000.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C041. Buttons in `$F5`, `$07A3`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

"NIHONBUSSAN CO.,LTD." at bank 3 $8C19 is the mark of the save RAM. The list at bank 5 $8E0A is a special mahjong hand.
