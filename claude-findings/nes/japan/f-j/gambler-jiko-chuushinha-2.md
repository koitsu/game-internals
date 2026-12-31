# Gambler Jiko Chuushinha 2 (J)

Gambler Jiko Chuushinha 2 (Japan).nes

- MD5: 45a67d6a50a9c5967bd632521150d69d
- SHA1: 37de73386452f41da4a7edd6c12cb8ee58777200
- SHA256: ad8866de36113694888c045a5d37b60e38bb570764aa3c226145e5b3f38d67d0

## Secrets

### See the hands of the others

You need a third controller in the expansion port, and it must hold **B + Up + Down** at the start of a player's turn. A normal controller cannot press Up and Down together. In free play the menu on **Select** can show the hands too, so this helps little.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $E870, RESET $FFD8, IRQ $E937.

Status: **from code.** Nothing was run.

Pad routine: the controllers are read at bank 6 $80E9, bank 9 $82A7. Buttons in `$4A`, `$14`, `$1B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 9 $8292: only if `$6FF1` is not 0, bit 1 of $4016 is read as a third controller; $4C sets `$6FF7`-`$6FF9` and `$6522`. $8555 then draws the tiles face up.
