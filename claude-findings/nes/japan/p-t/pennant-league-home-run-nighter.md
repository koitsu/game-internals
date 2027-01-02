# Pennant League!! - Home Run Nighter (J)

Pennant League!! - Home Run Nighter (Japan).nes

- MD5: 6d825f6c8f3a59c1228ae9b9cdba4893
- SHA1: 30b02626f7432213b828ab245d7b0335d7b5baf5
- SHA256: aec816a1d69f9c2de7f029d2c7a008bce1d0f349ed3e1a2ceca0651f1c26318d

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C05D, RESET $FFD0, IRQ $C0AE.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $D4C3. Held buttons in `$C7` (controller 1) and `$C8` (controller 2, without Select and Start), the directions as a number in `$BD` and `$BE`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison at $D764 looks for HOMERUN NIGHTE in the save RAM, to see whether it holds a game. The tests of two buttons at bank 3 $BBDE, $BC54 and $BCCB are a direction together with B, for running to a base; bank 6 $8245 is A with one direction, for a throw.

In the game the buttons are read as `$C7,x`, where x is the player who bats or throws. Controller 2 alone is tested only when its player chooses a team (bank 7 $DD74) and in a menu during the game (bank 7 $E57B). Select (bank 7 $E4CB) puts $FF into `$0500`, and Start ($E533) puts 0 there again. This is a menu of the normal game. Reset (bank 7 $D50B) clears the memory and looks at no buttons.
