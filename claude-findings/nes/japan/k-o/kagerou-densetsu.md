# Kagerou Densetsu (J)

Kagerou Densetsu (Japan).nes

- MD5: f38f170b2a911884b3cdcbaf2e35623f
- SHA1: 0823418ba06fe5f557e80a2c7bd89500dcd02dd1
- SHA256: dbc24a8754555ef4a4a39241cac8d90580151dc2cc4d3c7b45390527803b6171

## Secrets

### Bring a dead fighter back

1. When one of your three fighters is dead, press **A** on the map and choose the first line of the menu, ひとがえる (change the person). The three names come.
2. Hold **A + Up** on controller 2, and nothing else on it.
3. Choose with **A** on controller 1.
4. The dead fighter lives again. The other two each give him a quarter of their energy.

Confirmed: tried in the emulator.

### Test functions that cannot be used

A test that fills some numbers of the game is never reached. A test of the save memory asks for all four directions on controller 2 at the same time, which is not possible on a normal controller.

Tried, but it did not work: a normal controller cannot do it (found by reading the code, not by a test).

### Walk through everything on the map

Hold **A** on controller 2 while you walk on the map with controller 1. Trees no longer stop you, and by the code nothing else does.

Confirmed: tried in the emulator. Without A on controller 2 the same way was blocked at once.

### No enemies on the map

Hold **B** on controller 2 while you walk on the map. No enemy attacks you. By the code you can hold A and B together and have both.

Confirmed: tried in the emulator. 130 steps with B brought no fight; without it a fight began after 33 steps.

### Start a fight when you like, and choose a boss

1. On the map press **A** for the menu with ひとがえる, しょくじ and セーブ.
2. Press **Start**. A fight against an ordinary enemy begins at once.

If you hold buttons on controller 2 when the fight begins, a strong enemy comes instead:

| Held on controller 2 | Enemy |
|---|---|
| **A** | すいしょう |
| **B** | つちくれ |
| **A + B** | ふうび, in front of a castle |
| anything else, for example **Up** | かえん |

They are far too strong at the beginning. By the code the same happens in a fight that begins by itself, so let go of controller 2 if you only wanted to walk through the trees.

Confirmed: tried in the emulator with all four.

### A second player plays the enemy

1. On the map press **A** for the menu.
2. Press **Select** instead of Start. A fight begins, and the enemy now does only what **controller 2** says.

You can also choose the enemy in the same way as above, by holding buttons on controller 2 while you press Select.

Confirmed: tried in the emulator. The enemy came with Left and went away with Right. After Start it came and attacked by itself.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E80B, RESET $E72E, IRQ $E80A.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 6 $BAEC, bank 7 $E8CF. `$18` / `$1C` = held and new buttons of controller 1, `$1D` / `$21` = of controller 2.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Test code that is left over

- Bank 6 $BBE2 fills `$06E1`-`$06E9` with $A0 when you press B + Down on controller 1 and hold A + Up on controller 2. No call to it was found: **unused**.
- Bank 6 $BC4E (called from $BDBD): **A + Up** changes the counters `$077A`-`$077C`.
- Bank 7 $F347: with **A + B + Select + Start** held (wrong, see below) the game goes through the save memory; controller 2 takes part in it. It looks like a test or a way to erase the saved games. Do not try it with a saved game you want to keep.

### Other places with more than one button

- bank 6 $BBE2: `lda 1D; cmp #22; bne BC0E; lda 18; cmp #11; bne BC0E; jmp BBF1; lda #A0` (B + Down)
- bank 6 $BC4E: `lda 1D; cmp #11; bne BCCF; jsr BC14; lda 077A; beq BC69; lda 077B; beq BC88` (A + Up)
- bank 6 $BBE8: `lda 18; cmp #11; bne BC0E; jmp BBF1; lda #A0; sta 06E1; sta 06E2; sta 06E3` (A + Up)

### Read again in the code (26 December 2026)

Buttons: `$18` held and `$1C` new are controller 1, `$1D` held and `$21` new are controller 2. Order of the bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (bank 7 $E8CF).

**Bank 6 $BC4E is not a leftover.** $BDB4 waits for a new A on controller 1 (`$1C`) in a screen that lists three names ($0715, $071A, $071F) with a sign ($5D) at everyone whose number is 0. Then $BC4E runs with `$1D` = $11, that is A + Up on controller 2. `$077A`-`$077C` are the energy of the three fighters, loaded from the save memory $7FD3, $7FE3, $7FF3. If one of them is 0, a quarter of each of the other two (plus 1, $BCD0) is taken away and given to him. The result is saved again and `$047D`, the energy of the fighter in play, is loaded. If two are 0, only the first is helped. That these numbers are the energy follows from bank 4 $900C and bank 6 $A0F5, where hits are taken from `$047D`. How the screen is opened was not followed.

**Bank 7 $F347** needs the high half of `$1D` full, that is Up, Down, Left and Right together on controller 2, not A + B + Select + Start. It is a factory test of the save memory (bank 7 $F338, called with the machine switched on; it waits for A on controller 1 and checks $7F80 = $55 and $7FFF = $AA).

To test: one of `$7FD3`, `$7FE3`, `$7FF3` = 0, the screen with the three names, A + Up held on controller 2, A on controller 1: that number is no longer 0, the other two are smaller.

Seen in MesenCE (26 December 2026): map, A, first line, screen with the three names. The energy of the second fighter was set to 0 by hand ($7FE3; numbers in hexadecimal: 28, 0, 20). With A + Up held on controller 2 and A on controller 1 it became 1F, 14, 19. Without controller 2 it stayed 28, 0, 20.

### Controller 2 on the map and in fights

- Walls: bank 7 $D8AE tests the next square for all four directions. With A held on controller 2 (`$1D` bit 0) it answers 0 (free) at once.
- Enemies: after each step $D2E5 skips the draw for a fight ($FF00) when B is held on controller 2 (`$1D` bit 1).
- Menu: $D886 (Start) sets `$71` = 0, $D893 (Select) sets `$71` = 1. Both set `$0484` = 0 and begin a fight. In a fight bank 6 $B2F2 clears `$1D` and `$21` while `$71` = 0, so controller 2 works only with `$71` = 1.
- Boss: bank 6 $B62B, at the start of a fight with `$0484` = 0: if any button of controller 2 is held, A and B choose `$0484`: none of the two = 1, A = 2, B = 3, both = 4. $D254 sets `$0484` = 0 for the ordinary fights too.

Seen in MesenCE (31 December 2026): new game, map at (2,9). Left for 150 frames: stopped at column 1; with A on controller 2 it went on to column $0E of the next screen. Right and Left in turn: 33 steps and then $D301 (fight); with B on controller 2, 130 steps and $D301 never ran. Menu and Start: `$71` = 0, enemy きつつき. Menu and Select: `$71` = 1. Up, A, B and A + B held on controller 2: `$0484` = 1, 2, 3, 4. Control run: the menu left alone stayed open.

Read again on 31 December 2026: the other places are the fights, the menus and the names. The read of $4017 at bank 6 $BAEC (two bits of a light gun) leads to a routine that only returns ($FD24). Reset ($E72E) looks at no buttons.
