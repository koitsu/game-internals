# Takahashi Meijin no Bouken-jima II (J)

Takahashi Meijin no Bouken-jima II (Japan).nes

- MD5: 5778aec4315ff84380deb4a4dd0e394e
- SHA1: 1ad426971885be52b5aaae9b0ee33c74fe93488e
- SHA256: 55fe19f82dba84b4227e7f898bd1b50cd42b1ad8c4d13b153cd2702a757d2e53

## Secrets

Both are the same in the American version, [Adventure Island II](../../usa/a-e/adventure-island-ii.md).

### Choose the island

1. On the title screen wait until START and CONTINUE are shown.
2. Press **Right, Left, Right, Left, A, B, A, B**. These must be the first eight buttons that you press there. If you press a wrong one, press Reset and try again.
3. A list of the eight islands opens (ワールド セレクト モード). **Up** and **Down** choose, **A** starts on that island.

After a game over on the second island or later the code does not work until you press Reset.

Confirmed: tried in the emulator.

### Keep your items when you continue

First you need a prize from one secret room. It is in one stage of the first island (しだのもり じま). That stage is a cave, and you can miss it, because the way over the island depends on the exits that you take.

**Get the prize:** the hidden entrance is on the ground in the late part of the cave, just after a step down. Jump about there until something pops out, and touch it. The room can be used only once.

**Use it:** after a game over choose CONTINUE on the title screen, hold any **direction** and press **Start**. You keep all your stored items.

It works until you choose START, press Reset or switch off.

Confirmed: the second part was tried in the emulator, with the prize, the items and the line CONTINUE set by hand. Without a direction, or without the prize, all items were lost. The secret room was not visited in this version; its place is taken from the code and from the American version, which has the same one.

### Leftover

Several test menus of the makers are still in the game (pictures, sounds, ending, staff list, a jump to any stage, items), but no way to open them was found.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E0CF, RESET $FFAE, IRQ $E163.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $E1C2. Buttons in `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Choose the island

- Bank 5 $9191 (called at $8A4E while `$D0` is less than 2) writes the first eight new presses (`$65`) to `$0320` (counter `$DF`) and compares them with the table $879E (runs at $A79E) `01 02 01 02 80 40 80 40`. If they are right, `$70` = $0B and `$71` = $0A: the list of the islands. $B817: `$D0` = line + 1.
- Correction: an earlier version of this file said that the code opens TEST MODE. That menu is another one, see below.

Seen in MesenCE (26 and 31 December 2026): the code opens the list with eight islands; `$DF` = 8, `$70` = $0B.

### Keep the items

- Bank 5 $8AE5: with CONTINUE (`$D8` not 0) and Start, $AB04 clears the five item counts `$07C8`-`$07CC`, unless a direction is held (`$67`) and `$03D0` is not 0.
- `$03D0` is set only at $B33B, prize 9 of the secret room, which is given if the room was entered from scene $20 (`$03D4`) and `$03D0` is still 0 ($B38B). START clears it ($8AD2).
- The tables with the scenes of the eight islands (bank 5 $A43E) and the objects of scene $20 are the same bytes as in the American version: scene $20 is only on the first island, at map position $12.

Seen in MesenCE (31 December 2026), `$D8` = 1 and two of each item set by hand: with `$03D0` = 1 and Right + Start all stay at 2; with Start alone, and with `$03D0` = 0 and Right + Start, all become 0.

### Menus that cannot be opened

- $8A6C and $8A75 would open the scene menu (`$70` = $0B, `$71` = 0) and another island menu (`$71` = 5), but nothing calls them. TEST MODE (`$70` = $0C: OBJ, CHA, SOUND, ENDING, STAFF, WARP, ITEM) is reached only from there with Select.
- The word DEBUG FL is the flag `$F8`. Only those menus set it ($B517, $B6A7). With it Select freezes the game, A on controller 2 goes on by one frame ($F4DF) or switches a colour editor in the pause ($F5D6), and B on controller 2 changes the player (bank 6 $AA7B).
